"""gothsheet.py OUT.png [scale] - blackletter habits on other scripts: under each row the letters as they are now, above them the new ones"""
import sys,os,pickle,re,importlib; sys.path[:0]=['/home/claude/w/code','/home/claude/w/pua']; os.chdir('/home/claude/w/code')
from skb import *; from store import unpack,skb as SKB; import letters as L, ink as I, cairocffi as cairo
mod=importlib.import_module(os.environ.get('MOD','wose'))
W=pickle.load(open('../out/where.pkl','rb'))
ROWS=[('Latin','Georgian and conscripts'),('Georgian','აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ'),('Asomtavruli','ႠႡႢႣႤႥႦႧႨႩႪႫႬႭႮႯ'),('Armenian','ԱԲԳԴԵԶԷԸաբգդեզէըթժիլ'),('Hebrew','אבגדהוזחטיכלמנסעפצקרשת'),('Tengwar',''.join(map(chr,[*range(0xE000,0xE012)]))),('Klingon',''.join(map(chr,range(0xF8D0,0xF8E4)))),('Shidinn',''.join(map(chr,range(0xF1B00,0xF1B12)))),('Cirth',''.join(map(chr,range(0xE080,0xE096)))),('Cherokee','ᎠᎡᎢᎣᎤᎥᎦᎧᎨᎩᎪᎫᎬᎭᎮᎯᎰᎱ'),('Deseret','𐐀𐐁𐐂𐐃𐐄𐐅𐐆𐐇𐐈𐐉𐐊𐐋𐐌𐐍'),('Devanagari','अआइईउऊएओकखगघचछजझ'),('Thai','กขคฆงจฉชซฌญฎฐฑฒณด'),('Sitelen Pona',''.join(map(chr,(0xF1900,0xF1911,0xF1912,0xF1914,0xF1919,0xF1930,0xF1937,0xF194E,0xF1961,0xF196B,0xF196D,0xF1980))))]
ROWS+=[('Arabic',''.join(map(chr,(0xfe8e,0xfe91,0xfe92,0xfe90,0xfe9f,0xfea0,0xfea3,0xfeaa,0xfeae,0xfeb3,0xfeb4,0xfeb2,0xfebb,0xfec3,0xfecb,0xfecc,0xfed3,0xfee3,0xfee4,0xfee2,0xfeea,0xfef4)))),('Tibetan','ཀཁགངཅཆཇཉཏཐདནཔཕབམ'),('Ethiopic','ሀለሐመሠረሰሸቀበተቸኀነኘአከ'),('Runes','ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗ'),('Coptic','ⲀⲂⲄⲆⲈⲊⲌⲎⲐⲒⲔⲖⲘⲚⲜⲞⲠ'),('Kana','あいうえおかきくけこアイウエオカキク'),('Hangul','가나다라마바사아자한글꽃'),('Tamil','அஆஇஈஉஎஏஐஒகஙசஞட'),('Burmese','ကခဂဃငစဆဇဈညဋဌဍ'),('Canadian','ᐁᐃᐅᐊᐯᐱᐳᐸᑌᑎᑐᑕᑫᑭᑯᑲ'),('Sitelen Pona',''.join(map(chr,range(0xF1900,0xF1910)))),('Standard Galactic',''.join(map(chr,range(0xEB40,0xEB52)))),('Ewellic',''.join(map(chr,range(0xE680,0xE692)))),('Unifon',''.join(map(chr,range(0xE740,0xE752))))]
if os.environ.get('ROWS'): ROWS=[ROWS[int(i)] for i in os.environ['ROWS'].split(',')]
def paths(c):
    if c in L.C: r=parse(L.C[c]); X=[p[0] for q in r for p in q.p]; m=62; return [S([(x-min(X)+m,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in r],max(X)-min(X)+2*m
    s,k=W[c]; a,ss=unpack(SKB(s)[k]); return ss,a
NEW=os.environ.get('PAR') or I.PR['LATW']+' HMIN=8 RHO=0.30'
if __name__=='__main__':
    D=pickle.load(open('../out/W_lgc.pkl','rb')); U=pickle.load(open('../out/lgc_W.pkl','rb'))['UNI']
    class G_: pass
    def core(c): q=G_(); q.adv,q.ends,q.on,q.x,q.y,q.dx,q.dy=D[U[c]]; return q
    cs=sorted({ord(x) for n,t in ROWS for x in t if x!=' ' and W.get(ord(x),('',))[0]!='core'}); A=[];B=[]
    for c in cs: ss,a=paths(c); A.append(pack(c,ss,a)); nn,na=mod.hand(ss,a,c); B.append(pack(c,nn,na))
    g0=run('W',A,I.PR['SCRW']+' AXIS=0','/tmp/go0'); g1=run('W',B,NEW+' AXIS=0','/tmp/go1')
    s=float(sys.argv[2]) if len(sys.argv)>2 else .13; w=1980; h=int(1000*s); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,2*h*len(ROWS)+20); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint()
    for i,(n,t) in enumerate(ROWS):
        for j,g in enumerate((g1,g0)):
            if n=='Latin' and j: continue
            y=(2*i+j)*h+int(740*s); cr.set_source_rgb(.7,0,0); cr.set_font_size(12); cr.move_to(4,y-int(560*s)); cr.show_text(n if j==0 else '(now)'); x=70
            cr.set_source_rgb(*((0,0,0) if j==0 else (.55,.55,.55)))
            for ch in t:
                c=ord(ch)
                if ch==' ': x+=250*s; continue
                q=core(c) if W.get(c,('',))[0]=='core' else g[c]; cpath(cr,q,x,y,s); cr.fill(); x+=q.adv*s
    sf.write_to_png(sys.argv[1]); print(sf.get_width(),sf.get_height())
