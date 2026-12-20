# air left inside each seated channel (between rail and foot), with and without the rail ridge
import pickle,numpy as np,manifold3d as mf,sys,os
sys.path.insert(0,'tools'); import base as BASE
D=pickle.load(open(os.environ.get('PARTS','parts3.pkl'),'rb'))
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
for n in ('bubu','dudu'):
    body=[p for p in D[n] if p['name'].endswith('_than')][0]; F=M(body['V']+[0,0,BASE.BASE_T],body['T'])
    feet=D['feet'][n]; cx,cy=D['base_off'][n]
    for pk in (False,True):
        bV,bT=BASE.make_base(feet,cx,cy,peak=pk); B=M(bV,bT); out=[]
        for f in feet:
            L=f['y1']-f['y0']-0.6
            box=mf.Manifold.cube((6,L,4.2)).translate((f['x']-3,f['y0']+0.3,BASE.BASE_T+0.0))
            air=box-F-B
            out.append('%.1f mm3 (%.2f mm2/mm)'%(air.volume(),air.volume()/L))
        print(n,'ridge' if pk else 'flat ',' | '.join(out))
