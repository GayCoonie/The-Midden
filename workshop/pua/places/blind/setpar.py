"""setpar.py - sets the paragraphs of texts.py as pictures, in Fieldhand (F) and in a plain open font (R) at the same height of the letters, and deals them out to blind readers.
picture(key,'F'|'R') -> image.   python setpar.py ROUND READERS COPIES_F COPIES_R [keys]  writes /home/claude/blindROUND/<reader>/NN.png and key<ROUND>.json"""
import sys,os,json,random,statistics; sys.path.insert(0,'/home/claude/par/blind')
from PIL import Image,ImageDraw,ImageFont; from fontTools.ttLib import TTFont
from texts import T
FD=os.environ.get('FHDIR','/home/claude/par/fonts/'); SUB='/home/claude/par/out/sub/'
FH=[os.environ.get('FHMAIN',FD+'FieldhandPen5-Regular.ttf')]+[FD+f'FieldhandPen5{x}-Regular.ttf' for x in('Old','HanA','HanB','HanC','Signs')]
REF=[SUB+'lgcx.ttf',SUB+'liv.ttf',SUB+'NotoSerifTibetan.ttf',SUB+'his.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf','/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc']
RTL={'Hebrew','Arabic','Syriac','Thaana','N’Ko','Adlam'}; LANG={'fa':'fa','ur':'ur','mr':'mr','sr':'sr','ja':'ja','zh':'zh-Hans','zht':'zh-Hant','ko':'ko','yi':'yi','vi':'vi','pl':'pl'}
_cm={}; _f={}; SS=2; JOINERS={0x200c,0x200d}
def cm(p):
    if p not in _cm: _cm[p]=set(TTFont(p,lazy=True,fontNumber=0).getBestCmap())
    return _cm[p]
def font(p,s):
    if (p,s) not in _f: _f[p,s]=ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
    return _f[p,s]
def pick(key,which):
    """the file that has most of the letters, and one for the spaces and stops that it may lack"""
    cs={ord(c) for c in T[key][2] if c not in '| '}-JOINERS; fs=[f for f in(FH if which=='F' else REF) if os.path.exists(f)]
    if which=='R' and key in('zh','zht'): fs=fs[::-1]
    best=max(fs,key=lambda p:len(cs&cm(p))); rest=cs-cm(best); second=next((p for p in fs if rest<=cm(p)),None) if rest else best
    if second is None: raise ValueError(f'{key} {which}: no font for '+' '.join('%X'%c for c in rest))
    return best,second
def words(line,best): 
    out=[]
    for w in line.split(' '):
        i=len(w)
        while i>0 and ord(w[i-1]) not in cm(best) and ord(w[i-1]) not in JOINERS: i-=1
        out.append((w[:i],w[i:]))
    return out
def ink(key,which):
    b,_=pick(key,which); f=font(b,200); hs=[]
    for w,_x in words(T[key][2].replace('|',''),b):
        if w: x=f.getbbox(w,language=LANG.get(key)); hs.append(x[3]-x[1])
    return statistics.mean(hs)
def picture(key,which,size=46,width=1000):
    script,_l,text,_h=T[key]; b,s2=pick(key,which); size=size*(1 if which=='F' else ink(key,'F')/ink(key,'R')); z=round(size*SS); f,g=font(b,z),font(s2,z); lang=LANG.get(key); rtl=script in RTL; gap=round(size*SS*(.30 if script not in('Tibetan',) else .42)); W=(width-60)*SS
    cjk=script in('Chinese','Japanese')
    def wid(line):
        return sum(f.getlength(a,language=lang)+(g.getlength(p) if p else 0) for a,p in words(line,b))+gap*(line.count(' '))
    units=[]      # (text, needs a space before)
    if cjk: units=[(c,False) for c in text]
    else:
        for w in text.split(' '):
            for i,p in enumerate(w.split('|')): units.append((p,i==0 and bool(units)))
    lines=['']
    for u,sp in units:
        t=lines[-1]+(' ' if sp and lines[-1] else '')+u
        if wid(t)>W and lines[-1] and not(cjk and u in '，。、；：！？）」'): lines.append(u)
        else: lines[-1]=t
    a=max(f.getbbox(l.replace(' ',''),anchor='ls',language=lang)[1]*-1 for l in lines); d=max(f.getbbox(l.replace(' ',''),anchor='ls',language=lang)[3] for l in lines); step=round((a+d)*1.18+size*SS*.12)
    H=step*len(lines)+60*SS; im=Image.new('L',(width*SS+(300*SS if script=='Mongolian' else 0),H),255); D=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        y=30*SS+i*step+a; x=30*SS if not rtl else (width-30)*SS
        for j,(w,p) in enumerate(words(l,b)):
            n=f.getlength(w,language=lang) if w else 0; m=g.getlength(p) if p else 0
            if rtl: x-=n; D.text((x,y),w,font=f,fill=0,anchor='ls',language=lang); x-=m; p and D.text((x,y),p,font=g,fill=0,anchor='ls'); x-=gap
            else: w and D.text((x,y),w,font=f,fill=0,anchor='ls',language=lang); x+=n; p and D.text((x,y),p,font=g,fill=0,anchor='ls'); x+=m+gap
    if script=='Mongolian':      # columns run from left to right: every line is turned and set beside the one before
        cols=[im.crop((0,30*SS+i*step-round(step*.08),im.width,30*SS+(i+1)*step-round(step*.08))).rotate(-90,expand=True) for i in range(len(lines))]; hh=max(round(wid(l)) for l in lines)+80*SS
        o=Image.new('L',(sum(c.width for c in cols)+60*SS,hh),255); x=30*SS
        for c in cols: o.paste(c.crop((0,0,c.width,hh)),(x,0)); x+=c.width
        im=o
    return im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
def main(rnd,readers,nf,nr,keys):
    out=f'/home/claude/blind{rnd}/'; keys=keys or list(T); R=random.Random(1000+rnd); hands=[[] for _ in range(readers)]
    jobs=[(k,'F') for k in keys for _ in range(nf)]+[(k,'R') for k in keys for _ in range(nr)]; R.shuffle(jobs)
    for j in jobs:
        free=[h for h in hands if j[0] not in [x[0] for x in h]]; m=min((sum(x[1]==j[1] for x in h),len(h)) for h in free); R.choice([h for h in free if (sum(x[1]==j[1] for x in h),len(h))==m]).append(j)
    pics={}; key={}
    for i,h in enumerate(hands):
        n=chr(65+i); os.makedirs(out+n,exist_ok=True); R.shuffle(h)
        for q,j in enumerate(h,1):
            if j not in pics: pics[j]=picture(*j)
            pics[j].save(out+f'{n}/{q:02d}.png'); key[f'{n}/{q:02d}']=j
    json.dump(key,open(f'/home/claude/par/blind/key{rnd}.json','w')); print(len(jobs),'pictures for',readers,'readers',[len(h) for h in hands]); return pics
if __name__=='__main__': main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5:])
