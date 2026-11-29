import pdfplumber, re, json, sys
import os
F=os.environ.get("SDL_PDF","/mnt/user-data/uploads/SDL___-___Basico-Edicao-Revisada-v1_02.pdf")
GUTTER={}   # {página: x da calha}; padrão = metade da página. Defina por suplemento com extract_paths.GUTTER.update({...})
def cols(pg):
    W=pg.width; g=GUTTER.get(pg.page_number,W/2)
    return [(0,g),(g,W)]
HFONT=("Stonecross","Athelas-Regular-SC")
import unicodedata
def _na(x): return unicodedata.normalize("NFD",x.lower()).encode("ascii","ignore").decode()
_ACENTO=None
def _acentos():
    global _ACENTO
    if _ACENTO is None:
        v=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"vocab.json"))); mp={}
        for w,n in v.items():
            if w!=_na(w) and w.isalpha():
                k=_na(w)
                if k not in mp or n>mp[k][1]: mp[k]=(w,n)
        _ACENTO={k:x[0] for k,x in mp.items()}
    return _ACENTO
def restaurar_acentos(txt):
    ac=_acentos(); out=[]
    for w in txt.split(" "):
        if w and w.isalpha() and w.lower()==_na(w) and _na(w) in ac and len(w)>3:
            c=ac[_na(w)]; w=c.upper() if w.isupper() and len(w)>1 else (c[:1].upper()+c[1:] if w[:1].isupper() else c)
        out.append(w)
    return " ".join(out)
def _titulos(pg,x0,x1):
    """Reconstrói títulos em fonte de maiúsculas decorativas (swash 14pt + versaletes 10pt) como 'palavras' do tipo H."""
    cs=[c for c in pg.chars if any(h in c['fontname'] for h in HFONT) and x0<=c['x0']<x1 and 40<c['top']<735]
    if not cs: return []
    cs.sort(key=lambda c:c['top'])
    faixas=[];atual=[cs[0]]
    for c in cs[1:]:
        if c['top']-atual[-1]['top']<=5: atual.append(c)
        else: faixas.append(atual); atual=[c]
    faixas.append(atual); out=[]
    for f in faixas:
        f.sort(key=lambda c:c['x0']); txt=""
        for c in f:
            t=c['text']
            if c['size']>=12 and t.isalpha(): t=t.upper()
            elif t.isalpha(): t=t.lower()
            txt+=t
        txt=re.sub(r"\s+"," ",txt).strip(); txt=re.sub(r"^(?:[-–]\s*)+","",txt); txt=re.sub(r"(?:\s[-–])+\s*$","",txt); txt=restaurar_acentos(txt)
        if len(txt)<2: continue
        # palavras sem espaço entre versalete e swash seguinte já vêm separadas por ' ' (14pt)
        out.append({'text':txt,'x0':f[0]['x0'],'top':min(c['top'] for c in f),'fontname':'Stonecross-SC700','size':14})
    return out
def lines_of(pg, x0, x1):
    tem=any(any(h in c['fontname'] for h in HFONT) for c in pg.chars)
    base=pg.filter(lambda o: o.get('object_type')!='char' or not any(h in o['fontname'] for h in HFONT)) if tem else pg
    ws=[w for w in base.extract_words(extra_attrs=["fontname","size"],keep_blank_chars=False) if x0<=w['x0']<x1 and 40<w['top']<765 and not ((w['top']>=735 and 'PoisonHope' in w['fontname']) or (w['top']>=742 and w['size']>=11))]
    if tem: ws+=_titulos(pg,x0,x1)
    ws.sort(key=lambda w:w['top'])
    out=[];grp=[];ref=None
    for w in ws:
        if ref is None or abs(w['top']-ref)>3.2:
            out+=sorted(grp,key=lambda x:x['x0']);grp=[];ref=w['top']
        grp.append(w)
    out+=sorted(grp,key=lambda x:x['x0'])
    return out
def kind(w):
    fn=w['fontname']
    if 'PoisonHope' in fn: return 'H'
    if ('Stonecross' in fn or 'Athelas-Regular-SC' in fn) and w['size']>=12: return 'H'
    if 'BloodCrow' in fn and w['size']>=13: return 'H'
    if 'Bold' in fn: return 'B'
    return 'T'
def run(pages):
    out=[]
    for pn in pages:
        with pdfplumber.open(F) as pdf:
            pg=pdf.pages[pn-1]
            for (a,b) in cols(pg):
                ws=lines_of(pg,a,b)
                out.append((pn,ws))
    return out
if __name__=="__main__":
    pn=int(sys.argv[1])
    for pn_,ws in run([pn]):
        buf=[];cur=None
        for w in ws:
            k=kind(w)
            if k!=cur:
                buf.append(f"\n[{k}] ");cur=k
            buf.append(w['text']+" ")
        print("".join(buf)); print("-----COL-----")
