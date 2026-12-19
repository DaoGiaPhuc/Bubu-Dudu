import numpy as np, pickle, scipy.sparse as sp, scipy.sparse.csgraph as cg
o,m=pickle.load(open('v2.pkl','rb'))
def comps(V,T):
    rows=np.repeat(np.arange(len(T)),3)
    A=sp.coo_matrix((np.ones(len(rows)),(rows,T.ravel())),shape=(len(T),len(V))).tocsr()
    n,l=cg.connected_components(A@A.T,directed=False); return n,l
out={}
for k,v in o.items():
    if k in('2','7'): continue
    n,l=comps(v['V'],v['T']); out[v['name']]=l; info=[]
    for c in range(n):
        P=v['V'][v['T'][l==c]].reshape(-1,3); info.append((c,(l==c).sum(),P.min(0).round(1),P.max(0).round(1)))
    print(v['name'],n)
    if v['name'] in('Dudu_gold','Dudu_red','Dudu_blue','Dudu_white','Dudu_black','Bubu_black','Bubu_gold'):
        for i in info: print('   ',i)
pickle.dump(out,open('ocomps.pkl','wb'))
