/* Sistema solar real: Sol + 8 planetas (Tierra = baricentro Tierra-Luna), gravedad newtoniana,
   integrador simpléctico leapfrog (patada-deriva-patada). Entrada: estados heliocéntricos J2000 (ERFA plan94).
   Uso: ./sistema_solar entrada.txt dias dt cada_dias   → imprime estados heliocéntricos finales y diagnósticos. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NB 9
static const double k2 = 0.01720209895*0.01720209895;
static const double inv_m[NB] = {1.0, 6023600.0, 408523.71, 328900.56, 3098708.0, 1047.3486, 3497.898, 22902.98, 19412.24};
double m[NB], x[NB][3], v[NB][3], a[NB][3];
static void acel(void){
  for(int i=0;i<NB;i++) a[i][0]=a[i][1]=a[i][2]=0;
  for(int i=0;i<NB;i++) for(int j=i+1;j<NB;j++){
    double d[3]={x[j][0]-x[i][0],x[j][1]-x[i][1],x[j][2]-x[i][2]};
    double r2=d[0]*d[0]+d[1]*d[1]+d[2]*d[2], ir3=1.0/(r2*sqrt(r2));
    for(int c=0;c<3;c++){a[i][c]+=m[j]*d[c]*ir3; a[j][c]-=m[i]*d[c]*ir3;}
  }
}
static double energia(void){
  double E=0; for(int i=0;i<NB;i++) E+=0.5*m[i]*(v[i][0]*v[i][0]+v[i][1]*v[i][1]+v[i][2]*v[i][2]);
  for(int i=0;i<NB;i++) for(int j=i+1;j<NB;j++){double d0=x[j][0]-x[i][0],d1=x[j][1]-x[i][1],d2=x[j][2]-x[i][2];E-=m[i]*m[j]/sqrt(d0*d0+d1*d1+d2*d2);}
  return E;
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); double dias=atof(argv[2]), dt=atof(argv[3]), cada=atof(argv[4]);
  for(int i=0;i<NB;i++) m[i]=k2/inv_m[i];
  for(int c=0;c<3;c++){x[0][c]=0;v[0][c]=0;}
  for(int i=1;i<NB;i++) if(fscanf(f,"%lf %lf %lf %lf %lf %lf",&x[i][0],&x[i][1],&x[i][2],&v[i][0],&v[i][1],&v[i][2])!=6) return 1;
  if(argc>6) x[3][0]+=atof(argv[6]);
  /* a baricéntrico */
  double M=0,cx[3]={0},cv[3]={0}; for(int i=0;i<NB;i++){M+=m[i];for(int c=0;c<3;c++){cx[c]+=m[i]*x[i][c];cv[c]+=m[i]*v[i][c];}}
  for(int i=0;i<NB;i++) for(int c=0;c<3;c++){x[i][c]-=cx[c]/M; v[i][c]-=cv[c]/M;}
  FILE*ser=argc>5?fopen(argv[5],"w"):NULL;
  double E0=energia(), maxdE=0; long n=(long)(dias/dt+0.5), paso_reg=(long)(cada/dt+0.5);
  double amin[NB],amax[NB],emax[NB]; for(int i=1;i<NB;i++){amin[i]=1e9;amax[i]=0;emax[i]=0;}
  for(long s=0;s<n;s++){
    /* Yoshida (1990), cuarto orden simpléctico: error de precesión ∝ (dt/T)^4 */
    static const double w1=1.3512071919596578, w0=-1.7024143839193153;
    const double cc[4]={w1/2,(w0+w1)/2,(w0+w1)/2,w1/2}, dd[3]={w1,w0,w1};
    for(int k=0;k<4;k++){
      for(int i=0;i<NB;i++) for(int c=0;c<3;c++) x[i][c]+=cc[k]*dt*v[i][c];
      if(k<3){ acel(); for(int i=0;i<NB;i++) for(int c=0;c<3;c++) v[i][c]+=dd[k]*dt*a[i][c]; }
    }
    if((s+1)%paso_reg==0){
      double dE=fabs((energia()-E0)/E0); if(dE>maxdE) maxdE=dE;
      for(int i=1;i<NB;i++){ double r[3],u[3]; for(int c=0;c<3;c++){r[c]=x[i][c]-x[0][c];u[c]=v[i][c]-v[0][c];}
        double rr=sqrt(r[0]*r[0]+r[1]*r[1]+r[2]*r[2]), vv=u[0]*u[0]+u[1]*u[1]+u[2]*u[2], mu=m[0]+m[i];
        double sa=1.0/(2.0/rr-vv/mu); double rv=r[0]*u[0]+r[1]*u[1]+r[2]*u[2];
        double e=sqrt(pow(1-rr/sa,2)+rv*rv/(mu*sa));
        if(sa<amin[i])amin[i]=sa; if(sa>amax[i])amax[i]=sa; if(e>emax[i])emax[i]=e;
        if(ser){ double ev[3]; for(int c=0;c<3;c++) ev[c]=((vv-mu/rr)*r[c]-rv*u[c])/mu;   /* vector de excentricidad */
                 if(i==2) fprintf(ser,"%.1f %.8f %.8f",(s+1)*dt,ev[0],ev[1]);
                 if(i==3) fprintf(ser," %.8f",e);
                 if(i==5) fprintf(ser," %.8f %.8f\n",ev[0],ev[1]); } }
    }
  }
  printf("{\"dias\":%.0f,\"dt\":%g,\"error_energia_max\":%.3e,\"planetas\":[",dias,dt,maxdE);
  for(int i=1;i<NB;i++){ printf("{\"x\":[%.10f,%.10f,%.10f],\"a_min\":%.6f,\"a_max\":%.6f,\"e_max\":%.5f}%s",
      x[i][0]-x[0][0],x[i][1]-x[0][1],x[i][2]-x[0][2],amin[i],amax[i],emax[i],i<NB-1?",":""); }
  printf("]}\n"); return 0;
}
