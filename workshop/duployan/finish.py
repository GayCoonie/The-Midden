"""finish.py W|R OUT.ttf - puts our drawings and the tables that program.py made together into the finished font. Hyphen and the width of a space come from our own Regular"""
import sys,os,pickle; sys.path.insert(0,'/home/claude/w/code'); import numpy as np; import ttf; from skb import read_oub; from fontTools.ttLib import TTFont
VER='1.310'; FAM={'W':'Wodewose','R':'Ringmend'}; O='/home/claude/w/out/'; FONTS=os.environ.get('FONTS','/home/claude/w/fonts/')
CREDIT="The letter forms and joining rules were made with David Corbett's Duployan font program, https://github.com/dscorbett/duployan-font : Copyright 2018-2019, 2022-2026 David Corbett, Copyright 2019-2022 Google LLC, Apache License 2.0, http://www.apache.org/licenses/LICENSE-2.0 ."
LICENCE="Licensed under OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0, at your choice. "+CREDIT+" His part stays under the Apache License 2.0. Whichever licence you choose, keep this notice with the font."
class G: pass
def make(st,out):
    s=TTFont(O+f'duployan/{st}.otf'); sh=pickle.load(open(O+f'duployan/{st}.shift','rb')); o=TTFont(O+'sub/Shorthand.ttf').getGlyphOrder(); ink={o[k]:g for k,g in read_oub(O+f'{st}_Shorthand.oub')}; B=ttf.Builder(); inv={}; alone=[]; [inv.setdefault(g,[]).append(c) for c,g in s.getBestCmap().items()]
    R=TTFont(FONTS+FAM[st]+'-Regular.ttf'); rc=R.getBestCmap(); gl=R['glyf']
    for n in s.getGlyphOrder():
        u=inv.get(n,()); a=R['hmtx'][rc[0x20]][0] if 0x20 in u or 0xa0 in u else s['hmtx'][n][0]
        if n in sh: B.add(n,ink[n],a,u,dx=sh[n])
        elif n in ink and len(ink[n].x): assert u,n; q=ink[n]; x=int(q.x.min()); B.add(n,q,int(q.x.max())-x+170,u,dx=85-x); alone.append(n)      # a letter that text takes apart
        else: B.add(n,None,a,u)
    p,e,fl=gl[rc[0x2d]].getCoordinates(gl); g=G(); p=np.array(p); g.x,g.y=p[:,0].astype(np.int16),p[:,1].astype(np.int16); g.ends=np.array(e,np.uint16); g.on=np.array(fl,np.uint8)&1; g.adv=R['hmtx'][rc[0x2d]][0]; B.add('hyphen',g,g.adv,(0x2d,)); B.add('zerospace',None,0,(0x200b,))
    N=R['name']; names={i:N.getDebugName(i) for i in (0,8,9,10,14)}; names[0]=f'Copyright 2026 The {FAM[st]} Project Authors (Coonie). '+CREDIT; names[13]=LICENCE
    f=B.font(FAM[st]+' Duployan','Regular',VER,asc=950,desc=-300,names=names,post3=True,xh=500 if st=='W' else 520)
    for t in ('GDEF','GSUB','GPOS'): f[t]=s[t]
    f.save(out); print(out,os.path.getsize(out),'bytes',len(f.getGlyphOrder()),'glyphs',len(f.getBestCmap()),'characters',len(alone),'letters for programs that set no text')
if __name__=='__main__': make(*sys.argv[1:3])
