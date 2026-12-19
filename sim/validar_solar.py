import erfa, json, subprocess, numpy as np
J2000=2451545.0
def st(jd,n):
    p,v=erfa.plan94(jd,0.0,n); return np.array(p,float), np.array(v,float)
with open("ini.txt","w") as f:
    for n in range(1,9):
        p,v=st(J2000,n); f.write(" ".join(f"{q:.15e}" for q in list(p)+list(v))+"\n")
out=json.loads(subprocess.run(["./sistema_solar","ini.txt","36525","0.1","100"],capture_output=True,text=True).stdout)
nombres=["Mercurio","Venus","Tierra-Luna","Marte","Júpiter","Saturno","Urano","Neptuno"]
res=[]
for n,pl in enumerate(out["planetas"],1):
    r,_=st(J2000+36525,n); s=np.array(pl["x"])
    ang=np.degrees(np.arccos(np.clip(np.dot(s,r)/np.linalg.norm(s)/np.linalg.norm(r),-1,1)))*3600
    res.append((nombres[n-1],round(float(ang),1)))
print(out["error_energia_max"], res)
json.dump({"validacion_100_anios":out,"error_arcsec":res},open("solar_100.json","w"),ensure_ascii=False)
