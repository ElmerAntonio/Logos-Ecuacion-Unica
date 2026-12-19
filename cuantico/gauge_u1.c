/* Teoría de gauge U(1) en una red 2D L×L periódica: acción de Wilson S = β Σ_P (1 - cos θ_P).
   Es la versión en red del término de fuerzas −¼ F_{μν}F^{μν} de la ecuación.
   Resultado exacto (volumen infinito): ⟨cos θ_P⟩ = I1(β)/I0(β). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2]={0x123456789ABCDEFULL,0xFEDCBA9876543210ULL};
static inline uint64_t nx(void){uint64_t s1=s[0];const uint64_t s0=s[1];s[0]=s0;s1^=s1<<23;s[1]=s1^s0^(s1>>17)^(s0>>26);return s[1]+s0;}
static inline double u01(void){return (nx()>>11)*(1.0/9007199254740992.0);}
int L; double *th; /* th[(x*L+y)*2+mu] */
#define LK(x,y,m) th[((((x)+L)%L)*L+(((y)+L)%L))*2+(m)]
static double plaq(int x,int y){return LK(x,y,0)+LK(x+1,y,1)-LK(x,y+1,0)-LK(x,y,1);}
int main(int argc,char**argv){
  double beta=atof(argv[1]); L=atoi(argv[2]); long sweeps=atol(argv[3]);
  th=calloc(2*L*L,sizeof(double)); long term=sweeps/10,nb=40,per=(sweeps-term)/nb; double bm[40]={0};
  double d=beta<1?3.1:fmin(3.1,2.5/sqrt(beta));
  for(long sw=0;sw<sweeps;sw++){
    for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int m=0;m<2;m++){
      double *l=&LK(x,y,m),o=*l,nw=o+d*(2*u01()-1);
      /* plaquetas que contienen el enlace */
      double before,after;
      if(m==0){ before=cos(plaq(x,y))+cos(plaq(x,y-1)); *l=nw; after=cos(plaq(x,y))+cos(plaq(x,y-1)); }
      else    { before=cos(plaq(x,y))+cos(plaq(x-1,y)); *l=nw; after=cos(plaq(x,y))+cos(plaq(x-1,y)); }
      double dS=-beta*(after-before); if(!(dS<0||u01()<exp(-dS))) *l=o;
    }
    if(sw>=term){double p=0;for(int x=0;x<L;x++)for(int y=0;y<L;y++)p+=cos(plaq(x,y));p/=L*L;long b=(sw-term)/per;if(b<nb)bm[b]+=p;}
  }
  double mean=0,var=0;for(int b=0;b<nb;b++){bm[b]/=per;mean+=bm[b];}mean/=nb;for(int b=0;b<nb;b++)var+=(bm[b]-mean)*(bm[b]-mean);
  double I0=0,I1=0;for(int k=0;k<200;k++){double t=pow(beta/2,2*k)/tgamma(k+1)/tgamma(k+1);I0+=t;I1+=t*(beta/2)/(k+1);}
  printf("{\"beta\":%g,\"L\":%d,\"barridos\":%ld,\"plaqueta\":%.6f,\"err\":%.6f,\"exacto\":%.6f}\n",beta,L,sweeps,mean,sqrt(var/(nb*(nb-1))),I1/I0);
  return 0;}
