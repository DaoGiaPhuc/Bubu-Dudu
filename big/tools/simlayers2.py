import json, numpy as np, re
FILN=['Trang','Xanh','Den','Vang','Hong','NauSang','XanhLa','Cam','NauDam']
sched=__import__('pickle').load(open(__import__('os').environ.get('PARTS','parts2.pkl'),'rb'))['SCHED']
layers=np.round(np.r_[0.2,0.2+0.16*np.arange(1,480)],3)
ok=True
for plate in (1,2):
    d=f"{__import__('os').environ.get('SIMDIR','render')}/plate{plate}"; man=json.load(open(d+'/manifest.json')); need={}
    for g in man:
        f=int(re.match(r'f(\d+)_',g['name']).group(1))
        V=np.fromfile(d+'/'+g['v'],np.float32).reshape(-1,3); T=np.fromfile(d+'/'+g['t'],np.uint32).reshape(-1,3)
        z=V[T][:,:,2]; lo=z.min(1); hi=z.max(1)
        # layer i covers (layers[i-1], layers[i]]; triangle present if overlaps
        bot=np.r_[0,layers[:-1]]
        a=np.searchsorted(layers,lo+1e-6,side='left'); b=np.searchsorted(layers,hi-1e-6,side='left')  # a flat face lying exactly on a layer boundary has no volume in either layer
        k=b>=a; a,b=a[k],b[k]
        pres=np.zeros(len(layers)+1,int); np.add.at(pres,a,1); np.add.at(pres,np.minimum(b+1,len(layers)),-1)
        need[f]=need.get(f,np.zeros(len(layers),bool))|(np.cumsum(pres)[:-1]>0)
    def loaded(slot,zv):
        cur=None
        for zs,f in sched[plate][slot]:
            if zv>=zs-1e-6: cur=f
        return cur
    maxc=0; bad=[]
    for i,zv in enumerate(layers):
        present=[f for f in need if need[f][i]]
        maxc=max(maxc,len(present))
        inslots={loaded(s,zv) for s in (1,2,3,4)}
        miss=[FILN[f-1] for f in present if f not in inslots]
        if miss: bad.append((zv,miss))
    print(f'Plate {plate}: max colors in one layer = {maxc}; layers with missing filament: {len(bad)}', bad[:10])
    for zp in [zs for s in sched[plate].values() for zs,_ in s[1:]]:
        i=np.searchsorted(layers,zp-1e-6)
        print('  pause at',zp,'-> layer z',layers[i],'present:',[FILN[f-1] for f in need if need[f][i]])
    # pause safety: the spool being taken out must not be used in the layer right before the pause
    for slot,seq in sched[plate].items():
        for k in range(1,len(seq)):
            zp,newf=seq[k]; oldf=seq[k-1][1]; i=np.searchsorted(layers,zp-1e-6)
            used=bool(need.get(oldf,np.zeros(len(layers),bool))[i-1]); 
            print('  pause %.2f slot %d: %s -> %s ; old spool used in previous layer (%.2f)? %s'%(zp,slot,FILN[oldf-1],FILN[newf-1],layers[i-1],'YES - RISK' if used else 'no'))
            if used: bad.append((zp,'old spool loaded'))
    ok&=not bad
print('ALL OK' if ok else 'PROBLEMS')
