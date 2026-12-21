# Cache signed-distance grids so garment tuning is fast.
import numpy as np, pickle, open3d as o3d, sys, time, os
RES=0.14
C=pickle.load(open('clean.pkl','rb')); P=pickle.load(open('gparams.pkl','rb'))
def scene_of(V,T):
    s=o3d.t.geometry.RaycastingScene(); s.add_triangles(o3d.core.Tensor(V.astype(np.float32)),o3d.core.Tensor(T.astype(np.uint32))); return s
def pts(xs):
    X,Y,Z=np.meshgrid(*xs,indexing='ij'); return np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32),X.shape
def run(scene,Pp,signed=True):
    out=np.empty(len(Pp),np.float32); n=3_000_000
    for i in range(0,len(Pp),n):
        q=o3d.core.Tensor(Pp[i:i+n]); out[i:i+n]=(scene.compute_signed_distance(q) if signed else scene.compute_distance(q)).numpy()
    return out
name=sys.argv[1]; part=sys.argv[2]; p=P[name]; cx,cy=p['cx'],p['cy']; t0=time.time()
V,T=C[name]['V'],C[name]['T']
if part=='torso':
    xs=[np.arange(a,b+RES,RES) for a,b in [(cx-25,cx+25),(cy-21,cy+21),(p['z_hem']-1.5,p['z_neck']+1.0)]]
    Pp,sh=pts(xs); full=run(scene_of(V,T),Pp)
    keep=V[T].mean(1)[:,2]<p['z_neck']-0.2
    tor=run(scene_of(V,T[keep]),Pp,signed=False)
    dt=np.where(full<0,-tor,tor)
    np.savez(f'cache/{name}_torso.npz',x0=[x[0] for x in xs],shape=sh,full=full.reshape(sh),torso=dt.reshape(sh))
else:
    zlo=p['hat']['zlo'] if 'hat' in p else p['band']['zlo']-1
    xs=[np.arange(a,b+RES,RES) for a,b in [(cx-26,cx+26),(cy-24,cy+24),(zlo,p['ztop']+3)]]
    Pp,sh=pts(xs); full=run(scene_of(V,T),Pp); d={'full':full.reshape(sh)}
    if name=='bubu':
        E=pickle.load(open('earless.pkl','rb')); d['earless']=run(scene_of(E['V'],E['T']),Pp).reshape(sh)
        d['ear']=run(scene_of(V,T[E['ear_tri']]),Pp,signed=False).reshape(sh)
    np.savez(f'cache/{name}_head.npz',x0=[x[0] for x in xs],shape=sh,**d)
print(name,part,'done',round(time.time()-t0),'s',sh)
