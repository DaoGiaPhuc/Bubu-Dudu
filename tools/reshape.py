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
    # ---- crisp, solid face paint: rebuild outlines and cut the mesh along them ----
    import sys; sys.path.insert(0,'tools'); import facepaint as fp
    V0=C[n]['V'].astype(np.float64); cen0=V0[T].mean(1); front=(cen0[:,1]-ctr[1])<0
    second=(np.isin(c,['pink','tongue']) if n=='bubu' else (c=='orange'))&feat&front
    fmask=feat&front
    FL=fp.build_fields(V0,T,None,ctr,fmask,second); print('  shapes',FL['info'])
    def region(X):
        q=X-ctr; uv=fp.proj(X,ctr); hi=FL['lo']+np.array(FL['F1'].shape)*fp.PX
        return (q[:,1]<0)&(X[:,2]>27.0)&(X[:,2]<49.5)&(uv>FL['lo']+0.05).all(1)&(uv<hi-0.05).all(1), uv
    lab=np.array(c,dtype=object)
    for key in ('F1','F2'):
        rg,uv=region(V); g=np.ones(len(V)); g[rg]=fp.sample(FL[key],FL['lo'],uv[rg])
        V,T,par,nn=fp.cut(V,T,g); lab=lab[par]; free=np.r_[free,np.zeros(nn,bool)]
    cen=V[T].mean(1); rg,uv=region(cen)
    f1=fp.sample(FL['F1'],FL['lo'],uv[rg]); f2=fp.sample(FL['F2'],FL['lo'],uv[rg])
    base='white' if n=='bubu' else 'dudu_body'; sec='pink' if n=='bubu' else 'orange'
    featlabs=['black','pink','tongue'] if n=='bubu' else ['black','orange']
    old=lab[rg]; new=np.where(f2<0,sec,np.where(f1<0,'black',np.where(np.isin(old,featlabs),base,old)))
    lab[rg]=new; print('  tris',len(T),'relabelled',int((old!=new).sum()))
    cen=V[T].mean(1)
    if n=='bubu':
        feat=np.isin(lab,['black','pink','tongue'])&(cen[:,2]>28)&(cen[:,2]<48)
        c=lab
        eyes=feat&(c=='black'); mx=cen[feat,0].mean()
        ex=[cen[eyes&(cen[:,0]<mx),0].mean(),cen[eyes&(cen[:,0]>mx),0].mean()]
        shift=P[n]['cx']-np.mean(ex); info['bubu_shift']=float(shift)
        V[:,0]+=shift*ss(26.8,29.5,V[:,2]); print('  head shift',round(shift,3))
    else:
        # rounder back of the head / nape: a smooth bell (peak ~z 42) instead of a flat plateau,
        # strongest on the centre line and easing off toward the sides so the back reads as a dome
        cy=P[n]['cy']; cx=P[n]['cx']; z=V[:,2]
        wz=np.where((z>27)&(z<58),np.sin(np.pi*np.clip((z-27)/31,0,1))**2,0.0)
        wy=ss(-1,13,V[:,1]-cy); wx=1-0.45*ss(6,18,np.abs(V[:,0]-cx))
        V[:,1]+=1.8*wz*wy*wx
    out[n]=dict(V=V,T=T,free=np.r_[C[n]['free'],np.zeros(len(V)-len(C[n]['free']),bool)],lab=np.asarray(lab if n=='dudu' else c,dtype=object))
pickle.dump(out,open('clean.pkl','wb')); pickle.dump(info,open('reshape.pkl','wb'))
