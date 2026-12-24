"""port.py OUT - copies David Corbett's program from the folder corbett, which is as he published it, to OUT, and makes the copy run on Python 3.12. It needs three things from 3.15:
a list like [*x for y in z], annotations that nobody looks up, and sentinel(). It changes nothing that the program does. Every changed file says so at its top, as his licence asks"""
import re,glob,ast,os,shutil,sys
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1]
NOTE='# Changed for The Midden by port.py, so that it runs on Python 3.12. The file as David Corbett published it: https://github.com/dscorbett/duployan-font\n'
def close(s,i):
    """where the bracket that opens at i closes"""
    d=0; q=None
    while True:
        c=s[i]
        if q:
            if c=='\\': i+=1
            elif c==q: q=None
        elif c in '"\'': q=c
        elif c in '([{': d+=1
        elif c in ')]}':
            d-=1
            if d==0: return i
        i+=1
def loop(s):
    """where the word "for" stands in a comprehension; None in a plain list"""
    d=0; q=None
    for i,c in enumerate(s):
        if q:
            if c==q: q=None
        elif c in '"\'': q=c
        elif c in '([{': d+=1
        elif c in ')]}': d-=1
        elif d==0 and c==',': return None
        elif d==0 and re.match(r'\sfor\s',s[i:i+5]): return i
def port(s):
    s=re.sub(r'except ([\w.]+(?:, [\w.]+)+):',r'except (\1):',s)
    for m in reversed(list(re.finditer(r'[\[({]\s*\*(?!\*)',s))):      # [*X for V in Y] becomes [z_ for V in Y for z_ in (X)]
        j=close(s,m.start()); body=s[m.end():j]; k=loop(body)
        if k is not None: s=s[:m.start()+1]+'z_'+body[k:].rstrip().rstrip(',')+' for z_ in ('+body[:k].strip()+')'+s[j:]
    b=ast.parse(s).body; L=s.split('\n'); at=b[0].end_lineno if isinstance(b[0],ast.Expr) else b[0].lineno-1
    L[at:at]=['','from __future__ import annotations']; s='\n'.join(L)
    if 'sentinel(' in s: s=s.replace('\nCLONE_DEFAULT = ',"\ndef sentinel(name):\n    return type(name, (), {'__repr__': lambda self: name})()\n\n\nCLONE_DEFAULT = ",1)
    ast.parse(s); return NOTE+s
if __name__=='__main__':
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(HERE+'/corbett',OUT); n=0
    for p in glob.glob(OUT+'/**/*.py',recursive=True): s=open(p,encoding='utf8').read(); open(p,'w',encoding='utf8').write(port(s)); n+=1
    print('files made ready',n)
