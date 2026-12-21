# export a whole plate (objects with their build offsets) for the studio: pexp.py PARTS plate outdir
import numpy as np, pickle, sys
sys.path.insert(0,'render'); from export import export
P,pl,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
D=pickle.load(open(P,'rb')); FIL=D['FIL']; G=[]
on=[o for o in D['objects'] if o[2]==pl]; cx=np.mean([o[3][0] for o in on]); cy=np.mean([o[3][1] for o in on])
for o in on:
    for p in o[1]:
        V=(p['V']+np.array([o[3][0]-cx,o[3][1]-cy,0])).astype(np.float32); T=p['T']
        pa=np.full(len(T),p['ext']) if p['paint'] is None else np.where(p['paint']==0,p['ext'],p['paint'])
        for f in np.unique(pa): G.append((f'{o[0][:4]}f{f}_{p["name"][:8]}',FIL[f-1][1],V,T[pa==f]))
export(G,out); print('exported',out,len(G))
