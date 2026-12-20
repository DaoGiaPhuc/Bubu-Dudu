# Detachable, locking stand.
# - The figure is cut off just above its old base disc (a whole number of 0.16 mm layers, so every
#   colour-change pause only moves down and stays on a layer boundary).
# - Each foot gets a TAPERED SLIDING DOVETAIL channel in its sole: closed at the front (hard stop, nothing
#   visible from the front), open at the back. The base carries two matching rails.
#   Fit: set the figure ~6 mm behind its spot, push it forward until it stops. The dovetail undercut keeps
#   it from lifting or tipping; the taper wedges it snug exactly at the stop.
# - The base is wide (dia 43 mm) and centred under the figure's centre of mass.
# Printability: rail flanks lean ~18 deg from vertical (no support), channel roof is a ~4.3 mm bridge,
# channel mouth is chamfered against elephant's foot.
import numpy as np, manifold3d as mf
from shapely.geometry import Polygon, LineString
from shapely.ops import polylabel

CUTS = dict(bubu=2.24, dudu=2.08)  # old base tops: Bubu 2.128, Dudu 2.0 -> next multiple of 0.16 above
CUT = 2.08
# dovetail (half widths, mm)
DT_WB, DT_WT, DT_H = 1.4, 2.0, 1.8     # rail: 2.8 wide at the root, 4.0 at the top, 1.8 high (0.6 undercut each side)
DT_TAPER = 0.15                         # rail/channel half width shrinks by this much at the leading (front) end
CLR_S, CLR_T = 0.12, 0.2                # side / top clearance at the home position
MOUTH = 0.3                             # chamfer at the channel mouth (first-layer squish)
WALL_F, BACK_IN = 1.6, 0.4              # front wall ahead of the stop; rail ends this far inside the foot's back
BASE_R, BASE_T = 21.5, 3.5

def to_manifold(V, T, fid=None):
    m = mf.Mesh(vert_properties=np.ascontiguousarray(V, np.float32), tri_verts=np.ascontiguousarray(T, np.uint32),
                face_id=None if fid is None else np.ascontiguousarray(fid, np.uint32))
    M = mf.Manifold(m); assert M.status() == mf.Error.NoError, M.status()
    return M

def from_manifold(M):
    m = M.to_mesh(); V = np.asarray(m.vert_properties)[:, :3].astype(np.float64); T = np.asarray(m.tri_verts).astype(np.int64)
    return V, T, m

def revolve(profile, segs=96):
    return mf.Manifold.revolve(mf.CrossSection([np.asarray(profile, np.float64)]), segs)

def hull(pts): return mf.Manifold.hull_points(np.asarray(pts, np.float64))

def tapered_prism(x, y0, y1, z0, z1, hw0, hw1, taper):
    """trapezoid section in x-z (half width hw0 at z0, hw1 at z1), running y0 (front, narrowed by taper) -> y1"""
    P = []
    for y, d in ((y0, taper), (y1, 0.0)):
        P += [(x - hw0 + d, y, z0), (x + hw0 - d, y, z0), (x - hw1 + d, y, z1), (x + hw1 - d, y, z1)]
    return hull(P)

def feet_info(M, z0, z1):
    """per foot: centre x (deepest point of the sole region kept over the channel height) and the
    front/back extent of the foot along the channel line at every height"""
    zs = np.linspace(z0 + 0.03, z1, 7); polys = None; slices = []
    for z in zs:
        P = [Polygon(c).buffer(0) for c in M.slice(z).to_polygons() if len(c) > 2]
        P = [p for p in P if p.area > 20]; slices.append(P)
        polys = P if polys is None else [a.intersection(b) for a in polys for b in P if a.intersects(b)]
        polys = [p for p in polys if p.area > 5]
    out = []
    for p in polys:
        if p.geom_type != 'Polygon': p = max(p.geoms, key=lambda g: g.area)
        c = polylabel(p, 0.02); x = c.x
        ylo, yhi = [], []
        for P in slices:
            for q in P:
                s = q.intersection(LineString([(x, -100), (x, 100)]))
                if s.is_empty or not q.contains(c.buffer(0.01)) and q.distance(c) > 3: continue
                ys = np.array(s.coords if s.geom_type == 'LineString' else [pt for g in s.geoms for pt in g.coords])[:, 1]
                ylo.append(ys.min()); yhi.append(ys.max())
        out.append(dict(x=x, y=c.y, inr=p.exterior.distance(c), front=max(ylo), back_min=min(yhi), back_max=max(yhi)))
    return sorted(out, key=lambda f: f['x'])

def cut_body(V, T, paint, foot_paint, CUT=CUT):
    """figure body cut flat at CUT, with a dovetail channel in each sole; returns V, T, paint, feet"""
    M = to_manifold(V, T, np.arange(len(T)))
    M = M.trim_by_plane((0, 0, 1), CUT)
    feet = feet_info(M, CUT, CUT + DT_H + CLR_T + 0.2)
    cutters = []
    for f in feet:
        hw_top = DT_WT + CLR_S
        assert f['inr'] >= hw_top + 1.0, f"foot too narrow for the channel: {f['inr']:.2f}"
        y0 = f['front'] + WALL_F; f['y0'] = y0; f['y1'] = f['back_min'] - BACK_IN
        assert f['y1'] - y0 > 3.0, 'channel too short'
        sl = (DT_WT - DT_WB) / DT_H                                  # flank slope (half width per mm)
        z0, z1 = CUT - 1.0, CUT + DT_H + CLR_T
        hw0 = DT_WB + CLR_S - sl * 1.0                               # extended 1 mm below the sole
        hw1 = DT_WB + CLR_S + sl * (DT_H + CLR_T)
        cutters.append(tapered_prism(f['x'], y0, f['back_max'] + 3.0, z0, z1, hw0, hw1, DT_TAPER))
        # mouth chamfer
        cutters.append(tapered_prism(f['x'], y0, f['back_max'] + 3.0, CUT - 1.0, CUT + MOUTH, DT_WB + CLR_S + MOUTH + 1.0, DT_WB + CLR_S, DT_TAPER))
    M = M - mf.Manifold.batch_boolean(cutters, mf.OpType.Add)
    V2, T2, m = from_manifold(M)
    fid = np.asarray(m.face_id).astype(np.int64)
    p2 = paint[np.clip(fid, 0, len(paint) - 1)].copy()
    tz = V2[T2][:, :, 2]; cen = V2[T2].mean(1)
    new = np.all(np.abs(tz - CUT) < 1e-3, axis=1)                    # sole cap
    for f in feet:                                                    # channel faces
        new |= (np.abs(cen[:, 0] - f['x']) < DT_WT + CLR_S + MOUTH + 0.1) & (cen[:, 2] < CUT + DT_H + CLR_T + 0.05) & (cen[:, 1] > f['y0'] - 0.05)
    p2[new] = foot_paint
    return V2, T2, p2, feet

def make_base(feet, cx, cy):
    """base centred at (cx, cy) in figure coordinates (feet given in figure coordinates, sole at z=0)"""
    r = 1.0
    prof = [(0, 0), (BASE_R - 0.4, 0), (BASE_R, 0.4), (BASE_R, BASE_T - r)]
    for a in np.linspace(0, np.pi / 2, 10)[1:]:
        prof.append((BASE_R - r + r * np.cos(a), BASE_T - r + r * np.sin(a)))
    prof += [(0, BASE_T)]
    B = revolve(prof, 240).translate((cx, cy, 0))
    rails = []
    for f in feet:
        z0, z1 = BASE_T - 0.3, BASE_T + DT_H
        sl = (DT_WT - DT_WB) / DT_H
        rails.append(tapered_prism(f['x'], f['y0'], f['y1'], z0, z1, DT_WB - sl * 0.3, DT_WT, DT_TAPER))
    B = B + mf.Manifold.batch_boolean(rails, mf.OpType.Add)
    V, T, _ = from_manifold(B)
    return V, T
