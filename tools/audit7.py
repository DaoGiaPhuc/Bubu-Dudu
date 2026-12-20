import numpy as np, pickle
from scipy.spatial import cKDTree
from shapely.ops import unary_union
from shapely.geometry import Point
R=pickle.load(open('audit_slices.pkl','rb')); D=pickle.load(open(__import__('os').environ.get('PARTS','parts2.pkl'),'rb'))
FN={1:'Trang',2:'Xanh',3:'Den',4:'Vang',5:'Hong',6:'NauSang',7:'XanhLa',8:'Cam',9:'NauDam'}
def comps(g):
    if g is None or g.is_empty: return []
    return list(g.geoms) if hasattr(g,'geoms') else [g]
for n in ('bubu','dudu'):
    body=[p for p in D[n] if p['name'].endswith('_than')][0]; V,T=body['V'],body['T']
    c=V[T].mean(1); pa=np.where(body['paint']==0,body['ext'],body['paint']); tree=cKDTree(c)
    nrm=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)
    hs=R[n]['hs']; P=R[n]['parts']; NL=len(hs)
    U=[unary_union([L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty]) for k in range(NL)]
    feat={1,3,5,8} if n=='bubu' else {3,8,9}
    out=[]
    for k in range(1,NL):
        d=U[k].difference(U[k-1].buffer(0.277,8))
        for cc in comps(d):
            if cc.area<0.3: continue
            minx,miny,maxx,maxy=cc.bounds
            for x in np.arange(minx,maxx,0.5):
                for y in np.arange(miny,maxy,0.5):
                    p=Point(x,y)
                    if not cc.contains(p): continue
                    j=k-1
                    while j>=0 and not U[j].contains(p): j-=1
                    if j<0: continue
                    dd,ii=tree.query([x,y,hs[j]],k=8)
                    ii=[i for i,d_ in zip(ii,dd) if d_<1.0 and nrm[i,2]>0]
                    if not ii: continue
                    col=pa[ii[0]]
                    face=(n=='bubu' and col in (3,5)) or (n=='dudu' and col in (3,8))
                    if face and 20<hs[j]<50: out.append((round(hs[k],2),round(hs[j],2),round(x,1),round(y,1),FN[col],round(float(nrm[ii[0],2]),2)))
    print(n,'support points landing on face paint (overhang z, landing z, x, y, colour, up-normal):')
    for o in out: print('   ',o)
