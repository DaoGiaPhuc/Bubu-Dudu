import numpy as np, pickle, trimesh, sys, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'tools'); import base as BASE
D=pickle.load(open(os.environ.get('PARTS','parts2.pkl'),'rb'))
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; f1=ImageFont.truetype(F,28); f2=ImageFont.truetype(F,22)
def sec(parts,origin,normal,ax,rng,S,title,notes=()):
    (u0,u1),(v0,v1)=rng; W=int((u1-u0)*S); H=int((v1-v0)*S)
    im=Image.new('RGB',(W,H+46),'white'); dr=ImageDraw.Draw(im)
    for g in np.arange(np.ceil(u0),u1,0.5): dr.line([((g-u0)*S,46),((g-u0)*S,H+46)],fill=(242,242,242) if g%1 else (225,225,225))
    for g in np.arange(np.ceil(v0),v1,0.5): dr.line([(0,46+(v1-g)*S),(W,46+(v1-g)*S)],fill=(242,242,242) if g%1 else (225,225,225))
    for V,T,col in parts:
        s=trimesh.Trimesh(V,T,process=False).section(plane_origin=origin,plane_normal=normal)
        if s is None: continue
        for e in s.discrete:
            pts=[((q[ax[0]]-u0)*S,46+(v1-q[ax[1]])*S) for q in e]
            if len(pts)>2: dr.polygon(pts,fill=col,outline=(70,70,70))
    dr.text((10,8),title,fill=(0,0,0),font=f1)
    for (u,v,t,c) in notes: dr.text(((u-u0)*S,46+(v1-v)*S),t,fill=c,font=f2)
    return im,dr
ims=[]
for n,col in (('bubu',(205,205,205)),('dudu',(195,126,90))):
    body=[p for p in D[n] if p['name'].endswith('_than')][0]; ft=D['feet'][n]
    bp=D['bases'][n][0]; bV=bp['V']+np.array([*D['base_off'][n],0])
    fig=(body['V']+[0,0,BASE.BASE_T],body['T'],col); bas=(bV,bp['T'],(30,30,30))
    f=ft[0]; ym=(f['y0']+f['y1'])/2
    a,_=sec([fig,bas],(0,ym,0),(0,1,0),(0,2),((f['x']-6,ft[1]['x']+6),(1.5,8)),55,f'{n.capitalize()}: mặt cắt ngang qua 2 ray')
    b,dr=sec([fig,bas],(f['x'],0,0),(1,0,0),(1,2),((f['front']-3,f['back_max']+6),(1.5,8)),55,f'{n.capitalize()}: mặt cắt dọc theo ray',
             [(f['front']-2.8,7.6,'◀ PHÍA MẶT',(0,0,0)),(f['back_max']+2.4,7.6,'PHÍA LƯNG ▶',(0,0,0)),
              (f['y0']-1.9,6.2,'chặn ▼',(200,0,0)),(f['back_max']+0.3,4.6,'miệng rãnh',(0,130,0))])
    # arrow: figure is pushed toward the back
    S=55; u0=f['front']-3; y_=46+(8-6.2)*S; x0=(f['y0']+1-u0)*S; x1=(f['y1']-0.5-u0)*S
    tw=dr.textlength('lắp: đẩy bé lùi về sau đến khi chặt tay',font=f2)
    dr.rectangle([x0-28,y_-20,max(x1+30,x0-20+tw+8),y_+14+f2.size+10],fill=(255,255,255),outline=(0,90,200))
    dr.line([(x0,y_),(x1,y_)],fill=(0,90,200),width=5); dr.polygon([(x1,y_-12),(x1+22,y_),(x1,y_+12)],fill=(0,90,200))
    dr.text((x0-20,y_+14),'lắp: đẩy bé lùi về sau đến khi chặt tay',fill=(0,90,200),font=f2)
    ims+= [a,b]
W=max(i.width for i in ims); H=sum(i.height for i in ims)+10*len(ims)
S_=Image.new('RGB',(W,H),'white'); y=0
for i in ims: S_.paste(i,(0,y)); y+=i.height+10
S_.save('qc10/lock.png'); print(S_.size)
