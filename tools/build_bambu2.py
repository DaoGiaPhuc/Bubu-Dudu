# Assemble final printable parts (fitted garments + clean bodies) with 1x AMS (4 slots) colour plan.
import numpy as np, pickle
A=pickle.load(open('assembled2.pkl','rb'))
FIL=[('Trắng','#F7F7F5'),('Xanh dương','#1279BC'),('Đen','#141414'),('Vàng','#F2C12E'),('Hồng','#F4B1A7'),
     ('Nâu sáng','#C37E5A'),('Xanh lá','#2F7D45'),('Cam','#E9A450'),('Nâu đậm','#6B4226')]
IDX=dict(W=1,BL=2,K=3,Y=4,PK=5,BR=6,GR=7,OR=8,DB=9)
# pause plan (layer top z at which the swapped filament starts being used)
P_BUBU=[(21.96,{4:5},'Khay 4: thay VANG bang HONG')]
P_DUDU=[(11.72,{3:3},'Khay 3: thay TRANG bang DEN'),
        (15.88,{3:1},'Khay 3: thay DEN bang TRANG'),
        (26.12,{3:3,4:8},'Khay 3: thay TRANG bang DEN + Khay 4: thay XANH LA bang CAM'),
        (45.96,{4:9},'Khay 4: thay CAM bang NAU DAM')]
SCHED={1:{1:[(0,1)],2:[(0,2)],3:[(0,3)],4:[(0,4),(21.96,5)]},
       2:{1:[(0,6)],2:[(0,2)],3:[(0,1),(11.72,3),(15.88,1),(26.12,3)],4:[(0,7),(26.12,8),(45.96,9)]}}
def orient(V,T):
    vol=np.einsum('ij,ij->i',V[T[:,0]],np.cross(V[T[:,1]],V[T[:,2]])).sum()
    return T if vol>0 else T[:,::-1].copy()
def part(name,code,V,T,paint=None):
    T=orient(V,T)  # paint stays aligned: flipping winding keeps triangle order
    return dict(name=name,ext=IDX[code],V=np.asarray(V,np.float64),T=np.asarray(T),paint=paint)
out={}
for n,ps in A.items():
    parts=[]
    for nm,code,V,T,paint in ps:
        if n=='dudu' and nm.startswith('Khoa_that_lung'): nm,code='Khoa_that_lung (nau sang - mau dong)','BR'
        if nm=='Bong_den_GR': nm='Bong_den (xanh la)'
        if nm=='Bong_den_BL': nm='Bong_den (xanh)'
        if nm.startswith('Bong_den_') and code in ('Y','RD'):
            zlo=V[:,2].min(); code='W' if zlo>=15.88 else 'BL'
            nm=f'Bong_den ({"trang" if code=="W" else "xanh"})'
        if paint is not None:
            p=np.zeros(len(T),np.int8)
            for c in set(paint)-{''}: p[paint==c]=IDX[c]
            if n=='dudu':   # base ring stays brown (no black needed in first layers)
                zc=V[T][:,:,2].max(1); p[(p==IDX['K'])&(zc<=2.3)]=0
            paint=p
        parts.append(part(nm,code,V,T,paint))
    # merge same-name/same-colour small parts (bulbs)
    merged={}
    for p in parts:
        k=(p['name'],p['ext']) if p['paint'] is None else (id(p),)
        if k in merged and p['paint'] is None:
            q=merged[k]; q['T']=np.vstack([q['T'],p['T']+len(q['V'])]); q['V']=np.vstack([q['V'],p['V']])
        else: merged[k]=p
    parts=list(merged.values())
    allV=np.vstack([p['V'] for p in parts]); mn=allV.min(0); mx=allV.max(0)
    c=np.array([(mn[0]+mx[0])/2,(mn[1]+mx[1])/2,mn[2]])
    for p in parts: p['V']=p['V']-c
    print(n,'size',(mx-mn).round(2),'parts',[(p['name'],p['ext'],len(p['T'])) for p in parts])
    out[n]=parts
pickle.dump(dict(bubu=out['bubu'],dudu=out['dudu'],FIL=FIL,PAUSES={1:P_BUBU,2:P_DUDU},SCHED=SCHED),open('parts2.pkl','wb'))
