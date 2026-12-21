# Clean, solid face paint with crisp edges.
# 1) The face labels are rasterised in a head-centred angular projection (metric, 0.02 mm/px).
# 2) Each feature is cleaned: holes filled (no unpainted specks), eyes and cheeks replaced by their
#    best-fit ellipse, other shapes (mouths) smoothed to remove the triangle zig-zag.
# 3) The mesh is cut exactly along the new outlines (marching triangles on a signed-distance field),
#    so colour boundaries are smooth curves instead of triangle staircases.
import numpy as np, scipy.ndimage as ndi
from PIL import Image, ImageDraw

PX = 0.02      # mm per raster pixel
R0 = 20.0      # radius used to turn angles into mm

def proj(X, ctr):
    q = X - ctr
    return np.c_[np.arctan2(q[:, 0], -q[:, 1]) * R0, np.arctan2(q[:, 2], np.hypot(q[:, 0], q[:, 1])) * R0]

def build_fields(V0, T, lab, ctr, feat_mask, second_mask, smooth_px=8, ellipse_ok=0.93):
    """V0: geometry used for rasterising (original, raised features). lab: per-tri bool masks.
    feat_mask: triangles of the feature colours (all of them); second_mask: the 2nd colour (pink/orange)."""
    uv = proj(V0, ctr)
    tri = uv[T]
    sel = feat_mask
    lo = tri[sel].reshape(-1, 2).min(0) - 1.5; hi = tri[sel].reshape(-1, 2).max(0) + 1.5
    W, H = (np.ceil((hi - lo) / PX)).astype(int)
    img = Image.new('L', (int(W), int(H)), 0); dr = ImageDraw.Draw(img)
    def draw(mask, val):
        P = (tri[mask] - lo) / PX
        for p in P: dr.polygon([tuple(p[0]), tuple(p[1]), tuple(p[2])], fill=val)
    draw(feat_mask & ~second_mask, 1); draw(second_mask, 2)
    L = np.array(img).T.astype(np.int8)                          # L[ix, iy]
    feat = ndi.binary_fill_holes(L > 0)
    # filled pixels take the nearest painted label (unpainted specks inside a feature disappear)
    _, (ix, iy) = ndi.distance_transform_edt(L == 0, return_indices=True)
    L = np.where(feat, L[ix, iy], 0)
    comp, nc = ndi.label(feat)
    out = np.zeros_like(L)
    gx, gy = np.meshgrid(np.arange(L.shape[0]), np.arange(L.shape[1]), indexing='ij')
    info = []
    for k in range(1, nc + 1):
        m = comp == k
        if m.sum() < 200: continue                               # dust
        labs = np.unique(L[m]); area = m.sum()
        sl = ndi.find_objects(m.astype(int))[0]
        xs, ys = gx[m].astype(float), gy[m].astype(float)
        mx, my = xs.mean(), ys.mean(); cov = np.cov(np.vstack([xs, ys]))
        ev, evec = np.linalg.eigh(cov); rad = 2 * np.sqrt(ev)
        ell_area = np.pi * rad[0] * rad[1]
        # how well an ellipse explains the shape (IoU)
        d = np.stack([gx - mx, gy - my], -1) @ evec
        inside = (d[..., 0] / rad[0]) ** 2 + (d[..., 1] / rad[1]) ** 2 <= 1
        iou = (inside & m).sum() / (inside | m).sum()
        if len(labs) == 1 and iou > ellipse_ok:
            out[inside] = labs[0]; info.append(('ellipse', int(labs[0]), round(iou, 3), (rad * PX).round(2)))
        else:
            # smooth each label of this component separately, then take the strongest
            ind = [ndi.gaussian_filter(((L == v) & m).astype(np.float32), smooth_px) for v in (1, 2)]
            bg = ndi.gaussian_filter((~m).astype(np.float32), smooth_px)
            stack = np.stack([bg] + ind); win = stack.argmax(0)
            near = ndi.binary_dilation(m, iterations=4 * smooth_px)
            out[near & (win > 0)] = win[near & (win > 0)]; info.append(('smooth', [int(v) for v in labs], round(iou, 3)))
    # signed distances (mm), negative inside
    def sd(mask): return (ndi.distance_transform_edt(~mask) - ndi.distance_transform_edt(mask)) * PX
    F1 = sd(out > 0); F2 = sd(out == 2)
    return dict(lo=lo, F1=F1.astype(np.float32), F2=F2.astype(np.float32), info=info)

def sample(F, lo, uv):
    idx = ((uv - lo) / PX).T
    return ndi.map_coordinates(F, idx, order=1, mode='nearest')

def cut(V, T, g, eps=1e-4):
    """Split every triangle crossed by g=0; returns V, T, parent index of each new triangle."""
    g = np.where(np.abs(g) < eps, eps, g)
    s = g > 0
    st = s[T]; mixed = st.any(1) & ~st.all(1)
    keep = np.where(~mixed)[0]; mt = np.where(mixed)[0]
    Tm = T[mt]; sm = st[mixed]
    # lone vertex: the one whose sign differs from the other two
    lone = np.where(sm.sum(1) == 1, np.argmax(sm, 1), np.argmin(sm, 1))
    r = np.stack([lone, (lone + 1) % 3, (lone + 2) % 3], 1)
    A = np.take_along_axis(Tm, r, 1); a, b, c = A[:, 0], A[:, 1], A[:, 2]
    # new vertices on edges (a,b) and (a,c), shared between neighbouring triangles
    E = np.vstack([np.sort(np.c_[a, b], 1), np.sort(np.c_[a, c], 1)])
    ue, inv = np.unique(E, axis=0, return_inverse=True)
    t = g[ue[:, 0]] / (g[ue[:, 0]] - g[ue[:, 1]])
    newV = V[ue[:, 0]] + t[:, None] * (V[ue[:, 1]] - V[ue[:, 0]])
    base = len(V); pab = base + inv[:len(a)]; pac = base + inv[len(a):]
    newT = np.vstack([np.c_[a, pab, pac], np.c_[pab, b, c], np.c_[pab, c, pac]])
    parent = np.r_[keep, mt, mt, mt]
    return np.vstack([V, newV]), np.vstack([T[keep], newT]), parent, len(newV)
