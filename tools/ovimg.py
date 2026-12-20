import numpy as np, pickle, sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from shapely.ops import unary_union
R=pickle.load(open('audit_slices.pkl','rb'))
jobs=[('bubu',4.20),('bubu',4.52),('bubu',25.16),('dudu',3.24),('dudu',6.76),('dudu',23.24)]
fig,ax=plt.subplots(2,3,figsize=(18,12))
def draw(a,g,**kw):
    if g is None or g.is_empty: return
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon': continue
        x,y=p.exterior.xy; a.fill(x,y,**kw)
        for i in p.interiors: x,y=i.xy; a.fill(x,y,color='white')
for a,(n,z) in zip(ax.flat,jobs):
    hs=np.array(R[n]['hs']); P=R[n]['parts']; k=int(np.argmin(abs(hs-z)))
    U=lambda k: unary_union([L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty])
    prev=U(k-1); cur=U(k); ov=cur.difference(prev.buffer(0.277,8))
    draw(a,prev,color='#bbbbbb')
    draw(a,ov,color='red')
    names=[nm[:14] for nm,_,L in P if L[k][0] is not None and not L[k][0].is_empty and L[k][0].intersects(ov.buffer(0.1))]
    a.set_title(f'{n} z={hs[k]:.2f} overhang {ov.area:.1f} mm2\n{names}',fontsize=9); a.set_aspect('equal')
plt.tight_layout(); plt.savefig('qc10/ovimg.png',dpi=70)
