# clearance between the rail ridge and the channel's gable roof when the figure is seated (per foot, per height)
import pickle,numpy as np,manifold3d as mf,sys,os
from shapely.geometry import Polygon,box
sys.path.insert(0,'tools'); import base as BASE
D=pickle.load(open(os.environ.get('PARTS','parts3.pkl'),'rb'))
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
def sl(m,z):
    o=Polygon()
    for c in m.slice(z).to_polygons():
        if len(c)>2: o=o.symmetric_difference(Polygon(c).buffer(0))
    return o
for n in ('bubu','dudu'):
    body=[p for p in D[n] if p['name'].endswith('_than')][0]
    F=M(body['V']+[0,0,BASE.BASE_T],body['T'])
    feet=D['feet'][n]; cx,cy=D['base_off'][n]
    bV,bT=BASE.make_base(feet,cx,cy); B=M(bV,bT)
    print(n,'overlap at seat %.4f mm3'%(F^B).volume(), ' base vol %.0f'%B.volume())
    for f in feet:
        clip=box(f["x"]-4,f["y0"]+0.3,f["x"]+4,f["y1"]-0.3); worst=9; zs=[]; gl=[]
        for z in np.arange(BASE.BASE_T+1.62,BASE.BASE_T+4.0,0.08):
            r=sl(B,z).intersection(clip)
            if r.is_empty: continue
            fig=sl(F,z).intersection(clip.buffer(2))
            d=r.distance(fig) if not fig.is_empty else 9
            worst=min(worst,d); zs.append(z); gl.append((round(z-BASE.BASE_T,2),round(d,2)))
        # remaining air above the ridge inside the channel (mm2 at mid-length section)
        print(gl)
        print('  foot x%.1f: ridge to roof min horizontal gap %.2f mm, ridge top z %.2f above sole'%(f['x'],worst,max(zs)-BASE.BASE_T))
