# Mesh decimation with error control; painted meshes are decimated per colour region with locked borders
import numpy as np, pyfqmr, trimesh, manifold3d as mf
from scipy.spatial import cKDTree

def _simp(V, T, target, border=True, agg=7):
    s = pyfqmr.Simplify(); s.setMesh(np.ascontiguousarray(V, np.float64), np.ascontiguousarray(T, np.int32))
    s.simplify_mesh(target_count=int(target), aggressiveness=agg, preserve_border=border, verbose=0)
    V2, T2, _ = s.getMesh(); return np.asarray(V2), np.asarray(T2, np.int64)

def is_manifold(V, T):
    e = np.sort(np.vstack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), axis=1)
    _, cnt = np.unique(e, axis=0, return_counts=True)
    if (cnt != 2).any(): return False
    try:
        m = mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(T, np.uint32)))
        return m.status() == mf.Error.NoError and m.volume() > 0
    except Exception:
        return False

def _cp(mesh, pts, chunk=4000):
    out = []
    for k in range(0, len(pts), chunk): out.append(trimesh.proximity.closest_point(mesh, pts[k:k + chunk])[1])
    return np.concatenate(out)

def deviation(V0, T0, V1, T1, n=40000):
    """exact two-sided surface deviation (sampled): returns (99.9th pct, max) in mm"""
    a = trimesh.Trimesh(V0, T0, process=False); b = trimesh.Trimesh(V1, T1, process=False)
    rng = np.random.default_rng(0)
    pb = trimesh.sample.sample_surface(b, n, seed=1)[0]; pa = trimesh.sample.sample_surface(a, n, seed=2)[0]
    d = np.r_[_cp(a, pb), _cp(b, pa)]
    return float(np.percentile(d, 99.9)), float(d.max())

def weld(V, T, tol=1e-6):
    q = np.round(V / tol).astype(np.int64); _, idx, inv = np.unique(q, axis=0, return_index=True, return_inverse=True)
    T2 = inv.reshape(-1)[T]; keep = (T2[:, 0] != T2[:, 1]) & (T2[:, 1] != T2[:, 2]) & (T2[:, 0] != T2[:, 2])
    return V[idx], T2[keep], keep

def decimate_plain(V, T, ratio, tol=0.02):
    for r in (ratio, ratio * 1.5, ratio * 2.2, min(0.9, ratio * 3.2)):
        V2, T2 = _simp(V, T, len(T) * r, border=False)
        if not is_manifold(V2, T2): continue
        e99, emax = deviation(V, T, V2, T2)
        if e99 <= tol: return V2, T2, r, e99, emax, tol
    return V, T, 1.0, 0.0, 0.0, tol

def decimate_painted(V, T, paint, ext, ratio, tol=0.02):
    col = np.where(paint == 0, ext, paint)
    for r in (ratio, ratio * 1.5, ratio * 2.2):
        Vs, Ts, Cs = [], [], []; off = 0
        for c in np.unique(col):
            f = np.where(col == c)[0]; sub = T[f]; u, inv = np.unique(sub.ravel(), return_inverse=True)
            sv = V[u]; st = inv.reshape(-1, 3)
            if len(st) > 200: sv, st = _simp(sv, st, len(st) * r, border=True)
            Vs.append(sv); Ts.append(st + off); Cs.append(np.full(len(st), c)); off += len(sv)
        V2 = np.vstack(Vs); T2 = np.vstack(Ts); C2 = np.concatenate(Cs)
        V2, T2, keep = weld(V2, T2); C2 = C2[keep]
        if not is_manifold(V2, T2): continue
        e99, emax = deviation(V, T, V2, T2)
        if e99 <= tol:
            p2 = np.where(C2 == ext, 0, C2).astype(paint.dtype)
            return V2, T2, p2, r, e99, emax, tol
    return V, T, paint, 1.0, 0.0, 0.0, tol
