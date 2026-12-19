/* Diagonalización exacta (Lanczos, sin guardar la matriz) de la cadena de Ising cuántica
   H = −Σ σᶻᵢσᶻᵢ₊₁ − g Σ σˣᵢ, periódica, N espines: espacio de Hilbert de 2^N amplitudes.
   Es Û = e^{−iHt} en miniatura: H es el generador de la evolución del estado. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
int N; long D; double g; double *dg;
static void Hv(const double*v,double*w){
  #pragma omp parallel for schedule(static)
  for(long i=0;i<D;i++){double s=dg[i]*v[i];for(int j=0;j<N;j++)s-=g*v[i^(1L<<j)];w[i]=s;}
}
static double dot(const double*a,const double*b){double s=0;
  #pragma omp parallel for reduction(+:s)
  for(long i=0;i<D;i++)s+=a[i]*b[i];return s;}
static int sturm(double*al,double*be,int k,double x){int c=0;double q=al[0]-x;if(q<0)c++;for(int i=1;i<k;i++){q=al[i]-x-be[i]*be[i]/(q==0?1e-300:q);if(q<0)c++;}return c;}
static double lowest(double*al,double*be,int k){double lo=-1e9,hi=1e9;for(int i=0;i<k;i++){double r=fabs(be[i])+(i+1<k?fabs(be[i+1]):0);if(al[i]-r<hi)hi=al[i]-r+1e9*0;}
  lo=-1e9;hi=1e9;for(int it=0;it<200;it++){double m=0.5*(lo+hi);if(sturm(al,be,k,m)>=1)hi=m;else lo=m;}return 0.5*(lo+hi);}
int main(int argc,char**argv){
  N=atoi(argv[1]); g=atof(argv[2]); D=1L<<N; double t0=omp_get_wtime();
  dg=malloc(D*sizeof(double)); double*v0=malloc(D*sizeof(double)),*v1=malloc(D*sizeof(double)),*w=malloc(D*sizeof(double));
  if(!dg||!v0||!v1||!w){printf("{\"N\":%d,\"error\":\"memoria\"}\n",N);return 1;}
  #pragma omp parallel for
  for(long i=0;i<D;i++){int e=0;for(int j=0;j<N;j++){int a=(i>>j)&1,b=(i>>((j+1)%N))&1;e+=(a==b)?1:-1;}dg[i]=-(double)e;}
  /* vector inicial: simétrico (todos iguales) + ruido pequeño determinista */
  double nrm=0; for(long i=0;i<D;i++){v1[i]=1.0+0.01*sin(0.37*i);nrm+=v1[i]*v1[i];} nrm=sqrt(nrm); for(long i=0;i<D;i++){v1[i]/=nrm;v0[i]=0;}
  double al[400],be[400]; be[0]=0; double prev=1e9,E=0; int k;
  for(k=0;k<400;k++){
    Hv(v1,w); al[k]=dot(w,v1);
    #pragma omp parallel for
    for(long i=0;i<D;i++)w[i]-=al[k]*v1[i]+(k?be[k]:0)*v0[i];
    double b=sqrt(dot(w,w)); E=lowest(al,be,k+1);
    if(fabs(E-prev)<1e-13*fabs(E)&&k>10)break; prev=E;
    #pragma omp parallel for
    for(long i=0;i<D;i++){v0[i]=v1[i];v1[i]=w[i]/b;} be[k+1]=b;
  }
  double ex=0; for(int n=0;n<N;n++){double kk=M_PI*(2*n+1)/N;ex-=sqrt(1+g*g-2*g*cos(kk));}
  printf("{\"N\":%d,\"g\":%g,\"dimension\":%ld,\"E0_lanczos\":%.12f,\"E0_exacta\":%.12f,\"diferencia\":%.2e,\"iteraciones\":%d,\"segundos\":%.2f,\"memoria_GB\":%.2f}\n",
    N,g,D,E,ex,fabs(E-ex),k+1,omp_get_wtime()-t0,4.0*D*8/1e9);
  return 0;}
