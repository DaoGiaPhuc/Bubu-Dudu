# overhang check (layer-by-layer) for the band region: model + band + fill
import pickle,numpy as np,manifold3d as mf,os
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
D=pickle.load(open('parts3.pkl','rb')); P=D['dudu']
f=pickle.load(open(os.environ.get('FILL','band2_fill.pkl'),'rb'))
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
parts=[M(p['V'],p['T']) for p in P if not p['name'].startswith(('Tam_lot','Lap_'))]+[M(f['V'],f['T'])]
A=mf.Manifold.batch_boolean(parts,mf.OpType.Add)
clip=box(-30,-15,30,5)
def sl(z):
    g=[Polygon(c).buffer(0) for c in A.slice(z).to_polygons() if len(c)>2]
    out=Polygon()
    for p in g: out=out.symmetric_difference(p)
    return out.intersection(clip)
zs=np.round(0.2+0.16*np.arange(int((42-0.2)/0.16),int((60-0.2)/0.16)),2)
prev=sl(zs[0]-0.08); tot=0
for z in zs:
    cur=sl(z-0.08); ov=cur.difference(prev.buffer(0.277,8)); 
    for g in (ov.geoms if hasattr(ov,'geoms') else [ov]):
        if g.area>0.05: print('  z %.2f overhang %.2f mm2 at x %.1f..%.1f y %.1f..%.1f'%(z,g.area,*np.array(g.bounds)[[0,2,1,3]])); tot+=g.area
    prev=cur
print('total',round(tot,2))
