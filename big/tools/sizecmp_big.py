# True-scale size sheet for the x1.5 version (branch 'big'): figures (orthographic renders, 10 px = 1 mm) beside a
# ruler and a bank card. A4 landscape at 10 px/mm, saved as a 254 dpi PDF so it prints at real size.
from PIL import Image, ImageDraw, ImageFont
import numpy as np
K=10; Wc,Hc=297*K,210*K; BG=(0xf4,0xf2,0xee)
im=Image.new('RGB',(Wc,Hc),BG); dr=ImageDraw.Draw(im)
F=lambda s,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
GY=170*K
def mm(x): return int(round(x*K))
RED=(200,40,40)
def arrow_v(x,y0,y1,txt):
    dr.line([(x,y0),(x,y1)],fill=RED,width=4)
    for y,d in ((y0,1),(y1,-1)): dr.polygon([(x,y),(x-12,y+22*d),(x+12,y+22*d)],fill=RED)
    for y in (y0,y1): dr.line([(x-25,y),(x+25,y)],fill=RED,width=3)
    t=Image.new('RGBA',(400,60),(0,0,0,0)); ImageDraw.Draw(t).text((200,30),txt,font=F(40,True),fill=RED,anchor='mm')
    t=t.rotate(90,expand=True); im.paste(t,(x+8,(y0+y1)//2-200),t)
def arrow_h(x0,x1,y,txt):
    dr.line([(x0,y),(x1,y)],fill=RED,width=4)
    for x,d in ((x0,1),(x1,-1)): dr.polygon([(x,y),(x+22*d,y-12),(x+22*d,y+12)],fill=RED)
    for x in (x0,x1): dr.line([(x,y-22),(x,y+22)],fill=RED,width=3)
    dr.text(((x0+x1)//2,y+20),txt,font=F(36,True),fill=RED,anchor='mt')
RX=mm(12)
dr.rectangle([RX,GY-mm(135),RX+mm(14),GY],fill=(250,226,140),outline=(150,120,40),width=3)
for i in range(0,131):
    L=mm(6) if i%10==0 else (mm(4) if i%5==0 else mm(2.3)); y=GY-mm(i)
    dr.line([(RX,y),(RX+L,y)],fill=(60,50,20),width=3 if i%10==0 else 2)
    if i%10==0 and i: dr.text((RX+mm(7),y),str(i//10),font=F(34,True),fill=(60,50,20),anchor='lm')
dr.text((RX+mm(7),GY-mm(2.5)),'cm',font=F(26),fill=(60,50,20),anchor='lm')
x=mm(32)
info=[('bubu','Bubu',121.2,81.0,48.5,(75.6,102.1)),('dudu','Dudu',111.6,74.7,47.1,(65.0,89.1))]
for n,name,H,W,belly,(mw,mh) in info:
    f=Image.open(f'qc11/szb_{n}.png').convert('RGB'); a=np.asarray(f).astype(int)
    m=np.abs(a-np.array(BG)).max(2)>6; ys,xs=np.nonzero(m); x0,x1=xs.min(),xs.max()
    im.paste(f.crop((x0,0,x1+1,1300)),(x,GY-1300)); cx=x+(x1-x0)//2; ox=x+(450-x0)
    arrow_v(x+(x1-x0)+mm(4),GY-mm(H),GY,f'cao {H/10:.1f} cm'.replace('.',','))
    arrow_h(x,x+(x1-x0),GY+mm(6),f'rộng nhất {W/10:.1f} cm'.replace('.',','))
    dr.text((cx,GY-mm(H)-mm(8)),name,font=F(52,True),fill=(40,40,40),anchor='mm')
    yb=GY-mm(5.25+18.0)-mm(9); x0b,x1b=ox-mm(belly/2),ox+mm(belly/2)
    dr.line([(x0b,yb),(x1b,yb)],fill=(255,210,0),width=5)
    for xx in (x0b,x1b): dr.line([(xx,yb-16),(xx,yb+16)],fill=(255,210,0),width=5)
    dr.rounded_rectangle([ox-mm(12),yb-mm(7.6),ox+mm(12),yb-mm(2.4)],radius=8,fill=(255,210,0))
    dr.text((ox,yb-mm(5)),f'bụng {belly/10:.1f} cm'.replace('.',','),font=F(30,True),fill=(30,30,30),anchor='mm')
    x+=(x1-x0)+mm(19)
cw,ch=mm(54),mm(85.6); cx0=x
dr.rounded_rectangle([cx0,GY-ch,cx0+cw,GY],radius=mm(3.2),fill=(150,200,235),outline=(60,110,160),width=4)
dr.rounded_rectangle([cx0+mm(8),GY-ch+mm(10),cx0+mm(20),GY-ch+mm(19)],radius=mm(1.5),fill=(225,195,90))
for i,t in enumerate(('Thẻ ngân hàng','/ căn cước','8,6 × 5,4 cm')): dr.text((cx0+cw//2,GY-ch//2+i*mm(6)),t,font=F(34,True),fill=(30,60,100),anchor='mm')
dr.line([(mm(10),GY),(Wc-mm(6),GY)],fill=(120,120,120),width=3)
dr.text((Wc//2,mm(8)),'Bubu & Dudu bản TO (×1,5) – kích thước thật, đã lắp đế',font=F(58,True),fill=(30,30,30),anchor='mm')
dr.text((Wc//2,mm(15.5)),'In trên giấy A4 nằm ngang, tỉ lệ 100 % ("Actual size", không "Fit to page") là đúng kích thước thật.',font=F(32),fill=(90,90,90),anchor='mm')
notes=['• Phần chính (không tính tai treo, dây đèn, gạc, chỏm mũ): Bubu 7,6 × 10,2 cm, Dudu 6,5 × 8,9 cm,',
       '   cả hai đều lớn hơn thẻ ngân hàng (5,4 × 8,6 cm). Đế tròn Ø6,5 cm.',
       '• Bản thường (nhánh main): Bubu cao 8,1 cm, Dudu cao 7,4 cm.']
for i,t in enumerate(notes): dr.text((mm(12),GY+mm(15)+i*mm(6.5)),t,font=F(32),fill=(50,50,50))
dr.rectangle([Wc-mm(62),GY+mm(18),Wc-mm(12),GY+mm(22)],fill=(30,30,30)); dr.text((Wc-mm(37),GY+mm(25)),'vạch kiểm tra = đúng 5 cm',font=F(28),fill=(60,60,60),anchor='mt')
im.save('qc11/kich_thuoc_that_big.png'); im.save('qc11/kich_thuoc_that_big_A4.pdf',resolution=254.0)
im.resize((Wc//2,Hc//2),Image.LANCZOS).save('qc11/kich_thuoc_that_big_xem.png'); print('end x mm',(x+cw)/K)
