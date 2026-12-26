import json,os,sys; from fontTools.ttLib import TTFont
FD='/home/claude/par/fonts/'; SUB='/home/claude/par/out/sub/'
FH=[FD+'FieldhandPen5-Regular.ttf']+[FD+f'FieldhandPen5{x}-Regular.ttf' for x in('Old','HanA','HanB','HanC','Signs')]
REF=[SUB+f for f in sorted(os.listdir(SUB)) if f.endswith(('.ttf','.otf'))]
cm={p:set(TTFont(p,lazy=True,fontNumber=0).getBestCmap()) for p in FH+REF}
T=json.load(open('texts_gf.json',encoding='utf-8')); READ=set('Latn Grek Cyrl Hebr Arab Deva Beng Guru Gujr Orya Taml Telu Knda Mlym Sinh Thai Laoo Tibt Mymr Geor Hang Ethi Cher Cans Khmr Mong Copt Tfng Olck Nkoo Syrc Thaa Adlm Java Mtei Armn Jpan Kore Hans Hant Hani Hira Kana'.split())
for k,v in T.items():
    if v['script'] in READ or 'akuapem' in k: continue
    cs={ord(c) for c in v['text'] if not c.isspace()}-{0x200c,0x200d,0x200b}
    r=[]
    for name,L in(('F',FH),('R',REF)):
        b=max(L,key=lambda p:len(cs&cm[p])); miss=cs-cm[b]; allm=cs-set().union(*[cm[p] for p in L]); r.append(f"{name} {os.path.basename(b).replace('-Regular.ttf','').replace('FieldhandPen5','FH')} -{len(miss)}/{len(cs)}"+(' none:'+','.join('%X'%c for c in sorted(allm))[:60] if allm else ''))
    print(k,v['name'][:26],len(v['text'].split()),'words;',' ; '.join(r))
