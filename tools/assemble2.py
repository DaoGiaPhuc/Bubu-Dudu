import numpy as np, pickle, sys
sys.path.insert(0,'render'); sys.path.insert(0,'tools'); from export import export
C=pickle.load(open('clean.pkl','rb')); o,m=pickle.load(open('v2.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb'))
G=pickle.load(open('garments2.pkl','rb')); cls=pickle.load(open('cls.pkl','rb'))
B={v['name']:v for v in o.values()}
COL={'W':'#F7F7F5','BL':'#1279BC','K':'#141414','Y':'#F2C12E','PK':'#F4B1A7','BR':'#C37E5A','GR':'#2F7D45','OR':'#E9A450','DB':'#6B4226'}
SH=pickle.load(open('reshape.pkl','rb'))['bubu_shift']
def sub(name,cs,shift=(0,0,0)):
    v=B[name]; mask=np.isin(oc[name],cs); T=v['T'][mask]; u=np.unique(T); r=np.full(len(v['V']),-1); r[u]=np.arange(len(u)); return v['V'][u].astype(np.float64)+np.array(shift),r[T]
from ring import surface_z
from lug import make_lug
def head_centre(V):
    h=V[V[:,2]>40]; return (h[:,0].min()+h[:,0].max())/2,(h[:,1].min()+h[:,1].max())/2
def centre_x(V,cx):
    V=V.copy(); V[:,0]+=cx-(V[:,0].min()+V[:,0].max())/2; return V
def parts(name):
    P=pickle.load(open('gparams.pkl','rb'))[name]
    out=[]; gar,PP=G[name]
    for nm,ext,mesh in gar:
        if mesh is not None: out.append((nm,ext,mesh[0],mesh[1],None))
    if name=='bubu':
        bV,bT=sub('Bubu_gold',[0]); bV=centre_x(bV,P['cx']); bV[:,1]+=PP['belt_front_y']+0.45-bV[:,1].max()
        out.insert(0,('Khoa_that_lung (vang)','Y',bV,bT,None))
        # keyring: centred over the head (hangs straight), thick tube sunk into the hat with a flared collar
        hatm=[(V,T) for nm,e,V,T,p in out if nm.startswith('Mu_om')]
        hx,hy=head_centre(C['bubu']['V']); rV,rT,ri=make_lug(hatm,hx,hy); print('bubu ring',round(hx,2),round(hy,2),ri)
        out.append(('Moc_khoa (den)','K',rV,rT,None))
        out.append(('Chom_bong_mu (trang)','W',*sub('Bubu_white',[8],(SH,0,0)),None))
        c=C['bubu']['lab'] if 'lab' in C['bubu'] else cls['bubu']; paint=np.full(len(c),'',object)
        paint[c=='black']='K'; paint[np.isin(c,['pink','tongue'])]='PK'
        out.append(('Bubu_than','W',C['bubu']['V'],C['bubu']['T'],paint))
    else:
        bV,bT=sub('Dudu_gold',[0]); bV=centre_x(bV,P['cx']); bV[:,1]+=PP['belt_front_y']+0.45-bV[:,1].max()
        out.insert(0,('Khoa_that_lung (den)','K',bV,bT,None))
        hx,hy=head_centre(C['dudu']['V'])
        # antlers: footprint centred on the band's width and fully sunk into it (no overhang off the edge)
        bandV,bandT=[(V,T) for nm,e,V,T,p in out if nm.startswith('Bang_do')][0]
        for grp in [range(6),range(6,12)]:
            aV,aT=sub('Dudu_dark_brown',list(grp)); zb=aV[:,2].min(); base=aV[aV[:,2]<zb+1.2]; c=base.mean(0)
            rad=max(np.ptp(base[:,0]),np.ptp(base[:,1]))/2
            sl=bandV[np.abs(bandV[:,0]-c[0])<0.3]; yc=(sl[:,1].min()+sl[:,1].max())/2
            th=np.linspace(0,2*np.pi,48,endpoint=False); rr=np.r_[np.zeros(1),np.repeat([0.5,1.0],48)]*rad
            pts=np.c_[c[0]+rr*np.r_[0,np.cos(th),np.cos(th)], yc+rr*np.r_[0,np.sin(th),np.sin(th)]]
            zs=surface_z([(bandV,bandT)],pts); assert np.isfinite(zs).all(), 'antler footprint leaves the band'
            dz=zs.min()-0.45-zb; ty=yc-c[1]
            aV=aV+np.array([0,ty,dz]); print('antler move',np.round([0,ty,dz],2),'band y',round(sl[:,1].min(),2),round(sl[:,1].max(),2),'surface z',zs.min().round(2),zs.max().round(2))
            out.append(('Gac (nau dam)','DB',aV,aT,None))
        bodym=[(C['dudu']['V'],C['dudu']['T']),(bandV,bandT)]
        rV,rT,ri=make_lug(bodym,hx,hy); print('dudu ring',round(hx,2),round(hy,2),ri)
        out.append(('Moc_khoa (den)','K',rV,rT,None))
        from garland import deform
        Vb=C['dudu']['V']; rb_=np.hypot(Vb[:,0]-P['cx'],Vb[:,1]-P['cy']); base_top=float(Vb[(rb_>15)&(Vb[:,2]<6),2].max()); print('base_top',base_top)
        cloth=[(V,T) for nm,ext,V,T,p in out]+[(C['dudu']['V'],C['dudu']['T'])]
        bl=[('GR',sub('Dudu_green',[c])) for c in [1,2,3]]+[('Y',sub('Dudu_gold',[c])) for c in [1,2,3]]+[('RD',sub('Dudu_red',[c])) for c in [0,1,2]]+[('BL',sub('Dudu_blue',[c])) for c in [10,11]]
        # the right-hand low bulb straddles the hem pause: slide it down along the hanging end (stays below 8.6 mm -> yellow)
        k,(gV,gT)=bl[2]; gV=gV+np.array([0.35,0,-1.4]); bl[2]=(k,(gV,gT))
        for i,dz in [(-1,-0.12),(7,-0.36),(8,1.0)]:   # keep bulbs clear of the colour-change layers
            k,(gV,gT)=bl[i]; bl[i]=(k,(gV+np.array([0,0,dz]),gT))
        w,bb,dy=deform(sub('Dudu_green',[0]),[b for _,b in bl],cloth,P['cx'],base_top); print('garland max move',dy.max().round(2))
        out.append(('Day_den (xanh la)','GR',*w,None))
        # final bulb colours (1 AMS: yellow lives in slot 3 below the hem, white above, tan/blue around the belt)
        for (k,_),(bV,bT) in zip(bl,bb):
            zlo,zhi=bV[:,2].min(),bV[:,2].max()
            if zhi<=8.62: k='Y'
            elif (8.84<=zlo and zhi<=11.70) or zlo>=15.88: k='W'
            elif 11.72<=zlo and zhi<=15.86: k='BL'   # on the black belt: blue reads clearly
            else: k='BL'
            print('bulb',k,round(zlo,2),round(zhi,2))
            out.append(('Bong_den_'+k,k,bV,bT,None))
        c=C['dudu']['lab'] if 'lab' in C['dudu'] else cls['dudu']; paint=np.full(len(c),'',object)
        paint[c=='black']='K'; paint[c=='dark_brown']='DB'; paint[c=='orange']='OR'
        out.append(('Dudu_than','BR',C['dudu']['V'],C['dudu']['T'],paint))
    return out
if __name__=='__main__':
    COL['RD']='#E0404E'
    allp={}
    for name in ['bubu','dudu']:
        ps=parts(name); allp[name]=ps; g=[]
        for nm,ext,V,T,paint in ps:
            if paint is None: g.append((nm,COL[ext],V.astype(np.float32),T))
            else:
                base=paint==''; g.append((nm,COL[ext],V.astype(np.float32),T[base]))
                for k in set(paint[~base]): g.append((nm+k,COL[k],V.astype(np.float32),T[paint==k]))
        export(g,f'render/n2_{name}')
    pickle.dump(allp,open('assembled2.pkl','wb'))
