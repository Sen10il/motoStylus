// Moto stylus shape study: true-scale (mm) signed-distance models of 4 concepts, small-memory renderer.
// x = pen axis (0 = tip, 120 = top of ring), y = ring width, z = out of the bike panel.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <pthread.h>
typedef double D; typedef struct {D x,y,z;} V;
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))
static V v(D x,D y,D z){V r={x,y,z};return r;}
static V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static V mul(V a,D s){return v(a.x*s,a.y*s,a.z*s);}
static V sub(V a,V b){return add(a,mul(b,-1));} static D dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static V nrm(V a){return mul(a,1/sqrt(dot(a,a)));} static V crs(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static D cl(D x,D a,D b){return x<a?a:x>b?b:x;}
static D ss(D a,D b,D x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static D smin(D a,D b,D k){D h=MAX(k-fabs(a-b),0)/k;return MIN(a,b)-h*h*k*.25;}
static D smax(D a,D b,D k){return -smin(-a,-b,k);}
static D ext(D d,D z,D h,D r){D a=d+r,b=fabs(z)-h+r;return MIN(MAX(a,b),0)+hypot(MAX(a,0),MAX(b,0))-r;}
static D chf(D d,D z,D h,D c){D b=fabs(z)-h;return smax(MAX(d,b),(d+b+c)*.70710678,.5);}
static D rbox(D x,D y,D hx,D hy,D r){D a=fabs(x)-hx+r,b=fabs(y)-hy+r;return MIN(MAX(a,b),0)+hypot(MAX(a,0),MAX(b,0))-r;}
static D seg(D x,D y,D ax,D ay,D bx,D by){D px=x-ax,py=y-ay,qx=bx-ax,qy=by-ay,h=cl((px*qx+py*qy)/(qx*qx+qy*qy),0,1);return hypot(px-qx*h,py-qy*h);}
static D ucap(D x,D y,D x1,D r1,D x2,D r2){ // tangent-line hull of 2 circles on the axis, x1>x2
  D h=x1-x2,b=(r1-r2)/h,a=sqrt(1-b*b);D px=fabs(y),py=x1-x;D k=-px*b+py*a; if(k<0)return hypot(px,py)-r1; if(k>a*h)return hypot(px,py-h)-r2; return px*a+py*b-r1;}
static D prof(const D*t,int n,D x){ // smooth profile through (x,w) pairs
  if(x<=t[0])return t[1]; for(int i=0;i<n-1;i++) if(x<t[2*i+2]) return t[2*i+1]+(t[2*i+3]-t[2*i+1])*ss(t[2*i],t[2*i+2],x); return t[2*n-1];}
enum{PEN,ACC,HOLD,MESH,METAL,TAPE,GROUND,LEAF,GLOVE,SKIN};
typedef struct{D d;int m;} H; static H hm(H a,D d,int m){if(d<a.d){a.d=d;a.m=m;}return a;}
static int C=0; static __thread int SHDW=0; static D BASE; // z of the tape face
static H tip(H h,D x,D y,D z,D r){D q=hypot(y,z);
  D dome=hypot(MIN(x-r,0),q)-r; dome=MAX(dome,x-8); h=hm(h,dome,MESH);
  D f=MAX(q-(r+.55),fabs(x-9.2)-1.6); f=smax(f,-(fabs(x-9.2)-.25+ (r+.4-q)*-0.0)+-0.0>0?-9:-9,.1); return hm(h,f,METAL);}
/* ---------- A PILEN ---------- */
static const D wA[]={10,4.3,50,7.0,58,6.6,72,5.2};
static D shA(D x,D y){return fabs(y)-(x<50?4.3+(cl(x,0,50)-10)*2.7/40:prof(wA+2,3,x));}
static H penA(V p){D x=p.x,y=p.y,z=p.z;H h={1e9,PEN};
  D s=MAX(shA(x,y),MAX(10-x,x-86));
  D t=ucap(x,y,101,19,66,3.6); D o=smin(s,t,5);
  o=smax(o,-(hypot(x-44,fabs(y)-8.5)-2.9),.8);
  D d=chf(o,z,4,1.7); D c=14-hypot(x-101,y); d=smax(d,c+0.0,2.2);
  // long thumb scallop on the front of the neck
  D sc=hypot(hypot((x-71)*.30,y),z-9.5)-6.6; d=smax(d,-sc,1.0);
  D g=fabs(z)-.8; D dg=smax(d,-MAX(g,-(d+.35)),.1); int m=(g<.05&&d>-1.2)?ACC:PEN; h=hm(h,dg*.9,m); return tip(h,x,y,z,3);}
static H hldA(V p){D x=p.x,y=p.y,z=p.z;H h={1e9,HOLD};
  D hw=10.2+(x+4)*4.0/60; D o=smax(fabs(y)-hw,fabs(x-26)-30,7);
  D zt=7.4; D body=MAX(o,MAX(z-zt,-7.5-z)); body=smax(body,(o+(z-zt)+4.2)*.70710678,1.6); body=smax(body,z-zt,1);
  // dropped chevron mouth
  body=smax(body,-MAX((49+.55*fabs(y)-x)*.87,3.9-z),.6);
  D cav=MAX(MAX(shA(x,y)-.3,fabs(z)-4.3),-6-x); body=smax(body,-cav,.5);
  D win=MAX(fabs(y)-cl((x-6)*.32,0,3.7),MAX(5-x,3-z)); body=smax(body,-win,.8);
  D sl=MAX(MAX(fabs(shA(x,y)-3.15)-.65,24.35-x),-4.3-z); body=smax(body,-sl,.4);
  D bp=MAX(hypot(x-44.35,fabs(y)-8.7)-2.9,fabs(z)-3.9); bp=MAX(bp,shA(x,y)-1.5); h=hm(h,body*.85,HOLD); h=hm(h,bp*.9,LEAF);
  h=hm(h,MAX(o+1,fabs(z+8.05)-.55),TAPE); return h;}
/* ---------- B HALO ---------- */
static const D rB[]={10,3.7,16,4.6,54,5.4,64,5.2,82,3.9};
static D shB(D x,D q){return q-prof(rB,5,x);}
static H penB(V p){D x=p.x,y=p.y,z=p.z,q=hypot(y,z);H h={1e9,PEN};
  D s=MAX(shB(x,q),MAX(10-x,x-84)); s=smax(s,-(hypot(x-44,q-7.2)-2.7),.7);
  for(int i=0;i<5;i++) s=smax(s,-(hypot(x-(61+i*3.4),q-6.1)-1.35),.5);
  D t=hypot(hypot(x-100,y)-17,z)-3; D d=smin(s,t,9);
  int m=(fabs(x-57.2)<.9)?ACC:PEN; h=hm(h,d*.9,m); return tip(h,x,y,z,3);}
static H hldB(V p){D x=p.x,y=p.y,z=p.z,q=hypot(y,z);H h={1e9,HOLD};
  D r=9.4+1.3*ss(10,56,x); D o=smax(q-r,fabs(x-26.5)-29.5,4.5);
  D e=(hypot((x-26.5)/36.,y/15.5)-1)*14.5; D pl=ext(e,z+11.2,1.8,1.2); D nk=MAX(MAX(fabs(y)-5,fabs(x-26.5)-25),fabs(z+7)-3.5);
  D b=smin(smin(o,nk,6),pl,7); b=MAX(b,-13-z);
  b=smax(b,-MAX(shB(x,q)-.3,-9-x),.6);
  for(int i=-1;i<=1;i++){D a=i*1.15,cy=y*cos(a)-z*sin(a),cz=y*sin(a)+z*cos(a); b=smax(b,-MAX(MAX(fabs(cy)-.7,24-x),-cz),.5);} 
  D bp=hypot(x-44.35,q-7.4)-2.6; bp=MAX(bp,q-7); bp=MAX(bp,-1.5-z);
  h=hm(h,b*.85,HOLD); h=hm(h,bp,LEAF); h=hm(h,MAX(e+1,fabs(z+13.5)-.55),TAPE); return h;}
/* ---------- C KARAMBIT ---------- */
#define RC 150.
static void bend(D x,D y,D*s,D*t){D a=atan2(x-50,y+RC);*s=50+a*RC;*t=hypot(x-50,y+RC)-RC;}
static const D uC[]={56,5.8,70,5.0,84,5.0}, lC[]={56,5.8,70,4.6,84,4.4};
static D shC(D s,D t){D w=3.9+(cl(s,9,56)-9)*1.9/47; return t>0?t-(s<56?w:prof(uC,3,s)):-t-(s<56?w:prof(lC,3,s));}
static D hwC(D s){return 7.6+(s+4)*2.2/60;}
#define SC 103.9
#define TC (-5.0)
static H penC(V p){D s,t;bend(p.x,p.y,&s,&t);D z=p.z;H h={1e9,PEN};D x=s+1.0;
  D o=MAX(shC(s,t),MAX(9-s,s-92)); D rg=hypot(s-SC,t-TC)-19; o=smin(o,rg,13);
  for(int i=0;i<6;i++) o=smax(o,-(hypot(s-(60+i*3.3),t-6.15)-1.25),.5);
  D d=chf(o,z,4.2,2.6); d=smax(d,14-hypot(s-SC,t-TC),2.6);
  D nt=MAX(hypot(s-44,z-6.0)-2.7,fabs(t)-9); d=smax(d,-nt,.7);
  D fl=MAX(fabs(t-.2)-1.0,MAX(56-s,s-79)); fl=MAX(fl,3.5-z); D df=smax(d,-fl,.4);
  int m=(fl<.12)?ACC:PEN; h=hm(h,df*.9,m); return tip(h,x,t,z,3);}
static H hldC(V p){D s,t;bend(p.x,p.y,&s,&t);D z=p.z;H h={1e9,HOLD};
  D o=smax(fabs(t)-hwC(s),fabs(s-26)-30.5,5);
  D b=MAX(chf(o,z,7.6,3.0),-7.7-z);
  D fo=smax(fabs(t)-hwC(s)-5.2,fabs(s-26)-33,11); D fg=ext(fo,z+6.2,1.5,1.2); b=smin(b,fg,3); b=MAX(b,-7.7-z);
  b=smax(b,-MAX(MAX(shC(s,t)-.3,fabs(z)-4.5),-9-s),.5);
  D u=rbox(s-41,t+.2,21,3.3,2.2); D us=MAX(MAX(fabs(u-.6)-.6,21-s),4-z); b=smax(b,-us,.4);
  D ln=MAX(MAX(fabs(t+.2)-3.3,3-z),21-s); 
  D bp=MAX(hypot(s-44.3,z-6.3)-2.6,MAX(fabs(t+.2)-3.0,z-6)); 
  D tb=ext(rbox(s-51.5,t+.2,3.2,3.1,1.4),z-7.6,2.1,.9); 
  h=hm(h,b*.85,HOLD); h=hm(h,bp*.9,LEAF); h=hm(h,tb,ACC); (void)ln;
  h=hm(h,MAX(fo+1,fabs(z+8.25)-.55),TAPE); return h;}
/* ---------- D SKELETT ---------- */
static D arcD(D x,D y,D ra,D rb,D mid,D half){ // arc centred on angle mid, +-half
  D a=atan2(y,x)-mid; while(a>M_PI)a-=2*M_PI; while(a<-M_PI)a+=2*M_PI; a=fabs(a); D r=hypot(x,y);
  if(a<half)return fabs(r-ra)-rb; return hypot(r*cos(a-half)-ra,r*sin(a-half))-rb;}
static D shD(D x,D y){return fabs(y)-(x<20?4.2+2.8*ss(9,20,x):7.0-1.0*ss(56,84,x));}
static H penD(V p){D x=p.x,y=p.y,z=p.z;H h={1e9,PEN};
  D o=smax(shD(x,y),MAX(10-x,x-83),1);
  o=smin(o,hypot(x-39,fabs(y)-5.3)-2.9,1.6);
  D eye=rbox(x-39,y,17,4.2,4.1); o=smax(o,-eye,.8);
  D w=1e9; // trellis: zig-zag struts in an open bay
  D bay=rbox(x-70,y,10.5,3.9,1.5); D st=1e9; D zz[5][2]={{59.5,-5},{65,5},{71,-5},{77,5},{82.5,-5}}; for(int i=0;i<4;i++) st=MIN(st,seg(x,y,zz[i][0],zz[i][1],zz[i+1][0],zz[i+1][1])-1.15);
  w=smax(bay,-st,1.0); o=smax(o,-w,.6);
  D a=arcD(x-102.1,y,16.5,2.5,-2.45,2.10); o=smin(o,a,7);
  D d=ext(o,z,3.6,1.3); int m=(st<.3&&bay<-.1)?ACC:PEN; h=hm(h,d*.9,m); return tip(h,x,y,z,3);}
static H hldD(V p){D x=p.x,y=p.y,z=p.z;H h={1e9,HOLD};
  D o=smax(fabs(y)-(9.0+(x+4)*2.0/60),fabs(x-26)-30,6); D b=smax(ext(o,z,7,3.0),-6.6-z,.2);
  b=smax(b,-MAX(MAX(shD(x,y)-.35,fabs(z)-3.95),-9-x),.5);
  D top=MAX(rbox(x-24,y,14.5,30,3.5),-3.95-z); // open waist between the two hoops
  D wl=MAX(top,3.2-z); D tpo=MAX(rbox(x-24,y,14.5,6.6,3),3-z); b=smax(b,-MIN(tpo,1e9),.6); (void)wl;
  D sw=rbox(x-39,z,3.8,4.0,1.2); b=smax(b,-MAX(sw,6-fabs(y)),.3);
  D tr=1e9; {D xx=x-19; D aa=rbox(xx,z-.2,12.0,2.9,1.2); D s2=seg(x,z,8,-3,16,3.4)-1; s2=MIN(s2,seg(x,z,16,3.4,24,-3)-1); s2=MIN(s2,seg(x,z,24,-3,32,3.4)-1); tr=smax(aa,-s2,.8);} 
  b=smax(b,-MAX(tr,7.3-fabs(y)),.5);
  D pl=ext(smax(fabs(y)-(12.5+(x+4)*2.0/60),fabs(x-26)-33,12),z+5.4,1.3,1.0); b=smin(b,pl,3.0); b=MAX(b,-6.7-z);
  h=hm(h,b*.85,HOLD); h=hm(h,MAX(smax(fabs(y)-(11.5+(x+4)*2.0/60),fabs(x-26)-32,12),fabs(z+7.25)-.55),TAPE); return h;}
/* ---------- E: release ring study (karambit neck, open ring, two thin flex spots) ---------- */
static D OPEN,FX,FY; static int FING;
static H penE(V p){D s,t;bend(p.x,p.y,&s,&t);D z=p.z;H h={1e9,PEN};
  D o=MAX(shC(s,t),MAX(9-s,s-84)); for(int i=0;i<6;i++) o=smax(o,-(hypot(s-(60+i*3.3),t-6.15)-1.25),.5);
  D X=s-SC,Y=t-TC,rad=M_PI/180; 
  D fix=arcD(X,Y,16.5,2.5,rad*171,rad*66);            // short arm + root: 105..237 deg
  D hb=-112*rad,hx=16.5*cos(hb),hy=16.5*sin(hb);       // main flex spot
  D c=cos(OPEN),sn=sin(OPEN),qx=X-hx,qy=Y-hy; D mx=hx+qx*c-qy*sn,my=hy+qx*sn+qy*c; // moving arm swung open
  D mov=arcD(mx,my,16.5,2.5,rad*-42,rad*77);           // 35..-119 deg
  o=smin(o,fix,11); o=smin(o,mov,1.5); o=smax(o,-(hypot(X-20.6*cos(hb),Y-20.6*sin(hb))-4.2),1.6);
  D d=chf(o,z,4.2,1.5); int m=PEN; if(hypot(X-15.2*cos(hb),Y-15.2*sin(hb))<4.1) m=ACC; h=hm(h,d*.85,m); h=tip(h,s+1,t,z,3);
  if(FING){D fa=(SC+FX-50)/RC,fR=RC+TC+FY,fx=p.x-50-fR*sin(fa),fy=p.y+RC-fR*cos(fa); D q=hypot(fx,fy); D f=ext(q-12,z,16,1.2); h=hm(h,f,q<9.6?SKIN:GLOVE);} return h;}
static H pen(V p){return C==4?penE(p): C==0?penA(p):C==1?penB(p):C==2?penC(p):penD(p);} static H hld(V p){return C==0?hldA(p):C==1?hldB(p):C==2?hldC(p):hldD(p);}
static const D BZ[]={-8.6,-14.05,-8.8,-7.8,-9}; static const D HP[]={4,3,4.2,3.6,4.2};
/* scene: mode 0 parked+loose pen, 1 parked only, 2 section z, 3 pen only, 4 section along axis */
static int MODE,INV; static D LY,LA; static int CUT;
static D clipd(V p){ if(MODE==2)return p.z; if(MODE==4){ if(C==2){D s,t;bend(p.x,p.y,&s,&t);return -(t+.2);} return -p.y;} return -1e9;}
static H map(V p,int*obj){H a={1e9,0};*obj=0;
  if(MODE!=3){D bb=MAX(MAX(fabs(p.x-58)-68,fabs(p.y)-30),fabs(p.z)-18); if(bb>6&&!SHDW)a.d=bb-3; else {a=pen(p);*obj=1;H b=hld(p);if(b.d<a.d){a=b;*obj=2;}
    D c=clipd(p); if(c>a.d){a.d=c;}}}
  else {a=pen(p);*obj=1;}
  if(MODE==0){V q=p;q.y-=LY;q.x-=58;D c=cos(LA),s=sin(LA);V r=v(q.x*c+q.y*s+58,-q.x*s+q.y*c,p.z-(BZ[C]+HP[C]+(C==1?.0:0)));
    D bb=MAX(MAX(fabs(r.x-60)-66,fabs(r.y+(C==2?6:0))-28),fabs(r.z)-8); H b={1e9,0}; if(bb>6&&!SHDW)b.d=bb-3; else b=pen(r); if(b.d<a.d){a=b;*obj=3;}}
  if((MODE==0||MODE==1)&&SHDW<2){D g=p.z-BZ[C]; if(g<a.d){a.d=g;a.m=GROUND;*obj=4;}}
  return a;}
static D md(V p){int o;return map(p,&o).d;}
static V norm(V p){D e=.02;return nrm(v(md(v(p.x+e,p.y,p.z))-md(v(p.x-e,p.y,p.z)),md(v(p.x,p.y+e,p.z))-md(v(p.x,p.y-e,p.z)),md(v(p.x,p.y,p.z+e))-md(v(p.x,p.y,p.z-e))));}
static int W,HT,SS=2,ORTHO; static V eye,fw,rt,up; static D FOV; static float *buf,*gn; static int *gid; static int Y0,NR;
static V sky(V r,V L){ // studio: soft overhead box + strip light
  D k=ss(.55,.9,dot(r,L)); D st=ss(.90,.97,dot(r,nrm(v(.25,-.85,.5)))); D b=.10+.18*(r.z*.5+.5)+1.1*k+.9*st; return v(b,b,b*1.02);}
static void shade(int px,int py){ D u=((px+.5)/(W*SS)-.5)*2,w=(.5-(py+.5)/(HT*SS))*2; D as=(D)W/HT; V o,d;
  if(ORTHO){o=add(eye,add(mul(rt,u*as*FOV),mul(up,w*FOV)));d=fw;} else {o=eye;d=nrm(add(fw,add(mul(rt,u*as*FOV),mul(up,w*FOV))));}
  D t=0;int ob=0;H h={0,0};int hit=0; for(int i=0;i<260&&t<1200;i++){V p=add(o,mul(d,t));h=map(p,&ob);if(h.d<.006){hit=1;break;}t+=h.d*.92;}
  int k=(py-Y0)*W*SS+px; float*c=buf+3*k; if(!hit){c[0]=c[1]=c[2]=-1;gid[k]=-1;gn[3*k]=gn[3*k+1]=gn[3*k+2]=0;return;}
  V p=add(o,mul(d,t)),n=norm(p); V L=nrm(v(.62,-.50,.85)); V al; D sp=.35,ro=40;
  switch(h.m){case PEN:al=INV?v(.028,.030,.034):v(.66,.65,.62);if(INV)sp=.55;break;case ACC:al=v(.93,.62,.05);break;case HOLD:al=v(.030,.032,.036);sp=.55;break;case LEAF:al=v(.93,.62,.05);break;
   case GLOVE:al=v(.30,.17,.085);sp=.12;break;case SKIN:al=v(.70,.47,.35);sp=.1;break;
   case MESH:al=v(.10,.10,.11);sp=.15;break;case METAL:al=v(.55,.55,.56);sp=1.2;break;case TAPE:al=v(.35,.06,.05);break;default:al=v(.215,.225,.235);sp=0;}
  int cutf=0; if(MODE==2||MODE==4){ if(fabs(clipd(p))<.03){cutf=1;}}
  if(cutf){ D hs=ob==1?p.x+p.y+p.z:p.x-p.y-p.z; hs=hs/2.6; hs-=floor(hs); V b=h.m==PEN?v(.80,.79,.76):h.m==HOLD?v(.20,.215,.235):al; if((h.m==PEN||h.m==HOLD)&&hs<.16)b=mul(b,h.m==PEN?.72:1.9); c[0]=b.x;c[1]=b.y;c[2]=b.z; gid[k]=200+ob*10+h.m; gn[3*k]=0;gn[3*k+1]=0;gn[3*k+2]=1; return; }
  D sh=1; if(!ORTHO||MODE==1||MODE==3){D q=.6; SHDW=2; for(int i=0;i<70&&q<150;i++){D r=md(add(add(p,mul(n,.05)),mul(L,q)));if(r<.004){sh=0;break;}sh=MIN(sh,8*r/q);q+=cl(r*.8,.3,5);} SHDW=0; sh=sh*sh*(3-2*sh);}
  SHDW=1; D ao=0,sc=1; for(int i=1;i<=5;i++){D q=.35*i*i*.55;ao+=(q-md(add(p,mul(n,q))))*sc;sc*=.62;} ao=cl(1-.34*ao,.12,1); SHDW=0;
  D nl=MAX(dot(n,L),0),hem=.5+.5*n.z; D fil=MAX(dot(n,nrm(v(-.3,.9,.4))),0);
  V col=mul(al,1.25*nl*sh+(.42*hem+.16+.22*fil)*ao); V r=sub(d,mul(n,2*dot(d,n))); D fr=.04+.55*pow(1-MAX(-dot(d,n),0),5); V sk=sky(r,L); D hs=pow(MAX(dot(n,nrm(sub(L,d))),0),ro);
  col=add(col,mul(sk,sp*(fr+(h.m==METAL?.35:.03))*ao)); col=add(col,v(hs*sp*.35*sh,hs*sp*.35*sh,hs*sp*.35*sh));
  c[0]=col.x;c[1]=col.y;c[2]=col.z; gid[k]=ob*10+h.m; gn[3*k]=n.x;gn[3*k+1]=n.y;gn[3*k+2]=n.z;}
static int row; static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER;
static void*wk(void*a){(void)a;for(;;){pthread_mutex_lock(&mu);int y=row++;pthread_mutex_unlock(&mu);if(y>=Y0+NR)return 0; if(y<0||y>=HT*SS)continue;for(int x=0;x<W*SS;x++)shade(x,y);}}
static D ton(D x){x=MAX(x,0);x=x*(1+x*.12)/(1+x*.55)*1.22;return pow(cl(x,0,1),1/2.2);}
static void bbox(void){ // measured extents of the pen and holder, 0.1 mm grid along each axis
  for(int k=0;k<2;k++){D lo[3]={1e9,1e9,1e9},hi[3]={-1e9,-1e9,-1e9};for(D x=-12;x<126;x+=.2)for(D y=-34;y<34;y+=.2)for(D z=-15;z<14;z+=.1){H h=k?hld(v(x,y,z)):pen(v(x,y,z));if(h.d<0&&(k==0||h.m!=TAPE)){lo[0]=MIN(lo[0],x);hi[0]=MAX(hi[0],x);lo[1]=MIN(lo[1],y);hi[1]=MAX(hi[1],y);lo[2]=MIN(lo[2],z);hi[2]=MAX(hi[2],z);}}
  printf("%c %s x %.1f..%.1f  y %.1f..%.1f  z %.1f..%.1f\n","ABCD"[C],k?"holder":"pen",lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]);}
  D ta=0;for(D x=-12;x<66;x+=.2)for(D y=-26;y<20;y+=.2){H b=hld(v(x,y,BZ[C]+.5));if(b.d<0)ta+=.0004;} printf("  tape %.1f cm2\n",ta); D vol=0,vh=0,cl2=0;for(D x=-8;x<122;x+=.4)for(D y=-32;y<32;y+=.4)for(D z=-14;z<12;z+=.4){H a=pen(v(x,y,z)),b=hld(v(x,y,z));if(a.d<0)vol+=.064;if(b.d<0&&b.m!=TAPE)vh+=.064;if(a.d<-.12&&b.d<-.12)cl2+=.064;}
  printf("  pen %.1f cm3  holder %.1f cm3  overlap %.2f mm3\n",vol/1000,vh/1000,cl2);}
// args: concept mode view W H SS out  (view: 0 hero persp, 1 front ortho, 2 side ortho, 3 detent zoom front, 4 detent zoom side)
int main(int c,char**a){ if(c<3)return 1; C=atoi(a[1]); if(!strcmp(a[2],"bbox")){bbox();return 0;} MODE=atoi(a[2]);int vw=atoi(a[3]);W=atoi(a[4]);HT=atoi(a[5]);SS=atoi(a[6]);
  INV=getenv("INV")!=0; FING=getenv("FX")!=0; if(FING){FX=atof(getenv("FX"));FY=atof(getenv("FY"));} if(getenv("OPEN"))OPEN=atof(getenv("OPEN"))*M_PI/180; LY=57;LA=-.10; V tg; if(vw==0||vw==5){tg=v(58,vw==5?(C==2?-6:0):28,-2);D di=430;eye=add(tg,mul(nrm(v(-.30,-.55,1.0)),di));ORTHO=0;FOV=.176;up=v(1,0,0);} 
  else {ORTHO=1; if(vw==1){tg=v(58,C==2?-3:0,0);FOV=82;eye=add(tg,v(0,0,200));} else if(vw==6){tg=v(97,-7,0);FOV=48;eye=add(tg,v(0,0,200));} else if(vw==2){tg=v(58,0,0);FOV=82;eye=add(tg,v(0,-200,0));}
    else if(vw==3){tg=v(38,0,0);FOV=23;eye=add(tg,v(0,0,200));} else {tg=v(38,0,0);FOV=23;eye=add(tg,v(0,-200,0));}}
  fw=nrm(sub(tg,eye));up=v(1,0,0);rt=nrm(crs(fw,up));up=crs(rt,fw);
  int BR=16; size_t N=(size_t)W*SS*(BR*SS+2);buf=malloc(N*12);gn=malloc(N*12);gid=malloc(N*4);
  FILE*f=fopen(a[7],"wb");fprintf(f,"P6\n%d %d\n255\n",W,HT);int SW=W*SS,SH=HT*SS;D bg[3]={.945,.940,.925};
  for(int yb=0;yb<HT;yb+=BR){ int ye=MIN(yb+BR,HT); Y0=yb*SS-1; NR=(ye-yb)*SS+2; row=Y0; pthread_t th[2];for(int i=0;i<2;i++)pthread_create(th+i,0,wk,0);for(int i=0;i<2;i++)pthread_join(th[i],0);
  for(int y=yb;y<ye;y++)for(int x=0;x<W;x++){D s[3]={0,0,0};for(int j=0;j<SS;j++)for(int i=0;i<SS;i++){int X=x*SS+i,Y=y*SS+j,k=(Y-Y0)*SW+X;D e=0;
     for(int q=0;q<4;q++){int XX=X+(q==0)-(q==1),YY=Y+(q==2)-(q==3);if(XX<0||YY<0||XX>=SW||YY>=SH)continue;int m=(YY-Y0)*SW+XX;if(gid[m]!=gid[k])e=MAX(e,gid[m]/10!=gid[k]/10||gid[m]<0||gid[k]<0?.85:.4);else if(gid[k]>=0){D dn=gn[3*k]*gn[3*m]+gn[3*k+1]*gn[3*m+1]+gn[3*k+2]*gn[3*m+2];e=MAX(e,.42*(1-ss(.35,.86,dn)));}}
     D cc[3];for(int q=0;q<3;q++){D z=buf[3*k+q];cc[q]=z<0?bg[q]:(gid[k]>=200?pow(z,1/2.2):ton(z));cc[q]=cc[q]*(1-e)+.07*e;s[q]+=cc[q];}}
    for(int q=0;q<3;q++)fputc((int)cl(s[q]/(SS*SS)*255+.5,0,255),f);}} fclose(f);return 0;}
