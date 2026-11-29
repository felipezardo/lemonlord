"""Uma Morte Gloriosa -> js/data/suplementos/uma-morte-gloriosa.js  (uso: SDL_PDF=/tmp/grp/morte.pdf python3 sup_morte.py)"""
import os,re,json
os.environ.setdefault("SDL_PDF","/tmp/grp/morte.pdf")
from sup_lib import *
from sup_lib import _titulo
FONTE="Uma Morte Gloriosa"
T7=list(tokens(range(5,11)))
def indice(pred,ini=0,toks=T7):
    return next(i for i,(pn,k,t) in enumerate(toks) if i>=ini and pred(k,t))
# ---------- Jotun ----------
i_j=indice(lambda k,t:k=='H' and t=="JOTUNS")
i_c=indice(lambda k,t:k=='H' and t.startswith("Criando um Jotun"))
descJ=next(t for pn,k,t in T7[i_j+1:i_c] if k=='T')
lore=[{"t":n.rstrip(": "),"x":x} for n,x in pares([(k,t) for pn,k,t in T7[i_j+1:i_c]])]
i_n=indice(lambda k,t:k=='H' and "Jotun Novato Nível 1" in t,i_c)
P=pares([(k,t) for pn,k,t in T7[i_c+1:i_n]]); d={}
for n,t in P: d.setdefault(n,t)
att=re.search(r"Força (\d+), Agilidade (\d+), Intelecto (\d+), Vontade (\d+)",d["Valores de Atributos Iniciais"])
ks=[n for n,_ in P]; k_id=next(i for i,n in enumerate(ks) if "Idiomas e Profissões" in n)
idiomas=P[k_id][1]
talentos=[{"n":n,"t":t} for n,t in P[k_id+1:]]
tj=trilhas(range(8,10)); jot=[t for t in tj if t["id"]=="jotun"][0]
# seção "Criaturas de Tamanho 2" (regra de tamanho para o Jotun)
i_t=indice(lambda k,t:k=='H' and t=="Criaturas de Tamanho 2")
lore.append({"t":"Criaturas de Tamanho 2","x":" ".join(t for pn,k,t in T7[i_t+1:] if k=='T' and True and not re.match(r"^\d",t))[:3000].split("NOVAS TRILHAS")[0]})
jotun={"id":"jotun","nome":"Jotun","desc":descJ,"lore":lore,"atr":dict(zip(["forca","agilidade","intelecto","vontade"],map(int,att.groups()))),
 "percepcao":0,"vidaBonus":0,"tamanho":[re.search(r"(\d)",d["Tamanho"]).group(1)],"velocidade":int(re.match(r"\d+",d["Velocidade"]).group(0)),"corrupcao":0,"insanidade":0,
 "idiomas":idiomas,"talentos":talentos,"niveisProprios":{k:v for k,v in jot["niv"].items()}}
# ---------- trilhas ----------
tr=trilhas(range(10,13)); tr=[t for t in tr if t["id"]!="jotun"]
for t in tr:
    m=re.search(r"você precisa ser (?:um|uma) (\w+)",t["desc"])
    if m: t["requer"]=m.group(1).capitalize()
# ---------- feitiços ----------
sp=feiticos(range(12,15))
feit=[{k:v for k,v in s.items() if k!="_pag"} for s in sp]
trad_info=[{"nome":"Espiritualismo","atr":"vontade","trevas":False}]
# ---------- profissões Jotun ----------
T9=list(tokens([9]))
i_p=indice(lambda k,t:k=='H' and "Profissões" in t and "jotun" in t.lower(),0,T9)
txt=" ".join(t for pn,k,t in T9[i_p+1:] if k=='T')
profs=[];pos=0
for n in range(1,21):
    m=re.search(rf"(?:^|\s){n} (?=[A-ZÀ-Ú])",txt[pos:]); 
    if not m: break
    ini=pos+m.end(); nx=re.search(rf"\s{n+1} (?=[A-ZÀ-Ú])",txt[ini:]); fim=ini+nx.start() if nx else len(txt)
    profs.append(txt[ini:fim].strip()); pos=fim
# ---------- religião e equipamento inicial ----------
T6=list(tokens([6]))
rel_txt=" ".join(t for pn,k,t in T6 if k=='T' and "tradições da Batalha, Destruição e Runas" in t)
m=re.search(r"tradições da (\w+), (\w+) e (\w+) são associadas",rel_txt); assert m
religioes=[["Deuses Sombrios",[m.group(1),m.group(2),m.group(3)]]]
ini={}
for pn,k,t in T6:
    pass
i_e=indice(lambda k,t:k=='H' and t=="EQUIPAMENTO INICIAL",0,T6)
equip={n.rstrip(": "):x for n,x in pares([(k,t) for pn,k,t in T6[i_e+1:]])}
# ---------- relíquias ----------
rel=[];on=False;cur=None
for pn,k,t in tokens(range(22,25)):
    if k=='H' and "RELÍQUIAS" in t: on=True; continue
    if not on: continue
    if pn>=24: break
    if k=='H': cur={"nome":_titulo(re.sub(r"^(?:[-–]\s*)+","",t)),"preco":"—","disp":"Relíquia","cat":"Relíquia","desc":""}; rel.append(cur)
    elif cur and k=='B': cur["desc"]+="\n"+t.rstrip(":")+". "
    elif cur and k=='T': cur["desc"]+=("" if cur["desc"].endswith(" ") or not cur["desc"] else " ")+t
for r in rel: r["desc"]=re.sub(r"\s+\n","\n",r["desc"]).strip()
sup={"id":"uma-morte-gloriosa","nome":"Uma Morte Gloriosa","abreviacao":FONTE,"versao":"1",
 "ancestralidades":[jotun],"trilhas":tr,"tradicoesInfo":trad_info,"feiticos":feit,"itens":rel,
 "profissoes":{"Jotun":profs},"religioes":religioes,
 "equipInicial":[{"titulo":"Povo dos Ermos (terras gélidas)","niveis":equip}],
 "efeitos":{"Treino com Armas":[{"quando":"ataque-arma","dadivas":1,"auto":True}]}}
js_suplemento(sup,"../js/data/suplementos/uma-morte-gloriosa.js")
print("Jotun níveis próprios:",{k:(v.get("escolhaUm"),[x["n"] for x in v["tal"]],v["car"],v.get("mag")) for k,v in jotun["niveisProprios"].items()})
print("talentos Jotun:",[x["n"] for x in talentos],"| lore:",[l["t"] for l in lore])
print("trilhas:",[(t["nome"],t["tier"],list(t["niv"]),t.get("requer")) for t in tr])
print("feitiços:",len(feit),sorted({(s["trad"],s["grau"]) for s in feit}))
print("profissões Jotun:",len(profs),profs[:3],profs[-1]); print("religião:",religioes); print("equip:",equip); print("relíquias:",[(r["nome"],len(r["desc"])) for r in rel])
