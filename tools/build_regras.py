import os
import json,re
from build_paths import tokens
parts=[];on=False
for pn,k,t in tokens([61]):
    if k=='H' and t=="Escolhendo uma Trilha de Especialista Secundária": on=True; continue
    if not on: continue
    if k=='H': parts.append("\n\n"+t+"\n")
    elif k=='B': parts.append("\n• "+t+" ")
    else: parts.append((" " if parts and not parts[-1].endswith(("\n"," ")) else "")+t)
txt="".join(parts)
txt=re.sub(r"\s*•\s*(?=(Aumente|Descubra|Aprenda|Você ganha os benefícios))","\n• ",txt)
txt=re.sub(r"\n• \n","\n",txt)
txt=txt.replace("indicados. •","indicados.")
txt=re.sub(r" •(?=\n|$)","",txt).replace("\n• \n• ","\n• ")
import subprocess
BAS=os.environ.get("SDL_PDF_BASICO","/mnt/user-data/uploads/SDL___-___Basico-Edicao-Revisada-v1_02.pdf")
bt=re.sub(r"\s+"," ",subprocess.run(["pdftotext","-f","100","-l","114",BAS,"-"],capture_output=True,text=True).stdout)
def achar(pat):
    m=re.search(pat,bt); assert m,pat; return m.group(1).strip()
extra={"armadura":achar(r"• Requisitos: (Se estiver usando armadura.*?Velocidade\.)"),
 "arma":achar(r"(Se atacar com uma arma cujos requisitos você não cumpre, faça a rolagem de ataque com 1 revés\.)"),
 "aprender":achar(r"(Se sua trilha permite usar magia.*?igual ou inferior ao seu valor de Poder\.)"),
 "descobrir":achar(r"(Se sua trilha permite descobrir tradições mágicas.*?feitiços de grau 0\.)"),
 "trocar":achar(r"(Sempre que você aprender um novo feitiço, pode.*?mesmo grau ou inferior\.)")}
open("../js/data/regras.js","w").write("window.SDL=window.SDL||{};\n/* Regras citadas do Livro Básico (p. 60, Trilhas de Especialista). */\nSDL.regras="+json.dumps(dict({"secundaria":txt.strip()},**extra),ensure_ascii=False,indent=1)+";\n")
print(txt)
