// Bending model of the open ring: the arm is a chain of small beams, the finger a round bar pulled out along a direction.
// Friction, shear and plastic yield are left out, so read the results as a comparison and a starting point for test prints.
// ring_sim FlexT FlexA FlexB Ri Ro GapA GapB finger_d pull_angle PenT Edge E [bore_radius root_angle]  (mm, degrees, MPa)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 64
#define RAD (M_PI/180)
static double FT,FA,FB,Ri,Ro,GA,GB,FD,PA,PT,ED,E,R=14,RT=5,A0=-125*RAD; static double S; // S = angle of each S-curve
static double ray(double cr,double ca,double rad,double psi,int far_){double c=cos(psi-ca)*cr,d=c*c-cr*cr+rad*rad;if(d<0)return -1;return far_?c+sqrt(d):c-sqrt(d);}
static double outer(double a){ double rf=R+FT,ro=R+RT; if(a>=FA&&a<=FB)return rf; double o=a<FA?FA-a:a-FB; if(o>=S)return ro; double c=ray(rf+Ri,0,Ri,o,0), v=ray(ro-Ro,S,Ro,o,1); double sj=0; // joint angle between the two arcs
  {double x1=(rf+Ri),x2=(ro-Ro)*cos(S),y2=(ro-Ro)*sin(S),k=Ri/(Ri+Ro);sj=atan2(y2*k,x1+(x2-x1)*k);} return o<sj?(c>0?c:rf):(v>0?v:ro);}
static double In(double t){double e=ED<t/2-.1?ED:t/2-.1,f=e; return PT*t*t*t/12-4*(e*f/2*pow(t/2-e/3,2)+f*e*e*e/36);} // four 45 degree edge facets taken off
#define KS .05
static double px[N+1],py[N+1],th[N+1],k[N],ds[N],tt[N]; static int nP; static double cx[400],cy[400]; static int own[400]; // contact points in the unbent shape, own = joints that move them
static double A[N+1][N+2],QX[400],QY[400],JX[N],JY[N],kp=40;
static double build(const double*ph,double q,double X,double ux,double uy,double*fx,double*fy,int mat){ // energy, finger force and (mat) the linear system
 double T=0,en=0,jx=px[0],jy=py[0],ang[N+1]; JX[0]=jx;JY[0]=jy;ang[0]=0; for(int i=0;i<N;i++){en+=.5*k[i]*ph[i]*ph[i];T+=ph[i];ang[i+1]=T;if(i<N-1){double ex=px[i+1]-px[i],ey=py[i+1]-py[i];jx+=ex*cos(T)-ey*sin(T);jy+=ex*sin(T)+ey*cos(T);JX[i+1]=jx;JY[i+1]=jy;}}
 double Cx=X*ux-q*uy,Cy=X*uy+q*ux; *fx=*fy=0; en+=.5*KS*q*q; if(mat){memset(A,0,sizeof A);for(int i=0;i<N;i++){A[i][i]=k[i];A[i][N+1]=-k[i]*ph[i];}A[N][N]=KS;A[N][N+1]=-KS*q;}
 for(int p=0;p<nP;p++){int o=own[p];double x=cx[p],y=cy[p]; if(o>0){double ex=x-px[o-1],ey=y-py[o-1],t=ang[o];x=JX[o-1]+ex*cos(t)-ey*sin(t);y=JY[o-1]+ex*sin(t)+ey*cos(t);} QX[p]=x;QY[p]=y; double dx=x-Cx,dy=y-Cy,d=hypot(dx,dy),pen=FD-d; if(pen<=0||d<1e-9)continue; double nx=dx/d,ny=dy/d; en+=.5*kp*pen*pen; *fx-=kp*pen*nx*-1;*fy-=kp*pen*ny*-1; if(!mat)continue;
  double g[N+1]; for(int i=0;i<N;i++)g[i]=i<o?(-(y-JY[i])*nx+(x-JX[i])*ny):0; g[N]=uy*nx-ux*ny; for(int i=0;i<=N;i++)if(g[i]){for(int j=0;j<=N;j++)A[i][j]+=kp*g[i]*g[j];A[i][N+1]+=kp*pen*g[i];}}
 return en;}
int main(int c,char**a){ int bad=0; if(c<13)return 1; FT=atof(a[1]);FA=atof(a[2])*RAD;FB=atof(a[3])*RAD;Ri=atof(a[4]);Ro=atof(a[5]);GA=atof(a[6])*RAD;GB=atof(a[7])*RAD;FD=atof(a[8])/2;PA=atof(a[9])*RAD;PT=atof(a[10]);ED=atof(a[11]);E=atof(a[12]); if(c>13)R=atof(a[13]); if(c>14)A0=atof(a[14])*RAD;
 {double rf=R+FT,ro=R+RT;S=acos((pow(rf+Ri,2)+pow(ro-Ro,2)-pow(Ri+Ro,2))/(2*(rf+Ri)*(ro-Ro)));}
 double a0=A0,da=(GA-a0)/N; double tmin=9; for(int i=0;i<N;i++){double m=a0+(i+.5)*da,t=outer(m)-R;tt[i]=t;if(t<tmin)tmin=t;double r=R+t/2;px[i]=r*cos(m);py[i]=r*sin(m);ds[i]=r*da;k[i]=E*In(t)/ds[i];}
 for(int i=0;i<=N;i++){double m=a0+i*da;cx[nP]=R*cos(m);cy[nP]=R*sin(m);own[nP++]=i;} for(int j=1;j<12;j++){double q=M_PI*j/12,rm=R+RT/2,rr=RT/2;double lx=-rr*cos(q),ly=rr*sin(q);cx[nP]=(rm+lx)*cos(GA)-ly*sin(GA);cy[nP]=(rm+lx)*sin(GA)+ly*cos(GA);own[nP++]=N;}
 int nm=nP; for(double m=GB;m<A0+360*RAD;m+=2*RAD){cx[nP]=R*cos(m);cy[nP]=R*sin(m);own[nP++]=0;} for(int j=1;j<12;j++){double q=M_PI*j/12,rm=R+RT/2,rr=RT/2;double lx=-rr*cos(q),ly=-rr*sin(q);cx[nP]=(rm+lx)*cos(GB)-ly*sin(GB);cy[nP]=(rm+lx)*sin(GB)+ly*cos(GB);own[nP++]=0;}
 double ph[N]={0},q=0; double gap=2*(R+RT/2)*sin((GB-GA)/2)-RT; double Fpk=0,epk=0,xpk=0,F8gap=-1; int out=0;
 double ux=cos(PA),uy=sin(PA); double lastF=0;
 for(double X=0;X<46;X+=.1){ double fx=0,fy=0;
  int okk=0; double lam=0;
  for(int it=0;it<200;it++){ double en=build(ph,q,X,ux,uy,&fx,&fy,1); for(int i=0;i<=N;i++)A[i][i]*=1+lam;
   for(int i=0;i<=N;i++){double pv=A[i][i];for(int j=i;j<=N+1;j++)A[i][j]/=pv;for(int r=0;r<=N;r++)if(r!=i&&A[r][i]){double f=A[r][i];for(int j=i;j<=N+1;j++)A[r][j]-=f*A[i][j];}}
   double d[N+1],m=0;for(int i=0;i<=N;i++){d[i]=A[i][N+1];m=fmax(m,fabs(d[i])*(i<N?20:1));} if(m<1e-5){okk=1;build(ph,q,X,ux,uy,&fx,&fy,0);break;}
   double sc=m>.5?.5/m:1,p2[N],q2; int good=0; for(int h=0;h<14;h++,sc*=.5){for(int i=0;i<N;i++)p2[i]=ph[i]+sc*d[i];q2=q+sc*d[N];if(build(p2,q2,X,ux,uy,&fx,&fy,0)<en){good=1;break;}}
   if(!good){okk=m<1e-3;build(ph,q,X,ux,uy,&fx,&fy,0);if(okk||lam>1)break;lam=lam?lam*4:.01;continue;} memcpy(ph,p2,sizeof p2);q=q2;lam*=.3;}
  if(!okk){bad++;continue;}
  double F=fx*ux+fy*uy,e=0;for(int i=0;i<N;i++)e=fmax(e,fabs(ph[i])*(tt[i]/2)/ds[i]); double g=hypot(QX[nm-6]-QX[nP-6],QY[nm-6]-QY[nP-6]); 
  if(F>Fpk){Fpk=F;xpk=X;} if(e>epk)epk=e; if(F8gap<0&&F>=8)F8gap=g; if(X>5&&F<.05&&Fpk>1){out=1;break;} lastF=F;}
 printf("neck %.2f mm, gap %.1f mm: peak pull %.1f N at %.1f mm travel, stretch %.1f %%, gap at 8 N %.1f mm%s\n",tmin,gap,Fpk,xpk,100*epk,F8gap,out?"":"  (finger did not come out)"); if(bad)printf("   (%d of 460 steps not settled)\n",bad); return 0;}
