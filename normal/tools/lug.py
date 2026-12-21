# Sturdy hanging lug: a solid arched tab with a through hole (axis = Y, so the figure hangs facing front),
# rooted 2.5 mm into the part below and flared into its surface with a fillet that follows the slope.
# The weakest layer (just above the surface) carries ~10 x 4.6 mm of material plus the fillet,
# about 4x the cross-section of a 2.7 mm wire loop.
import numpy as np, open3d as o3d
from skimage.measure import marching_cubes
from ring import surface_z, smin

def smax(a, b, k): return -smin(-a, -b, k)

def make_lug(meshes, x0, y0, **kw):
    # retry with a slightly different grid if decimation leaves a defect
    for res, target in [(0.055, 40000), (0.052, 40000), (0.055, 36000), (0.058, 44000), (0.05, 50000)]:
        V, T, info = _make_lug(meshes, x0, y0, res=res, target=target, **kw)
        if info['watertight'] and info['selfint'] == 0: break
    return V, T, info

def _make_lug(meshes, x0, y0, half_w=5.0, half_t=2.3, r_hole=2.25, clear=2.0, embed=2.5,
             flare=1.8, flare_len=1.1, edge=0.7, res=0.055, target=40000):
    span_x, span_y = half_w + flare + 1.5, half_t + flare + 1.5
    # surface height on a 2D grid around the lug
    xs = x0 + np.arange(-span_x, span_x + res, res); ys = y0 + np.arange(-span_y, span_y + res, res)
    GX, GY = np.meshgrid(xs, ys, indexing='ij')
    hs = surface_z(meshes, np.c_[GX.ravel(), GY.ravel()]).reshape(GX.shape)
    assert np.isfinite(hs).all(), 'lug footprint is not fully over the part'
    under = (np.abs(GX - x0) <= r_hole + 0.6) & (np.abs(GY - y0) <= half_t + flare)
    zc = hs[under].max() + clear + r_hole                     # hole sits fully above the fillet
    z0 = hs.min() - embed - 0.5; z1 = zc + half_w + 0.6
    zs = np.arange(z0, z1 + res, res)
    GX, GY, hs, zs = GX.astype(np.float32), GY.astype(np.float32), hs.astype(np.float32), zs.astype(np.float32)
    X = GX[..., None]; Y = GY[..., None]; Z = zs[None, None, :]; H = hs[..., None]
    qx, qy, qz = X - x0, Y - y0, Z - zc
    d = Z - H                                                  # height above the local surface
    fl = flare * np.exp(-np.clip(d, 0, None) / flare_len)       # fillet flare, follows the slope
    w = half_w + fl - edge; t = half_t + fl - edge
    prof = np.where(qz > 0, np.hypot(qx, qz) - (half_w - edge), np.abs(qx) - w)
    prof = smax(prof, (H - embed) - Z, 0.5)                    # rooted below the surface
    ey = np.abs(qy) - t
    sdf = np.hypot(np.clip(prof, 0, None), np.clip(ey, 0, None)) + np.minimum(np.maximum(prof, ey), 0) - edge
    hole = np.hypot(qx, qz) - r_hole
    sdf = smax(sdf, -hole, 0.45)                               # rounded hole mouths
    v, tri, _, _ = marching_cubes(sdf, 0.0, spacing=(res, res, res))
    v = v + np.array([xs[0], ys[0], zs[0]])
    m = o3d.geometry.TriangleMesh(o3d.utility.Vector3dVector(v), o3d.utility.Vector3iVector(tri.copy()))
    m = m.simplify_quadric_decimation(target).remove_degenerate_triangles().remove_unreferenced_vertices()
    V = np.asarray(m.vertices); T = np.asarray(m.triangles)
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]
    vol = np.einsum('ij,ij->i', a, np.cross(b, c)).sum() / 6
    if vol < 0: T = T[:, ::-1].copy(); vol = -vol
    m = o3d.geometry.TriangleMesh(o3d.utility.Vector3dVector(V), o3d.utility.Vector3iVector(T))
    # cross-section just above the highest surface point under the lug (the layer that would break first)
    zcut = hs[(np.abs(GX - x0) <= half_w) & (np.abs(GY - y0) <= half_t)].max() + 0.3
    k = np.searchsorted(zs, zcut); area = (sdf[:, :, k] < 0).sum() * res * res
    info = dict(zc=round(float(zc), 2), top=round(float(V[:, 2].max()), 2), surf=(round(float(hs.min()), 2), round(float(hs[under].max()), 2)),
                area_mm2=round(float(area), 1), vol=round(float(vol), 1), watertight=m.is_watertight(),
                selfint=len(np.asarray(m.get_self_intersecting_triangles())))
    return V, T, info
