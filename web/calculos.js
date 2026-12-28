/* Cálculos de las simulaciones. Se prueban contra los programas de Python con web/probar.js */
const CALC=(()=>{
const AA="ACDEFGHIKLMNPQRSTVWY";
/* P(conservar un aminoácido) tras m mutaciones repartidas al azar en 225 posiciones */
const pIgual=m=>1/20+19/20*Math.exp(-20/19*m/225);
/* Reconstruye el original con las copias elegidas (poda de Felsenstein, modelo libre). */
function reconstruir(C,elegidas){
  const original=C.sec[21];let bits=0,errores=[],texto="";
  const L=(n,i)=>{
    if(n<=19){if(!elegidas.has(n))return null;const v=new Float64Array(20);v[AA.indexOf(C.sec[n][i])]=1;return v}
    let v=null;
    for(const h of C.hijos[n]||[]){const l=L(h,i);if(!l)continue;v??=new Float64Array(20).fill(1);
      const q=pIgual(C.mut[h]),r=(1-q)/19;let s=0;for(const x of l)s+=x;for(let a=0;a<20;a++)v[a]*=r*s+(q-r)*l[a]}
    return v};
  for(let i=0;i<225;i++){
    const v=L(21,i);
    if(!v){bits+=Math.log2(20);errores.push(i);texto+="-";continue}
    let s=0,m=0;for(let a=0;a<20;a++){s+=v[a];if(v[a]>v[m])m=a}
    bits-=Math.log2(v[AA.indexOf(original[i])]/s);texto+=AA[m];if(AA[m]!==original[i])errores.push(i)}
  return{bits,errores,texto}}
/* Peso de n testigos que coinciden; c = parte de las veces en que todos repiten una misma fuente */
const testigos=(p,q,n,c)=>(c*p+(1-c)*p**n)/(c*q+(1-c)*q**n);
/* Intervalo de P(H|E) con una rival y una probabilidad reservada a lo no considerado */
function intervalo(previa,lH,lN,vacio){const h=previa*(1-vacio)*lH,n=(1-previa)*(1-vacio)*lN;return[h/(h+n+vacio),(h+vacio)/(h+n+vacio),h/(h+n)]}
const modos=l=>(l+1)**2-4,bitsCielo=l=>.5*Math.log2(1+modos(l)/2);
return{reconstruir,testigos,intervalo,modos,bitsCielo}})();
if(typeof module!=="undefined")module.exports=CALC;
