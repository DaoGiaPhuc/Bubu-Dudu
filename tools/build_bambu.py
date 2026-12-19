import numpy as np, pickle, zipfile, uuid, io, os, sys, json
o,m=pickle.load(open('v2.pkl','rb')); cls=pickle.load(open('cls.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb'))
byname={v['name']:v for v in o.values()}
# ---- filament table (project-wide, 1-based) ----
FIL=[('Trắng','#F7F7F5'),('Xanh dương','#1279BC'),('Đen','#141414'),('Vàng','#F2C12E'),('Hồng','#F4B1A7'),
     ('Nâu sáng','#C37E5A'),('Xanh lá','#2F7D45'),('Cam','#E9A450'),('Nâu đậm','#6B4226')]
W,BL,K,Y,PK,BR,GR,OR,DB=range(1,10)
P_DUDU=[11.72,17.0,25.48,30.92,45.96]; P_BUBU=[21.96]
def sub(v,mask):
    T=v['T'][mask]; used=np.unique(T); r=np.full(len(v['V']),-1); r[used]=np.arange(len(used))
    return v['V'][used].astype(np.float64), r[T]
def part(name,ext,V,T,paint=None): return dict(name=name,ext=ext,V=V,T=T,paint=paint)
# ---- Bubu ----
def body_paint(name, default, mapping, V, T):
    c=cls[name]; zc=V[T][:,:,2].mean(1)
    p=np.zeros(len(T),np.int8)
    for k,f in mapping.items(): p[c==k]=f
    return p
B=byname
bv=B['Bubu_body']
bpaint=body_paint('bubu',W,{'black':K,'pink':PK,'tongue':PK,'HID_bag':BL,'HID_black':0,'white':0},bv['V'],bv['T'])
bubu=[part('Khoa_that_lung (vang)',Y,*sub(B['Bubu_gold'],np.ones(len(B['Bubu_gold']['T']),bool))),
      part('Chi_tiet_den (that lung, moc khoa)',K,*sub(B['Bubu_black'],np.ones(len(B['Bubu_black']['T']),bool))),
      part('Vien_trang (mu, co ao, gau)',W,*sub(B['Bubu_white'],np.ones(len(B['Bubu_white']['T']),bool))),
      part('Mu_va_ao (xanh)',BL,*sub(B['Bubu_blue'],np.ones(len(B['Bubu_blue']['T']),bool))),
      part('Bubu_than (mat, ma, tai, chan da to mau)',W,bv['V'].astype(np.float64),bv['T'],bpaint)]
# ---- Dudu ----
dv=B['Dudu_body']; dc=cls['dudu']; zc=dv['V'][dv['T']][:,:,2].mean(1)
dpaint=np.zeros(len(dv['T']),np.int8)
dpaint[dc=='black']=K; dpaint[dc=='dark_brown']=DB; dpaint[dc=='orange']=OR
hid=np.isin(dc,['HID_doll','HID_strap']); dpaint[hid&(zc<27.4)]=BL
# base ring (state3 comp below z 2.2) -> keep body brown
lab,info=pickle.load(open('comps.pkl','rb'))['dudu']
for i,d in enumerate(info):
    if d['state']==3 and d['mx'][2]<=2.2: dpaint[lab==i]=0
gold=B['Dudu_gold']; gl=oc['Dudu_gold']; red=B['Dudu_red']; rl=oc['Dudu_red']; blue=B['Dudu_blue']; bll=oc['Dudu_blue']
def zr(v,l,c): z=v['V'][v['T'][l==c]][:,:,2]; return z.min(),z.max()
white_bulbs=[]; blue_bulbs=[]
for v,l,cs,nm in [(gold,gl,[1,2,3],'gold'),(red,rl,[0,1,2],'red')]:
    for c in cs:
        a,b=zr(v,l,c); (white_bulbs if a>=P_DUDU[1] and b<=P_DUDU[3] else blue_bulbs).append((v,l,c))
def merge(lst):
    Vs=[];Ts=[];off=0
    for v,l,c in lst:
        V,T=sub(v,l==c); Vs.append(V); Ts.append(T+off); off+=len(V)
    return np.vstack(Vs),np.vstack(Ts)
bb_blue=[(blue,bll,10),(blue,bll,11)]+blue_bulbs
dudu=[part('Khoa_that_lung (den - gop vao that lung)',K,*sub(gold,gl==0)),
      part('Bong_den (trang)',W,*merge(white_bulbs)),
      part('Bong_den (xanh duong)',BL,*merge(bb_blue)),
      part('Day_den (xanh la)',GR,*sub(B['Dudu_green'],np.ones(len(B['Dudu_green']['T']),bool))),
      part('Chi_tiet_den (that lung, moc khoa)',K,*sub(B['Dudu_black'],np.ones(len(B['Dudu_black']['T']),bool))),
      part('Vien_trang (co ao, gau, nut)',W,*sub(B['Dudu_white'],np.ones(len(B['Dudu_white']['T']),bool))),
      part('Gac_tuan_loc (nau dam)',DB,*sub(B['Dudu_dark_brown'],np.ones(len(B['Dudu_dark_brown']['T']),bool))),
      part('Ao_va_bom_toc (xanh)',BL,*sub(blue,~np.isin(bll,[10,11]))),
      part('Dudu_than (mat, ma, long tai da to mau)',BR,dv['V'].astype(np.float64),dv['T'],dpaint)]
print('white bulbs',len(white_bulbs),'blue bulbs',len(blue_bulbs))
# ---- center objects ----
def center(parts):
    allV=np.vstack([p['V'] for p in parts]); mn=allV.min(0); mx=allV.max(0)
    c=np.array([(mn[0]+mx[0])/2,(mn[1]+mx[1])/2,mn[2]])
    for p in parts: p['V']=p['V']-c
    return mx-mn
print('bubu size',center(bubu)); print('dudu size',center(dudu))
pickle.dump(dict(bubu=bubu,dudu=dudu,FIL=FIL,P_DUDU=P_DUDU,P_BUBU=P_BUBU),open('parts.pkl','wb'))
