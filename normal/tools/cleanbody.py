import numpy as np, pickle, scipy.sparse as sp, scipy.sparse.linalg as spl, sys
o,m=pickle.load(open('v2.pkl','rb')); comps=pickle.load(open('comps.pkl','rb'))
def acc_mask(name):
    lab,info=comps[name]; st=np.load(f'{name}_ref.npy',allow_pickle=True).item()['states']
    sel=np.zeros(len(lab),bool)
    for i,d in enumerate(info):
        s=d['state']; mn,mx=d['mn'],d['mx']
        if name=='bubu':
            if s in(4,5): sel[lab==i]=True
            elif s==3 and mn[2]>2.2 and mx[2]<28.2: sel[lab==i]=True        # bag face + neck ring
            elif s==1 and mx[2]<25: sel[lab==i]=True
            elif s==0 and d['n']<5000 and mx[2]<25 and mn[2]>2.2: sel[lab==i]=True
        else:
            if s==4 and mn[2]<28: sel[lab==i]=True                         # strap (not cheeks)
            elif s in(1,2) and mx[2]<26: sel[lab==i]=True                    # doll
            elif s==3 and mn[2]>2.2 and mx[2]<28: sel[lab==i]=True
            elif s==5 and d['n']<5000 and mx[2]<26: sel[lab==i]=True
            elif s==0 and mx[2]>0.01: sel[lab==i]=True
    return sel
def clean(name,key,rings=3,out=None):
    V=o[key]['V'].astype(np.float64); T=o[key]['T']; nV=len(V)
    sel=acc_mask(name)
    # adjacency
    I=np.r_[T[:,0],T[:,1],T[:,2],T[:,1],T[:,2],T[:,0]]; J=np.r_[T[:,1],T[:,2],T[:,0],T[:,0],T[:,1],T[:,2]]
    A=sp.coo_matrix((np.ones(len(I)),(I,J)),shape=(nV,nV)).tocsr(); A.data[:]=1
    vin=np.zeros(nV,bool); vin[T[sel].ravel()]=True
    for _ in range(rings): vin=vin|(A@vin.astype(float)>0)
    # interior = vin minus vertices touching non-selected region beyond -> keep vin as free set; fixed = rest
    deg=np.asarray(A.sum(1)).ravel(); L=sp.diags(deg)-A
    M=(L@L).tocsr()
    fi=np.where(vin)[0]; fx=np.where(~vin)[0]
    Mii=M[fi][:,fi].tocsc(); Mib=M[fi][:,fx]
    rhs=-(Mib@V[fx]); X=np.zeros_like(V); X[fx]=V[fx]
    lu=spl.splu(Mii)
    for d in range(3): X[fi,d]=lu.solve(rhs[:,d])
    disp=np.linalg.norm(X-V,axis=1)
    print(name,'free verts',len(fi),'max disp',disp.max().round(2))
    return X,T,vin
res={}
for name,key in [('bubu','2'),('dudu','7')]:
    X,T,vin=clean(name,key); res[name]=dict(V=X,T=T,free=vin)
pickle.dump(res,open('clean.pkl','wb'))
sys.path.insert(0,'render'); from export import export
g=[]
for name,c in [('bubu','#DDDDDD'),('dudu','#C37E5A')]:
    r=res[name]; f=r['free'][r['T']].any(1)
    g.append((name,c,r['V'].astype(np.float32),r['T'][~f])); g.append((name+'f','#E05050',r['V'].astype(np.float32),r['T'][f]))
export(g,'render/clean')
