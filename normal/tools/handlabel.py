# Label hand triangles (bare skin) and wrist-ring triangles (cuff source) on the clean bodies.
import numpy as np, pickle, sys
sys.path.insert(0,'render'); from export import export
C=pickle.load(open('clean.pkl','rb')); P=pickle.load(open('gparams.pkl','rb')); A=pickle.load(open('arms.pkl','rb'))
HC={'bubu':[],'dudu':[]}
for n in ['bubu','dudu']:
    p=P[n]; cx=p['cx']
    if n=='bubu':
        for tip in p['tips']:
            tip=np.array(tip); s=np.sign(tip[0]-cx); HC[n].append((tip-np.array([s*2.6,0,0]),2.9))
    else:
        for e,a in A[n]:
            e=np.array(e); a=np.array(a); HC[n].append((e-a*2.4,3.1))
L={}
for n in ['bubu','dudu']:
    V,T=C[n]['V'],C[n]['T']; cen=V[T].mean(1)
    nr=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-12
    hand=np.zeros(len(T),bool); ring=np.zeros(len(T),bool)
    if n=='bubu':
      for c,R in HC[n]:
        v=cen-c; r=np.linalg.norm(v,axis=1); dot=(v*nr).sum(1)/np.maximum(r,1e-9)
        hand|=(r<R)&(dot>0.15)
        ring|=(r>=R)&(r<R+0.9)&(dot>0.15)
    else:   # Dudu: arms hang straight down -> planar wrist along the measured arm axis
      for e,a in A[n]:
        e=np.array(e); a=np.array(a); v=cen-e; s_=v@a; rad=v-np.outer(s_,a); rho=np.linalg.norm(rad,axis=1)
        out=(rad*nr).sum(1)/np.maximum(rho,1e-9)>0.2
        hand|=(s_>-2.9)&(rho<5.0)&(s_<1.0)
        ring|=(s_<=-2.9)&(s_>-4.1)&(rho<5.0)&out
    ring&=~hand
    if n=='bubu': ring|=hand      # white hand + white cuff -> one smooth mitten, no recessed hand
    L[n]=dict(hand=hand,ring=ring,centres=HC[n]); print(n,'hand tris',hand.sum(),'ring tris',ring.sum())
    g=[(n,'#DDDDDD',V.astype(np.float32),T[~hand&~ring]),(n+'h','#E05050',V.astype(np.float32),T[hand]),(n+'r','#3050E0',V.astype(np.float32),T[ring])]
    export(g,f'render/hl_{n}')
pickle.dump(L,open('handlabel.pkl','wb'))
