# list ALL overhang clusters (area>0.3) with their parts, per object
import numpy as np, pickle, os
from shapely.geometry import Point
from shapely.ops import unary_union
R=pickle.load(open('audit_slices.pkl','rb'))
def comps(g): return [] if g is None or g.is_empty else (list(g.geoms) if hasattr(g,'geoms') else [g])
for n in ('bubu','dudu'):
    hs=R[n]['hs']; P=R[n]['parts']; NL=len(hs)
    U=[unary_union([L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty]) for k in range(NL)]
    cl=[]
    for k in range(1,NL):
        for c in comps(U[k].difference(U[k-1].buffer(0.277,8))):
            if c.area<0.05: continue
            hit=None
            for C in cl:
                if k-C['k1']<=3 and C['last'].distance(c)<1.0: hit=C; break
            if hit is None: cl.append(dict(k0=k,k1=k,area=c.area,last=c,bb=list(c.bounds),mx=c.area))
            else:
                hit['k1']=k; hit['area']+=c.area; hit['last']=c; hit['mx']=max(hit['mx'],c.area); b=c.bounds; hit['bb']=[min(hit['bb'][0],b[0]),min(hit['bb'][1],b[1]),max(hit['bb'][2],b[2]),max(hit['bb'][3],b[3])]
    print('=====',n)
    for C in sorted(cl,key=lambda C:C['k0']):
        if C['area']<0.3: continue
        k=C['k0']
        who=[name[:12] for name,ext,L in P if L[k][0] is not None and L[k][0].buffer(0.3).intersects(C['last'].representative_point())]
        print('  z %.2f-%.2f area %.2f (max/layer %.2f) x[%.1f,%.1f] y[%.1f,%.1f] %s'%(hs[C['k0']],hs[C['k1']],C['area'],C['mx'],C['bb'][0],C['bb'][2],C['bb'][1],C['bb'][3],','.join(who)))
