/* Integral de caminos euclídea del oscilador armónico (m = ω = ħ = 1), Metropolis.
   S_E = Σ [ (x_{i+1}-x_i)^2/(2a) + a x_i^2/2 ],  periódico, N sitios, β = N a.
   Estimador: E0 ≈ ⟨x²⟩ (virial, válido para β grande).  Exacto en la red: ⟨x²⟩ = 1/(2 sqrt(1 + a²/4)).
   Salida: a, ⟨x²⟩, error (bloques), exacto_red, y la brecha E1-E0 a partir del correlador. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2]={0x9E3779B97F4A7C15ULL,0xD1B54A32D192ED03ULL};
static inline uint64_t nx(void){uint64_t s1=s[0];const uint64_t s0=s[1];s[0]=s0;s1^=s1<<23;s[1]=s1^s0^(s1>>17)^(s0>>26);return s[1]+s0;}
static inline double u01(void){return (nx()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
  double a=atof(argv[1]); int N=atoi(argv[2]); long sweeps=atol(argv[3]);
  double *x=calloc(N,sizeof(double)); double delta=2*sqrt(a);
  long term=sweeps/10, nb=50, per=(sweeps-term)/nb; double sum_b[50]={0}; long acc=0,tot=0;
  int T=(int)(1.0/a); double *G=calloc(T+2,sizeof(double)); long ng=0;
  for(long sw=0;sw<sweeps;sw++){
    for(int i=0;i<N;i++){
      int ip=(i+1)%N, im=(i-1+N)%N; double xo=x[i], xn=xo+delta*(2*u01()-1);
      double dS=((x[ip]-xn)*(x[ip]-xn)+(xn-x[im])*(xn-x[im])-(x[ip]-xo)*(x[ip]-xo)-(xo-x[im])*(xo-x[im]))/(2*a)+a*(xn*xn-xo*xo)/2;
      if(dS<0||u01()<exp(-dS)){x[i]=xn;acc++;} tot++;
    }
    if(sw>=term){ double m=0; for(int i=0;i<N;i++) m+=x[i]*x[i]; m/=N;
      long b=(sw-term)/per; if(b<nb) sum_b[b]+=m;
      if(sw%10==0){ for(int t=0;t<=T;t++){double c=0;for(int i=0;i<N;i++)c+=x[i]*x[(i+t)%N];G[t]+=c/N;} ng++; } }
  }
  double mean=0,var=0; for(int b=0;b<nb;b++){sum_b[b]/=per;mean+=sum_b[b];} mean/=nb;
  for(int b=0;b<nb;b++)var+=(sum_b[b]-mean)*(sum_b[b]-mean); double err=sqrt(var/(nb*(nb-1)));
  /* brecha: G(t) ~ cosh, para t<<β: E1-E0 = -ln(G(t+1)/G(t))/a, promediado en t ∈ [0.5,1] */
  double gap=0; int cnt=0; for(int t=(int)(0.3/a);t<(int)(1.0/a);t++){gap+=-log(G[t+1]/G[t])/a;cnt++;} gap/=cnt;
  double exact=1.0/(2*sqrt(1+a*a/4)); double gap_exact=2*asinh(a/2)/a;
  printf("{\"a\":%g,\"N\":%d,\"barridos\":%ld,\"x2\":%.6f,\"err\":%.6f,\"x2_exacto_red\":%.6f,\"brecha\":%.5f,\"brecha_exacta_red\":%.5f,\"aceptacion\":%.3f}\n",
         a,N,sweeps,mean,err,exact,gap,gap_exact,(double)acc/tot);
  return 0;
}
