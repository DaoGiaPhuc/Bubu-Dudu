# v5 body edits: centre Bubu's head on the torso, flatten face features flush with the head
# (no raised eyes/mouth/cheeks, no eye bags), and round out the back of Dudu's head.
import numpy as np, pickle, scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy.spatial import cKDTree
C=pickle.load(open('clean_v4.pkl','rb')); cls=pickle.load(open('cls.pkl','rb')); P=pickle.load(open('gparams.pkl','rb'))
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def adjacency(T,n):
    I=np.r_[T[:,0],T[:,1],T[:,2],T[:,1],T[:,2],T[:,0]]; J=np.r_[T[:,1],T[:,2],T[:,0],T[:,0],T[:,1],T[:,2]]
    A=sp.coo_matrix((np.ones(len(I)),(I,J)),shape=(n,n)).tocsr(); A.data[:]=1; return A
def biharm(V,T,free):
    A=adjacency(T,len(V)); L=sp.diags(np.asarray(A.sum(1)).ravel())-A; M=(L@L).tocsr()
    fi=np.where(free)[0]; fx=np.where(~free)[0]; X=V.copy()
    lu=spl.splu(M[fi][:,fi].tocsc()); rhs=-(M[fi][:,fx]@V[fx])
    for d in range(3): X[fi,d]=lu.solve(rhs[:,d])
    return X
out={}; info={}
for n in ['bubu','dudu']:
    V=C[n]['V'].copy(); T=C[n]['T']; c=cls[n]; cen=V[T].mean(1)
    if n=='bubu':
        feat=(np.isin(c,['black','pink','tongue']))&(cen[:,2]>28)&(cen[:,2]<48)
        eyes=feat&(c=='black')
        ex=[cen[eyes&(cen[:,0]<cen[feat,0].mean()),0].mean(),cen[eyes&(cen[:,0]>cen[feat,0].mean()),0].mean()]
        shift=P[n]['cx']-np.mean(ex); info['bubu_shift']=float(shift)
        V[:,0]+=shift*ss(26.8,29.5,V[:,2]); print('bubu head shift',round(shift,3))
    else:
        feat=(np.isin(c,['black','orange']))&(cen[:,2]>28)&(cen[:,2]<46)
        cy=P[n]['cy']; wz=ss(29,38,V[:,2])*(1-ss(47,58.5,V[:,2])); wy=ss(-1,13,V[:,1]-cy)
        V[:,1]+=2.6*wz*wy; print('dudu back bulge max',round((2.6*wz*wy).max(),2))
    fv=np.unique(T[feat]); kd=cKDTree(V[fv])
    d,_=kd.query(V,distance_upper_bound=2.2); free=np.isfinite(d)&(V[:,2]>27.5)
    X=biharm(V,T,free)
    disp=np.linalg.norm(X-V,axis=1); print(n,'face free verts',free.sum(),'max flatten',disp.max().round(2))
    out[n]=dict(V=X,T=T,free=C[n]['free'])
pickle.dump(out,open('clean.pkl','wb')); pickle.dump(info,open('reshape.pkl','wb'))
