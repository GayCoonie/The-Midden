"""mufi_list.py - what stands at each MUFI codepoint. Names of 479 from the list in the LaTeX package unicode-alphabets (MUFI 3.0 and 4.0).
The other 258 are letters with marks that MUFI 4.0 asks people to write as letter + marks; they were read from the printed table of characters in the Junicode manual. LET holds them, written as letter + marks."""
import csv,unicodedata as u
P='/mnt/project-files/private-use-characters/'
D={}
def row(first,s):
    b=int(first,16)
    for a in s.split():
        h,t=a.split(':',1); D[b+int(h,16)]=t
o,ac,gr,ma,br,di,db,dbel,dot,cu,ri,ci,vl='̨','́','̀','̄','̆','̈','̋','̣','̇','̉','̊','̂','̍'      # ogonek acute grave macron breve diaeresis double-acute dot-below dot curl ring circumflex vertical-line
UP={'e':'ͤ','a':'ͣ','o':'ͦ','u':'ͧ','i':'ͥ','v':'ͮ'}
def L(code,base,*m,small=None):
    """one capital at E0xx-E3xx and the small letter 400 higher"""
    m=''.join(m); D[code]=base+m; D[code+0x400]=(small or base.lower())+m
for c,b,m in ((0xE004,'A',o+ac),(0xE00A,'A',ma+ac),(0xE010,'A',ma+br),(0xE025,'A',db),(0xE02C,'A',UP['e']),(0xE033,'A',cu),(0xE036,'Æ',dbel),(0xE03A,'Æ',ma+ac),(0xE03D,'Æ',ma+br),(0xE03F,'Æ',br),(0xE040,'Æ',o),(0xE041,'Æ',db),(0xE042,'Æ',di),(0xE043,'Æ',dot),(0xE044,'B',ac),
 (0xE066,'C',dbel),(0xE076,'C',o),(0xE077,'D',ac),(0xE08F,'Ð',dbel),(0xE099,'E',o+ac),(0xE0B7,'E',ma+br),(0xE0BC,'E',o+ma),(0xE0C8,'E',di+ac),(0xE0D1,'E',db),(0xE0E1,'E',UP['a']),(0xE0E8,'E',o+dbel),(0xE0E9,'E',cu),(0xE0EA,'E',o+db),(0xE0EB,'E',o+dot),(0xE0EC,'E',o+di+ac),(0xE0EE,'F',dbel),(0xE0F0,'F',ac),
 (0xE101,'G',dbel),(0xE116,'H',ac),(0xE12A,'I',cu),(0xE135,'I',ma+ac),(0xE137,'I',ma+br),(0xE143,'I',db),(0xE150,'I','̅'),(0xE151,'J',dbel),(0xE152,'J','̅'),(0xE153,'J',ac),(0xE154,'J',ma),(0xE15C,'J',dot),(0xE162,'J',db),(0xE163,'J',cu),(0xE168,'K',dot),(0xE19E,'L',dot),(0xE1B8,'M',ma),(0xE1D2,'M','̅'),(0xE1DC,'N',ma),
 (0xE208,'O',o+dbel),(0xE20C,'O',o+ac),(0xE21B,'O',ma+br),(0xE22D,'O',di+ci),(0xE244,'O',UP['e']),(0xE246,'O',UP['u']),(0xE24F,'O',o+cu),(0xE252,'Ø',ma),(0xE253,'Ø',ma+br),(0xE255,'Ø',o),(0xE257,'Ø',o+ac),(0xE259,'Œ',ac),(0xE25D,'Œ',ma),(0xE260,'Œ',ma+br),(0xE26D,'P',dbel),(0xE282,'Q',dot),(0xE288,'Q',dbel),(0xE2E2,'T',ac),(0xE2EE,'T',o),
 (0xE309,'U',ma+ac),(0xE30B,'U',ma+br),(0xE315,'U',dot),(0xE317,'U',di+ci),(0xE324,'U',vl),(0xE32B,'U',UP['e']),(0xE32D,'U',UP['o']),(0xE331,'U',cu),(0xE337,'Þ',ac),(0xE33A,'V',ac),(0xE33B,'V',ci),(0xE342,'V',di),(0xE34B,'V',db),(0xE34C,'V',dot),(0xE34D,'V',ma),(0xE350,'W',db),(0xE353,'W',UP['e']),(0xE357,'W',ma),
 (0xE373,'Y',ma+ac),(0xE375,'Y',ma+br),(0xE376,'Y',br),(0xE37C,'Y',db),(0xE384,'Y',di+ac),(0xE385,'Y',cu),(0xE39F,'Þ',dbel),(0xE3D3,'O',cu),(0xE3D4,'Ø',cu),(0xE3E5,'Ꝼ',dbel),(0xE3E6,'Ꝩ',dbel),(0xE3E7,'Ꝩ',dot)): L(c,b,m)
D[0xE036+0x400]='æ'+dbel
for c,t in {0xE41A:'a'+di+ci,0xE41D:'a'+dbel+di,0xE41F:'a'+ri+ci,0xE42D:'a'+UP['o'],0xE42E:'a'+UP['v'],0xE44D:'b'+'̶',0xE491:'d'+'̶',0xE498:'e'+dbel+ac,0xE49F:'e'+o+ci,0xE4CD:'e'+di+ma,0xE4CF:'e'+ri,0xE4E2:'e'+UP['i'],0xE4E3:'e'+UP['v'],0xE517:'h'+'̶',0xE548:'i̯',0xE54A:'ı'+UP['e'],0xE54B:'ı'+UP['v'],0xE550:'ı'+'̅',0xE552:'ȷ'+'̅',
 0xE58C:'l'+'̅',0xE596:'l'+ma,0xE5A4:'l̥',0xE5B1:'l'+'̶',0xE5C5:'m̥',0xE5D2:'m'+'̅',0xE5D7:'n'+ci,0xE5EE:'n̥',0xE60E:'o'+o+ci,0xE62C:'o'+di+ac,0xE637:'o'+ri,0xE643:'o'+UP['a'],0xE645:'o'+UP['i'],0xE647:'o'+UP['v'],0xE665:'p'+ma,0xE681:'q'+ma,0xE68B:'ꝗ'+'̃',0xE6A3:'r̥',0xE727:'u̯',0xE72C:'u'+UP['i'],0xE72D:'u'+UP['o'],0xE734:'ẜ-thorn',0xE735:'ẜ-thorn-bar',
 0xE743:'v'+ri,0xE74E:'v'+'̶',0xE754:'w'+UP['o'],0xE77B:'y'+'̶',0xE781:'y'+UP['e'],0xE79E:'f'+'̶',0xE7A2:'þ'+'̶',0xE7B2:'n'+'̶',0xE7C1:'ꝛ'+dbel,0xE7C2:'ſ'+dbel,0xE7C3:'k'+'̶',0xE7C7:'h-longs-bar',0xE7C8:'k-longs-bar',0xE7CC:'ↄ'+ma,0xE7E4:'r'+'̵'}.items(): D[c]=t
del D[0xE55C]
LET=D
CSVN={int(r['codepoint'],16):r['name'].strip() for r in csv.DictReader(open(P+'method/lists/unicode-alphabets.mufi.csv',encoding='utf8'))}
WIKI={int(r['codepoint'],16) for r in csv.DictReader(open(P+'characters-by-set.csv',encoding='utf8')) if r['set'].startswith('MUFI')}
if __name__=='__main__':
    miss=sorted(WIKI-set(CSVN)-set(D)); print('letters',len(D),'still open',['%X'%c for c in miss]); print('not on the list',['%X %s'%(c,D[c]) for c in sorted(set(D)-WIKI)]); print('both',['%X'%c for c in sorted(set(D)&set(CSVN))]); print(len(WIKI|set(CSVN)|set(D)))
