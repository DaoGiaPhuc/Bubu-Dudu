# Sturdy keyring loop: a torus (ring plane = XZ) sunk into the surface below it, joined by a flared collar.
# Tube 2.7 mm thick, hole 4.2 mm (fits a split ring / chain), at least 0.8 mm clear above the surface.
import numpy as np, open3d as o3d
from skimage.measure import marching_cubes

def surface_z(meshes, xy):
    sc = o3d.t.geometry.RaycastingScene()
    for V, T in meshes:
        sc.add_triangles(o3d.core.Tensor(V.astype(np.float32)), o3d.core.Tensor(T.astype(np.uint32)))
    r = np.c_[xy, np.full(len(xy), 200.0), np.zeros((len(xy), 2)), -np.ones(len(xy))].astype(np.float32)
    t = sc.cast_rays(o3d.core.Tensor(r))['t_hit'].numpy()
    return 200.0 - t

def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)

def make_ring(meshes, x0, y0, **kw):
    # retry with a slightly different grid if decimation leaves a defect
    for res, target in [(0.05, 40000), (0.047, 40000), (0.05, 36000), (0.053, 44000), (0.045, 50000)]:
        V, T, info = _make_ring(meshes, x0, y0, res=res, target=target, **kw)
        if info['watertight'] and info['selfint'] == 0: break
    return V, T, info

def _make_ring(meshes, x0, y0, r_tube=1.35, hole=2.1, clear=0.8, res=0.05, target=40000):
    R = hole + r_tube
    # highest surface point under the ring's footprint
    gx, gy = np.meshgrid(np.linspace(x0 - R - r_tube, x0 + R + r_tube, 25), np.linspace(y0 - r_tube, y0 + r_tube, 9))
    zs = surface_z(meshes, np.c_[gx.ravel(), gy.ravel()]); zs = zs[np.isfinite(zs)]
    ztop, zlow = zs.max(), zs.min()
    zc = ztop + clear + hole                      # hole bottom = ztop + clear
    zbot = zlow - 2.2 + 0.013                            # collar reaches well inside the part below
    lo = np.array([x0 - R - r_tube - 1.5, y0 - 3.5, zbot - 0.5]); hi = np.array([x0 + R + r_tube + 1.5, y0 + 3.5, zc + R + r_tube + 0.5])
    n = np.ceil((hi - lo) / res).astype(int) + 1
    X, Y, Z = np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij')
    qx, qy, qz = X - x0, Y - y0, Z - zc
    tor = np.sqrt((np.hypot(qx, qz) - R) ** 2 + qy ** 2) - r_tube
    # collar: cone from radius 2.9 at the bottom to the tube radius just below the hole
    ztip = zc - hole - 0.35
    f = np.clip((Z - zbot) / (ztip - zbot), 0, 1); rad = 2.9 + (r_tube + 0.15 - 2.9) * f
    col = -smin(-(np.hypot(qx, qy) - rad), -np.maximum(zbot - Z, Z - ztip), 0.6)   # rounded bottom edge
    sdf = smin(tor, col, 0.7)
    # keep the hole open
    hole_c = np.hypot(qx, qz) - (hole - 0.0)
    sdf = np.maximum(sdf, -np.maximum(hole_c, np.abs(qy) - 5))
    v, t, _, _ = marching_cubes(sdf, 0.0, spacing=(res, res, res))
    v = v + lo
    m = o3d.geometry.TriangleMesh(o3d.utility.Vector3dVector(v), o3d.utility.Vector3iVector(t.copy()))
    m = m.simplify_quadric_decimation(target).remove_degenerate_triangles().remove_unreferenced_vertices()
    V = np.asarray(m.vertices); T = np.asarray(m.triangles)
    info = dict(ztop=round(float(ztop), 2), zlow=round(float(zlow), 2), zc=round(float(zc), 2), top=round(float(V[:, 2].max()), 2),
                embed=round(float(zlow - zbot), 2), watertight=m.is_watertight(), selfint=len(np.asarray(m.get_self_intersecting_triangles())))
    return V, T, info
