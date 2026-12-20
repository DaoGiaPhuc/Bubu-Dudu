import numpy as np, pickle, trimesh
from shapely.ops import unary_union
from shapely.geometry import Point, box, Polygon
import sys; sys.path.insert(0,'tools'); import base as BASE
R=pickle.load(open('audit_slices.pkl','rb')); D=pickle.load(open(__import__('os').environ.get('PARTS','parts2.pkl'),'rb'))
FN={1:'Trang',2:'Xanh',3:'Den',4:'Vang',5:'Hong',6:'NauSang',7:'XanhLa',8:'Cam',9:'NauDam'}
def comps(g):
    if g is None or g.is_empty: return []
    return list(g.geoms) if hasattr(g,'geoms') else [g]
# ---- 1. pauses: is the spool being swapped possibly loaded in the nozzle?
print('== PAUSES')
for pl,n in ((1,'bubu'),(2,'dudu')):
    use=pickle.load(open(f'audit_use_{n}.pkl','rb')); hs=R[n]['hs']
    if pl==1: # plate 1 also prints the bases (black) in layers <=5.3
        pass
    for zv,swaps,msg in D['PAUSES'][pl]:
        k=int(np.argmin(abs(hs-zv)))
        prev=use[k-1]; olds=[]
        sched={}
        for slot,newf in swaps.items():
            # which filament was in that slot before? find from SCHED
            pass
        print(f'  plate {pl} pause Z={zv} (layer {k}) {msg}: layer below uses {sorted(FN[c] for c in prev)} | layer at pause uses {sorted(FN[c] for c in use[k])}')
print('  SCHED',D['SCHED'])
# ---- 2. where do supports land? (for overhang regions, look down the slice stack)
print('== SUPPORT LANDING')
for n in ('bubu','dudu'):
    hs=R[n]['hs']; P=R[n]['parts']; NL=len(hs)
    U=[unary_union([L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty]) for k in range(NL)]
    land={}
    for k in range(1,NL):
        d=U[k].difference(U[k-1].buffer(0.277,8))
        for c in comps(d):
            if c.area<0.3: continue
            # sample points
            minx,miny,maxx,maxy=c.bounds
            pts=[c.representative_point()]
            for x in np.arange(minx,maxx,1.0):
                for y in np.arange(miny,maxy,1.0):
                    p=Point(x,y)
                    if c.contains(p): pts.append(p)
            for p in pts[:60]:
                j=k-1
                while j>=0 and not U[j].contains(p): j-=1
                if j<0: key=('ban in',)
                else:
                    who=[name for name,ext,L in P if L[j][0] is not None and L[j][0].buffer(0.05).contains(p)]
                    # colour at landing: paint of nearest outline segment is unknown here; report part
                    key=('tren mo hinh',who[-1] if who else '?')
                land.setdefault(key,[]).append((round(hs[k],1),round(hs[j],1) if j>=0 else 0))
    print(' ',n)
    for key,v in sorted(land.items(),key=lambda kv:-len(kv[1])):
        zs=np.array(v); print('    %-40s %4d diem; vung treo z %.1f-%.1f; diem dat z %.1f-%.1f'%(' / '.join(key)[:40],len(v),zs[:,0].min(),zs[:,0].max(),zs[:,1].min(),zs[:,1].max()))
# ---- 3. structural thin features (whole object)
print('== THIN FEATURES (whole object)')
for n in ('bubu','dudu'):
    hs=R[n]['hs']; P=R[n]['parts']; NL=len(hs)
    rows=[]
    for k in range(NL):
        U=unary_union([L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty])
        for c in comps(U):
            if c.area<0.005: continue
            if c.buffer(-0.2).is_empty: rows.append((hs[k],'<0.4',c))
            elif c.buffer(-0.4).is_empty: rows.append((hs[k],'<0.8',c))
    print(' ',n,'components thinner than 0.4 mm: %d, 0.4-0.8 mm: %d'%(sum(r[1]=='<0.4' for r in rows),sum(r[1]=='<0.8' for r in rows)))
    # group by location
    grp={}
    for z,t,c in rows:
        x,y=c.centroid.coords[0]; key=(t,round(x/4),round(y/4))
        grp.setdefault(key,[]).append(z)
    for key,zs in sorted(grp.items(),key=lambda kv:min(kv[1])):
        who=[name for name,ext,L in P if any(L[int(np.argmin(abs(hs-zz)))][0] is not None and L[int(np.argmin(abs(hs-zz)))][0].buffer(0.3).contains(Point(key[1]*4,key[2]*4)) for zz in zs[:1])]
        print('    %s near x%+d y%+d  z %.1f-%.1f (%d layers) %s'%(key[0],key[1]*4,key[2]*4,min(zs),max(zs),len(zs),','.join(w[:14] for w in who)))
