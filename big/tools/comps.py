import numpy as np, pickle, scipy.sparse as sp, scipy.sparse.csgraph as cg
o,m=pickle.load(open('v2.pkl','rb'))
res={}
for name,key in [('bubu','2'),('dudu','7')]:
    st=np.load(f'{name}_ref.npy',allow_pickle=True).item()['states']
    V=o[key]['V'];T=o[key]['T']; nT=len(T)
    lab=np.full(nT,-1); info=[]
    for s in np.unique(st):
        idx=np.where(st==s)[0]; t=T[idx]
        # graph between triangles via shared vertices: bipartite tri-vertex
        rows=np.repeat(np.arange(len(idx)),3); cols=t.ravel()
        A=sp.coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(idx),len(V))).tocsr()
        G=A@A.T
        n,l=cg.connected_components(G,directed=False)
        for c in range(n):
            ii=idx[l==c]; P=V[T[ii]].reshape(-1,3)
            cid=len(info); lab[ii]=cid
            info.append(dict(state=int(s),n=len(ii),mn=P.min(0).round(1),mx=P.max(0).round(1)))
    print('==',name)
    for i,d in enumerate(info):
        if d['n']>20: print(i,d)
    res[name]=(lab,info)
pickle.dump(res,open('comps.pkl','wb'))
