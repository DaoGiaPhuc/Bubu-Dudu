import numpy as np, pickle, manifold3d as mf, os, sys
from shapely.geometry import Polygon
from PIL import Image, ImageDraw, ImageFont
D=pickle.load(open(os.environ.get('PARTS','parts3.pkl'),'rb')); FIL=D['FIL']
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; f1=ImageFont.truetype(F,26)
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
out=[]
for n in ('bubu','dudu'):
    S=22; X0,X1,Y0,Y1=-30,30,-22,16; W=int((X1-X0)*S); H=int((Y1-Y0)*S)
    im=Image.new('RGB',(W,H+40),(250,250,250)); dr=ImageDraw.Draw(im)
    for g in range(X0,X1+1,5): dr.line([((g-X0)*S,40),((g-X0)*S,H+40)],fill=(230,230,230))
    for g in range(Y0,Y1+1,5): dr.line([(0,40+(Y1-g)*S),(W,40+(Y1-g)*S)],fill=(230,230,230))
    tot=0
    for p in sorted(D[n],key=lambda p:0 if p['name'].startswith('Tam_lot') else 1):
        m=mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(p['V'],np.float32),tri_verts=np.ascontiguousarray(p['T'],np.uint32)))
        col=hexc(FIL[p['ext']-1][1])
        if p['name'].startswith('Tam_lot'): col=tuple(int(c*0.55+255*0.45) for c in col)
        if p['paint'] is not None:
            zc=p['V'][p['T']][:,:,2].max(1); pa=np.where(p['paint']==0,p['ext'],p['paint'])[zc<0.4]
            if len(pa): col=hexc(FIL[np.bincount(pa).argmax()-1][1])
        g=None
        for c in m.slice(0.1).to_polygons():
            if len(c)<3: continue
            q=Polygon(c).buffer(0); g=q if g is None else g.symmetric_difference(q)
        if g is None: continue
        tot+=g.area
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            dr.polygon([((x-X0)*S,40+(Y1-y)*S) for x,y in q.exterior.coords],fill=col,outline=(0,0,0))
            for r in q.interiors: dr.polygon([((x-X0)*S,40+(Y1-y)*S) for x,y in r.coords],fill=(250,250,250),outline=(0,0,0))
    dr.text((8,6),f'{n.capitalize()}: lớp đầu nhìn từ dưới (nhạt = tấm lót in tạm, có mấu bẻ)  ~{tot:.0f} mm²',fill=(0,0,0),font=f1)
    out.append(im)
S_=Image.new('RGB',(out[0].width,sum(i.height for i in out)+10),'white'); S_.paste(out[0],(0,0)); S_.paste(out[1],(0,out[0].height+10)); S_.save('qc10/firstlayer.png'); print('ok')
