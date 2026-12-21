# layerimg.py obj x0 x1 y0 y1 z1 z2 ... -> overlay of consecutive layers (prev grey, current outline red, part colours)
import pickle,numpy as np,sys
from shapely.ops import unary_union
from PIL import Image, ImageDraw, ImageFont
R=pickle.load(open('audit_slices.pkl','rb'))[sys.argv[1]]; hs=R['hs']; P=R['parts']
x0,x1,y0,y1=map(float,sys.argv[2:6]); zs=[float(z) for z in sys.argv[6:]]; S=30
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
def g(x): return [] if x is None or x.is_empty else (list(x.geoms) if hasattr(x,'geoms') else [x])
ims=[]
for z in zs:
    k=int(np.argmin(abs(hs-z))); W=int((x1-x0)*S); H=int((y1-y0)*S)
    im=Image.new('RGB',(W,H+30),'white'); d=ImageDraw.Draw(im)
    T=lambda c:[((x-x0)*S,30+(y1-y)*S) for x,y in c]
    prev=unary_union([L[k-1][0] for _,_,L in P if L[k-1][0] is not None])
    for p in g(prev):
        d.polygon(T(p.exterior.coords),fill=(200,200,200))
        for r in p.interiors: d.polygon(T(r.coords),fill='white')
    for nm,_,L in P:
        for p in g(L[k][0]):
            col=(255,0,0) if nm.startswith('Lap') else (0,0,255) if nm.startswith('Vien') else (0,0,0)
            d.line(T(p.exterior.coords),fill=col,width=2)
            for r in p.interiors: d.line(T(r.coords),fill=col,width=2)
    d.text((5,3),'z=%.2f (grey=layer below; blue=trim red=fill black=other)'%hs[k],fill='black',font=F); ims.append(im)
W=Image.new('RGB',(sum(i.width+10 for i in ims),ims[0].height),'white'); x=0
for i in ims: W.paste(i,(x,0)); x+=i.width+10
W.save('qc10/layers.png')
