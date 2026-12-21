# How many layers print a colour that is completely hidden (body inside the garments)?
import pickle,numpy as np
from shapely.ops import unary_union
R=pickle.load(open('audit_slices.pkl','rb')); FN=['Trang','Xanh','Den','Vang','Hong','NauSang','XanhLa','Cam','NauDam']
for n in ('bubu','dudu'):
    hs=R[n]['hs']; P=R[n]['parts']; hid=0; saved=0; rows=[]
    for k in range(len(hs)):
        body=[(L[k][0],L[k][1]) for name,_,L in P if name.endswith('_than') and L[k][0] is not None and not L[k][0].is_empty]
        others=[L[k][0] for name,_,L in P if not name.endswith('_than') and L[k][0] is not None and not L[k][0].is_empty]
        if not body or not others: continue
        g,cl=body[0]; cover=unary_union(others).buffer(0.12)
        vis=g.boundary.difference(cover).length
        if vis<0.5:                       # body outline fully under garments at this layer
            hid+=1
            other_cols=set()
            for name,_,L in P:
                if not name.endswith('_than'): other_cols|=set(L[k][1])
            only=set(cl)-other_cols
            if only: saved+=len(only); rows.append((round(hs[k],2),[FN[c-1] for c in only]))
    print(n,'layers with body fully hidden:',hid,'| layers where a hidden-only colour can be dropped:',len(rows),'-> changes saved ~',saved)
    if rows: print('   z %.2f-%.2f'%(rows[0][0],rows[-1][0]), rows[:3])
