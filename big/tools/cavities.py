# find enclosed internal voids of each printed object (union of all parts) -> list + optional filler meshes
import numpy as np, pickle, sys, os, trimesh, manifold3d as mf
sys.path.insert(0,'tools'); from ofill import M, VT
D=pickle.load(open(os.environ.get('PARTS','parts3.pkl'),'rb')); out={}
for n in ('bubu','dudu'):
    U=mf.Manifold.batch_boolean([M(p['V'],p['T']) for p in D[n]],mf.OpType.Add)
    V,T=VT(U); tm=trimesh.Trimesh(V,T,process=True)
    parts=tm.split(only_watertight=False); cav=[]
    for s in parts:
        vol=s.volume
        if vol<0: cav.append(s); 
    print(n,'shells',len(parts),'cavities',len(cav))
    for c in sorted(cav,key=lambda c:c.volume):
        print('   vol %.2f mm3 bbox %s'%(-c.volume,np.round(np.r_[c.bounds[0],c.bounds[1]],1)))
    out[n]=[(np.asarray(c.vertices),np.asarray(c.faces)[:,::-1]) for c in cav]
pickle.dump(out,open('cavities.pkl','wb'))
