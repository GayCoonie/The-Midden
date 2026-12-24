"""letters2.py - the chart's remaining letters: which way each one is made. table(st) -> {code: record}"""
from parts import *
import arab,arabx
from ucd import NAME
N={v:k for k,v in NAME.items()}
BL=['Phonetic Extensions Appendix','MUFI Compatibility-A','Alphanumeric Supplement','Latin Extended Appendix-A','MUFI Compatibility-B','MUFI Compatibility-C','Alphabetic Presentation Forms Appendix-A','MUFI-CYFI Compatibility','Latin Extended Appendix-B','MUFI-SIL Compatibility','CYFI Compatibility','Cyrillic Extended Appendix','MUFI Compatibility-D','Alphabetic Presentation Forms Appendix-B','Arabic Presentation Forms Appendix','Mathematical Alphanumeric Appendix']
ALLB={r['block'] for r in ROW.values()}
for b in BL: assert b in ALLB,b
CS=[c for c in BY if ROW[c]['block'] in BL and c!=0xF100]
MOVED={c:int(re.search(r'U\+([0-9A-F]{4,6})',ROW[c]['note'])[1],16) for c in BY if 'moved out' in ROW[c]['name'] or 'No Longer' in ROW[c]['name'] and 'U+' in ROW[c]['note']}
LIG={0xEE00:'ffr',0xEE01:'fti',0xEE02:'ti',0xEE03:'tti',0xEE04:'ttr',0xEE05:'tty',0xEE10:'ffj',0xEE11:'gy',0xEE13:'Th',0xEE1B:'kh',0xEE1C:'sh',0xEE1D:'th',0xEE1F:'zh',0xEE2F:'rr',0xEE30:'St',0xEEC4:'ck',0xEEC7:'ey',0xEEC8:'fä',0xEEC9:'fj',0xEECA:'fr',0xEECB:'ft',0xEECC:'fü',0xEECD:'fy',0xEECE:'fft',0xEECF:'ffy',0xEED0:'fty',0xEED1:'gg',0xEED8:'tr',0xEED9:'tt',0xEEDB:'ty',0xEEDD:'PP',0xEAD0:'gr',0xEBA0:'ſä',0xEBA1:'ſh',0xEBA2:'ſi',0xEBA3:'ſl',0xEBA4:'ſö',0xEBA5:'ſp',0xEBA6:'ſſ',0xEBA7:'ſſi',0xEBA8:'ſſl',0xEBA9:'ſti',0xEBAA:'ſtr',0xEBAB:'ſü',0xF1BB:'ch',0xF1BC:'fö',0xF0C0:'EA',0xF0C1:'ea',0xF4F7:'ſt',0xF4F9:'ll',0xF4FA:'ſch',0xF4FB:'ſj',0xF4FC:'ſk',0xF4FE:'ſſk',0xF4FF:'ſſt'}
SUP={0xE4EE:'#',0xE4EF:'$'}
def undot(st,ch):
    """our own mathematical i or j without its dot"""
    c=N[ch]; o=own(st,c); iv=sorted((o.y[k].min(),o.y[k].max()) for k in contours(o)); g=[list(iv[0])]
    for lo,hi in iv[1:]:
        if lo<g[-1][1]+4: g[-1][1]=max(g[-1][1],hi)
        else: g.append([lo,hi])
    H=g[-1][1]; cut=[p[0] for p in g[1:] if p[0]>.5*H]; big=[(hi-lo,lo,hi) for lo,hi in g]; body=max(big)
    return dict(k='copy',g=pick(o,lambda a,b,c_,d:b<body[2]),adv=o.adv)
def enlarged(st,n):
    t=n.replace('Latin Enlarged Letter Small ',''); u={'D Rotunda':'ꝺ','Eth':'ð','Thorn':'þ','Dotless I':'ı','Dotless J':'ȷ','Insular F':'ꝼ','Long S':'ſ','A With Acute':'á','Ligature A E':'æ','E With Ogonek':'ę','E With Acute':'é'}.get(t,t.lower())
    if len(u)!=1: raise KeyError(u)
    return enl(st,u)
def smallcap(st,n):
    m=re.match(r'(Latin|Greek|Cyrillic) (?:Letter )?Small Capital (?:Letter |Ligature )?(.*)$',n) or re.match(r'Fullwidth (Latin) Letter Small Capital (.)$',n); 
    if not m: raise KeyError(n)
    for k in (f'{m[1]} CAPITAL LETTER {m[2]}',f'{m[1]} CAPITAL LIGATURE {m[2]}'):
        c=N.get(k.upper())
        if c and F['W'].glyph(c) and F['R'].glyph(c):
            r=sc(st,chr(c))
            if n.startswith('Full'): a=1000; d=(a-r['adv'])/2; r=dict(r,ss=sh(r['ss'],lambda x,y:(x+d,y)),adv=a,m=None)
            return r
    raise KeyError(n)
BLOB={0xF1F4,0xF3FD,0xF3FE,0xE4E4}
def heart(y,mark):
    return lambda st:ink([S([(-40,y+24,46)],DOT),S([(40,y+24,46)],DOT),S([(-80,y+2,1),(0,y-92,1),(80,y+2,1),(0,y+30,1)],FILL)],'LGX',mark=mark,adv=0)
OWN={0xEEBC:heart(-120,'bottom'),0xEEBE:heart(690,'top'),0xF1FC:lambda st:ink([S([(-700,-70,.5),(-520,-130,.8),(-200,-172,1),(200,-172,1),(520,-130,.8),(700,-70,.5)],STROKE)],'LGX',mark='bottom',adv=0)}
OWN.update(arabx.TAB)
def one(st,c,AR):
    n=ROW[c]['name']; b=ROW[c]['block']
    if c in OWN: return OWN[c](st)
    if c in MOVED: return copy(st,MOVED[c])
    if c in AR: return shaped(st,*AR[c])
    try:
        if c in LIG: return lig(st,LIG[c])
        if c in SUP: return sup(st,SUP[c])
        if 'Dotless' in n and n.startswith(('Mathematical','Double-Struck')): return undot(st,n.upper().replace('DOTLESS ','').replace('DOUBLE-STRUCK ITALIC SMALL ','DOUBLE-STRUCK ITALIC SMALL '))
        if 'Enlarged Letter' in n and 'Ligature E' not in n: return enlarged(st,n)
        if 'Small Capital' in n and b=='Alphabetic Presentation Forms Appendix-B': return smallcap(st,n)
        if b!='Arabic Presentation Forms Appendix' and not re.search('Strokes?( |$)|Slash|Reversed|Turned',n) and c not in(0xEA50,0xEA51):
            f=F[st]; q=[F[s].byname(0xE000,chr(0xE000),n.upper(),'') for s in 'WR']
            if None not in q:
                q=q[0 if st=='W' else 1]
                if n.startswith('Combining'): return ink(sh(q.s,lambda x,y:(x-f.mc,y)),hs=q.hs,adv=0,mark='bottom' if 'Below' in n else 'top')
                return G(q)
    except (KeyError,AttributeError,TypeError): pass
    if n.startswith('Combining'):
        ys=np.nonzero(pic(c).any(1))[0]; cy=(BASE-(ys[0]+ys[-1])/2)/K; return traced(st,c,mark='bottom' if cy<-60 else 'top' if cy>430 else 'mid')
    if b=='Arabic Presentation Forms Appendix': return traced(st,c,cls='SCR',fit=(.9,1.0) if st=='W' else (1.05,1.05))
    return traced(st,c,blob=c in BLOB)
def table(st,cs=None):
    AR=arab.table(st)[0]; cs=cs or CS; pretrace([c for c in cs if c not in MOVED and c not in AR]); return {c:one(st,c,AR) for c in cs}
if __name__=='__main__':
    from render import *; import time
    import pickle
    if os.path.exists('/tmp/pua/tr.pkl'): import parts; parts._tr.update(pickle.load(open('/tmp/pua/tr.pkl','rb')))
    cs=[c for c in CS if c not in MOVED]; t=time.time(); D={st:table(st,cs) for st in 'WR'}; pickle.dump(__import__('parts')._tr,open('/tmp/pua/tr.pkl','wb')); print(len(cs),round(time.time()-t,1)); W=inked('W',D['W']); R=inked('R',D['R']); print(round(time.time()-t,1)); 
    how=lambda r:r['k']+('' if r['k']=='copy' else r['cls']); import collections; print(collections.Counter(how(r) for r in D['W'].values()))
    import pickle; pickle.dump((cs,W,R),open('/tmp/pua/l2.pkl','wb'))
