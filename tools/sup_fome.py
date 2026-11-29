"""A Fome no Vazio -> js/data/suplementos/a-fome-no-vazio.js  (uso: SDL_PDF=/tmp/grp/fome.pdf python3 sup_fome.py)"""
import os,re,json
os.environ.setdefault("SDL_PDF","/tmp/grp/fome.pdf")
import extract_paths as ep
ep.GUTTER.update({39:302,40:302,41:302,42:302})   # páginas em que a coluna direita começa em x≈303
from sup_lib import *
FONTE="A Fome no Vazio"
def media(expr):
    m=re.fullmatch(r"(\d+)d(\d+)\+(\d+)",expr); n,f,k=map(int,m.groups()); return int(n*(f+1)/2+k)
# ---------- ancestralidades de homens-fera (atributos por dados) ----------
T=list(tokens(range(44,50)))
def anc_dados(nome,h_nome):
    ini=next(i for i,(pn,k,t) in enumerate(T) if k=='H' and t==f"Criando um {nome}")
    fim=next(i for i,(pn,k,t) in enumerate(T) if i>ini and k=='H' and t.startswith(f"{nome} Especialista Nível 4"))
    P=pares([(k,t) for pn,k,t in T[ini+1:fim]]); d={}
    for n,t in P: d.setdefault(n,t)
    atrD={ATRN[k]:v for k,v in re.findall(r"(Força|Agilidade|Intelecto|Vontade) (\d+d\d+\+\d+)",d["Valores Iniciais de Atributo"])}
    perc=int(re.search(r"Intelecto \+ (\d+)",d["Percepção"]).group(1)); vb=re.search(r"Força \+ (\d+)",d["Vida"]); vb=int(vb.group(1)) if vb else 0
    ks=[n for n,_ in P]; i0=next(i for i,n in enumerate(ks) if "Idiomas e Profissões" in n)
    fim2=next((i for i,(pn,k,t) in enumerate(T) if i>fim and k=='H'),len(T))
    n4=pares([(k,t) for pn,k,t in T[fim+1:fim2]]); d4=dict(n4)
    alvos={h_nome,h_nome+"s",re.sub(r"ão$","ões",h_nome)}
    h=next((i for i,(pn,k,t) in enumerate(T) if k=='H' and t in alvos and i<ini),None)
    desc=next((t for pn,k,t in T[h+1:ini] if k=='T'),"") if h is not None else ""
    return {"id":slug(nome),"nome":nome,"desc":desc,"atr":{k:media(v) for k,v in atrD.items()},"atrDados":atrD,"dados":{"insanidade":"1d3","corrupcao":"1d3"},
      "percepcao":perc,"vidaBonus":vb,"tamanho":[re.match(r"(\d+)",d["Tamanho"]).group(1)],"velocidade":int(re.match(r"\d+",d["Velocidade"]).group(0)),"corrupcao":0,"insanidade":0,
      "idiomas":P[i0][1],"talentos":[{"n":n,"t":t} for n,t in P[i0+1:]],
      "nivel4":{"car":{"vida":int(re.search(r"Vida \+(\d+)",d4["Características"]).group(1))},"escolha":"","opcoes":["talento"],"talento":[{"n":n,"t":t} for n,t in n4 if n!="Características"][0]}}
anc=[anc_dados("Fomoriano","Fomoriano"),anc_dados("Papão","Papão"),anc_dados("Warg","Warg")]

# ---------- Encarnação (níveis próprios; forma natural) ----------
T7=list(tokens(range(73,77)))
def ix(pred,ini=0): return next(i for i,(pn,k,t) in enumerate(T7) if i>=ini and pred(k,t))
i_e=ix(lambda k,t:k=='H' and t=="Encarnações"); i_p=ix(lambda k,t:k=='H' and t=="Personagens Encarnações",i_e)
descE=next(t for pn,k,t in T7[i_e+1:i_p] if k=='T')
loreE=[{"t":n.rstrip(": "),"x":x} for n,x in pares([(k,t) for pn,k,t in T7[i_e+1:i_p]])]
for tit in ("Personagens Encarnações","Primeira Forma","Se tornando uma Encarnação"):
    i=ix(lambda k,t:k=='H' and t==tit); loreE.append({"t":tit,"x":" ".join(t for pn,k,t in T7[i+1:] if k=='T' and True)[:0]})
# (textos das seções são lidos por faixa abaixo)
def faixa(titulo):
    i=ix(lambda k,t:k=='H' and t==titulo); j=next((j for j,(pn,k,t) in enumerate(T7) if j>i and k=='H'),len(T7))
    return T7[i+1:j]
loreE=[l for l in loreE if l["t"] not in ("Personagens Encarnações","Primeira Forma","Se tornando uma Encarnação")]
for tit in ("Personagens Encarnações","Primeira Forma","Se tornando uma Encarnação"):
    loreE.append({"t":tit,"x":" ".join(t for pn,k,t in faixa(tit) if k=='T')})
fe=faixa("Forma Encarnada"); loreE.append({"t":"Forma Encarnada","x":"\n".join((n.rstrip(": ")+": "+x) for n,x in pares([(k,t) for pn,k,t in fe]))})
ic=ix(lambda k,t:k=='H' and t=="Criando uma Encarnação"); i_f=ix(lambda k,t:k=='H' and t=="Forma Encarnada",ic)
PE=pares([(k,t) for pn,k,t in T7[ic+1:i_f]]); dE={}
for n,t in PE: dE.setdefault(n,t)
ksE=[n for n,_ in PE]; i0=next(i for i,n in enumerate(ksE) if "Idiomas e Profissões" in n)
atrE=dict(re.findall(r"(Força|Agilidade|Intelecto|Vontade) (—|\d+)",dE["Valores de Atributos Iniciais"]))
trE=[t for t in trilhas(range(75,77)) if t["nome"].startswith("Encarna")][0]
NOTA="Vida +1 na forma natural e +4 na forma encarnada"
assert any(NOTA in t for pn,k,t in T7 if k=='T')
for l in trE["niv"].values(): l["nota"]=NOTA
encarn={"id":"encarnacao","nome":"Encarnação","desc":descE,"lore":loreE,"atr":{ATRN[k]:(0 if v=="—" else int(v)) for k,v in atrE.items()},"vidaDe":"vontade","vidaBonus":0,"percepcao":0,
  "tamanho":["1/4"],"velocidade":int(re.match(r"\d+",dE["Velocidade"]).group(0)),"corrupcao":0,"insanidade":0,"idiomas":"Nenhuma",
  "talentos":[{"n":n,"t":t} for n,t in PE[i0+1:]],"niveisProprios":trE["niv"]}
anc.append(encarn)
# ---------- trilha do culto ----------
tr=[t for t in trilhas(range(38,40)) if t["nome"].startswith("Sacerdote do Lorde")]
i_l=next(i for i,(pn,k,t) in enumerate(tokens(range(38,39))) if k=='H' and t=="Lutando pelo Lorde Demônio")
_tl=list(tokens(range(38,39))); tr[0]["desc"]=next(t for pn,k,t in _tl[i_l+1:] if k=='T')
# ---------- feitiços demoníacos ----------
feit=[{k:v for k,v in s.items() if k!="_pag"} for s in feiticos(range(39,43))]
# ---------- religiões (cultos) ----------
cultos=[("Cultistas da Sombra Eterna",["Demonologia","Proibida","Sombras"]),("Cavaleiros do Deus Verdadeiro",["Celestial","Demonologia","Fogo"]),("As Crianças da Mãe",["Caos","Demonologia","Proibida"]),("Inominados",["Caos","Demonologia","Destruição"]),
 ("Filósofos do Príncipe Brilhante",["Demonologia","Proibida","Ilusão"]),("Saqueadores do Rei Caveira",["Batalha","Demonologia","Destruição"]),("Perseguidores da Estrela Nômade",["Celestial","Demonologia","Fogo"]),("Irmãs da Mão Azul",["Demonologia","Adivinhação","Telepatia"])]
tab=next(t for pn,k,t in tokens([38]) if k=='T' and t.startswith("Demonologia†"))
bruto=sorted(re.sub(r"[†‡]","",w).strip(",") for w in re.findall(r"[A-ZÀ-Ú][a-zà-ú]+†?,?",tab))
mine=sorted(w for _,l in cultos for w in l)+[w for n,_ in cultos for w in re.findall(r"[A-ZÀ-Ú][a-zà-ú]+",n)]
assert sorted(bruto)==sorted(mine),("tabela de cultos diverge",set(bruto)^set(mine))
externas=sorted({t for _,l in cultos for t in l if t in("Demonologia","Telepatia")}|{s["trad"] for s in feit if s["trad"] in("Alquimia","Demonologia","Telepatia","Feérica")})
# ---------- itens de culto ----------
alvo=["Apocalipticon","Retentor do Juramento","O Espigão Seminal","Estandarte da Descrença","Instrumento das Revelações","Elmo de Caveira","O Grande Planetário","Néctar da Donzela da Noite"]
itens=[];cur=None
for pn,k,t in tokens(range(25,39)):
    if k=='H':
        cur={"nome":t,"preco":"—","disp":"Relíquia","cat":"Relíquia de culto","desc":""} if t in alvo else None
        if cur: itens.append(cur)
        continue
    if cur and k=='B': cur["desc"]+="\n"+t.rstrip(":")+". "
    elif cur and k=='T': cur["desc"]+=("" if cur["desc"].endswith((" ","\n")) or not cur["desc"] else " ")+t
for r in itens: r["desc"]=re.sub(r"\s+\n","\n",r["desc"]).strip()
sup={"id":"a-fome-no-vazio","nome":"A Fome no Vazio","abreviacao":FONTE,"versao":"1","externas":externas,
 "ancestralidades":anc,"trilhas":tr,"feiticos":feit,"religioes":[[n,l] for n,l in cultos],"itens":itens}
js_suplemento(sup,"../js/data/suplementos/a-fome-no-vazio.js")
print("anc:",[(a["nome"],a.get("atrDados"),a["percepcao"],a["vidaBonus"],[t["n"] for t in a["talentos"]]) for a in anc])
print("trilha:",[(t["nome"],t["tier"],{k:(l["esc"],l["car"],l.get("mag"),[x["n"] for x in l["tal"]]) for k,l in t["niv"].items()}) for t in tr])
import collections; print("feitiços:",len(feit),dict(collections.Counter(s["trad"] for s in feit))); print("externas:",externas); print("itens:",[(r["nome"],len(r["desc"])) for r in itens])
