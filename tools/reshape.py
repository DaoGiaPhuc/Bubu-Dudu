# v5 body edits (rev 2): flatten raised face features by pushing them straight in toward the head
# centre (radial projection onto a smooth surface fitted around them), so painted shapes keep exactly
# their original outline. Then centre Bubu's head on the torso and round out the back of Dudu's head.
import numpy as np, pickle
from scipy.spatial import cKDTree
from scipy.interpolate import RBFInterpolator
C=pickle.load(open('clean_v4.pkl','rb')); cls=pickle.load(open('cls.pkl','rb')); P=pickle.load(open('gparams.pkl','rb'))
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
out={}; info={}
for n in ['bubu','dudu']:
    V=C[n]['V'].astype(np.float64).copy(); T=C[n]['T']; c=cls[n]; cen=V[T].mean(1)
    if n=='bubu': feat=np.isin(c,['black','pink','tongue'])&(cen[:,2]>28)&(cen[:,2]<48)
    else:         feat=np.isin(c,['black','orange'])&(cen[:,2]>28)&(cen[:,2]<46)
    fv=np.unique(T[feat]); d,_=cKDTree(V[fv]).query(V,distance_upper_bound=8.0)
    head=V[:,2]>27.5
    free=(d<2.4)&head; ring=(d>=2.6)&(d<7.0)&head
    hv=V[(V[:,2]>30)&(V[:,2]<50)]; ctr=np.array([V[fv,0].mean(),hv[:,1].mean(),40.0])
    def sph(X):
        q=X-ctr; r=np.linalg.norm(q,axis=1); return np.c_[np.arctan2(q[:,0],-q[:,1]),np.arctan2(q[:,2],np.hypot(q[:,0],q[:,1]))],r,q/r[:,None]
    uv_r,r_r,_=sph(V[ring]); idx=np.random.default_rng(0).choice(len(r_r),min(6000,len(r_r)),replace=False)
    f=RBFInterpolator(uv_r[idx],r_r[idx],kernel='thin_plate_spline',smoothing=1e-3)
    uv_f,r_f,dir_f=sph(V[free]); rn=f(uv_f)
    V[free]=ctr+dir_f*rn[:,None]
    print(n,'free',free.sum(),'radial change min/max',np.round((rn-r_f).min(),2),np.round((rn-r_f).max(),2))
    # the old feature side-walls collapse onto their outline: relax folded triangles on the surface
    import scipy.sparse as sp
    def nrm(X): return np.cross(X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]])
    I=np.r_[T[:,0],T[:,1],T[:,2],T[:,1],T[:,2],T[:,0]]; J=np.r_[T[:,1],T[:,2],T[:,0],T[:,0],T[:,1],T[:,2]]
    A=sp.coo_matrix((np.ones(len(I)),(I,J)),shape=(len(V),len(V))).tocsr(); A.data[:]=1; deg=np.asarray(A.sum(1)).ravel()
    m=free[T].any(1)
    for it in range(60):
        fl=m&(np.einsum('ij,ij->i',nrm(V),V[T].mean(1)-ctr)<0)
        if it%10==0: print('  iter',it,'folded',int(fl.sum()))
        if not fl.any(): break
        mv=np.zeros(len(V),bool); mv[T[fl].ravel()]=True; mv=(A@mv.astype(float)>0)|mv; mv&=free
        avg=(A@V)/deg[:,None]; V[mv]=0.5*V[mv]+0.5*avg[mv]
        uv,_,dr=sph(V[mv]); V[mv]=ctr+dr*f(uv)[:,None]       # back onto the fitted surface
    if n=='bubu':
        eyes=feat&(c=='black'); mx=cen[feat,0].mean()
        ex=[cen[eyes&(cen[:,0]<mx),0].mean(),cen[eyes&(cen[:,0]>mx),0].mean()]
        shift=P[n]['cx']-np.mean(ex); info['bubu_shift']=float(shift)
        V[:,0]+=shift*ss(26.8,29.5,V[:,2]); print('  head shift',round(shift,3))
    else:
        cy=P[n]['cy']; wz=ss(29,38,V[:,2])*(1-ss(47,58.5,V[:,2])); wy=ss(-1,13,V[:,1]-cy)
        V[:,1]+=2.6*wz*wy
    out[n]=dict(V=V,T=T,free=C[n]['free'])
pickle.dump(out,open('clean.pkl','wb')); pickle.dump(info,open('reshape.pkl','wb'))
