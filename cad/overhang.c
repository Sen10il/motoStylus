// Finds faces that would print in thin air: every downward face flatter than 45 degrees that is not on the bed, grouped into
// patches, with the widest unsupported span of each. overhang part.stl   (part as it lies on the bed, Z up)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double v[9],n[3],a;int g;}T; static int f(int*p,int i){while(p[i]!=i)i=p[i]=p[p[i]];return i;}
int main(int c,char**av){FILE*p=fopen(av[1],"rb");char h[80];unsigned n;fread(h,1,80,p);fread(&n,4,1,p);T*t=calloc(n,sizeof(T));double zmin=1e9;int m=0;
 for(unsigned i=0;i<n;i++){float a[12];short s;fread(a,4,12,p);fread(&s,2,1,p);T q;for(int j=0;j<9;j++){q.v[j]=a[3+j];if(j%3==2&&a[3+j]<zmin)zmin=a[3+j];}double*v=q.v,A[3],B[3];for(int k=0;k<3;k++){A[k]=v[3+k]-v[k];B[k]=v[6+k]-v[k];}
  q.n[0]=A[1]*B[2]-A[2]*B[1];q.n[1]=A[2]*B[0]-A[0]*B[2];q.n[2]=A[0]*B[1]-A[1]*B[0];double l=sqrt(q.n[0]*q.n[0]+q.n[1]*q.n[1]+q.n[2]*q.n[2]);if(l<1e-12)continue;for(int k=0;k<3;k++)q.n[k]/=l;q.a=l/2;q.g=m;t[m++]=q;}
 T*o=malloc(m*sizeof(T));int k=0;for(int i=0;i<m;i++){double z=fmin(t[i].v[2],fmin(t[i].v[5],t[i].v[8]));if(t[i].n[2]<-cos(44.0*M_PI/180)&&z>zmin+.05)o[k++]=t[i];}
 int*g=malloc(k*sizeof(int));for(int i=0;i<k;i++)g[i]=i;for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(fabs(o[i].v[3*x]-o[j].v[3*y])<1e-3&&fabs(o[i].v[3*x+1]-o[j].v[3*y+1])<1e-3&&fabs(o[i].v[3*x+2]-o[j].v[3*y+2])<1e-3)g[f(g,i)]=f(g,j);
 int cnt=0;for(int r=0;r<k;r++)if(f(g,r)==r){double A=0,lo[3]={1e9,1e9,1e9},hi[3]={-1e9,-1e9,-1e9},w=0;for(int i=0;i<k;i++)if(f(g,i)==r){A+=o[i].a;w=fmin(w,o[i].n[2]);for(int j=0;j<9;j++){lo[j%3]=fmin(lo[j%3],o[i].v[j]);hi[j%3]=fmax(hi[j%3],o[i].v[j]);}}
  if(A>.3){printf("  %.1f mm2 at X %.1f..%.1f Y %.1f..%.1f, %.1f..%.1f mm above the bed, flattest %.0f deg from vertical, span %.1f mm\n",A,lo[0],hi[0],lo[1],hi[1],lo[2]-zmin,hi[2]-zmin,acos(-w<1?sqrt(1-w*w):0)*180/M_PI,fmin(hi[0]-lo[0],hi[1]-lo[1]));cnt++;}}
 printf("%s: %d patches flatter than 45 degrees off the bed\n",av[1],cnt);return 0;}
