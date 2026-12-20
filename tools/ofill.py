# 45-degree support-free fill under overhangs, restricted to a zone (shared helper)
import numpy as np, manifold3d as mf
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
def M(V,T):
    m=mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
    assert m.status()==mf.Error.NoError; return m
def VT(m):
    mm=m.to_mesh(); return np.asarray(mm.vert_properties)[:,:3].astype(np.float64), np.asarray(mm.tri_verts).astype(np.int64)
def sl(m,z):
    g=None
    for c in m.slice(z).to_polygons():
        if len(c)>2:
            p=Polygon(c).buffer(0); g=p if g is None else g.symmetric_difference(p)
    return g if g is not None else Polygon()
def geoms(g): return [] if g is None or g.is_empty else (list(g.geoms) if hasattr(g,'geoms') else [g])
def extrude(g,z0,z1):
    loops=[]
    for p in geoms(g):
        if p.geom_type!='Polygon' or p.area<1e-4: continue
        p=orient(p,1.0); loops.append(np.asarray(p.exterior.coords)[:-1]); loops+=[np.asarray(r.coords)[:-1] for r in p.interiors]
    if not loops: return mf.Manifold()
    return mf.Manifold.extrude(mf.CrossSection(loops),z1-z0).translate((0,0,z0))
def fill45(Ms,zlo,zhi,zone,dz=0.04,maxdepth=None,minarea=0.02):
    """Ms: manifolds of the object. Returns (fill manifold, list of (z, polygon))"""
    zs=np.arange(zhi,zlo-1e-9,-dz)
    A=[unary_union([sl(m,z) for m in Ms]) for z in zs]
    E=A[0]; out=[]; age=None
    for k in range(1,len(zs)):
        cand=E.buffer(-dz,8).intersection(zone)
        E=unary_union([A[k],cand])
        f=E.difference(A[k]).buffer(-0.01).buffer(0.01)
        f=f.buffer(0.12,8).buffer(-0.12,8).simplify(0.015)
        f=unary_union([p for p in geoms(f) if p.area>minarea])
        out.append((zs[k],f))
    slabs=[extrude(f.buffer(0.03,4),z-0.005,z+dz+0.005) for z,f in out if not f.is_empty]
    F=mf.Manifold.batch_boolean(slabs,mf.OpType.Add) if slabs else mf.Manifold()
    return F,out

def smooth(F,iters=40):
    import trimesh
    V,T=VT(F); m=trimesh.Trimesh(V,T,process=True)
    trimesh.smoothing.filter_taubin(m,lamb=0.5,nu=-0.53,iterations=iters)
    return M(m.vertices,m.faces)
