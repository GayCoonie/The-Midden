"""dicts.py DIRECTORY - real words from spelling dictionaries, to learn from and to test with. The dictionaries have licences of their own and are not part of this repository; no word of them goes into the fonts or the rules.
Put into DIRECTORY: the unpacked Debian packages hunspell-{ar,bn,bo,dz,gu,he,hi,lo,ml,ne,si,te,th} myspell-fa (their .dic files), the word lists of aspell-{am,ar,bn,fa,gu,hi,hy,kn,ml,mr,or,pa,ta,te} (turned into text with precat, named a_*.txt),
and khmerdict.txt, burmesedict.txt and laodict.txt from the ICU project (icu4c/source/data/brkitr/dictionaries).
Writes train.json (seven words in ten) and test.json (the other three, which the program never learns from). Which word goes where depends on its MD5 sum only, so it comes out the same every time.
  dicts.py DIRECTORY ; MORE=DIRECTORY/train.json python3 polish.py liv:Deva ; dicttest.py DIRECTORY/test.json"""
import sys,os,re,json,hashlib,glob; from collections import Counter,defaultdict
from fontTools import unicodedata as UD
def main(R):
    D=defaultdict(set)
    def put(w):
        c=Counter(UD.script(x) for x in w); c.pop('Zyyy',0); c.pop('Zinh',0)
        if len(c)==1 and len(w)<=40: D[next(iter(c))].add(w)
    for f in sorted(glob.glob(R+'/**/*.dic',recursive=True)+glob.glob(R+'/**/a_*.txt',recursive=True)+glob.glob(R+'/**/*dict.txt',recursive=True)):
        b=open(f,'rb').read(); t=None
        for enc in('utf-8-sig','iso8859-8','cp1256'):
            try: t=b.decode(enc); break
            except UnicodeDecodeError: pass
        for l in (t or '').split('\n'):
            w=re.split(r'[/\t#]',l)[0].strip(); w and put(w)
    D={k:sorted(v) for k,v in D.items() if len(v)>200 and k not in('Latn','Cyrl','Grek','Hang')}; last=lambda w: int(hashlib.md5(w.encode()).hexdigest(),16)%10
    for nm,ok in(('train',lambda w:last(w)<7),('test',lambda w:last(w)>=7),('all',lambda w:True)): Q={k:[w for w in v if ok(w)] for k,v in D.items()}; json.dump(Q,open(f'{R}/{nm}.json','w'),ensure_ascii=False); print(nm,{k:len(v) for k,v in Q.items()})
if __name__=='__main__': main(sys.argv[1])
