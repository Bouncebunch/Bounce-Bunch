#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 4
#define KM 6
static int K=5;static double RB=27,GAP=56,GRAV=620,SPIN=1;
#define TH 6.0
#define DT (1/2400.0)
static double RR[KM];static int ELIM=0;static double TMIN=9,TMAX=16;
static unsigned long long s;static double rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)/9007199254740992.0;}
int layer(double d){int l=0;for(int k=0;k<K;k++)if(d>RR[k])l++;return l;}
static FILE*F,*E;
typedef struct{double T;int win,leadch,falls,near,winlast,uniq;double sl[N];double gap;double sinceLast;}Res;
Res run(unsigned seed,int dump){
 s=seed*2654435761ULL+88172645463325252ULL;for(int i=0;i<10;i++)rnd();
 double x[N],y[N],vx[N],vy[N],a0[KM],w[KM],hw[KM],lasthit[N]={0};
 for(int k=0;k<K;k++){a0[k]=rnd()*2*M_PI;w[k]=(k%2?1:-1)*(0.55+0.5*rnd())*SPIN;hw[k]=GAP/RR[k];}
 for(int i=0;i<N;i++){double a=M_PI/4+i*M_PI/2,q=ELIM?RB*2.2:62;x[i]=q*cos(a);y[i]=q*sin(a);double b=rnd()*2*M_PI;vx[i]=420*cos(b);vy[i]=420*sin(b);}
 if(dump){fprintf(F,"%d",K);for(int k=0;k<K;k++)fprintf(F," %.6f %.6f %.6f",a0[k],w[k],hw[k]);fprintf(F,"\n");}
 int L[N]={0},lead=-1,dead[N]={0},nd=0;double lo=0;Res r={0};r.win=-1;int seen[N]={0};double lastT=-1;
 for(int st=0;st<45*2400;st++){double t=st*DT;
  if(dump&&st%10==0){for(int i=0;i<N;i++)fprintf(F,"%.2f %.2f ",x[i],y[i]);fprintf(F,"\n");}
  for(int i=0;i<N;i++){vy[i]+=GRAV*DT;x[i]+=vx[i]*DT;y[i]+=vy[i]*DT;}
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){if(dead[i]||dead[j])continue;double dx=x[j]-x[i],dy=y[j]-y[i],d=sqrt(dx*dx+dy*dy);if(d<2*RB&&d>0){dx/=d;dy/=d;double o=(2*RB-d)/2;x[i]-=dx*o;y[i]-=dy*o;x[j]+=dx*o;y[j]+=dy*o;double v=(vx[j]-vx[i])*dx+(vy[j]-vy[i])*dy;if(v<0){vx[i]+=v*dx;vy[i]+=v*dy;vx[j]-=v*dx;vy[j]-=v*dy;if(dump&&-v>60)fprintf(E,"%.4f B %d %d %.0f %.3f %.3f\n",t,i,j,-v,dx,dy);}}}
  for(int i=0;i<N;i++){if(dead[i])continue;double d=hypot(x[i],y[i]),an=atan2(y[i],x[i]);
   for(int k=0;k<K;k++){if(fabs(d-RR[k])>RB+TH)continue;double g=a0[k]+w[k]*t;double da=remainder(an-g,2*M_PI);double px,py;
    if(fabs(da)>=hw[k]){px=RR[k]*cos(an);py=RR[k]*sin(an);}else{double c=g+(da>0?hw[k]:-hw[k]);px=RR[k]*cos(c);py=RR[k]*sin(c);}
    double nx=x[i]-px,ny=y[i]-py,q=hypot(nx,ny);if(q>=RB+TH||q<1e-6)continue;nx/=q;ny/=q;x[i]=px+nx*(RB+TH);y[i]=py+ny*(RB+TH);
    double v=vx[i]*nx+vy[i]*ny;if(v<0){double kick=(rnd()-.5)*90;vx[i]-=2*v*nx-kick*-ny;vy[i]-=2*v*ny-kick*nx;
     double sp=hypot(vx[i],vy[i]);double c=sp<380?380/sp:sp>820?820/sp:1;vx[i]*=c;vy[i]*=c;
     if(dump&&-v>50)fprintf(E,"%.4f W %d %d %.0f %.3f %.3f\n",t,i,k,-v,nx,ny);}
    d=hypot(x[i],y[i]);}
   if(ELIM){ if(d>RR[0]+RB){dead[i]=1;nd++;if(r.gap==0||t-lo<r.gap)r.gap=t-lo;lo=t;if(dump)fprintf(E,"%.4f O %d %d 0 0 0\n",t,i,nd);
     if(nd==N-1){for(int j=0;j<N;j++)if(!dead[j])r.win=j;r.T=t;return r;}} continue;}
   /* hysteresis */
   int l=L[i];if(l<K&&d>RR[l]+12)l++;else if(l>0&&d<RR[l-1]-12)l--;
   if(l!=L[i]){if(l<L[i]){r.falls++;}if(dump)fprintf(E,"%.4f %c %d %d 0 0 0\n",t,l>L[i]?'U':'D',i,l);L[i]=l;
     int best=-1,mx=0,c=0;for(int j=0;j<N;j++)if(L[j]>mx)mx=L[j];for(int j=0;j<N;j++)if(L[j]==mx){c++;best=j;}
     if(c==1&&best!=lead){lead=best;r.leadch++;if(!seen[best]){seen[best]=1;r.uniq++;}if(dump)fprintf(E,"%.4f L %d %d 0 0 0\n",t,best,mx);}
   }
   if(d>RR[K-1]+45){r.win=i;r.T=t;int o=0;for(int j=0;j<N;j++)if(j!=i&&L[j]==K-1)o++;r.near=o;r.sinceLast=t-lastT;
     if(dump)fprintf(E,"%.4f X %d %.1f %.1f 0 0\n",t,i,vx[i],vy[i]);return r;}
  }
  if(st%240==0){for(int i=0;i<N;i++){}static int wl[N];if(st==0)memset(wl,0,sizeof wl);}
  {/* last time each ball was sole last */int mn=9,c=0,b=0;for(int j=0;j<N;j++)if(L[j]<mn)mn=L[j];for(int j=0;j<N;j++)if(L[j]==mn){c++;b=j;}if(c==1)r.sl[b]=t;
   r.winlast=0;(void)0;}
  if(0)break;
 }
 return r;}
int main(int c,char**v){ /* K RB GAP GRAV SPIN  dump SEED | find START WANT */
 K=atoi(v[1]);RB=atof(v[2]);GAP=atof(v[3]);GRAV=atof(v[4]);SPIN=atof(v[5]);if(K==1){ELIM=1;RR[0]=430;TMAX=17;}else for(int k=0;k<K;k++)RR[k]=120+340.0*k/(K-1);
 if(v[6][0]=='d'){F=fopen("traj.txt","w");E=fopen("ev.txt","w");Res r=run(atoi(v[7]),1);fclose(F);fclose(E);printf("%d %.4f %d %d\n",r.win,r.T,r.sl[r.win]>.3*r.T,r.near);return 0;}
 unsigned a=atoi(v[7]);int want=atoi(v[8]);double best=-1;unsigned bs=0;
 for(unsigned i=a;i<a+6000;i++){Res r=run(i,0);if(r.win!=want||r.T<TMIN||r.T>TMAX)continue;if(ELIM){double q=r.gap;if(q>best){best=q;bs=i;}if(q>2.4)break;continue;}double q=1.5*(r.leadch>8?8:r.leadch)+4*(r.sl[r.win]/r.T)+2*(r.near>0)+r.uniq;if(q>best){best=q;bs=i;}if(q>17)break;}
 printf("%u %.1f\n",bs,best);return best<0;}
