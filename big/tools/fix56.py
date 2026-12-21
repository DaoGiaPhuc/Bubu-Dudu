# v5.6 print-robustness fixes applied on top of parts2.pkl -> parts3.pkl
import numpy as np, pickle, manifold3d as mf, trimesh, sys, os
from shapely.geometry import Polygon, Point, MultiPolygon, box
from shapely.ops import unary_union
sys.path.insert(0,'tools'); import base as BASE
S=BASE.S                      # branch 'big': model enlarged S times (shape sizes scale, process values stay absolute)
# shoe colour line (Bubu): 3.10 at S=1; scaled: just above the layer boundary nearest to 3.10*S
ZSH=3.10 if S==1 else round(0.2+0.16*round((3.10*S-0.2)/0.16)+0.02,2)
D=pickle.load(open(os.environ.get('BASEP','parts2.pkl'),'rb'))
STEPS=os.environ.get('STEPS','all')
OPT_IN={'roof','ridge'}   # gable channel roof + rail ridge: tried in v5.6/v5.6.1, kept OFF by request (plain dovetail, flat ceiling)
def on(s): return (STEPS=='all' and s not in OPT_IN) or s in STEPS.split(',')
def M(V,T):
    m=mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
    assert m.status()==mf.Error.NoError, m.status(); return m
def VT(m):
    mm=m.to_mesh(); return np.asarray(mm.vert_properties)[:,:3].astype(np.float64), np.asarray(mm.tri_verts).astype(np.int64)
def polys(m,z):
    g=None
    for c in m.slice(z).to_polygons():
        if len(c)>2:
            p=Polygon(c).buffer(0); g=p if g is None else g.symmetric_difference(p)
    return g if g is not None else Polygon()
def geoms(g): return [] if g.is_empty else (list(g.geoms) if hasattr(g,'geoms') else [g])
def extrude(g,z0,z1):
    cs=[np.asarray(r.coords)[:-1][::-1] if False else np.asarray(r.coords)[:-1] for p in geoms(g) for r in [p.exterior]+list(p.interiors)]
    # CrossSection wants CCW outers / CW holes: rebuild via orient
    from shapely.geometry.polygon import orient
    loops=[]
    for p in geoms(orient(g,1.0) if g.geom_type=='Polygon' else MultiPolygon([orient(q,1.0) for q in geoms(g)])):
        loops.append(np.asarray(p.exterior.coords)[:-1]); loops+= [np.asarray(r.coords)[:-1] for r in p.interiors]
    return mf.Manifold.extrude(mf.CrossSection(loops),z1-z0).translate((0,0,z0))
log=[]
# ---------- F11: close open tubes (antlers, garland wire) ----------
def cap_and_union(p):
    m=trimesh.Trimesh(p['V'],p['T'],process=True)
    parts=[]
    for b in m.split(only_watertight=False):
        V=b.vertices.copy(); T=b.faces.copy()
        if not b.is_watertight:
            # directed boundary edges
            E=np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]])
            key=lambda e:(min(e),max(e))
            from collections import Counter
            cnt=Counter(map(tuple,np.sort(E,1)))
            bd=[tuple(e) for e in E if cnt[tuple(sorted(e))]==1]
            nxt={a:b_ for a,b_ in bd}
            seen=set(); newT=[]; newV=[]
            for s in list(nxt):
                if s in seen: continue
                loop=[s]; seen.add(s); c=nxt[s]
                while c!=s: loop.append(c); seen.add(c); c=nxt[c]
                ci=len(V)+len(newV); newV.append(V[loop].mean(0))
                for i in range(len(loop)):
                    a,b_=loop[i],loop[(i+1)%len(loop)]
                    newT.append((b_,a,ci))
            V=np.vstack([V,newV]); T=np.vstack([T,newT])
        if trimesh.Trimesh(V,T,process=False).volume<0: T=T[:,::-1].copy()   # inside-out shell (e.g. antler tip balls) -> flip
        parts.append(M(V,T))
    U=mf.Manifold.batch_boolean(parts,mf.OpType.Add)
    return U
if on('repair'):
    for n in ('bubu','dudu'):
        for p in D[n]:
            m=trimesh.Trimesh(p['V'],p['T'],process=False)
            if p['paint'] is None and not m.is_watertight:
                U=cap_and_union(p); p['V'],p['T']=VT(U)
                log.append(f'repair {n} {p["name"]}: watertight={trimesh.Trimesh(p["V"],p["T"],process=False).is_watertight} vol={U.volume():.1f}')
# ---------- F2a: flat stems under the garland tips ----------
ZC=0.45
if on('tips'):
    n='dudu'
    for p in D[n]:
        if p['paint'] is not None or not (p['name'].startswith('Day_den') or p['name'].startswith('Bong_den')): continue
        m=M(p['V'],p['T']); g=polys(m,ZC)
        tip=[q for q in geoms(g) if abs(q.centroid.x)>20*S]
        if not tip: continue
        # a tip that only grazes the plate (section < 0.45 mm2 at ZC) takes its stem from the lowest height where
        # the section is at least 0.45 mm2 (scaled model: the left wire end sat 0.01 mm2 on the plate)
        keep=m; stems=[]
        for q in tip:
            z=ZC
            while q.area<0.45 and z<1.5:
                z=round(z+0.05,3); c=[r for r in geoms(polys(m,z)) if abs(r.centroid.x)>20*S and r.distance(q.centroid)<1.5]
                if c: q=max(c,key=lambda r:r.area)
            keep=keep-extrude(q.buffer(1.0),-0.01,z)                      # only near the tips
            stems.append(extrude(q,0,z+0.02)); log.append(f'tips {p["name"]}: stem from z {z:.2f}, area {q.area:.2f}')
        m2=keep+mf.Manifold.batch_boolean(stems,mf.OpType.Add) if len(stems)>1 else keep+stems[0]; p['V'],p['T']=VT(m2)
        
# ---------- F2b: printing pad with breakaway tabs ----------
GAP,PAD_T,TAB_T=0.5,0.52,0.52
if on('pad'):
    for n,ext in (('bubu',3),('dudu',6)):
        body=[p for p in D[n] if p['name'].endswith('_than')][0]; B=M(body['V'],body['T'])
        feet=D['feet'][n]
        fp=[q for q in geoms(polys(B,0.1)) if q.area>5]
        tips=[]
        for p in D[n]:
            if p['paint'] is None and (p['name'].startswith('Day_den') or p['name'].startswith('Bong_den')):
                tips+= [q for q in geoms(polys(M(p['V'],p['T']),0.1)) if q.area>0.3]
        tips=list(geoms(unary_union(tips)))
        low=unary_union([polys(M(p['V'],p['T']),z) for p in D[n] for z in (0.1,0.4,0.7,1.0)])
        R=unary_union([unary_union(fp).convex_hull.buffer(7.0,16)]+[t.buffer(3.5,16) for t in tips])
        SW=BASE.DT_WT+0.6   # 2.6 at S=1: channel mouth half width + margin
        slots=[box(f['x']-SW,f['y0']-0.3,f['x']+SW,f['back_max']+4.0) for f in feet]
        keepout=unary_union([q.convex_hull.buffer(GAP,16) for q in fp]+[t.buffer(GAP,16) for t in tips]+[s.buffer(GAP) for s in slots]+[low.buffer(GAP,16)])
        pad=R.difference(keepout).buffer(-0.5,16).buffer(0.5,16)
        # tabs: narrow (0.6) where they touch the part, wide (1.2) in the pad
        tabs=[]
        def add_tabs(q,k,wn,ww,avoid):
            ext=q.exterior; L=ext.length; cand=[]
            for s_ in np.arange(0,L,0.25):
                P=ext.interpolate(s_); P2=ext.interpolate((s_+0.3)%L); P0=ext.interpolate((s_-0.3)%L)
                t=np.array([P2.x-P0.x,P2.y-P0.y]); t/=np.linalg.norm(t)+1e-9; nn=np.array([t[1],-t[0]])
                if q.buffer(0.01).contains(Point(P.x+nn[0]*0.3,P.y+nn[1]*0.3)): nn=-nn
                if avoid is not None and avoid.distance(P)<0.6: continue
                c=np.array([P.x,P.y])
                from shapely.geometry import LineString
                ray=LineString([c+nn*0.05,c+nn*3.0]); hit=ray.intersection(pad.boundary)
                if hit.is_empty: continue
                pts=[hit] if hit.geom_type=='Point' else [g for g in getattr(hit,'geoms',[]) if g.geom_type=='Point']
                if not pts: continue
                d=min(np.linalg.norm(np.array([g.x,g.y])-c) for g in pts)
                if d>2.6 or q.contains(Point(*(c+nn*0.3))): continue
                quad=Polygon([c-nn*0.15-t*wn/2,c-nn*0.15+t*wn/2,c+nn*(d+0.6)+t*ww/2,c+nn*(d+0.6)-t*ww/2])
                if quad.buffer(-0.05).intersection(unary_union(fp)).area>0.3: continue    # would cut across a foot
                cand.append((c,quad))
            pick=[cand[0]] if cand else []
            while len(pick)<k and len(pick)<len(cand):
                d=[min(np.linalg.norm(c-pc) for pc,_ in pick) for c,_ in cand]; pick.append(cand[int(np.argmax(d))])
            tabs.extend(q_ for _,q_ in pick)
        av=unary_union([box(f['x']-SW,f['back_min']-1.0,f['x']+SW,f['back_max']+4.0) for f in feet])
        for q in fp: add_tabs(q,6,0.6,1.2,av)
        for q in tips: add_tabs(q,2,0.5,1.0,None)
        T_=unary_union(tabs)
        pm=extrude(pad,0,PAD_T)+extrude(T_,0,TAB_T)
        V,T=VT(pm)
        D[n].append(dict(name='Tam_lot_in (bo sau khi in)',ext=ext,V=V,T=T,paint=None))
        log.append(f'pad {n}: pad area {pad.area:.0f} mm2, {len(tabs)} tabs, feet first-layer {sum(q.area for q in fp):.1f} mm2, tips {[round(t.area,2) for t in tips]}')
# ---------- F4: belt top one layer lower so black is not in the nozzle at the 13.80 pause ----------
BELT_Z=float(os.environ.get('BELT_Z','13.46' if S==1 else 'nan'))   # scaled model: set from tools/sched.py
if on('belt') and BELT_Z==BELT_Z:
    for p in D['dudu']:
        if p['name'].startswith('That_lung'):
            m=M(p['V'],p['T']); z0=m.bounding_box()[5]
            m=m.trim_by_plane((0,0,-1),-BELT_Z); p['V'],p['T']=VT(m)
            log.append(f'belt dudu: top {z0:.2f} -> {m.bounding_box()[5]:.2f}')
# ---------- F5: smooth support-free 50deg fill under Bubu's fur trim + inside the C-pocket at the hat rim ----------
if on('fill'):
    from vfill import vfill
    n='bubu'; Ms=[M(p['V'],p['T']) for p in D[n] if not p['name'].startswith(('Tam_lot','Lap_'))]
    roofs=[M(p['V'],p['T']) for p in D[n] if p['name'].startswith(('Vien_long_mu','Mu_om_dau'))]
    if S!=1:   # scaled model: build the fill at 1x with exactly the main settings, then scale it up (same shape, same quality)
        Ms=[m.scale((1/S,1/S,1/S)) for m in Ms]; roofs=[m.scale((1/S,1/S,1/S)) for m in roofs]
    F=vfill(Ms,roofs,36.4,49.5,dx=0.05,slope=1.2,sigma=1.0,ovl=0.0)
    if S!=1: F=F.scale((S,S,S))
    V,T=VT(F); lst=[p for p in D[n] if not p['name'].startswith('Lap_')]
    lst.insert(len(lst)-1,dict(name='Lap_vien_mu (do vien long, trang)',ext=1,V=V,T=T,paint=None)); D[n][:]=lst
    log.append(f'fill bubu trim: vol {F.volume():.0f} mm3, z {V[:,2].min():.2f}-{V[:,2].max():.2f}, {len(T)} tris')
# ---------- enclosed cavities (e.g. hollow hat crown above Bubu's head): fill solid ----------
if on('cavity'):
    from scipy.spatial import cKDTree
    for n in ('bubu','dudu'):
        src=[p for p in D[n] if not p['name'].startswith(('Tam_lot','Lap_khoang'))]
        U=mf.Manifold.batch_boolean([M(p['V'],p['T']) for p in src],mf.OpType.Add)
        V,T=VT(U); tm=trimesh.Trimesh(V,T,process=True)
        C=np.vstack([p['V'][p['T']].mean(1) for p in src]); E=np.concatenate([np.full(len(p['T']),p['ext']) if p['paint'] is None else np.where(p['paint']==0,p['ext'],p['paint']) for p in src])
        tree=cKDTree(C); k=0
        for s in tm.split(only_watertight=False):
            if s.volume>-10.0*S**3: continue   # small voids (antler tubes) are harmless; filling them risks visible specks
            cv=np.asarray(s.vertices); cf=np.asarray(s.faces)[:,::-1]
            _,ii=tree.query(cv); ext=int(np.bincount(E[ii]).argmax())
            ct=trimesh.Trimesh(cv,cf,process=False); z0,z1=ct.bounds[0][2],ct.bounds[1][2]; slabs=[]
            for z in np.arange(z0+0.08,z1,0.16):
                sec=ct.section(plane_origin=(0,0,z),plane_normal=(0,0,1))
                if sec is None: continue
                pl,_=sec.to_planar() if False else (None,None)
                g=unary_union([Polygon(e[:,:2]).buffer(0) for e in sec.discrete if len(e)>3])
                g=g.buffer(-0.05,4).simplify(0.03)
                if not g.is_empty: slabs.append(extrude(g,max(z0,z-0.081),min(z1,z+0.081)))
            m=mf.Manifold.batch_boolean(slabs,mf.OpType.Add); Vc,Tc=VT(m); k+=1
            lst=[p for p in D[n]]; lst.insert(len(lst)-1,dict(name=f'Lap_khoang_kin_{k}',ext=ext,V=Vc,T=Tc,paint=None)); D[n][:]=lst
            log.append(f'cavity {n} #{k}: vol {m.volume():.1f} mm3 z {Vc[:,2].min():.1f}-{Vc[:,2].max():.1f} -> filled with F{ext}')
# ---------- F8: keyring hole -> truncated 45deg teardrop (no support inside the hole) ----------
if on('lug'):
    for n in ('bubu','dudu'):
        lp=[p for p in D[n] if p['name'].startswith('Moc_khoa')][0]; tl=trimesh.Trimesh(lp['V'],lp['T'],process=False)
        sec=tl.section(plane_origin=tl.bounds.mean(0),plane_normal=(0,1,0))
        loops=sorted([Polygon(e[:,[0,2]]) for e in sec.discrete],key=lambda P:P.area)
        hole=loops[0]; xc,zc=hole.centroid.coords[0]; r=(hole.area/np.pi)**0.5
        tri=Polygon([(xc-r*np.cos(np.pi/4),zc+r*np.sin(np.pi/4)),(xc,zc+r*2**0.5),(xc+r*np.cos(np.pi/4),zc+r*np.sin(np.pi/4))])
        td=unary_union([hole.buffer(0.02,32),tri]).intersection(box(xc-5*S,zc-5*S,xc+5*S,zc+r+0.75))
        y0,y1=tl.bounds[0][1]-1,tl.bounds[1][1]+1
        cut=extrude(td,0,y1-y0).rotate((90,0,0)).translate((0,y1,0))
        for q in D[n]:
            m=M(q['V'],q['T'])
            if (m^cut).volume()>1e-4:
                assert q['paint'] is None, q['name']
                v0=m.volume(); m=m-cut; q['V'],q['T']=VT(m)
                log.append(f'lug {n}: {q["name"][:14]} -{v0-m.volume():.2f} mm3 (hole r {r:.2f} centre x{xc:.2f} z{zc:.2f}, top bar now {tl.bounds[1][2]-(zc+r+0.75):.2f} mm)')
# ---------- F8: dovetail channel ceiling -> 50deg gable (self-supporting, no support/bridge in the slot) ----------
if on('roof'):
    from base import prism, dt_half, DT_H, CLR_T, CLR0
    for n in ('bubu','dudu'):
        b=[p for p in D[n] if p['name'].endswith('_than')][0]; m=M(b['V'],b['T']); cut=[]
        for f in D['feet'][n]:
            zb=DT_H+CLR_T; ya,yb=f['y0'],f['back_max']+3.0
            ha,hb=dt_half(DT_H,ya,f,CLR0)+0.02,dt_half(DT_H,yb,f,CLR0)+0.02
            rise=max(ha,hb)/np.tan(np.radians(50))
            g=prism(f['x'],ya,yb,zb-0.05,zb+rise,ha,0.03,hb,0.03); cut.append(g)
            # wall check: gable section must sit inside the body with >=0.8 mm of material
            worst=9.0
            for z in np.arange(zb+0.02,zb+rise,0.1):
                bs=polys(m,z); gs=polys(g,z).intersection(box(f['x']-6,ya-1,f['x']+6,f['back_min']-1.0))
                if gs.is_empty: continue
                ring=gs.buffer(3.0).difference(gs).intersection(box(f['x']-6,ya-3,f['x']+6,f['back_min']-1.0))
                air=ring.difference(bs)
                if not air.is_empty: worst=min(worst,gs.distance(air))
            log.append(f'roof {n} foot x{f["x"]:.1f}: thinnest wall around gable {worst:.2f} mm')
            log.append(f'roof {n} foot x{f["x"]:.1f}: gable apex z {zb+rise:.2f} (was flat ceiling at {zb:.2f}, span {2*ha:.2f}-{2*hb:.2f} mm)')
        mm=BASE.to_manifold(b['V'],b['T'],np.arange(len(b['T'])))
        mm=mm-mf.Manifold.batch_boolean(cut,mf.OpType.Add)
        V2,T2,me=BASE.from_manifold(mm); fid=np.asarray(me.face_id).astype(np.int64)
        old=b['paint'] if b['paint'] is not None else np.zeros(len(b['T']),np.int64)
        cen=V2[T2].mean(1); newf=np.zeros(len(T2),bool)
        for f in D['feet'][n]:
            newf|=(np.abs(cen[:,0]-f['x'])<2.4)&(cen[:,2]>DT_H+CLR_T-0.1)&(cen[:,2]<DT_H+CLR_T+2.0)&(cen[:,1]>f['y0']-0.1)
        # channel faces take the colour the old channel ceiling had
        ceil=np.where(np.abs(b['V'][b['T']][:,:,2].mean(1)-(DT_H+CLR_T))<0.02)[0]
        fp=int(np.bincount(old[ceil]).argmax()) if len(ceil) else 0
        p2=old[np.clip(fid,0,len(old)-1)].copy(); p2[newf]=fp
        log.append(f'roof {n}: body {len(b["T"])}->{len(T2)} tris, channel paint {fp}')
        b['V'],b['T']=V2,T2; b['paint']=p2 if b['paint'] is not None else None
# ---------- rail ridge: bases rebuilt so each rail fills the channel's gable roof (no empty pocket in the foot) ----------
if on('ridge'):
    for n in ('bubu','dudu'):
        cx,cy=D['base_off'][n]; bV,bT=BASE.make_base(D['feet'][n],cx,cy,peak=True)
        p=D['bases'][n][0]; p['V'],p['T']=bV-np.array([cx,cy,0]),bT
        log.append(f'ridge {n}: base vol {M(p["V"],p["T"]).volume():.0f} mm3')
# ---------- headband ends (Dudu): crisp 48deg chamfer wedge (convex hull, planar faces) under each band tip ----------
# (a voxel/SDF fill was tried first: it supported the tips but left a wavy lip below the band end -> replaced)
if on('band'):
    import band3
    n='dudu'; F=band3.wedges(D[n],HH=1.6*S,S=S,log=lambda *a: log.append(' '.join(map(str,a))))
    V,T=VT(F); lst=[p for p in D[n] if not p['name'].startswith('Lap_bang_do')]
    lst.insert(len(lst)-1,dict(name='Lap_bang_do (do dau bang do, xanh)',ext=2,V=V,T=T,paint=None)); D[n][:]=lst
    log.append(f'band dudu: wedge vol {F.volume():.2f} mm3, z {V[:,2].min():.2f}-{V[:,2].max():.2f}, comps {len(F.decompose())}')
# ---------- F10: shoe-paint boundary specks on Bubu (one-layer slivers at z 2.6 white / 4.04 black) ----------
if on('specks'):
    b=[p for p in D['bubu'] if p['name']=='Bubu_than'][0]
    from zsplit import split_z   # long cut-body triangles cross the shoe line: split them at z 3.10 so the paint can stop there
    b['V'],b['T'],b['paint']=split_z(b['V'],b['T'],b['paint'] if b['paint'] is not None else np.zeros(len(b['T']),np.int64),ZSH)
    pa=np.where(b['paint']==0,b['ext'],b['paint']); t=b['V'][b['T']]; c=t.mean(1); zmn=t[:,:,2].min(1); zmx=t[:,:,2].max(1)
    w2b=(pa==1)&(c[:,2]<ZSH)&(c[:,2]>1.0);   # every white face under the split line -> black: the shoe top is one flat line (was zmn<2.70: left white teeth down to z 2.70)
    b2w=((pa==3)&(zmx>3.95*S)&(c[:,2]<6.0*S))|((pa==3)&(c[:,2]>ZSH)&(c[:,2]<6.0*S))   # shoe-top tips above the 3.10 split line
    b['paint']=b['paint'].copy(); b['paint'][w2b]=3; b['paint'][b2w]=0
    log.append(f'specks bubu: {w2b.sum()} white->black below z{ZSH}, {b2w.sum()} black->white above z3.85 (shoe top edge)')
# ---------- F14: error-controlled decimation (paint borders locked), deviation <= 0.02 mm ----------
if on('decim'):
    import decim as DC
    for n in ('bubu','dudu'):
        for p in D[n]:
            nt=len(p['T'])
            if nt<20000: continue
            nm=p['name']; r=0.3 if nm.endswith('_than') else 0.03 if nm.startswith('Lap_khoang') else 0.1 if nm.startswith('Lap_bang') else 0.3 if nm.startswith('Lap_') else 0.4
            tol=0.05 if nm.startswith('Lap_khoang') else 0.02
            if p['paint'] is not None:
                V2,T2,p2,rr,e99,emx=DC.decimate_painted(p['V'],p['T'],p['paint'],p['ext'],r,tol)[:6]; p['paint']=p2
            else:
                V2,T2,rr,e99,emx=DC.decimate_plain(p['V'],p['T'],r,tol)[:5]
            p['V'],p['T']=V2,T2
            log.append(f'decim {n} {nm[:22]}: {nt} -> {len(T2)} tris (ratio {rr:.2f}, dev99.9 {e99:.4f} max {emx:.4f} mm)')
pickle.dump(D,open(os.environ.get('OUT3','parts3.pkl'),'wb'))
print('\n'.join(log))
