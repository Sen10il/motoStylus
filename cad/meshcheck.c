// Independent check of the slide-in path: turns the pen mesh about the curve centre and tests its surface points against the
// holder mesh (and the holder's points against the pen). meshcheck pen.stl holder.stl [straight] | also: meshcheck solid part.stl
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{double v[9];}T; typedef struct{T*t;int n;double lo[3],hi[3];}M;
static M load(const char*f){M m={0};FILE*p=fopen(f,"rb");char h[80];unsigned n;fread(h,1,80,p);fread(&n,4,1,p);m.n=n;m.t=malloc(n*sizeof(T));for(int k=0;k<3;k++){m.lo[k]=1e9;m.hi[k]=-1e9;}
 for(unsigned i=0;i<n;i++){float a[12];short s;fread(a,4,12,p);fread(&s,2,1,p);for(int j=0;j<9;j++){m.t[i].v[j]=a[3+j];int k=j%3;if(a[3+j]<m.lo[k])m.lo[k]=a[3+j];if(a[3+j]>m.hi[k])m.hi[k]=a[3+j];}}fclose(p);return m;}
static int inside(const M*m,const double*o){ for(int k=0;k<3;k++)if(o[k]<m->lo[k]||o[k]>m->hi[k])return 0; // signed crossings along a skewed ray
 double d[3]={.0137,.0291,1};int w=0;for(int i=0;i<m->n;i++){const double*v=m->t[i].v;double a[3],b[3],s[3],h[3],q[3];for(int k=0;k<3;k++){a[k]=v[3+k]-v[k];b[k]=v[6+k]-v[k];s[k]=o[k]-v[k];}
 h[0]=d[1]*b[2]-d[2]*b[1];h[1]=d[2]*b[0]-d[0]*b[2];h[2]=d[0]*b[1]-d[1]*b[0];double e=a[0]*h[0]+a[1]*h[1]+a[2]*h[2];if(fabs(e)<1e-14)continue;double u=(s[0]*h[0]+s[1]*h[1]+s[2]*h[2])/e;if(u<0||u>1)continue;
 q[0]=s[1]*a[2]-s[2]*a[1];q[1]=s[2]*a[0]-s[0]*a[2];q[2]=s[0]*a[1]-s[1]*a[0];double r=(d[0]*q[0]+d[1]*q[1]+d[2]*q[2])/e;if(r<0||u+r>1)continue;if((b[0]*q[0]+b[1]*q[1]+b[2]*q[2])/e>0)w+=e>0?1:-1;}return w!=0;}
static double ptd(const double*p,const double*v){ // distance point to triangle
 double a[3],b[3],c[3];for(int k=0;k<3;k++){a[k]=v[3+k]-v[k];b[k]=v[6+k]-v[k];c[k]=p[k]-v[k];}double d1=0,d2=0,aa=0,ab=0,bb=0;for(int k=0;k<3;k++){d1+=a[k]*c[k];d2+=b[k]*c[k];aa+=a[k]*a[k];ab+=a[k]*b[k];bb+=b[k]*b[k];}
 double D=aa*bb-ab*ab,best=1e18;if(D>1e-18){double s=(bb*d1-ab*d2)/D,t=(aa*d2-ab*d1)/D;if(s>=0&&t>=0&&s+t<=1){best=0;for(int k=0;k<3;k++){double x=c[k]-s*a[k]-t*b[k];best+=x*x;}return sqrt(best);}}
 for(int e=0;e<3;e++){const double*x=v+3*e,*y=v+3*((e+1)%3);double n=0,l=0;for(int k=0;k<3;k++){n+=(p[k]-x[k])*(y[k]-x[k]);l+=(y[k]-x[k])*(y[k]-x[k]);}double t=l>0?n/l:0;t=t<0?0:t>1?1:t;double z=0;for(int k=0;k<3;k++){double g=p[k]-x[k]-t*(y[k]-x[k]);z+=g*g;}if(z<best)best=z;}return sqrt(best);}
static double depth(const M*m,const double*p){double b=1e9;for(int i=0;i<m->n;i++){double x=ptd(p,m->t[i].v);if(x<b)b=x;}return b;}
static int ST; // 1: straight pull along x
static void rot(const double*p,double a,double*o){if(ST){o[0]=p[0]-a*150;o[1]=p[1];o[2]=p[2];return;}double x=p[0]-50,y=p[1]+150,c=cos(a),s=sin(a);o[0]=50+x*c-y*s;o[1]=-150+x*s+y*c;o[2]=p[2];}
int main(int c,char**a){ if(!strcmp(a[1],"solid")){M m=load(a[2]);long in=0,n=0;double g=.5;for(double x=m.lo[0]+.13;x<m.hi[0];x+=g)for(double y=m.lo[1]+.17;y<m.hi[1];y+=g)for(double z=m.lo[2]+.11;z<m.hi[2];z+=g){double p[3]={x,y,z};n++;in+=inside(&m,p);}printf("%s: solid volume by point sampling %.0f mm3\n",a[2],in*g*g*g);return 0;}
 ST=c>3&&!strcmp(a[3],"straight"); M p=load(a[1]),h=load(a[2]);double S[]={0,1,2,3,4,6,8,12,18,26,36,42,48,55,62};
 for(int i=0;i<15;i++){double th=-S[i]/150,wd=0,wp[3]={0};long n=0,hit=0;for(int d=0;d<2;d++){M*x=d?&h:&p,*y=d?&p:&h;for(int t=0;t<x->n;t++)for(int q=3;q<7;q+=1){if(q>4)break;double P[3],Q[3];static const double w[7][3]={{1,0,0},{0,1,0},{0,0,1},{.34,.33,.33},{.5,.5,0},{0,.5,.5},{.5,0,.5}};for(int k=0;k<3;k++)P[k]=w[q][0]*x->t[t].v[k]+w[q][1]*x->t[t].v[3+k]+w[q][2]*x->t[t].v[6+k];
   rot(P,d?-th:th,Q);n++;if(inside(y,Q)){double e=depth(y,Q);if(e>.02){hit++;if(e>wd){wd=e;memcpy(wp,d?P:Q,24);}}}}}
  printf("out %2.0f mm: %ld of %ld points inside, deepest %.2f mm at (%.1f, %.1f, %.1f)\n",S[i],hit,n,wd,wp[0],wp[1],wp[2]);fflush(stdout);}
 return 0;}
