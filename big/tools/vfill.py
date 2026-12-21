# Smooth support-free fill under an overhanging feature ("roof"), via stacked 2D SDFs + marching cubes.
# Envelope recursion (top -> down):  B = closefill(F_{k+1} > 0) inside zone_k ;  F_k = max(min(sdf(B) - slope*dz, Zsdf_k), O_k)
# zone_k = columns under the roof (roof projection grown inward by `inner`), only below the roof bottom in that column.
# Fill = {F > 0} minus model  ->  G = min(F, -O)  -> marching cubes -> decimate -> manifold.
import numpy as np, manifold3d as mf
from scipy import ndimage as ndi
from skimage import measure
from PIL import Image, ImageDraw
from ofill import M, VT, sl, geoms

def raster(g, x0, y0, dx, nx, ny):
    im = Image.new('L', (nx, ny), 0); d = ImageDraw.Draw(im)
    for p in geoms(g):
        if p.geom_type != 'Polygon': continue
        d.polygon([((x - x0) / dx, (y - y0) / dx) for x, y in p.exterior.coords], fill=1)
        for r in p.interiors:
            d.polygon([((x - x0) / dx, (y - y0) / dx) for x, y in r.coords], fill=0)
    return np.asarray(im, bool)

def sdf2(b, dx):
    if not b.any(): return np.full(b.shape, -1e3, np.float32)
    if b.all(): return np.full(b.shape, 1e3, np.float32)
    return ((ndi.distance_transform_edt(b) - ndi.distance_transform_edt(~b)) * dx).astype(np.float32)

def disk(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]; return x * x + y * y <= r * r + 0.5

def unionall(gs):
    from shapely.ops import unary_union
    return unary_union([g for g in gs if g is not None and not g.is_empty])

def vfill(Ms, roofs, zlo, zhi, dx=0.05, slope=1.2, sigma=1.0, close_r=0.6, inner=3.0, outer=0.6,
          minvol=0.5, target_tris=150000, extra_zone=None, ovl=0.12, depth=7.0, vgap=0.4, smooth_iters=0):
    """Ms: all manifolds of the object (model). roofs: manifolds whose undersides need the fill."""
    R = unionall([sl(r, z) for r in roofs for z in np.arange(zlo, zhi, 0.15)])
    bx = R.buffer(inner + 1.5).bounds
    x0, y0 = bx[0] - dx, bx[1] - dx; nx, ny = int((bx[2] - bx[0]) / dx) + 3, int((bx[3] - bx[1]) / dx) + 3
    zs = np.arange(zhi, zlo - 1e-9, -dx)
    # roof bottom per column
    hb = np.full((ny, nx), np.nan, np.float32)
    for z in zs:
        b = raster(unionall([sl(r, z) for r in roofs]), x0, y0, dx, nx, ny); hb[b] = z
    p0 = ~np.isnan(hb)
    d_in, idx = ndi.distance_transform_edt(~p0, return_indices=True)
    hbn = hb[idx[0], idx[1]]
    proj = ndi.binary_dilation(p0, disk(int(round(outer / dx))))
    # fill allowed in roof columns, and up to `inner` mm inward (towards the body) under the roof
    colz = ndi.binary_fill_holes(proj) & (d_in * dx <= inner) | proj
    if extra_zone is not None: colz &= raster(extra_zone, x0, y0, dx, nx, ny)
    G = np.empty((len(zs), ny, nx), np.float32); OO = np.empty_like(G); FF = np.empty_like(G); F = None; r = int(round(close_r / dx)); st = disk(r)
    lr = np.full((ny, nx), -1e9, np.float32)
    for k, z in enumerate(zs):
        rb = raster(unionall([sl(r, z) for r in roofs]), x0, y0, dx, nx, ny); lr[rb] = z
        lrn = lr[idx[0], idx[1]]
        Zb = colz & (lrn >= z) & (lrn - z <= depth)
        O = sdf2(raster(unionall([sl(m, z) for m in Ms]), x0, y0, dx, nx, ny), dx)
        if F is None: F = O
        else:
            B = F > 0
            Bc = ndi.binary_closing(np.pad(B, r), st)[r:-r, r:-r]
            Bc = B | ((Bc | ndi.binary_fill_holes(Bc)) & Zb)
            F = np.maximum(np.minimum(sdf2(Bc, dx) - dx * slope, sdf2(Zb, dx)), O)
        G[k] = np.minimum(F, -O); OO[k] = O; FF[k] = F
    if vgap:
        model = OO > 0; solid = model | (G > 0); n = int(round(vgap / dx)); up = np.zeros_like(model); dn = np.zeros_like(model)
        for s_ in range(1, n + 1):
            up[s_:] |= solid[:-s_]; dn[:-s_] |= model[s_:]
        gap = ~solid & up & dn & ndi.binary_dilation(G > 0, iterations=int(round(1.0 / dx)))
        G = np.where(gap, np.maximum(G, 0.15), G); del up, dn, model
    if ovl:
        near = ndi.binary_dilation(G > 0, iterations=3)
        G = np.where(near, np.minimum(FF, -OO + ovl), G)
    # vertical overlap into the model above/below the fill (layer-quantisation safety)
    model = OO > 0; Gp = G.copy()
    for s_ in range(1, 4):
        dn = np.full_like(G, -1.0); dn[s_:] = Gp[:-s_]   # value of the voxel s_ above
        up = np.full_like(G, -1.0); up[:-s_] = Gp[s_:]   # value of the voxel s_ below
        G = np.where(model & (dn > 0), np.maximum(G, np.minimum(dn, 0.1)), G)
        G = np.where(model & (up > 0), np.maximum(G, np.minimum(up, 0.1)), G)
    del OO, FF, model, Gp, dn, up
    if sigma: G = ndi.gaussian_filter(G, sigma)
    G = np.pad(G, 1, constant_values=-1.0)
    v, f, _, _ = measure.marching_cubes(G, 0.0)
    kk, j, i = v[:, 0] - 1, v[:, 1] - 1, v[:, 2] - 1
    V = np.c_[x0 + i * dx, y0 + j * dx, zhi - kk * dx]; T = f[:, ::-1].copy()
    if target_tris and len(T) > target_tris:
        import pyfqmr
        s = pyfqmr.Simplify(); s.setMesh(V, T); s.simplify_mesh(target_count=target_tris, aggressiveness=5, preserve_border=True, verbose=0)
        V, T, _ = s.getMesh()
    if smooth_iters:
        import trimesh
        tm = trimesh.Trimesh(V, T, process=False)
        trimesh.smoothing.filter_taubin(tm, lamb=0.5, nu=-0.53, iterations=smooth_iters); V = np.asarray(tm.vertices)
    m = mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(T, np.uint32)))
    if m.status() != mf.Error.NoError:
        import trimesh
        tm = trimesh.Trimesh(V, T, process=True); tm.fill_holes(); trimesh.repair.fix_normals(tm)
        m = mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(tm.vertices, np.float32), tri_verts=np.ascontiguousarray(tm.faces, np.uint32)))
    assert m.status() == mf.Error.NoError, m.status()
    if m.volume() < 0: raise RuntimeError('inverted')
    comps = [c for c in m.decompose() if c.volume() > minvol]
    m = mf.Manifold.batch_boolean(comps, mf.OpType.Add) if comps else mf.Manifold()
    return m
