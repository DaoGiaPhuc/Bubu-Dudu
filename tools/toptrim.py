# One-layer colour specks at the very top of small unpainted parts (e.g. the apex of a bulb ending just above a
# layer boundary): the slicer prints a dot of that colour on its own layer = one more filament change for a
# 0.1 mm cap. Only when no other part prints that colour in that layer. Trim such a cap to the layer boundary below when it is tiny (top-layer section < AMAX mm2 and
# removed volume < VMAX mm3). Usage: python3 tools/toptrim.py in.pkl out.pkl [list]
import numpy as np, pickle, sys, manifold3d as mf
AMAX, VMAX = 0.6, 0.15
layers=np.round(np.r_[0.2,0.2+0.16*np.arange(1,900)],3)
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
sys.path.insert(0,'tools'); from sched import need
D=pickle.load(open(sys.argv[1],'rb')); dry=len(sys.argv)>3
for n in ('bubu','dudu'):
    for p in D[n]:
        if p['paint'] is not None or p['name'].startswith(('Tam_lot','Lap_')): continue
        others=need([q for q in D[n] if q is not p])     # colours the rest of the figure prints per layer
        m=M(p['V'],p['T']); zt=p['V'][:,2].max(); i=int(np.searchsorted(layers,zt-1e-6))
        if i==0: continue
        for comp in [m]:
            mid=layers[i]-0.08; a=comp.slice(mid).area() if zt>mid else 0.0
            cut=comp.trim_by_plane((0,0,-1),-layers[i-1]); dv=comp.volume()-cut.volume()
            alone=not others.get(p['ext'],np.zeros(len(layers),bool))[i]   # only a real speck costs a change
            if zt>mid and a<AMAX and dv<VMAX and alone:
                print(f'{n} {p["name"][:28]:28s} top z {zt:.3f} in layer {layers[i]:.2f}: section {a:.3f} mm2 -> trim to {layers[i-1]:.2f} (-{dv:.3f} mm3)')
                if not dry:
                    mm=cut.to_mesh(); p['V']=np.asarray(mm.vert_properties)[:,:3].astype(np.float64); p['T']=np.asarray(mm.tri_verts).astype(np.int64)
if not dry: pickle.dump(D,open(sys.argv[2],'wb'))
