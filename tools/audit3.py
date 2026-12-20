import numpy as np, pickle
from shapely.ops import unary_union
from shapely.geometry import Point
R=pickle.load(open('audit_slices.pkl','rb')); D=pickle.load(open(__import__('os').environ.get('PARTS','parts2.pkl'),'rb'))
FN={1:'Trang',2:'Xanh',3:'Den',4:'Vang',5:'Hong',6:'NauSang',7:'XanhLa',8:'Cam',9:'NauDam'}
def comps(g):
    if g is None or g.is_empty: return []
    return list(g.geoms) if hasattr(g,'geoms') else [g]
for n in ('bubu','dudu','base'):
    hs=R[n]['hs']; P=R[n]['parts']; NL=len(hs)
    U=[unary_union([L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty]) for k in range(NL)]
    print('\n=====',n,'layers',NL,'height',hs[-1])
    A=np.array([u.area for u in U]);
    j=[(k,A[k-1],A[k]) for k in range(1,NL) if A[k-1]>5 and (A[k]<0.5*A[k-1])]
    print('abrupt area drops (possible slicing gaps):',[(round(hs[k],2),round(a,1),round(b,1)) for k,a,b in j][:10])
    # first layer
    print('first layer area %.1f mm2, components:'%A[0],[(round(c.area,1),tuple(np.round(c.centroid.coords[0],1))) for c in comps(U[0])])
    # islands
    isl=[]
    for k in range(1,NL):
        for c in comps(U[k]):
            if c.area>0.02 and not c.intersects(U[k-1]): isl.append((round(hs[k],2),round(c.area,2),tuple(np.round(c.centroid.coords[0],1))))
    print('floating islands (start in mid-air, need support):',len(isl)); 
    for x in isl[:25]: print('   ',x)
    # overhang needing support (approx 30 deg threshold => 0.277 mm offset per 0.16 layer)
    OV=[]
    for k in range(1,NL):
        d=U[k].difference(U[k-1].buffer(0.277,8))
        for c in comps(d):
            if c.area>0.3: OV.append((k,c))
    # cluster by xy proximity across consecutive layers
    cl=[]
    for k,c in OV:
        hit=None
        for C in cl:
            if k-C['k1']<=3 and C['last'].distance(c)<1.0: hit=C; break
        if hit is None: cl.append(dict(k0=k,k1=k,area=c.area,last=c,bb=list(c.bounds),cen=[c.centroid.coords[0]]))
        else:
            hit['k1']=k; hit['area']+=c.area; hit['last']=c; b=c.bounds; hit['bb']=[min(hit['bb'][0],b[0]),min(hit['bb'][1],b[1]),max(hit['bb'][2],b[2]),max(hit['bb'][3],b[3])]
    print('overhang regions that the slicer will support (area>2):')
    for C in sorted(cl,key=lambda C:-C['area']):
        if C['area']<2: continue
        k=C['k0']; c0=Point(np.mean(C['cen'],0))
        who=[name for name,ext,L in P if L[k][0] is not None and L[k][0].buffer(0.3).intersects(C['last'].centroid)]
        print('   z %.2f-%.2f area %.1f bbox x[%.1f,%.1f] y[%.1f,%.1f] parts:%s'%(hs[C['k0']],hs[C['k1']],C['area'],C['bb'][0],C['bb'][2],C['bb'][1],C['bb'][3],','.join(w[:16] for w in who)))
    # thin features per part
    print('thin regions per part (<0.4 mm wide: may be dropped / <0.8 mm: single wall):')
    for name,ext,L in P:
        t4=t8=0; z4=[]; drop=[]
        for k,(g,cl_) in enumerate(L):
            if g is None or g.is_empty: continue
            o4=g.buffer(-0.2,4).buffer(0.2,4); o8=g.buffer(-0.4,4).buffer(0.4,4)
            a4=g.area-o4.area; a8=g.area-o8.area; t4+=a4; t8+=a8
            if a4>0.05: z4.append(hs[k])
            for c in comps(g):
                if c.area>0.01 and c.buffer(-0.2).is_empty: drop.append((round(hs[k],2),round(c.area,3)))
        if t4>0.5 or drop: print('   %-28s <0.4mm area*layers=%.1f in %d layers z[%s]; <0.8mm=%.1f; vanishing slivers:%d %s'%(name[:28],t4,len(z4),('%.1f-%.1f'%(min(z4),max(z4))) if z4 else '-',t8,len(drop),drop[:4]))
    # colour usage per layer
    use=[{} for _ in range(NL)]
    for name,ext,L in P:
        for k,(g,cl_) in enumerate(L):
            for c,l in cl_.items(): use[k][c]=use[k].get(c,0)+l
    tiny=[(round(hs[k],2),FN[c],round(l,2)) for k in range(NL) for c,l in use[k].items() if l<1.5]
    print('tool changes for tiny colour specks (<1.5 mm of outline in a layer):',len(tiny)); print('   ',tiny[:40])
    nchg=sum(max(len(u)-1,0) for u in use)+sum(1 for k in range(1,NL) if use[k] and use[k-1] and set(use[k])!=set(use[k-1]))
    print('layers with >1 colour: %d; estimated filament changes ~%d'%(sum(1 for u in use if len(u)>1),nchg))
    pickle.dump(use,open(f'audit_use_{n}.pkl','wb'))
