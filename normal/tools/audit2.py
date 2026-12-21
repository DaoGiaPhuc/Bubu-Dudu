# Audit 2: per-layer slicing of each printed object (parts + paint), saved for analysis
import numpy as np, pickle, sys, time
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
import shapely
D=pickle.load(open(__import__('os').environ.get('PARTS','parts2.pkl'),'rb'))
def layers(zmax):
    tops=[0.2]; 
    while tops[-1]<zmax: tops.append(round(tops[-1]+0.16,4))
    return np.array(tops)
def slice_part(V,T,paint,ext,hs):
    tz=V[T][:,:,2]; zmin=tz.min(1); zmax=tz.max(1)
    order=np.argsort(zmin); zs=zmin[order]
    out=[]
    for h in hs:
        h=h+1e-6
        cand=order[:np.searchsorted(zs,h)]; cand=cand[zmax[cand]>h]
        if len(cand)==0: out.append((None,{})); continue
        t=T[cand]
        E=np.stack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],1)  # (n,3,2)
        za=V[E[...,0],2]; zb=V[E[...,1],2]; cr=(za-h)*(zb-h)<0
        # per face two crossing edges
        Es=np.sort(E,axis=2); fi,ei=np.nonzero(cr)
        ek=Es[fi,ei]  # edge keys
        key=ek[:,0].astype(np.int64)*(len(V)+1)+ek[:,1]
        a=V[ek[:,0]]; b=V[ek[:,1]]; tt=((h-a[:,2])/(b[:,2]-a[:,2]))[:,None]; P=a+(b-a)*tt
        # pair per face
        o=np.argsort(fi,kind='stable'); fi=fi[o]; key=key[o]; P=P[o]
        ok=np.r_[fi[1:]==fi[:-1],False]; i0=np.nonzero(ok)[0]
        seg_face=cand[fi[i0]]; k0=key[i0]; k1=key[i0+1]; p0=P[i0][:,:2]; p1=P[i0+1][:,:2]
        # colour lengths
        col=np.full(len(seg_face),ext) if paint is None else np.where(paint[seg_face]==0,ext,paint[seg_face])
        L=np.linalg.norm(p1-p0,axis=1); cl={}
        for c in np.unique(col): cl[int(c)]=float(L[col==c].sum())
        # loops via key adjacency
        uk,inv=np.unique(np.r_[k0,k1],return_inverse=True); n=len(k0)
        a0=inv[:n]; a1=inv[n:]; pos=np.zeros((len(uk),2)); pos[a0]=p0; pos[a1]=p1
        adj={}
        for s,(u,v) in enumerate(zip(a0,a1)): adj.setdefault(u,[]).append(v); adj.setdefault(v,[]).append(u)
        seen=set(); rings=[]
        for st in adj:
            if st in seen: continue
            ring=[st]; seen.add(st); prev=None; cur=st
            while True:
                nx=[x for x in adj[cur] if x!=prev and (x not in seen or (x==st and len(ring)>2))]
                if not nx: break
                x=nx[0]
                if x==st: break
                ring.append(x); seen.add(x); prev,cur=cur,x
            if len(ring)>=3: rings.append(pos[ring])
        polys=[Polygon(r).buffer(0) for r in rings]
        g=None
        for p in polys:
            if p.is_empty: continue
            g=p if g is None else g.symmetric_difference(p)
        out.append((g,cl))
    return out
res={}
for n,parts in [('bubu',D['bubu']),('dudu',D['dudu']),('base',D['bases']['bubu'])]:
    zmax=max(p['V'][:,2].max() for p in parts); hs=layers(zmax); mids=hs-np.r_[0.1,np.full(len(hs)-1,0.08)]
    t0=time.time(); R=[]
    for p in parts:
        R.append((p['name'],p['ext'],slice_part(p['V'],p['T'],p['paint'],p['ext'],mids)))
    res[n]=dict(hs=hs,parts=R); print(n,len(hs),'layers',round(time.time()-t0),'s',flush=True)
pickle.dump(res,open('audit_slices.pkl','wb'))
