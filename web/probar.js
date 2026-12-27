/* Compara los cálculos de la página con los de Python. Uso: node web/probar.js */
const fs=require("fs"),path=require("path"),C=require("./calculos.js");
global.DATOS={};
for(const n of["nucleo","registro","fuentes","criticas","documentos"])new Function("DATOS",fs.readFileSync(path.join(__dirname,"datos",n+".js"),"utf8"))(DATOS);
const lee=n=>JSON.parse(fs.readFileSync(path.join(__dirname,"../unificacion",n),"utf8"));
let mal=0;const ver=(t,a,b,e=.05)=>{const ok=Math.abs(a-b)<=e;if(!ok)mal++;console.log(ok?"✔":"✘",t,a,b)};
const N=DATOS.nucleo,todas=C.reconstruir(N.copias,new Set(Array.from({length:19},(_,i)=>i+1))),m=lee("resultados_modelo.json").modelos.libre;
ver("Bits perdidos con las 19 copias",+todas.bits.toFixed(2),m.perdida_real,.06);ver("Errores con las 19 copias",todas.errores.length,m.errores_reales,0);
ver("Un testigo 0,95 frente a 0,05",C.testigos(.95,.05,1,0),19,1e-9);ver("Bits del cielo, ℓ = 1600",C.bitsCielo(1600),10.14,.005);ver("Bits del cielo, ℓ = 2500",C.bitsCielo(2500),10.79,.005);
ver("Sin reserva el intervalo se cierra",C.intervalo(.5,.9,.1,0)[0],.9,1e-9);
const inv=lee("inventario.json");ver("Investigaciones en la página",N.investigaciones.length,inv.investigaciones.length,0);
ver("Todas tienen área conocida",N.investigaciones.filter(i=>N.areas[i.area]).length,inv.investigaciones.length,0);
const sec=new Set(N.investigaciones.flatMap(i=>i.secciones));ver("Secciones del verificador sin investigación",N.secciones.filter(s=>!sec.has(s.id)).length,0,0);
ver("Fuentes",DATOS.fuentes.length,lee("fuentes.json").length,0);ver("Objeciones",DATOS.criticas.length,lee("criticas.json").length,0);
const ids=new Set(DATOS.fuentes.map(f=>f.id));ver("Fechas con fuente inexistente",N.contenido.tiempo.filter(h=>/^[A-Z]+\d+$/.test(h[5])&&!ids.has(h[5])).length,0,0);
ver("Conexiones con área inexistente",N.contenido.enlaces.filter(l=>!N.areas[l[0]]||!N.areas[l[1]]||!N.etiquetas.includes(l[4])).length,0,0);
process.exit(mal?1:0);
