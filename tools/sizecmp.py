# True-scale size comparison: figures (orthographic renders, 10 px = 1 mm) next to everyday objects.
# Canvas = A4 landscape at 10 px/mm, saved as a PDF at 254 dpi so it prints at real size.
from PIL import Image, ImageDraw, ImageFont
import numpy as np
K=10; Wc,Hc=297*K,210*K; BG=(0xf4,0xf2,0xee)
im=Image.new('RGB',(Wc,Hc),BG); dr=ImageDraw.Draw(im)
F=lambda s,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
GY=168*K                      # ground line (bottom of everything), mm from top
def mm(x): return int(round(x*K))
def arrow_v(x,y0,y1,txt,side=1):
    dr.line([(x,y0),(x,y1)],fill=(200,40,40),width=4)
    for y,d in ((y0,1),(y1,-1)): dr.polygon([(x,y),(x-12,y+22*d),(x+12,y+22*d)],fill=(200,40,40))
    for y in (y0,y1): dr.line([(x-25,y),(x+25,y)],fill=(200,40,40),width=3)
    t=Image.new('RGBA',(400,60),(0,0,0,0)); ImageDraw.Draw(t).text((200,30),txt,font=F(40,True),fill=(200,40,40),anchor='mm')
    t=t.rotate(90,expand=True); im.paste(t,(x-30-60 if side<0 else x+8,(y0+y1)//2-200),t)
def arrow_h(x0,x1,y,txt):
    dr.line([(x0,y),(x1,y)],fill=(200,40,40),width=4)
    for x,d in ((x0,1),(x1,-1)): dr.polygon([(x,y),(x+22*d,y-12),(x+22*d,y+12)],fill=(200,40,40))
    for x in (x0,x1): dr.line([(x,y-22),(x,y+22)],fill=(200,40,40),width=3)
    dr.text(((x0+x1)//2,y+20),txt,font=F(36,True),fill=(200,40,40),anchor='mt')
# --- vertical ruler at left (0-10 cm)
RX=mm(14)
dr.rectangle([RX,GY-mm(105),RX+mm(14),GY],fill=(250,226,140),outline=(150,120,40),width=3)
for i in range(0,101):
    L=mm(6) if i%10==0 else (mm(4) if i%5==0 else mm(2.3))
    y=GY-mm(i); dr.line([(RX,y),(RX+L,y)],fill=(60,50,20),width=3 if i%10==0 else 2)
    if i%10==0 and i: dr.text((RX+mm(7),y),str(i//10),font=F(34,True),fill=(60,50,20),anchor='lm')
dr.text((RX+mm(7),GY-mm(2.5)),'cm',font=F(26),fill=(60,50,20),anchor='lm')
# --- figures
x=mm(34)
info=[('bubu','Bubu',80.7,54.0),('dudu','Dudu',74.3,49.8)]
for n,name,H,W in info:
    f=Image.open(f'qc10/sz_{n}.png').convert('RGB'); a=np.asarray(f).astype(int)
    m=np.abs(a-np.array(BG)).max(2)>6; ys,xs=np.nonzero(m); x0,x1=xs.min(),xs.max()
    crop=f.crop((x0,0,x1+1,900)); im.paste(crop,(x,GY-900))
    cx=x+(x1-x0)//2
    arrow_v(x+(x1-x0)+mm(5),GY-mm(H),GY,f'cao {H/10:.1f} cm'.replace('.',','))
    arrow_h(x,x+(x1-x0),GY+mm(6),f'rộng nhất {W/10:.1f} cm'.replace('.',','))
    dr.text((cx,GY-mm(H)-mm(9)),name,font=F(52,True),fill=(40,40,40),anchor='mm')
    ox=x+(300-x0)                       # canvas x of the model's x=0 (render centre)
    bw={'bubu':32.3,'dudu':31.4}[n]; zb=3.5+12.0   # belly width at the belt (z=12 mm above the base top)
    yb=GY-mm(zb)-mm(6); x0b,x1b=ox-mm(bw/2),ox+mm(bw/2)
    dr.line([(x0b,yb),(x1b,yb)],fill=(255,210,0),width=5)
    for xx in (x0b,x1b): dr.line([(xx,yb-16),(xx,yb+16)],fill=(255,210,0),width=5)
    dr.rounded_rectangle([ox-mm(11.5),yb-mm(7.6),ox+mm(11.5),yb-mm(2.4)],radius=8,fill=(255,210,0))
    dr.text((ox,yb-mm(5)),f'bụng {bw/10:.1f} cm'.replace('.',','),font=F(30,True),fill=(30,30,30),anchor='mm')
    x+= (x1-x0)+mm(20)
# --- ATM / CCCD card standing (ID-1: 85.6 x 54.0 mm, r 3.2)
cw,ch=mm(54),mm(85.6); cx0=x; dr.rounded_rectangle([cx0,GY-ch,cx0+cw,GY],radius=mm(3.2),fill=(150,200,235),outline=(60,110,160),width=4)
dr.rounded_rectangle([cx0+mm(8),GY-ch+mm(10),cx0+mm(20),GY-ch+mm(19)],radius=mm(1.5),fill=(225,195,90))
for i,t in enumerate(('Thẻ ATM /','căn cước','8,6 × 5,4 cm')): dr.text((cx0+cw//2,GY-ch//2+i*mm(6)),t,font=F(36,True),fill=(30,60,100),anchor='mm')
x+=cw+mm(8)
# --- AA battery standing (50.5 x 14.5 mm)
bw,bh=mm(14.5),mm(50.5)
dr.rounded_rectangle([x,GY-bh+mm(1.5),x+bw,GY],radius=mm(1.5),fill=(40,40,40))
dr.rounded_rectangle([x,GY-bh+mm(1.5),x+bw,GY-bh+mm(16)],radius=mm(1.5),fill=(230,150,30))
dr.rectangle([x+mm(4.5),GY-bh,x+bw-mm(4.5),GY-bh+mm(1.6)],fill=(160,160,160))
dr.text((x+bw//2,GY-bh-mm(9)),'Pin AA',font=F(34,True),fill=(40,40,40),anchor='mm'); dr.text((x+bw//2,GY-bh-mm(4)),'5 cm',font=F(30),fill=(40,40,40),anchor='mm')
x+=bw+mm(8)
# --- bottle cap (side view, ~30 x 17 mm)
capw,caph=mm(30),mm(17)
dr.rounded_rectangle([x,GY-caph,x+capw,GY],radius=mm(2),fill=(40,120,200))
for i in range(1,30,2): dr.line([(x+mm(i),GY-caph+mm(2)),(x+mm(i),GY-mm(2))],fill=(25,90,160),width=3)
dr.text((x+capw//2,GY-caph-mm(9)),'Nắp chai',font=F(34,True),fill=(40,40,40),anchor='mm'); dr.text((x+capw//2,GY-caph-mm(4)),'nước Ø3 cm',font=F(30),fill=(40,40,40),anchor='mm')
# ground
dr.line([(mm(10),GY),(Wc-mm(8),GY)],fill=(120,120,120),width=3)
# title / notes
dr.text((Wc//2,mm(9)),'Bubu & Dudu – kích thước thật (đã lắp đế)',font=F(62,True),fill=(30,30,30),anchor='mm')
dr.text((Wc//2,mm(17)),'In trang này trên giấy A4 nằm ngang, tỉ lệ 100 % ("Actual size", không "Fit to page") là đúng kích thước thật – áp thước hoặc ngón tay vào để so.',font=F(32),fill=(90,90,90),anchor='mm')
notes=['• Bụng (ngang thắt lưng): Bubu khoảng 3,2 cm, Dudu khoảng 3,1 cm.',
       '• Đế tròn đen Ø4,3 cm, dày 0,35 cm. Chiều cao đã tính cả tai treo móc khoá trên đầu.',
       '• Để tham khảo: ngón trỏ người lớn dài khoảng 7–8 cm, ngón út rộng khoảng 1,4–1,6 cm.']
for i,t in enumerate(notes): dr.text((mm(14),GY+mm(16)+i*mm(7)),t,font=F(34),fill=(50,50,50))
# check strip: a 5 cm bar to verify print scale
dr.rectangle([Wc-mm(70),GY+mm(18),Wc-mm(20),GY+mm(22)],fill=(30,30,30)); dr.text((Wc-mm(45),GY+mm(25)),'vạch kiểm tra = đúng 5 cm',font=F(28),fill=(60,60,60),anchor='mt')
im.save('qc10/kich_thuoc_that.png'); im.save('qc10/kich_thuoc_that_A4.pdf',resolution=254.0)
im.resize((Wc//2,Hc//2),Image.LANCZOS).save('qc10/kich_thuoc_that_xem.png')
print('end x mm',x/K+30,'of 297')
