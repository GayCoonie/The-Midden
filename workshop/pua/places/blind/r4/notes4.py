"""notes4.py - the notes of the fourth round: real texts in scripts that nobody has read yet, from texts_gf.json, a passage out of the middle so that a reader can't recite the first line of a known text.
note(key, part) -> text;  picture(key, part, 'F'|'R') -> image"""
import sys,os,json,re; sys.path[:0]=['/home/claude/par/blind','/home/claude/par/blind/r4']
import setpar as S
from fontTools import unicodedata as UD
SUB='/home/claude/par/out/sub/'
for x in sorted(os.listdir(SUB)):
    if x.endswith('.ttf') and SUB+x not in S.REF: S.REF.insert(4,SUB+x)
G=json.load(open('/home/claude/par/blind/r4/texts_gf.json',encoding='utf-8')); X=json.load(open('/home/claude/par/blind/r4/more_texts.json',encoding='utf-8')) if os.path.exists('/home/claude/par/blind/r4/more_texts.json') else {}
for k,v in X.items(): G[k]=v
for k,m in {'sd_Sind':{0x964:None,0x2c:None},'doi_Dogr':{0x964:None,0x2d:0x20,0x27:None,0x2c:None},'sa_Phag':{0x1802:None,0x2c:None}}.items():      # signs for which no plain font stands beside the letters
    if k in G: G[k]={**G[k],'text':G[k]['text'].translate(m)}
def rtl(sc): return UD.script_horizontal_direction(sc,'LTR')=='RTL'
VIR=re.compile('VIRAMA|JOINER|SAKOT|COENG|INVISIBLE STACKER|CONJOINER')
import unicodedata as U
def nm(c):
    try: return UD.name(c)
    except Exception: return ''
def clusters(w):
    out=[]
    for c in w:
        if out and (UD.category(c)[0]=='M' or c in '\u200c\u200d' or VIR.search(nm(out[-1][-1])) and UD.category(c)[0]=='L' or out[-1][-1]=='\u200d'): out[-1]+=c
        else: out.append(c)
    return out
def note(k,part=0,letters=84):
    """about so many letters out of the text: part 0 starts at a third, part 1 at two thirds; whole words"""
    t=re.sub(r'[\u200b\u2060]','',G[k]['text']); L=[x.strip() for x in t.split('\n') if x.strip()]; seen=[]; 
    for x in L:
        if x not in seen: seen.append(x)
    t=' '.join(seen); ws=t.split(' ')
    if max(map(len,ws))>26:      # no spaces between the words: break between clusters
        ws=[x for w in ws for x in ([w] if len(w)<=8 else ['|'+c if i else c for i,c in enumerate(clusters(w))])]
    n=sum(len(w.lstrip('|')) for w in ws); a=0; i=0
    if n>letters*1.3:
        start=(.34 if part==0 else .67)*n if n>letters*3.1 else (0 if part==0 else n-letters)
        while i<len(ws) and a<start: a+=len(ws[i].lstrip('|')); i+=1
    out=[]; m=0
    while i<len(ws) and m<letters: out.append(ws[i]); m+=len(ws[i].lstrip('|')); i+=1
    s=''
    for w in out: s+=(w if w.startswith('|') else (' ' if s else '')+w)
    return s.lstrip('| ')
def put(k,part,letters=84):
    q=f'{k}#{part}'; sc=G[k]['script']; S.T[q]=(f'_{sc}',G[k]['name'],note(k,part,letters),'real')
    if rtl(sc): S.RTL.add(f'_{sc}')
    return q
def picture(k,part,which,letters=84,**a): return S.picture(put(k,part,letters),which,**a)
if __name__=='__main__':
    k=sys.argv[1]
    for part in(0,1): print(note(k,part).replace('|',''))
    for w in 'FR': im=picture(k,0,w); im.save(f'/home/claude/par/blind/r4/try_{w}.png'); print(im.size)
