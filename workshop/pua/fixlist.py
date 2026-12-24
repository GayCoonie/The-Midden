"""fixlist.py IN.csv HOARDGLASS.csv OUT.csv - repairs what reading the chart's pages as text got wrong: names cut at the end of a line, names one row too late, joined letters. Three flag codes that are wrong in the chart itself are put right and marked."""
import csv,re,sys
R=list(csv.DictReader(open(sys.argv[1]))); H={r['codepoint']:r['name'] for r in csv.DictReader(open(sys.argv[2])) if r['from'].startswith('Catrinity')}
J=str.maketrans({'ﬀ':'ff','ﬁ':'fi','ﬂ':'fl','ﬃ':'ffi','ﬄ':'ffl'}); log={'shifted':0,'joined':0,'letters':0}
for r in R: 
    n=(r['name']+r['note']).translate(J)
    if n!=r['name']+r['note']: log['letters']+=1; r['name']=r['name'].translate(J); r['note']=r['note'].translate(J)
def pair(r): m=re.search(r'\(U\+1F1([EF][0-9A-F]) U\+1F1([EF][0-9A-F]) ?\)',r['note']); return m and ''.join(chr(int(x,16)-0xE6+65) for x in m.groups())
carry=None
for k,r in enumerate(R):
    if r['block'] in('Regional Flags','GMail Emoji Compatibility'):
        if r['name'].startswith('≡'): r['note']=(r['name']+' '+r['note']).strip(); r['name']=''
        if not r['name'] and carry: r['name']=carry; log['shifted']+=1
        elif carry: r['_c']=carry
        carry=None; m=re.search(r'\s*\b((?:Flag For|Keycap)\b.*)$',r['note'])
        if m: carry=('Flag For '+m[1].split('Flag For ')[-1] if 'Flag For' in m[1] else m[1]).strip(); r['note']=r['note'][:m.start()].rstrip()
        continue
    carry=None; m=re.match(r"([A-Z][^≡•→]*?)\s*(?=[≡•→]|$)",r['note'])
    if m and not r['note'].startswith('U+') and m[1]: r['name']+=' '+m[1]; r['note']=r['note'][m.end():].strip(); log['joined']+=1
W=dict(zip('Five Six Seven Eight Nine'.split(),range(5)))
FIX={'FDE00':'Flag For Ascension Island','FE4E5':'Flag For Japan','FE4E8':'Flag For Germany','FDE09':'Flag For Antarctica','FDE12':'Flag For Barbados','FDE39':'Flag For Czechia','FDE61':'Flag For Guinea-Bissau','FDE89':'Flag For Lesotho','FDEAF':'Flag For Niue','FDED6':'Flag For São Tomé And Príncipe','FDEFE':'Flag For South Africa','FE834':'Keycap Digit Seven','FDF1D':'Flag For Indiana','FDF36':'Flag For Rhode Island','FDE98':'Flag For Mongolia',**{'F08E%d'%(5+i):'Small Capital Roman Numeral Twenty-'+w for w,i in W.items()}}
for r in R:
    c=r['codepoint']
    if c in FIX and (not r['name'] or c=='FDE98'): r['name']=FIX[c]
    r['name']=r['name'].replace('Curação','Curaçao')
BAD={'FDE61':('1F1FB','1F1FC','GW'),'FDE8D':('1F1FD','1F1FE','LY'),'FDF29':None}
for r in R:
    c=r['codepoint']
    if c in BAD:
        if c=='FDF29': r['note']=r['note'].replace('U+E0075 \U00100074','U+E0074 \U00100074')
        if BAD[c]: r['note']=r['note'].replace('U+'+BAD[c][0],'U+'+BAD[c][1])
        r['note']=(r['note']+' • the chart has a slip in this code, corrected here').strip()
print(log,'without a name',[r['codepoint'] for r in R if not r['name'].strip()][:40]); print('left over',[(r['codepoint'],r['name'],r['_c']) for r in R if '_c' in r][:20])
f=[r for r in R if r['block'] in('Regional Flags','GMail Emoji Compatibility')]
print([(r['codepoint'],r['name'],H.get(r['codepoint'])) for r in f if H.get(r['codepoint']) and r['name'].lower().replace('flag for ','').replace('the ','').replace('&','and')!=H[r['codepoint']].lower().replace('flag: ','').replace('&','and')][:90])
print([ (r['codepoint'],r['name'],r['note']) for r in R if r['codepoint'] in('FDE61','FDE8D','FDF29','FC962','F0432','FDF5A','FDF5B')])
w=csv.DictWriter(open(sys.argv[3],'w',newline=''),[k for k in R[0] if k!='_c'],extrasaction='ignore',lineterminator='\n'); w.writeheader(); w.writerows(R)
