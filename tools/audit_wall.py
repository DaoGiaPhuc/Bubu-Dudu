import numpy as np, pickle, manifold3d as mf, os
from shapely.geometry import Polygon
D=pickle.load(open(os.environ.get('PARTS','parts2.pkl'),'rb'))
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
for n in ('bubu','dudu'):
    body=[p for p in D[n] if p['name'].endswith('_than')][0]; F=M(body['V'],body['T'])
    print(n)
    for z in (0.1,0.42,0.9,1.4,1.8,2.0):
        g=None
        for c in F.slice(z).to_polygons():
            if len(c)>2:
                p=Polygon(c).buffer(0); g=p if g is None else g.symmetric_difference(p)
        th=[g.area-g.buffer(-r,8).buffer(r,8).area for r in (0.4,0.6,0.8)]
        print('  z=%.2f area %.1f mm2 | walls thinner than 0.8/1.2/1.6 mm: %.2f / %.2f / %.2f mm2'%(z,g.area,*th))
