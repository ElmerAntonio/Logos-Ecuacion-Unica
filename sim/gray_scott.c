/* Reacción-difusión de Gray-Scott: dos sustancias, reglas locales simples, partiendo de ruido.
   u' = Du∇²u − uv² + F(1−u),  v' = Dv∇²v + uv² − (F+k)v.   Salida: campo v en binario (float32). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define N 256
static float U[N][N],V[N][N],U2[N][N],V2[N][N];
static uint64_t s=0x9E3779B97F4A7C15ULL;
static double rnd(void){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
  double F=atof(argv[1]),k=atof(argv[2]); long pasos=atol(argv[3]); const double Du=0.16,Dv=0.08,dt=1.0;
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){U[i][j]=1.0f;V[i][j]=0.0f;}
  for(int p=0;p<40;p++){int ci=(int)(rnd()*N),cj=(int)(rnd()*N);           /* 40 manchas de 8×8 al azar, con ruido */
    for(int di=0;di<8;di++)for(int dj=0;dj<8;dj++){int a=(ci+di)%N,b=(cj+dj)%N;U[a][b]=0.5f+0.1f*(float)rnd();V[a][b]=0.25f+0.1f*(float)rnd();}}
  FILE*f0=fopen("gs_inicio.bin","wb");fwrite(V,sizeof V,1,f0);fclose(f0);
  for(long t=0;t<pasos;t++){
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
      int ip=(i+1)%N,im=(i+N-1)%N,jp=(j+1)%N,jm=(j+N-1)%N;
      float lu=U[ip][j]+U[im][j]+U[i][jp]+U[i][jm]-4*U[i][j], lv=V[ip][j]+V[im][j]+V[i][jp]+V[i][jm]-4*V[i][j];
      float uvv=U[i][j]*V[i][j]*V[i][j];
      U2[i][j]=U[i][j]+dt*(Du*lu-uvv+F*(1-U[i][j])); V2[i][j]=V[i][j]+dt*(Dv*lv+uvv-(F+k)*V[i][j]);
    }
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){U[i][j]=U2[i][j];V[i][j]=V2[i][j];}
  }
  FILE*f1=fopen("gs_final.bin","wb");fwrite(V,sizeof V,1,f1);fclose(f1);return 0;}
