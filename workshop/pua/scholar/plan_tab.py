import csv,sys,re
from mufi_list import *
sys.path.insert(0,'/home/claude/w/code')
C={int(r['codepoint'],16):r for r in csv.DictReader(open(P+'catrinity-characters.csv',encoding='utf8'))}
def norm(n):
    n=re.sub(r'\s+',' ',n.upper()).strip(); n=n.replace('LATIN ENLARGED LETTER SMALL','ENL').replace('LATIN ENLARGED SMALL','ENL').replace('LATIN ','').replace('LIGATURE ','LIG ').replace('CAPITAL LETTER UNCIAL M','CAPITAL LETTER M UNCIAL FORM')
    n=re.sub(r'\bLIG ((?:[A-Z] )+[A-Z])\b',lambda m:'LIG '+m[1].replace(' ',''),n); return n
OTHER={0xE501}|set(range(0xEF20,0xEF2E))|{0xF130}|set(range(0xF714,0xF72F))
HERE={c for c in WIKI|set(CSVN) if c in C and ('MUFI' in C[c]['block'] or c>=0xF100) and c not in OTHER}
BYN={norm(r['name']):c for c,r in C.items() if not (0xE000<=c<=0xE0FF)}
REST={c:CSVN[c] for c in CSVN if c not in HERE}
MOVED={c:BYN[norm(n)] for c,n in REST.items() if norm(n) in BYN}
if __name__=='__main__':
    print('here',len(HERE),'letters+marks',len(set(D)-HERE),'rest',len(REST),'elsewhere on the map',len(MOVED)); print(['%X=%X'%x for x in MOVED.items()])
    print('\n'.join('%X %s'%(c,n) for c,n in REST.items() if c not in MOVED))
