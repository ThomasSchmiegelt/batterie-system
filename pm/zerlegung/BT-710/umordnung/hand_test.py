import os, sys, json
os.environ["STECKER_PLUS"]="min"
import anordnung as A, suche as s
h=s.heute_zustand(); L,B=h["L"],h["B"]
st=A.start_hand(L,B)
pos={"Pyrosicherung":(215,40.5),"Hauptschuetz_plus":(55,58),"Hauptschuetz_minus":(190,171),"Shunt":(180,291),"BMS_Platine":(347,233),
     "Schmelzsicherung":(390,87.5),"Vorladeschuetz":(285,100),"Vorladewiderstand":(240,115),"Isolationswaechter":(300,150),"Gassensor":(240,330)}
rot={"Pyrosicherung":1,"Hauptschuetz_plus":0,"Hauptschuetz_minus":2,"Shunt":1,"BMS_Platine":0,"Schmelzsicherung":0,"Vorladeschuetz":0,"Vorladewiderstand":0,"Isolationswaechter":0,"Gassensor":0}
st["pos"]={k:[float(x),float(y)] for k,(x,y) in pos.items()}; st["rot"]=rot
st["stecker"]=["HV40","HV250","NV"]; st["ys"]=50.4; st["hv_x"]=dict(plus=290,minus=255)
json.dump(st,open("hand_start.json","w"))
E,m=A.bild(st,"hand_test.png")
print("Kreuz",len(m["cr"]),"Konf",len(m["co"]),"Ebenen",m["ebenen"],"stat",m["stat"],m["statmap"],"lv",m["lv"],"laenge",m["laenge"],"kabel",m["kabel_mm"])
