import numpy as np, pickle, manifold3d as mf, sys
from scipy.spatial import cKDTree
from shapely.ops import unary_union
from shapely.geometry import Point
sys.path.insert(0,'tools'); import base as BASE
R=pickle.load(open('audit_slices.pkl','rb')); D=pickle.load(open(__import__('os').environ.get('PARTS','parts2.pkl'),'rb'))
FN={0:'(mau part)',1:'Trang',2:'Xanh',3:'Den',4:'Vang',5:'Hong',6:'NauSang',7:'XanhLa',8:'Cam',9:'NauDam'}
def comps(g):
    if g is None or g.is_empty: return []
    return list(g.geoms) if hasattr(g,'geoms') else [g]
# paint lookup per object: KD tree over all part triangle centres, colour = paint or ext
def lut(parts):
    C=[];col=[];nz=[];nm=[]
    for p in parts:
        V,T=p['V'],p['T']; c=V[T].mean(1); C.append(c)
        pa=np.full(len(T),p['ext']) if p['paint'] is None else np.where(p['paint']==0,p['ext'],p['paint']); col.append(pa)
        n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12; nz.append(n[:,2]); nm+= [p['name']]*len(T)
    return cKDTree(np.vstack(C)),np.concatenate(col),np.concatenate(nz),np.array(nm)
for n in ('bubu','dudu'):
    hs=R[n]['hs']; P=R[n]['parts']; NL=len(hs)
    tree,col,nz,nm=lut(D[n])
    U=[unary_union([L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty]) for k in range(NL)]
    top={};under={}
    for k in range(1,NL):
        d=U[k].difference(U[k-1].buffer(0.277,8))
        for c in comps(d):
            if c.area<0.3: continue
            minx,miny,maxx,maxy=c.bounds; pts=[c.representative_point()]
            for x in np.arange(minx,maxx,0.7):
                for y in np.arange(miny,maxy,0.7):
                    p=Point(x,y)
                    if c.contains(p): pts.append(p)
            for p in pts:
                # underside colour (surface that receives support interface)
                q=np.array([p.x,p.y,hs[k]-0.16])
                dd,ii=tree.query(q,k=12); ii=ii[nz[ii]<0.2] if (nz[ii]<0.2).any() else ii
                under[FN[col[ii[0]]]]=under.get(FN[col[ii[0]]],0)+1
                j=k-1
                while j>=0 and not U[j].contains(p): j-=1
                if j<0: top['ban in']=top.get('ban in',0)+1; continue
                q=np.array([p.x,p.y,hs[j]]); dd,ii=tree.query(q,k=12); ii=ii[nz[ii]>0] if (nz[ii]>0).any() else ii
                key=FN[col[ii[0]]]+' ('+nm[ii[0]][:14]+') z%.0f'%(hs[j]//5*5)
                top[key]=top.get(key,0)+1
    print('=====',n)
    print(' mat duoi chi tiet bi do support (mau):',dict(sorted(under.items(),key=lambda x:-x[1])))
    print(' support dung tren:'); 
    for k_,v in sorted(top.items(),key=lambda x:-x[1]): print('    %-45s %d'%(k_,v))
# garland vs base in seated pose
bp=D['bases']['dudu'][0]
B=mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(bp['V']+[*D['base_off']['dudu'],0],np.float32),tri_verts=np.ascontiguousarray(bp['T'],np.uint32)))
g=[p for p in D['dudu'] if p['name'].startswith('Day_den')][0]
V=g['V']+[0,0,BASE.BASE_T]; cx,cy=D['base_off']['dudu']
low=V[V[:,2]<BASE.BASE_T+0.6]; r=np.hypot(low[:,0]-cx,low[:,1]-cy)
print('garland low points (seated): r from base centre %.2f-%.2f mm, z %.2f-%.2f; base top 3.5 flat to r=20.5, edge r=21.5'%(r.min(),r.max(),low[:,2].min(),low[:,2].max()))
# base surface height at those radii
def base_z(rr): return np.where(rr<=20.5,3.5,np.where(rr<=21.5,2.5+np.sqrt(np.clip(1-(rr-20.5)**2,0,1)),0))
print('  gap wire-to-base at lowest points: %.2f mm'%(low[:,2]-base_z(r)).min())
# volumes / weight
for n in ('bubu','dudu'):
    vol=sum(abs(np.einsum('ij,ij->i',p['V'][p['T'][:,0]],np.cross(p['V'][p['T'][:,1]],p['V'][p['T'][:,2]])).sum()/6) for p in D[n] if p['name'].endswith('_than'))
    print(n,'body volume %.1f cm3'%(vol/1000))
for n in ('bubu','dudu'):
    use=pickle.load(open(f'audit_use_{n}.pkl','rb'))
    print(n,'filament changes ~ sum(n-1) =',sum(max(len(u)-1,0) for u in use))
