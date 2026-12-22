"""Compose the concept sheets from the renders. Dimensions are drawn from the same coordinates the models use."""
import os
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; O=R+'out/'; F=R+'fonts/'
def ft(n,s): return ImageFont.truetype(F+n+'.ttf',s)
HB=lambda s:ft('BarlowCondensed-SemiBold',s); HM=lambda s:ft('BarlowCondensed-Medium',s); B=lambda s:ft('Barlow-Regular',s); BS=lambda s:ft('Barlow-SemiBold',s)
BG=(241,240,236); INK=(28,30,33); MUT=(98,102,106); YEL=(238,170,20); LINE=(190,190,184)
C=[
 dict(id='A',n='PILEN',tag='A flat arrow. The split line runs right round the edge.',w=27,l=60,h=16,hy=(-13.6,13.6),hx=(-4,56),
  det='Two side leaves, 20 mm long, click into notches in the pen.',lab=[('Leaf',(47,-9.9),(1,0)),('Notch',(44.2,6.2),(0,0))],
  good=['Pen prints flat: strong ring, clean split line','Tapered shank wedges tight, so no rattle','Low snag risk: no tab and no open hook'],bad=['Open front lets rain and dust in','If a leaf breaks, the taped holder must be replaced']),
 dict(id='B',n='HALO',tag='Round bar and round ring, to match a round headlight.',w=31,l=72,h=25,hy=(-15.4,15.4),hx=(-9.5,62.5),
  det='Slit collet grips a groove all the way round the pen.',good=['Goes in at any rotation','Cleanest classic look'],
  bad=['Tallest: 25 mm off the panel','Round pen needs supports, or two glued halves','Ring can turn in the wind']),
 dict(id='C',n='KARAMBIT',tag='Curved like a karambit knife, with a sheath to match.',w=35,l=67,h=19,hy=(-20,14.6),hx=(-7.4,59.2),
  det='One front leaf with a thumb tab. Lift the tab to release.',good=['Best grip: thumb ridges and an offset ring','Curve only fits one way round','Tab lets the detent be stiffer'],
  bad=['Tab sticks up and can snag','Curved fit is the hardest to tune']),
 dict(id='D',n='SKELETT',tag='Open frame. The struts echo the trellis chassis.',w=28,l=66,h=15,hy=(-14.2,14.2),hx=(-6.8,58.8),
  det='The pen is the spring: its slotted waist squeezes in.',good=['Lightest, and the lowest holder','Open hook lets a finger slip out sideways','A worn spring is replaced with the pen'],
  bad=['No taper, so the most likely to rattle','Thin struts and hook are the weakest parts','Windows collect bugs and road dirt','Finger can also slip out by accident'])]
S=800/164.
def arrow(d,p,q,fill=INK,w=2):
    import math
    d.line([p,q],fill=fill,width=w); a=math.atan2(q[1]-p[1],q[0]-p[0])
    for (x,y),s in((p,1),(q,-1)):
        d.polygon([(x,y)]+[(x+s*13*math.cos(a+t),y+s*13*math.sin(a+t)) for t in(.28,-.28)],fill=fill)
def lbl(d,xy,t,f,bg,fill=INK,anchor='mm'):
    b=d.textbbox(xy,t,font=f,anchor=anchor); d.rectangle([b[0]-6,b[1]-4,b[2]+6,b[3]+4],fill=bg); d.text(xy,t,font=f,fill=fill,anchor=anchor)
def wrap(d,x,y,t,f,w,fill=INK,lh=1.28):
    cur=''
    for word in t.split():
        if d.textlength((cur+' '+word).strip(),font=f)>w: d.text((x,y),cur,font=f,fill=fill); y+=int(f.size*lh); cur=word
        else: cur=(cur+' '+word).strip()
    d.text((x,y),cur,font=f,fill=fill); return y+int(f.size*lh)
def front(i):
    c=C[i]; im=Image.open(f'{O}f{i}.ppm'); d=ImageDraw.Draw(im); g=im.getpixel((600,20)); cy=-3 if i==2 else 0
    X=lambda y:310-(y-cy)*S; Y=lambda x:400-(x-58)*S; f=HB(30)
    L,Rr=46,574
    for x in(0,120): d.line([(L-14,Y(x)),(X(12 if x else 4),Y(x))],fill=INK,width=1)
    arrow(d,(L,Y(120)),(L,Y(0))); lbl(d,(L+6,Y(78)),'120',f,g)
    for x in(0,56,120): d.line([(X(-22 if x!=56 else -15),Y(x)),(Rr+14,Y(x))],fill=INK,width=1)
    arrow(d,(Rr,Y(120)),(Rr,Y(56))); lbl(d,(Rr-6,Y(92)),'64 out',f,g); arrow(d,(Rr,Y(56)),(Rr,Y(0))); lbl(d,(Rr-2,Y(28)),'56 in',f,g)
    rc=[(101,0),(100,0),(98.6,-16.0),(102.1,0)][i]; d.text((X(rc[1]),Y(rc[0])),'Ø28',font=HB(38),fill=(255,255,255),anchor='mm')
    yb=Y(c['hx'][0])+26; 
    for y in c['hy']: d.line([(X(y),yb-20),(X(y),yb+8)],fill=INK,width=1)
    arrow(d,(X(c['hy'][1]),yb),(X(c['hy'][0]),yb)); lbl(d,(X(sum(c['hy'])/2),yb+24),str(c['w']),f,g)
    return im
def side(i):
    c=C[i]; im=Image.open(f'{O}s{i}.ppm'); d=ImageDraw.Draw(im); g=im.getpixel((5,5)); Y=lambda x:400-(x-58)*S; X=lambda z:310-z*S
    zb=[-8.6,-14.05,-8.8,-7.8][i]; zt=zb+c['h']; yb=Y(c['hx'][0])+26
    for z in(zb,zt): d.line([(X(z),yb-22),(X(z),yb+8)],fill=INK,width=1)
    arrow(d,(X(zt),yb),(X(zb),yb)); d.text((X((zb+zt)/2),yb+26),str(c['h']),font=HB(30),fill=INK,anchor='mm')
    d.line([(X(zb)+1,Y(75)),(X(zb)+1,Y(-14))],fill=MUT,width=3); d.text((X(zb)+14,Y(66)),'Bike panel',font=BS(22),fill=MUT,anchor='lm')
    d.text((X(zb)+14,Y(20)),'Tape',font=BS(22),fill=(160,40,34),anchor='lm'); return im.crop((150,60,560,800))
def sheet(i):
    c=C[i]; W,H=1500,2010; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((48,28),c['id'],font=HB(120),fill=YEL); d.text((130,28),c['n'],font=HB(120),fill=INK); d.text((50,170),c['tag'],font=B(34),fill=MUT)
    h=Image.open(f'{O}h{i}.ppm').resize((820,984),Image.LANCZOS); im.paste(h,(48,236)); im.paste(front(i).resize((564,728),Image.LANCZOS),(888,236))
    y=984; d.text((888,y),'Size in mm',font=HB(38),fill=INK); y+=50
    for t in(f"Holder {c['l']} long, {c['w']} wide, {c['h']} tall",'Ring hole Ø28 (assumed glove size)'+('' if i!=3 else ', 23 gap'),'Tip shown Ø6 (assumed)'): y=wrap(d,888,y,t,B(27),564)
    y0=1262; d.line([(48,y0-14),(W-48,y0-14)],fill=LINE,width=2)
    z=Image.open(f'{O}{"q" if i==2 else "z"}{i}.ppm').resize((465,600),Image.LANCZOS); d.text((48,y0),'Detent, cut open',font=HB(38),fill=INK); im.paste(z,(48,y0+54)); wrap(d,48,y0+664,c['det'],B(26),470,MUT)
    s=side(i); s=s.resize((int(s.width*.84),int(s.height*.84)),Image.LANCZOS); d.text((560,y0),'Side, cut open',font=HB(38),fill=INK); im.paste(s,(550,y0+54))
    x=930; y=y0; d.text((x,y),'Good',font=HB(38),fill=INK); y+=52
    for t in c['good']: d.rectangle([x,y+12,x+12,y+24],fill=YEL); y=wrap(d,x+28,y,t,B(28),490)+10
    y+=16; d.text((x,y),'Weak',font=HB(38),fill=INK); y+=52
    for t in c['bad']: d.rectangle([x,y+12,x+12,y+24],fill=INK); y=wrap(d,x+28,y,t,B(28),490)+10
    im.save(f"{O}{c['id'].lower()}-{c['n'].lower()}.png",optimize=True)
def overview():
    W,H=1500,1960; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); d.text((40,22),'Moto stylus: four shapes',font=HB(74),fill=INK)
    for i,c in enumerate(C):
        x=40+(i%2)*720; y=126+(i//2)*915; h=Image.open(f'{O}h{i}.ppm').resize((700,840),Image.LANCZOS).crop((0,20,700,800)); im.paste(h,(x,y))
        d.text((x,y+788),c['id'],font=HB(60),fill=YEL); d.text((x+42,y+788),c['n'],font=HB(60),fill=INK); d.text((x+42+d.textlength(c['n'],font=HB(60))+18,y+814),f"holder {c['l']} x {c['w']} x {c['h']} mm",font=B(28),fill=MUT)
    im.save(O+'overview.png',optimize=True)
def pair():
    im=Image.new('RGB',(1400,1090),BG); im.paste(Image.open(O+'vit.ppm'),(0,0)); im.paste(Image.open(O+'svart.ppm'),(700,0)); d=ImageDraw.Draw(im)
    d.text((40,1014),'Vitpilen: white pen',font=HB(52),fill=INK); d.text((740,1014),'Svartpilen: black pen',font=HB(52),fill=INK); im.save(O+'a-pilen-pair.png',optimize=True)
def banner():
    W,H=2400,900; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    for i,c in enumerate(C):
        x=i*604; h=Image.open(f'{O}h{i}.ppm').resize((640,768),Image.LANCZOS).crop((40,0,628,768)); im.paste(h,(x,0))
        f=HB(92); d.text((x+14,782),c['id'],font=f,fill=YEL); d.text((x+76,782),c['n'],font=f,fill=INK)
    im.save(O+'banner.png',optimize=True)
def release():
    W,H=2010,1130; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); f=HB(64)
    T=[('On your finger','Grab the bar with the stylus still on.'),('It snags','The thin yellow spot bends. The gap opens.'),('It lets go','Your finger is free. The ring springs back.')]
    for i,(a,b) in enumerate(T):
        x=i*690; im.paste(Image.open(f'{O}r{i+1}.ppm'),(x,0)); d.text((x+24,800),str(i+1),font=HB(84),fill=YEL); d.text((x+78,814),a,font=f,fill=INK); wrap(d,x+26,908,b,B(40),590,MUT)
        if i: d.line([(x-25,40),(x-25,1080)],fill=LINE,width=2)
    d.text((26,1050),'Drawn, not built or tested yet.',font=B(32),fill=MUT)
    im.save(O+'release-ring.png',optimize=True)
def social():
    """GitHub social preview: 1280 x 640, key content at least 40 px from the edges."""
    W,H=1280,640; im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((48,24),'MOTO STYLUS',font=HB(104),fill=INK); d.rectangle([50,140,170,147],fill=YEL)
    x=W-48; d.text((x,52),'Stays on your finger.',font=HM(44),fill=INK,anchor='ra'); d.text((x,100),'Lets go when it has to.',font=HM(44),fill=INK,anchor='ra')
    for i in range(4):
        h=Image.open(f'{O}h{i}.ppm').crop((150,40,970,1185)).resize((287,401),Image.LANCZOS); im.paste(h,(48+i*299,188))
    im.save(O+'social-preview.png',optimize=True)
if __name__=='__main__':
    for i in range(4): sheet(i)
    overview(); pair(); banner(); release(); social()
