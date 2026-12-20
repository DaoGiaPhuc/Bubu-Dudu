# Pause / AMS-slot schedule from the model itself (needed after scaling: colour boundaries no longer fall on the
# old layers). Each slot has a fixed filament sequence; a pause before layer i swaps a slot to its next filament.
# A swap old->new is possible anywhere in the window (last layer using old, first layer using new]; it is placed
# at the first layer that needs the new filament. Swaps of different slots whose windows overlap share one pause.
# Colour presence per layer uses the same conservative rule as tools/simlayers2.py (any triangle of that colour
# reaching into the layer; flat faces lying exactly on a layer boundary excluded).
import numpy as np, pickle, os, sys
FILN=['TRANG','XANH','DEN','VANG','HONG','NAU SANG','XANH LA','CAM','NAU DAM']
SEQ={1:{1:[1],2:[2],3:[3],4:[4,5]}, 2:{1:[6],2:[2],3:[4,1,3,1,3],4:[7,8,9]}}
layers=np.round(np.r_[0.2,0.2+0.16*np.arange(1,900)],3)
def need(parts,dz=0.0,off=None):
    nd={}
    for p in parts:
        V,T=p['V'],p['T']; pa=np.full(len(T),p['ext']) if p['paint'] is None else np.where(p['paint']==0,p['ext'],p['paint'])
        z=V[T][:,:,2]+dz; lo=z.min(1); hi=z.max(1)
        for f in np.unique(pa):
            k=pa==f; a=np.searchsorted(layers,lo[k]+1e-6); b=np.searchsorted(layers,hi[k]-1e-6); ok=b>=a; a,b=a[ok],b[ok]
            pres=np.zeros(len(layers)+1,int); np.add.at(pres,a,1); np.add.at(pres,np.minimum(b+1,len(layers)),-1)
            nd[int(f)]=nd.get(int(f),np.zeros(len(layers),bool))|(np.cumsum(pres)[:-1]>0)
    return nd
def plan(nd,seq,who=None,log=print):
    sched={s:[(0,q[0])] for s,q in seq.items()}; wins=[]
    for s,q in seq.items():
        i0=0
        for k in range(1,len(q)):
            old,new=q[k-1],q[k]; u_new=np.nonzero(nd.get(new,np.zeros(len(layers),bool))[i0:])[0]
            if not len(u_new): log(f'slot {s}: {FILN[new-1]} never needed after layer {i0}'); continue
            nf=i0+u_new[0]; u_old=np.nonzero(nd.get(old,np.zeros(len(layers),bool))[:nf])[0]; ol=u_old[-1] if len(u_old) else -1
            # old must not be needed again before it comes back (or at all, if it never does)
            back=[j for j in range(k+1,len(q)) if q[j]==old]
            later=np.nonzero(nd.get(old,np.zeros(len(layers),bool))[nf:])[0]
            conflict=None
            if len(later) and (not back): conflict=f'{FILN[old-1]} still needed at layer z {layers[nf+later[0]]} after the swap to {FILN[new-1]} at z {layers[nf]}'
            wins.append([s,old,new,ol+1,nf,conflict]); i0=nf
    # merge overlapping windows of different slots into one pause; each pause sits in the middle of its window
    # (margin on both sides for small differences between this estimate and the slicer)
    wins.sort(key=lambda w:w[4]); P=[]
    for w in wins:
        if P and max(P[-1]['lo'],w[3])<=min(P[-1]['hi'],w[4]) and w[0] not in P[-1]['sw']:
            P[-1]['lo']=max(P[-1]['lo'],w[3]); P[-1]['hi']=min(P[-1]['hi'],w[4]); P[-1]['sw'][w[0]]=(w[1],w[2])
        else: P.append(dict(lo=w[3],hi=w[4],sw={w[0]:(w[1],w[2])}))
    for p in P: p['z']=(p['lo']+p['hi']+1)//2
    pauses=[]
    for p in P:
        z=float(layers[p['z']]); msg=' + '.join(f'Khay {s}: thay {FILN[o-1]} bang {FILN[n-1]}' for s,(o,n) in sorted(p['sw'].items()))
        pauses.append((z,{s:n for s,(o,n) in p['sw'].items()},msg))
        for s,(o,n) in p['sw'].items(): sched[s].append((z,n))
    return sched,pauses,wins
if __name__=='__main__':
    D=pickle.load(open(os.environ.get('PARTS','parts3.pkl'),'rb'))
    ok=True; SCH={}; PAU={}
    for pl,parts in ((1,D['bubu']+D['bases']['bubu']+D['bases']['dudu']),(2,D['dudu'])):
        nd=need(parts); sc,pa,wins=plan(nd,SEQ[pl])
        print(f'plate {pl}:')
        for s,o,n,lo,nf,c in wins:
            print(f'   slot {s} {FILN[o-1]:>8} -> {FILN[n-1]:<8} window: z {layers[lo]:.2f} .. {layers[nf]:.2f} ({nf-lo+1} layers)'+('' if nf>=lo else '  !! OVERLAP: old needed up to z %.2f'%layers[lo-1])+('' if not c else '  !! '+c))
            ok&=(nf>=lo) and not c
        for z,sw,m in pa: print(f'   PAUSE z {z:.2f}: {m}')
        SCH[pl]=sc; PAU[pl]=pa
    print('SCHEDULE OK' if ok else 'SCHEDULE CONFLICTS')
    if len(sys.argv)>1 and sys.argv[1]=='write' and ok:
        D['SCHED']=SCH; D['PAUSES']=PAU; pickle.dump(D,open(os.environ.get('PARTS','parts3.pkl'),'wb')); print('written to',os.environ.get('PARTS','parts3.pkl'))
