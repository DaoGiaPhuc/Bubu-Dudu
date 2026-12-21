# Bubu: flatten the ears into the head (biharmonic) so the hat crown can be a clean
# offset of the skull while the real ears poke through it.
import numpy as np, pickle, scipy.sparse as sp, scipy.sparse.linalg as spl
C=pickle.load(open('clean.pkl','rb')); cls=pickle.load(open('cls.pkl','rb'))
V=C['bubu']['V']; T=C['bubu']['T']; nV=len(V)
cz=V[T].mean(1)[:,2]; sel=(cls['bubu']=='black')&(cz>50)
I=np.r_[T[:,0],T[:,1],T[:,2],T[:,1],T[:,2],T[:,0]]; J=np.r_[T[:,1],T[:,2],T[:,0],T[:,0],T[:,1],T[:,2]]
A=sp.coo_matrix((np.ones(len(I)),(I,J)),shape=(nV,nV)).tocsr(); A.data[:]=1
vin=np.zeros(nV,bool); vin[T[sel].ravel()]=True
for _ in range(6): vin=vin|(A@vin.astype(float)>0)
deg=np.asarray(A.sum(1)).ravel(); L=sp.diags(deg)-A; M=(L@L).tocsr()
fi=np.where(vin)[0]; fx=np.where(~vin)[0]
lu=spl.splu(M[fi][:,fi].tocsc()); rhs=-(M[fi][:,fx]@V[fx]); X=V.copy()
for d in range(3): X[fi,d]=lu.solve(rhs[:,d])
print('ear verts',len(fi),'max disp',np.linalg.norm(X-V,axis=1).max())
pickle.dump(dict(V=X,T=T,ear_tri=sel),open('earless.pkl','wb'))
