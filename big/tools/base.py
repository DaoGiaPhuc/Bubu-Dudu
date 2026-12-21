# Detachable, locking stand (v5.6).
# - The figure is cut off just above its old base disc (a whole number of 0.16 mm layers, so every
#   colour-change pause only moves down and stays on a layer boundary).
# - Each foot gets a SELF-LOCKING TAPERED DOVETAIL channel in its sole: closed at the front (face side),
#   open at the back. The base carries two matching rails.
#   Rail and channel share the SAME taper (half width grows RATE mm per mm toward the back), so the fit
#   only tightens in the last millimetre: insert from the FRONT (figure set ~7-10 mm toward its face, heels
#   just ahead of the rails) and push it BACK until it wedges. Nominal zero clearance is reached
#   ~0.5-1 mm before the hard stop; a print that comes out tighter/looser only moves the seat a little
#   (0.1 mm of size error -> 0.1/RATE mm of travel) instead of jamming or rattling.
#   The taper half angle (atan RATE ~ 3.4 deg) is below the PLA friction angle, so the wedge holds by itself
#   and the undercut flanks pull the soles down onto the base.
# - The base is wide (dia 43 mm) and centred under the figure's centre of mass.
# Printability: rail flanks lean 25 deg from vertical (no support); the channel ceiling is a flat ~4.4 mm bridge with
# 0.3 mm head-room for sag (the figures set 'don't support bridges' so no support is put inside the channel);
# the channel mouth is chamfered against elephant's foot. (Optional gable roof / rail ridge: fix56.py roof/ridge, off.)
import numpy as np, manifold3d as mf
from shapely.geometry import Polygon, LineString
from shapely.ops import polylabel

import os
# SCALE: whole model enlarged S times (branch 'big'). Shape sizes scale with S; process values (clearances,
# chamfer for first-layer squish, taper rate, 0.16 mm layer grid) stay absolute so the lock behaves the same.
S = float(os.environ.get('SCALE', '1'))
_g = lambda z: round(np.ceil(z / 0.16 - 1e-9) * 0.16, 2)          # next multiple of 0.16 at or above z
CUTS = dict(bubu=_g(2.128 * S), dudu=_g(2.0 * S))  # old base tops: Bubu 2.128, Dudu 2.0 -> next multiple of 0.16 above
CUT = CUTS['dudu']
# dovetail (half widths, mm, at the back end y1 of the rail)
DT_WB, DT_WT, DT_H = 1.25 * S, 2.0 * S, _g(1.6 * S)   # rail: 2.5 wide at the root, 4.0 at the top, 1.6 high (0.75 undercut each side) at S=1
RATE = 0.07                             # half-width taper per mm of length (rail and channel identical)
CLR0 = 0.045                            # side clearance (per side) at the hard stop for a perfect print.
# FDM mating parts usually come out ~0.05-0.1 mm/side tighter than drawn, so a typical print wedges
# (zero clearance) ~0.5-1 mm before the stop; seat = (error - CLR0) / RATE
CLR_T = 0.3                             # roof head-room above the rail
MOUTH = 0.3                             # chamfer at the channel mouth (first-layer squish)
WALL_F, BACK_IN = 1.3 * S, 0.25          # front wall ahead of the stop; rail ends this far inside the foot's back
BASE_R, BASE_T = 21.5 * S, 3.5 * S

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

def prism(x, ya, yb, z0, z1, hw0a, hw1a, hw0b, hw1b):
    """trapezoid section in x-z (half widths hw0 at z0, hw1 at z1) given at ya and yb; hull between"""
    P = []
    for y, h0, h1 in ((ya, hw0a, hw1a), (yb, hw0b, hw1b)):
        P += [(x - h0, y, z0), (x + h0, y, z0), (x - h1, y, z1), (x + h1, y, z1)]
    return hull(P)

def dt_half(z, y, f, extra=0.0):
    """rail half width at height z above the base top / sole, at y (figure coords), for foot f"""
    sl = (DT_WT - DT_WB) / DT_H
    return DT_WB + sl * z - RATE * (f['y1'] - y) + extra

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
        assert f['inr'] >= DT_WT + 1.0, f"foot too narrow for the channel: {f['inr']:.2f}"
        y0 = f['front'] + WALL_F; f['y0'] = y0; f['y1'] = f['back_min'] - BACK_IN
        assert f['y1'] - y0 > 3.0, 'channel too short'
        ya, yb = y0, f['back_max'] + 3.0
        za, zb = -1.0, DT_H + CLR_T                                  # relative to the sole
        h = lambda z, y: dt_half(z, y, f, CLR0)
        cutters.append(prism(f['x'], ya, yb, CUT + za, CUT + zb, h(za, ya), h(zb, ya), h(za, yb), h(zb, yb)))
        # mouth chamfer (45 deg, MOUTH wide at the sole)
        m = lambda y: h(0, y)
        cutters.append(prism(f['x'], ya, yb, CUT - 1.0, CUT + MOUTH, m(ya) + MOUTH + 1.0, m(ya), m(yb) + MOUTH + 1.0, m(yb)))
    M = M - mf.Manifold.batch_boolean(cutters, mf.OpType.Add)
    V2, T2, m = from_manifold(M)
    fid = np.asarray(m.face_id).astype(np.int64)
    p2 = paint[np.clip(fid, 0, len(paint) - 1)].copy()
    tz = V2[T2][:, :, 2]; cen = V2[T2].mean(1)
    new = np.all(np.abs(tz - CUT) < 1e-3, axis=1)                    # sole cap
    for f in feet:                                                    # channel faces
        new |= (np.abs(cen[:, 0] - f['x']) < DT_WT + 0.6 + MOUTH + 0.1) & (cen[:, 2] < CUT + DT_H + CLR_T + 0.05) & (cen[:, 1] > f['y0'] - 0.05)
    p2[new] = foot_paint
    return V2, T2, p2, feet

PEAK_ANG = 50.0                         # channel gable pitch (fix56.py roof step); the rail ridge copies it
GAP_R = 0.50                            # vertical gap ridge -> roof (about 0.3 mm measured square to the roof; room for roof droop)
def make_base(feet, cx, cy, extra=0.0, peak=False):
    """base centred at (cx, cy) in figure coordinates (feet given in figure coordinates, sole at z=0).
    extra: grow the rails' half width (tolerance studies only)
    peak: give each rail a 50 deg ridge that fills the channel's gable roof (leaves ~0.25 mm clearance),
          so the assembled foot has no empty pocket above the rail."""
    r = 1.0
    prof = [(0, 0), (BASE_R - 0.4, 0), (BASE_R, 0.4), (BASE_R, BASE_T - r)]
    for a in np.linspace(0, np.pi / 2, 10)[1:]:
        prof.append((BASE_R - r + r * np.cos(a), BASE_T - r + r * np.sin(a)))
    prof += [(0, BASE_T)]
    B = revolve(prof, 240).translate((cx, cy, 0))
    rails = []
    for f in feet:
        za, zb = -0.3, DT_H
        h = lambda z, y: dt_half(z, y, f, extra)
        ya, yb = f['y0'], f['y1']
        rails.append(prism(f['x'], ya, yb, BASE_T + za, BASE_T + zb, h(za, ya), h(zb, ya), h(za, yb), h(zb, yb)))
        if peak:
            # follow the channel's gable (same section as fix56.py 'roof'): roof line from
            # (half width ha(y), z 1.85) to (0.03, apex). The ridge copies that line moved down by GAP_R.
            ha = lambda y: dt_half(DT_H, y, f, CLR0) + 0.02
            apex = DT_H + CLR_T + max(ha(f['y0']), ha(f['back_max'] + 3.0)) / np.tan(np.radians(PEAK_ANG))
            P = []
            for y in (ya, yb):
                hw = dt_half(zb, y, f); g0, z0 = ha(y), DT_H + CLR_T - 0.05   # nominal rail top half width; roof line foot
                k = (apex - z0) / (g0 - 0.03)                               # roof slope dz/dx
                # ridge flank parallel to the roof, GAP_R lower; starts at the rail top edge
                ztop_at = lambda x: z0 + (g0 - x) * k - GAP_R
                xr = 0.15
                assert ztop_at(hw) <= zb + 0.02, (ztop_at(hw), zb)
                e = extra                                                   # tolerance study: whole ridge grows/shrinks with the rail
                P += [(f['x'] - hw - e, y, BASE_T + zb - 0.01), (f['x'] + hw + e, y, BASE_T + zb - 0.01),
                      (f['x'] - xr - e, y, BASE_T + ztop_at(xr) + e * (np.hypot(1, k) - k)), (f['x'] + xr + e, y, BASE_T + ztop_at(xr) + e * (np.hypot(1, k) - k))]
            rails.append(hull(P))
    B = B + mf.Manifold.batch_boolean(rails, mf.OpType.Add)
    V, T, _ = from_manifold(B)
    return V, T
