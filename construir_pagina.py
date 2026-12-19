import json, re, glob
secs=[]; cur=None
for line in open("salida.txt",encoding="utf-8"):
    line=line.rstrip("\n"); m=re.match(r"^=== (.+) ===$", line)
    if m:
        cur=None if m.group(1)=="RESUMEN" else {"t":m.group(1),"i":[]}
        if cur: secs.append(cur)
        continue
    if cur is None: continue
    if line and line[0] in "✔•✘":
        k={"✔":"ok","•":"dato","✘":"mal"}[line[0]]; nom,_,det=line[1:].strip().partition(" — "); cur["i"].append([k,nom,det])
    elif line.strip() and cur["i"]: cur["i"][-1][2]+=" "+line.strip()
secs=[s for s in secs if s["i"]]
print(sum(1 for s in secs for i in s["i"] if i[0]=="ok"), sum(1 for s in secs for i in s["i"] if i[0]=="dato"))
json.dump(secs,open("resultados.json","w",encoding="utf-8"),ensure_ascii=False)
Q={"ed":[json.loads(l) for l in open("cuantico/ed.json") if l.strip()],
   "ho":[json.loads(open(f).read()) for f in sorted(glob.glob("cuantico/ho_*.json"))],
   "u1":[json.loads(open(f).read()) for f in sorted(glob.glob("cuantico/u1_*.json"))]}
t=open("pagina/plantilla.html",encoding="utf-8").read()
d=open("resultados.json",encoding="utf-8").read().replace("</","<\\/")
open("pagina/index.html","w",encoding="utf-8").write(t.replace("__DATOS__",d).replace("__CUANTICO__",json.dumps(Q)))
