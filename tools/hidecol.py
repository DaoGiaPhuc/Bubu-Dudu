# Body slabs that are completely covered by the garments (body outline hidden at that layer) take a colour
# that the layer prints anyway, so the hidden body colour costs no filament change. Look is unchanged.
import pickle,numpy as np,manifold3d as mf,os,sys
from shapely.ops import unary_union
VIS=0.05                                    # mm of body outline allowed to be uncovered (practically zero)
PREF=[2,1,3,6]                              # replacement colour preference: blue (slot always loaded), white, black, light brown
def M(V,T,fid=None):
    return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32),
                               face_id=None if fid is None else np.ascontiguousarray(fid,np.uint32)))
def plan(R,n):
    hs=np.array(R[n]['hs']); P=R[n]['parts']; picks=[]
    for k in range(len(hs)):
        body=[L[k] for name,_,L in P if name.endswith('_than') and L[k][0] is not None and not L[k][0].is_empty]
        others=[L[k] for name,_,L in P if not name.endswith('_than') and L[k][0] is not None and not L[k][0].is_empty]
        if not body or not others: picks.append(None); continue
        g,cl=body[0]; O=set().union(*[set(c) for _,c in others])
        vis=g.boundary.difference(unary_union([o for o,_ in others]).buffer(0.12)).length
        only=set(cl)-O
        if vis<VIS and only:
            r=next((c for c in PREF if c in O),sorted(O)[0]); picks.append(r)
        else: picks.append(None)
    slabs=[]
    for k,r in enumerate(picks):
        z0=0.0 if k==0 else hs[k-1]; z1=hs[k]
        if r is None: continue
        if slabs and slabs[-1][2]==r and abs(slabs[-1][1]-z0)<1e-6: slabs[-1][1]=z1
        else: slabs.append([z0,z1,r])
    return slabs
def apply(D,R,log=print):
    FN=['Trang','Xanh','Den','Vang','Hong','NauSang','XanhLa','Cam','NauDam']
    for n in ('bubu','dudu'):
        slabs=plan(R,n)
        if not slabs: continue
        i=[j for j,p in enumerate(D[n]) if p['name'].endswith('_than')][0]; b=D[n][i]
        paint=b['paint'] if b['paint'] is not None else np.zeros(len(b['T']),np.int64)
        m=M(b['V'],b['T'],np.arange(len(b['T'])))
        rest=m; new=[]
        for z0,z1,r in slabs:
            box=mf.Manifold.cube((400,400,z1-z0)).translate((-200,-200,z0))
            piece=m^box; rest=rest-box
            if piece.volume()<1e-3: continue
            mm=piece.to_mesh(); V=np.asarray(mm.vert_properties)[:,:3].astype(np.float64); T=np.asarray(mm.tri_verts).astype(np.int64)
            new.append(dict(name=f"{b['name']}_trong_ao z{z0:.2f}-{z1:.2f} ({FN[r-1].lower()}, bi che)",ext=r,V=V,T=T,paint=None))
            log(f'hide {n}: body z {z0:.2f}-{z1:.2f} hidden under garments -> {FN[r-1]} (vol {piece.volume():.0f} mm3)')
        mm=rest.to_mesh(); V=np.asarray(mm.vert_properties)[:,:3].astype(np.float64); T=np.asarray(mm.tri_verts).astype(np.int64)
        fid=np.asarray(mm.face_id).astype(np.int64); p2=paint[np.clip(fid,0,len(paint)-1)]
        # cut caps (flat faces on a slab plane) are new: give them no paint (= the body's own default colour,
        # which is what the slicer fills a body's interior with anyway); otherwise they would inherit a random index
        tz=V[T][:,:,2]; planes=np.array([z for s in slabs for z in s[:2]])
        cap=(np.ptp(tz,axis=1)<1e-4)&(np.abs(tz[:,0][:,None]-planes[None]).min(1)<1e-4)   # float32 vertices: ~4e-6 off at z 80
        p2=p2.copy(); p2[cap]=0; log(f'hide {n}: {int(cap.sum())} cut-cap faces set to default colour')
        b['V'],b['T'],b['paint']=V,T,(p2 if b['paint'] is not None else None)
        D[n][i+1:i+1]=new
    return D
if __name__=='__main__':
    D=pickle.load(open(sys.argv[1],'rb')); R=pickle.load(open(sys.argv[2],'rb'))
    if len(sys.argv)>4 and sys.argv[4]=='plan':
        for n in ('bubu','dudu'): print(n,[(round(a,2),round(b,2),c) for a,b,c in plan(R,n)])
    else:
        D=apply(D,R); pickle.dump(D,open(sys.argv[3],'wb'))
