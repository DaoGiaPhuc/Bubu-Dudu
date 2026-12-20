# Bubu hat = the v4 hat exactly (original design, ear sticking out), moved with the re-centred head;
# only the strip along the old hat's opening rim (the diagonal crease) is smoothed out on the mesh.
import numpy as np, pickle, sys, scipy.sparse as sp, scipy.ndimage as ndi
from scipy.spatial import cKDTree
MODE=sys.argv[3] if len(sys.argv)>3 else "taubin"
R=float(sys.argv[1]) if len(sys.argv)>1 else 4.0; IT=int(sys.argv[2]) if len(sys.argv)>2 else 150
G4=pickle.load(open('garments2_v4.pkl','rb')); G=pickle.load(open('garments2.pkl','rb'))
S=pickle.load(open('reshape.pkl','rb'))['bubu_shift']
hat=[m for nm,e,m in G4['bubu'][0] if nm.startswith('Mu_om')][0]; brim=[m for nm,e,m in G4['bubu'][0] if nm.startswith('Vien')][0]
V=hat[0].astype(np.float64).copy(); T=hat[1]
D=np.load('cache/bubu_head2.npz'); x0=D['x0']; RES=0.14
hd=ndi.map_coordinates(D['full'],((V-x0)/RES).T,order=1,cval=10)
o,m=pickle.load(open('v2.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb')); B={v['name']:v for v in o.values()}
v=B['Bubu_blue']; TT=v['T'][oc['Bubu_blue']==7]
E=np.sort(np.vstack([TT[:,[0,1]],TT[:,[1,2]],TT[:,[2,0]]]),1); u,c=np.unique(E,axis=0,return_counts=True); b=u[c==1]
t=np.linspace(0,1,30)[:,None,None]; P=(v['V'][b[:,0]][None]*(1-t)+v['V'][b[:,1]][None]*t).reshape(-1,3)
ph=ndi.map_coordinates(D['full'],((P-x0)/RES).T,order=1,cval=10); P=P[(ph>-6.0)&(P[:,0]>-52)]
d,_=cKDTree(P).query(V); w=np.clip(1-d/R,0,1); w=w*w*(3-2*w); w[hd<0.2]=0      # outer surface only
I=np.r_[T[:,0],T[:,1],T[:,2]]; J=np.r_[T[:,1],T[:,2],T[:,0]]
A=sp.coo_matrix((np.ones(2*len(I)),(np.r_[I,J],np.r_[J,I])),shape=(len(V),len(V))).tocsr(); A.data[:]=1
deg=np.asarray(A.sum(1)).ravel()
for it in range(IT):                      # Taubin (lambda/mu) keeps volume while removing the ridge
    for lam in ((0.5,) if MODE=="lap" else (0.5,-0.53)):
        L=(A@V)/deg[:,None]-V; V+= (lam*w)[:,None]*L
wg=(hd>0.2).astype(float)                    # light Taubin pass over the whole outer surface: removes facets
GIT=int(sys.argv[4]) if len(sys.argv)>4 else 140
for it in range(GIT):
    for lam in (0.5,-0.53):
        L=(A@V)/deg[:,None]-V; V+=(lam*wg)[:,None]*L
# fairing: minimise |L V'|^2 + a|V'-V|^2 on the outer surface -> removes 2-5 mm dents, keeps the 10+ mm shape
ALPHA=float(sys.argv[5]) if len(sys.argv)>5 else 0.003
if ALPHA>0:
    import scipy.sparse.linalg as spl
    Lu=sp.eye(len(V))-sp.diags(1/deg)@A
    a=np.where(hd>0.2,ALPHA,1e4)
    M=(Lu.T@Lu+sp.diags(a)).tocsc(); fac=spl.splu(M)
    V=np.stack([fac.solve(a*V[:,k]) for k in range(3)],1)
print('moved max',np.abs(V-hat[0]).max().round(2),'verts in strip',(w>0).sum())
V[:,0]+=S
# fur brim (v4 recipe, moved with the head), trimmed where it runs inside the drooping tail (no poking 'horn')
sys.path.insert(0,'tools'); from hatfix import load_head; from garments2 import mc, axes
import open3d as o3d
PS=pickle.load(open('gparams.pkl','rb')); H=PS['bubu']['hat']; H['r_brim']=2.3; H['t']=1.0; cx,cy=PS['bubu']['cx']+S,PS['bubu']['cy']
DD,xg,sh=load_head(S); X,Y,Z=axes(xg,sh)
n=np.array(H['n'])/np.linalg.norm(H['n']); p0=np.array(H['p0'])+np.array([S,0,0])
pl=(X-p0[0])*n[0]+(Y-p0[1])*n[1]+(Z-p0[2])*n[2]; de=DD['earless']
ang=np.arctan2(Y-cy,X-cx); rb=H['r_brim']*(1+0.07*np.sin(16*ang)+0.035*np.sin(41*ang+1.0))
ell=np.sqrt(((de-(H['t']+0.55))/1.55)**2+((pl-0.4)/rb)**2)-1.0
brimf=np.maximum(ell*rb,0.15-DD['ear'])
sel=(X<cx-12)&(brimf<1.0)
sc=o3d.t.geometry.RaycastingScene(); sc.add_triangles(o3d.core.Tensor(V.astype(np.float32)),o3d.core.Tensor(T.astype(np.uint32)))
q=np.stack([X[sel],Y[sel],Z[sel]],-1).astype(np.float32); hs=sc.compute_signed_distance(o3d.core.Tensor(q)).numpy()
tmp=brimf[sel]; brimf[sel]=np.maximum(tmp,0.45-hs)   # brim stops 0.45 mm short of the tail: tucked under it
bV,bT=mc(brimf,xg,'brim',target=140000); brim=(bV,bT)
res=[]
for nm,e,mm in G['bubu'][0]:
    if nm.startswith('Mu_om'): mm=(V,T)
    if nm.startswith('Vien'): mm=(bV,brim[1])
    res.append((nm,e,mm))
G['bubu']=(res,G['bubu'][1]); pickle.dump(G,open('garments2.pkl','wb'))
