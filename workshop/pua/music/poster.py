"""poster.py FAM MAIN.ttf DIR OUT.png - a few bars set with "FAM Music" and its own measurements, and a sample of signs"""
import sys,json,math
from PIL import Image,ImageDraw,ImageFont
FAM,MAIN,DIR,OUT=sys.argv[1:5]; J=json.load(open(f'{DIR}/{FAM} Music.json')); E=J['engravingDefaults']; BB=J['glyphBBoxes']; AW=J['glyphAdvanceWidths']; AN=J['glyphsWithAnchors']; from names import CODE
Q=2; W,H=2000*Q,2560*Q; im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im); F={}
def fnt(p,s): return F.setdefault((p,s),ImageFont.truetype(p,s))
def txt(x,y,s,size,anchor='ls',fill=0): d.text((x*Q,y*Q),s,font=fnt(MAIN,round(size*Q)),fill=fill,anchor=anchor)
def gl(n,x,y,sp): d.text((x*Q,y*Q),chr(CODE[n]),font=fnt(f'{DIR}/{FAM} Music.otf',round(sp*4*Q)),fill=0,anchor='ls')
def rect(x0,y0,x1,y1): d.rectangle((round(x0*Q),round(y0*Q),round(x1*Q)-1,round(y1*Q)-1),fill=0)
class Staff:
    """y = the bottom line; steps counted from it"""
    def __init__(s,x0,x1,y,sp,lines=5):
        s.x0,s.x1,s.y,s.sp,s.n=x0,x1,y,sp,lines; t=E['staffLineThickness']*sp
        for i in range(lines): rect(x0,y-i*sp-t/2,x1,y-i*sp+t/2)
    def Y(s,step): return s.y-step*s.sp/2
    def g(s,n,x,step=0): gl(n,x,s.Y(step),s.sp)
    def bar(s,x,kind='thin'):
        sp=s.sp; t=E['thinBarlineThickness']*sp; T=E['thickBarlineThickness']*sp; y0,y1=s.y-(s.n-1)*sp,s.y
        rect(x,y0,x+t,y1)
        if kind=='final': a=x+t+E['thinThickBarlineSeparation']*sp; rect(a,y0,a+T,y1)
    def ledger(s,x,step,n):
        w=BB[n]['bBoxNE'][0]*s.sp; t=E['legerLineThickness']*s.sp; e=E['legerLineExtension']*s.sp
        for k in list(range(-2,step-1,-2))+list(range(2*s.n,step+1,2)): rect(x-e,s.Y(k)-t/2,x+w+e,s.Y(k)+t/2)
    def head(s,x,step,n='noteheadBlack',up=None,stem=3.5,flag=None,dot=False,acc=None):
        sp=s.sp; up=step<4 if up is None else up; s.ledger(x,step,n); s.g(n,x,step)
        if acc: s.g(acc,x-(AW[acc]+.22)*sp,step)
        if dot: s.g('augmentationDot',x+(BB[n]['bBoxNE'][0]+.28)*sp,step+(1 if step%2==0 else 0))
        if stem:
            a=AN[n]['stemUpSE' if up else 'stemDownNW']; w=E['stemThickness']*sp; X=x+a[0]*sp-(w if up else 0); y=s.Y(step)-a[1]*sp; tip=s.Y(step)-(stem if up else -stem)*sp
            if flag:
                f=AN.get(flag,{}).get('stemUpNW' if up else 'stemDownSW',[0,0])[1]; gl(flag,X,tip,sp); tip-=f*sp
            rect(X,min(y,tip),X+w,max(y,tip)); return X,y,tip
    def group(s,notes,up,slope=0,h=3.4):
        """notes: (x, step, beams, dot, acc)"""
        sp=s.sp; R=[]; w=E['stemThickness']*sp; b=E['beamThickness']*sp; g=E['beamSpacing']*sp
        for x,st,nb,dot,acc in notes: r=s.head(x,st,up=up,stem=0,dot=dot,acc=acc); a=AN['noteheadBlack']['stemUpSE' if up else 'stemDownNW']; R.append((x+a[0]*sp-(w if up else 0),s.Y(st)-a[1]*sp,nb))
        x0=R[0][0]; k=slope*sp/max(1,(R[-1][0]-x0)); ex=min if up else max; base=ex((y-(h*sp if up else -h*sp))-k*(x-x0) for x,y,_ in R); B=lambda x:base+k*(x-x0)
        for x,y,_ in R: t=B(x); rect(x,min(t,y),x+w,max(t,y))
        def beam(xa,xb,i):
            o=i*(b+g)*(1 if up else -1); y=lambda x:B(x)+o; z=b if up else -b; d.polygon([(xa*Q,y(xa)*Q),(xb*Q,y(xb)*Q),(xb*Q,(y(xb)+z)*Q),(xa*Q,(y(xa)+z)*Q)],fill=0)
        beam(x0,R[-1][0]+w,0)
        for i,(x,y,nb) in enumerate(R):
            if nb>1:
                if i+1<len(R) and R[i+1][2]>1: beam(x,R[i+1][0]+w,1)
                elif not(i and R[i-1][2]>1): beam(x-1.1*sp if i else x,x+w if i else x+1.1*sp,1)
txt(100,150,f'{FAM} Music',86); txt(100,205,f'{len(AW):,} signs of the Standard Music Font Layout, one hand with {FAM}',34)
# ---- Greensleeves
sp=20; T='abcdefg'
def st(n): return {'E4':0,'F4':1,'G4':2,'A4':3,'B4':4,'C5':5,'D5':6,'E5':7,'F5':8,'G5':9,'D4':-1,'C4':-2,'G#4':2}[n]
def system(y,notes,first=True,end='thin',meter=True):
    s=Staff(100,1900,y,sp); s.g('gClef',118,2); x=118+3.4*sp
    if meter: s.g('timeSig6',x,6); s.g('timeSig8',x,2); x+=2.9*sp
    return s,x
def tune(y,bars,meter,last,dyn=None,words=None):
    s,x=system(y,None,meter=meter); unit=(1870-x)/sum(u for b in bars for *_,u in b if True) if bars else 0; wi=0
    tot=sum(n[-1] for b in bars for n in b)+len(bars)*.55; unit=(1880-x)/tot; k=0
    for bi,b in enumerate(bars):
        i=0; x+=.25*unit
        while i<len(b):
            n=b[i]
            if n[0]=='r': s.g(n[1],x,4); x+=n[-1]*unit; i+=1; continue
            nm_,kind,u=n; acc='accidentalSharp' if '#' in nm_ else None
            if words and k<len(words): txt(x+.6*sp,y+5.6*sp,words[k],30,'ms'); k+=1
            if dyn and (bi,i) in dyn: s.g(dyn[bi,i],x-1.2*sp,-6)
            if kind=='q': s.head(x,st(nm_),acc=acc); x+=u*unit; i+=1; continue
            if kind=='h.': s.head(x,st(nm_),'noteheadHalf',dot=True,acc=acc); x+=u*unit; i+=1; continue
            if kind=='8' : s.head(x,st(nm_),acc=acc,flag='flag8thUp' if st(nm_)<4 else 'flag8thDown'); x+=u*unit; i+=1; continue
            gr=[]; q=x; j=i
            for m_ in b[i:i+3]:
                nn,kk,uu=m_; gr.append((q,st(nn),{'8.':1,'16':2,'8b':1}[kk],kk=='8.','accidentalSharp' if '#' in nn else None)); q+=uu*unit
                if j>i and words and k<len(words): txt(gr[-1][0]+.6*sp,y+5.6*sp,words[k],30,'ms'); k+=1
                j+=1
            av=sum(g_[1] for g_ in gr)/3; s.group(gr,av<4,slope=-(gr[-1][1]-gr[0][1])*.18); x=q; i+=3
        if bi==len(bars)-1 and last: s.bar(1900-(E['thinBarlineThickness']+E['thinThickBarlineSeparation']+E['thickBarlineThickness'])*sp,'final')
        else: s.bar(min(x+.05*unit,1900-E['thinBarlineThickness']*sp))
        x+=.3*unit
    return s
d8=lambda a,b,c:[(a,'8.',1.25),(b,'16',.8),(c,'8b',1.05)]
txt(100,300,'Greensleeves',44)
tune(460,[[('A4','8',1.1)],[('C5','q',1.8),('D5','8',1.1)]+d8('E5','F5','E5'),[('D5','q',1.8),('B4','8',1.1)]+d8('G4','A4','B4')],True,False,{(0,0):'dynamicMP'},'A- las, my love, _ you do me wrong, _ to'.replace('_','\u200b').split(' '))
tune(712,[[('C5','q',1.8),('A4','8',1.1)]+d8('A4','G#4','A4'),[('B4','q',1.8),('G#4','8',1.1),('E4','q',1.8),('r','rest8th',1.2)]],False,True,None,'cast me off _ dis- cour- teous- ly'.replace('_','\u200b').split(' '))
# ---- chant
sp=22; txt(100,890,'Dies irae, on four lines',44); s=Staff(100,1290,1020,sp,4); s.g('chantCclef',112,6); x=230
for syl,p in zip('Di- es i- ræ, di- es il- la'.split(),(4,3,4,2,3,1,2,2)):      # C on the top line
    n='chantPunctum'; s.g(n,x,p-2); txt(x+.4*sp,1105,syl,34,'ms'); x+=122 if syl!='ræ,' else 180
    if syl=='ræ,': s.g('chantDivisioMinima',x-80,3)
s.g('chantDivisioFinalis',1290-BB['chantDivisioFinalis']['bBoxNE'][0]*sp,3) if 'chantDivisioFinalis' in CODE else None
# ---- signs
def row(y,title,names,sp,dy=0,x0=100,x1=1900,gap=1.0):
    txt(x0,y,title,30); names=[n for n in names if n in BB]; tot=sum(BB[n]['bBoxNE'][0]-BB[n]['bBoxSW'][0] for n in names)*sp; g=min(gap*sp*4,(x1-x0-tot)/max(1,len(names)-1)); x=x0
    for n in names: b=BB[n]; gl(n,x-b['bBoxSW'][0]*sp,y+dy,sp); x+=(b['bBoxNE'][0]-b['bBoxSW'][0])*sp+g
n_=lambda s:s.split()
row(1200,'Clefs and accidentals',n_('gClef cClef fClef unpitchedPercussionClef1 6stringTabClef accidentalDoubleFlat accidentalFlat accidentalNatural accidentalSharp accidentalDoubleSharp accidentalQuarterToneSharpStein accidentalThreeQuarterTonesFlatZimmermann accidentalFlatTwoArrowsUp accidentalSharpOneArrowDown accSagittal5CommaUp accSagittalSharp accidentalKoron accidentalSori'),18,105)
row(1420,'Heads, flags and rests',n_('noteheadDoubleWhole noteheadWhole noteheadHalf noteheadBlack noteheadXBlack noteheadDiamondBlack noteheadTriangleUpBlack noteheadSlashVerticalEnds noteDoWhole noteReHalf noteMiBlack note8thUp note16thUp note32ndUp flag64thUp restMaxima restWhole restHalf restQuarter rest8th rest16th rest32nd'),18,95)
row(1650,'Loudness, ornaments and repeats',n_('dynamicPP dynamicMF dynamicFF dynamicSforzando1 dynamicNiente fermataAbove ornamentTrill ornamentTurn ornamentMordent ornamentTremblement segno coda dalSegno repeat1Bar keyboardPedalPed keyboardPedalUp breathMarkComma caesura stringsUpBow stringsDownBow'),18,80)
row(1840,'Drums, bells and beaters',n_('pictTimpani pictSnareDrum pictTomTom pictBongos pictCongaDrum pictTriangle pictCowBell pictMaracas pictWoodBlock pictVibraslap pictTamTam pictGlsp pictXyl pictCrotales pictSleighBell pictBeaterSoftTimpaniUp pictBeaterHardYarnUp pictBeaterBrassMalletsUp pictGunshot pictWhip'),18,95)
row(2050,'Old notation',n_('mensuralGclef mensuralCclef mensuralFclef mensuralNoteheadMaximaWhite mensuralNoteheadLongaWhite mensuralBlackBrevis mensuralBlackSemibrevis mensuralProlation1 mensuralProlation3 chantPunctumVirga chantQuilisma chantStrophicus luteItalianFret3 luteFrenchFretC luteGermanLowerK daseianFinales1 kievanCClef kievanNoteQuarterStemUp'),23,95)
row(2270,'New notation',n_('wiggleVibratoLargestSlow wiggleCircularLarge wiggleSawtooth windTightEmbouchure windMultiphonicsBlackStem brassFlutterTongue2 harpPedalRaised harpStringNoiseStem elecMicrophone elecHeadphones elecPlay elecLoop accdnRH3RanksBassoon analyticsHauptstimme csymMajorSeventh figbass6Raised functionDD fingering3 tuplet3 conductorBeat3Compound'),18,95)
row(2450,'Arrows, handbells and lines',n_('arrowBlackUp arrowWhiteRight arrowOpenDown arrowheadBlackUpRight handbellsMartellato handbellsGyro handbellsSwing guitarShake guitarStrumUp guitarHalfOpenPedal pluckedSnapPizzicatoAbove vocalMouthOpen vocalTongueClickStockhausen wiggleTrill wiggleArpeggiatoUp wiggleGlissando octaveBaselineA ottavaAlta quindicesimaAlta ventiduesimaAlta miscEyeglasses miscDoNotPhotocopy'),20,80)
im=im.resize((W//2*1,H//2*1),Image.BOX) if Q==2 else im
im.save(OUT); print(OUT,im.size)
