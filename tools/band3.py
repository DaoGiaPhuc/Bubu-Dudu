# Headband ends (Dudu): crisp 50deg chamfer wedge under each band tip (convex hull, planar faces), landing on the skin.
import pickle,numpy as np,manifold3d as mf,os
from shapely.geometry import Polygon,box
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
def wedges(P, ang=48.0, HH=1.6, S=1.0, log=print):
    TAN=np.tan(np.radians(ang)); W=[]
    B=M(*[(p['V'],p['T']) for p in P if p['name'].startswith('Bang_do')][0])
    U=mf.Manifold.batch_boolean([M(p['V'],p['T']) for p in P if not p['name'].startswith(('Tam_lot','Lap_','Bang_do'))],mf.OpType.Add)
    def sl(m,z):
        out=Polygon()
        for c in m.slice(z).to_polygons():
            if len(c)>2: out=out.symmetric_difference(Polygon(c).buffer(0))
        return out
    for side,clip,sgn in (('L',box(-30*S,-12*S,-19.0*S,2*S),1),('R',box(15.5*S,-12*S,30*S,2*S),-1)):
        # lowest z where the band tip exists
        zs=np.arange(47.5*S,49.5*S,0.02); zb=next(z for z in zs if not sl(B,z).intersection(clip).is_empty)
        pt=sl(B,zb+0.06).intersection(clip)
        pts=np.array(pt.convex_hull.exterior.coords)[:-1]
        top=np.c_[pts,np.full(len(pts),zb+0.10)]; topb=np.c_[pts,np.full(len(pts),zb-0.02)]
        bot=np.c_[pts+[sgn*HH*TAN,0],np.full(len(pts),zb-HH)]
        w=mf.Manifold.hull_points(np.vstack([top,topb,bot]).astype(np.float32))
        w=w-U-B
        cs=sorted(w.decompose(),key=lambda m:-m.volume()); w=cs[0]
        log(side,'band tip z %.2f, wedge vol %.2f, comps dropped %d (%.3f mm3)'%(zb,w.volume(),len(cs)-1,sum(c.volume() for c in cs[1:])))
        W.append(w)
    F=W[0]+W[1]
    return F
if __name__=='__main__':
    D=pickle.load(open(os.environ.get('IN','parts3.pkl'),'rb'))
    F=wedges(D['dudu'],float(os.environ.get('ANG','48')),float(os.environ.get('HH','1.6')))
    mm=F.to_mesh(); V=np.asarray(mm.vert_properties)[:,:3].astype(np.float64); T=np.asarray(mm.tri_verts).astype(np.int64)
    print('fill vol %.2f tris %d z %.2f-%.2f'%(F.volume(),len(T),V[:,2].min(),V[:,2].max()))
    pickle.dump(dict(V=V,T=T),open(os.environ.get('OUT','band3_fill.pkl'),'wb'))
