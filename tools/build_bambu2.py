# Assemble final printable parts (fitted garments + clean bodies) with 1x AMS (4 slots) colour plan.
import numpy as np, pickle
import os
S=float(os.environ.get('SCALE','1'))      # branch 'big': whole model enlarged S times
A=pickle.load(open(os.environ.get('ASM','assembled2.pkl'),'rb'))
if S!=1: A={n:[(nm,c,np.asarray(V,np.float64)*S,T,p) for nm,c,V,T,p in ps] for n,ps in A.items()}
FIL=[('Trắng','#F7F7F5'),('Xanh dương','#1279BC'),('Đen','#141414'),('Vàng','#F2C12E'),('Hồng','#F4B1A7'),
     ('Nâu sáng','#C37E5A'),('Xanh lá','#2F7D45'),('Cam','#E9A450'),('Nâu đậm','#6B4226')]
IDX=dict(W=1,BL=2,K=3,Y=4,PK=5,BR=6,GR=7,OR=8,DB=9)
# pause plan (layer top z at which the swapped filament starts being used)
P_BUBU=[(21.96,{4:5},'Khay 4: thay VANG bang HONG')]
P_DUDU=[(8.84,{3:1},'Khay 3: thay VANG bang TRANG'),
        (11.72,{3:3},'Khay 3: thay TRANG bang DEN'),
        (15.88,{3:1},'Khay 3: thay DEN bang TRANG'),
        (26.12,{3:3,4:8},'Khay 3: thay TRANG bang DEN + Khay 4: thay XANH LA bang CAM'),
        (45.96,{4:9},'Khay 4: thay CAM bang NAU DAM')]
SCHED={1:{1:[(0,1)],2:[(0,2)],3:[(0,3)],4:[(0,4),(21.96,5)]},
       2:{1:[(0,6)],2:[(0,2)],3:[(0,4),(8.84,1),(11.72,3),(15.88,1),(26.12,3)],4:[(0,7),(26.12,8),(45.96,9)]}}
# detachable base: the figures lose the 2.08 mm base disc, so every pause moves down by exactly 13 layers
import sys; sys.path.insert(0,'tools'); import base as BASE
# (S!=1: provisional pauses at S*z; tools/sched.py recomputes them from the sliced model)
sh=lambda z,c: round(z*S-c,2) if z>0 else 0
PC={1:BASE.CUTS['bubu'],2:BASE.CUTS['dudu']}
P_BUBU=[(sh(z,PC[1]),d,m) for z,d,m in P_BUBU]; P_DUDU=[(sh(z,PC[2]),d,m) for z,d,m in P_DUDU]
SCHED={pl:{sl:[(sh(z,PC[pl]),f) for z,f in v] for sl,v in d.items()} for pl,d in SCHED.items()}
def ss_(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def orient(V,T):
    vol=np.einsum('ij,ij->i',V[T[:,0]],np.cross(V[T[:,1]],V[T[:,2]])).sum()
    return T if vol>0 else T[:,::-1].copy()
def part(name,code,V,T,paint=None):
    T=orient(V,T)  # paint stays aligned: flipping winding keeps triangle order
    return dict(name=name,ext=IDX[code],V=np.asarray(V,np.float64),T=np.asarray(T),paint=paint)
out={}; feet={}
for n,ps in A.items():
    parts=[]
    if n=='dudu':
        # garland: the free hanging ends now reach the build plate (they used to stop 0.8 mm above the old base)
        bodyV=[V for nm,c,V,T,p in ps if nm.endswith('_than')][0]; cxb=(bodyV[:,0].min()+bodyV[:,0].max())/2
        ps=list(ps); wi=[i for i,q in enumerate(ps) if q[0].startswith('Day_den')][0]; bi=[i for i,q in enumerate(ps) if q[0].startswith('Bong_den_')]
        W=ps[wi][2].copy()
        for side in (-1,1):
            endm=(side*(W[:,0]-cxb)>17*S)&(W[:,2]<9*S)
            bl=[i for i in bi if side*(ps[i][2][:,0].mean()-cxb)>17*S and ps[i][2][:,2].min()<9*S]
            zmin=min([W[endm,2].min()]+[ps[i][2][:,2].min() for i in bl]); drop=zmin-(BASE.CUTS['dudu']-0.15)
            w=lambda z: ss_(9.0*S,zmin+1.8*S,z)
            W[endm,2]-=drop*w(W[endm,2])
            for i in bl:
                q=list(ps[i]); q[2]=q[2]-np.array([0,0,drop*w(q[2][:,2].min())]); ps[i]=tuple(q)
            print('garland end',side,'zmin',round(zmin,2),'drop',round(drop,2),'bulbs',len(bl))
        q=list(ps[wi]); q[2]=W; ps[wi]=tuple(q)
    for nm,code,V,T,paint in ps:
        if n=='dudu' and nm.startswith('Khoa_that_lung'): nm,code='Khoa_that_lung (nau sang - mau dong)','BR'
        if nm.startswith('Bong_den_'):
            nm={'Y':'Bong_den (vang)','W':'Bong_den (trang)','BR':'Bong_den (nau dong)','BL':'Bong_den (xanh)','GR':'Bong_den (xanh la)'}[code]
        if paint is not None:
            p=np.zeros(len(T),np.int8)
            for c in set(paint)-{''}: p[paint==c]=IDX[c]
            if n=='dudu':   # base ring stays brown (no black needed in first layers)
                zc=V[T][:,:,2].max(1); p[(p==IDX['K'])&(zc<=2.3*S)]=0
            paint=p
            if nm.endswith('_than'):
                Vc=V-np.array([0,0,0]); V,T,paint,ft=BASE.cut_body(np.asarray(V,np.float64),np.asarray(T),paint,IDX['K'] if n=='bubu' else 0,BASE.CUTS[n])
                feet[n]=ft; print(n,'feet',[{k:round(float(v),2) for k,v in f.items()} for f in ft])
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
    c[2]=BASE.CUTS[n]
    for p in parts:
        p['V']=p['V']-c
        if p['paint'] is None: p['V'][:,2]=np.maximum(p['V'][:,2],0.0)     # garland tips: flat on the plate
    for f in feet[n]:
        f['x']-=c[0]
        for k in ('y','front','back_min','back_max','y0','y1'): f[k]-=c[1]
    print(n,'size',(mx-mn).round(2),'parts',[(p['name'],p['ext'],len(p['T'])) for p in parts])
    out[n]=parts
bases={}; base_off={}
for n in ('bubu','dudu'):
    # centre of mass of the figure (volume weighted; overlapping parts counted twice is close enough)
    tot=np.zeros(3); vol=0
    for p in out[n]:
        V=p['V']; T=p['T']; a,b_,c_=V[T[:,0]],V[T[:,1]],V[T[:,2]]; v6=np.einsum('ij,ij->i',a,np.cross(b_,c_)); vol+=v6.sum()/6; tot+=((a+b_+c_)/4*v6[:,None]).sum(0)/6
    com=tot/vol; cx,cy=float(com[0]),float(com[1])
    bV,bT=BASE.make_base(feet[n],cx,cy); bV=bV-np.array([cx,cy,0]); base_off[n]=(cx,cy)
    bases[n]=[part('De_'+n.capitalize()+' (den)','K',bV,bT)]
    r_feet=max(np.hypot(f['x']-cx,f['y']-cy) for f in feet[n])
    print('base',n,'COM',np.round(com,2),'feet max r from COM',round(r_feet,2),len(bT),bV.min(0).round(2),bV.max(0).round(2))
STRIDE=256*1.2
OBJ=[('Bubu',out['bubu'],1,(128,128),'fig'),('De_Bubu',bases['bubu'],1,(50,50),'base'),('De_Dudu',bases['dudu'],1,(206,50),'base'),
     ('Dudu',out['dudu'],2,(128+STRIDE,128),'fig')]
pickle.dump(dict(bubu=out['bubu'],dudu=out['dudu'],bases=bases,feet=feet,base_off=base_off,objects=OBJ,FIL=FIL,PAUSES={1:P_BUBU,2:P_DUDU},SCHED=SCHED),open(os.environ.get('OUT2','parts2.pkl'),'wb'))
