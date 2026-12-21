# Extend Bubu head grid upward (old hat + keyring reach above the original grid) and add old-hat distances.
import numpy as np, pickle, open3d as o3d, time
RES=0.14; t0=time.time()
C=pickle.load(open('clean.pkl','rb')); E=pickle.load(open('earless.pkl','rb'))
o,m=pickle.load(open('v2.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb')); B={v['name']:v for v in o.values()}
D=dict(np.load('cache/bubu_head.npz')); x0=D['x0']; sh=tuple(D['shape'])
nz=int(np.ceil((71.5-(x0[2]+RES*sh[2]))/RES))
ax=[x0[0]+RES*np.arange(sh[0]),x0[1]+RES*np.arange(sh[1]),x0[2]+RES*np.arange(sh[2],sh[2]+nz)]
X,Y,Z=np.meshgrid(*ax,indexing='ij'); q=o3d.core.Tensor(np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32))
def scn(V,T): s=o3d.t.geometry.RaycastingScene(); s.add_triangles(o3d.core.Tensor(V.astype(np.float32)),o3d.core.Tensor(T.astype(np.uint32))); return s
V,T=C['bubu']['V'],C['bubu']['T']
ext={'full':scn(V,T).compute_signed_distance(q).numpy(),'earless':scn(E['V'],E['T']).compute_signed_distance(q).numpy(),
     'ear':scn(V,T[E['ear_tri']]).compute_distance(q).numpy()}
for k in ext: D[k]=np.concatenate([D[k],ext[k].reshape(X.shape)],axis=2)
sh2=D['full'].shape
# old hat distances on the whole extended grid
ax=[x0[i]+RES*np.arange(sh2[i]) for i in range(3)]
X,Y,Z=np.meshgrid(*ax,indexing='ij'); q=o3d.core.Tensor(np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32))
v=B['Bubu_blue']; lab=oc['Bubu_blue']
D['old_shell']=scn(v['V'],v['T'][lab==7]).compute_distance(q).numpy().reshape(sh2)
D['old_solid']=scn(v['V'],v['T'][np.isin(lab,[8,9])]).compute_signed_distance(q).numpy().reshape(sh2)
D['shape']=np.array(sh2)
np.savez('cache/bubu_head2.npz',**D); print('done',sh2,round(time.time()-t0),'s')
