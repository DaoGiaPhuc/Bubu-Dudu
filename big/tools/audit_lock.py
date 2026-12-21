# Lock audit: slide-in from the front with rails printed bigger/smaller by e (per side).
import numpy as np, pickle, manifold3d as mf, sys, os
sys.path.insert(0,'tools'); import base as BASE
D=pickle.load(open(os.environ.get('PARTS','parts2.pkl'),'rb'))
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
for n in ('bubu','dudu'):
    body=[p for p in D[n] if p['name'].endswith('_than')][0]
    F=M(body['V']+[0,0,BASE.BASE_T+0.01],body['T']).trim_by_plane((0,0,-1),-(BASE.BASE_T+6))
    feet=D['feet'][n]; cx,cy=D['base_off'][n]
    print('=====',n,' rail length %.2f mm, insert start offset (heel ahead of rail) %.1f mm'%(feet[0]['y1']-feet[0]['y0'],max(f['back_max']-f['y0'] for f in feet)+0.5))
    for e in (-0.08,0.0,0.05,0.10,0.16,0.24):
        bV,bT=BASE.make_base(feet,cx,cy,extra=e); B=M(bV,bT)
        I=lambda dx,dy,dz: (F.translate((dx,dy,dz))^B).volume()
        # path from far front to the stop
        seat=None; path_ok=True
        for dy in np.arange(-12,0.001,0.05):
            v=I(0,dy,0)
            if v>2e-4: seat=dy-0.05; break
        if seat is None: seat=0.0
        # play at seat
        def play(ax):
            for s in np.arange(0.02,0.6,0.02):
                d=[0,seat,0]; d[ax]+=s
                if I(*d)>2e-4: return s-0.02
            return 0.6
        lift=play(2); side=play(0)
        print('  rail %+.2f mm/side: seats %.2f mm before the hard stop (engaged %.1f of %.1f mm); play: lift %.2f mm, sideways %.2f mm'%(e,-seat,feet[0]['y1']-feet[0]['y0']+seat,feet[0]['y1']-feet[0]['y0'],lift,side))
