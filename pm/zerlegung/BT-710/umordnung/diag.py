import sys, json, os
os.environ["STECKER_PLUS"]="min"
import anordnung as A, suche as s
st=json.load(open(sys.argv[1])); st=st.get("zustand",st)
r=s.geraete_rechtecke(st); L,B=st["L"],st["B"]
for n,b in r.items():
    v=[max(0,s.RM-b[0]),max(0,s.RM-b[1]),max(0,b[2]-(L-s.RM)),max(0,b[3]-(B-s.RM))]
    if sum(v)>0: print("Rand",n,[round(x,1) for x in v])
ns=list(r)
for i in range(len(ns)):
    for j in range(i+1,len(ns)):
        b1,b2=r[ns[i]],r[ns[j]]; sep=max(max(b2[0]-b1[2],b1[0]-b2[2]),max(b2[1]-b1[3],b1[1]-b2[3]))
        if sep<s.GAP: print("Gap",ns[i],ns[j],round(sep,1))
_,yend=s.stecker_lage(st); print("ys",st["ys"],yend,"hv_x",st["hv_x"])
E,m=A.energie(st,True); print(m["statmap"],len(m["cr"]),m["lv"])
for n in st["pos"]: print(n,st["pos"][n],st["rot"][n],[round(x) for x in r[n]])
