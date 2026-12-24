"""logos.py - brand and language logos: read from pictures (logos.pkl, see tracelogo.py) or drawn from memory.
Letters inside a logo are the family's own letters, fitted when the icon is made, because their widths differ from family to family."""
import os,pickle
from obj7 import *
from mods import SAME,frame,find
PIC=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logos.pkl'),'rb'))
def pic(g): return lambda solid: [Item('F',z,True,'k') for z in g]
for n,g in PIC.items(): B[n if n[:3]=='fa-' else 'lin_'+n[4:]]=pic(g)
def word(t,w,h,x=50,y=50,col='D',solid=True,turn=0):
    """a word in the family's letters, as large as the space w x h allows"""
    a=unary_union([inkof(q) for q in ic.draw(f'K t 50 50 50 {t}',True,LW)]); x0,y0,x1,y1=a.bounds; k=min(w/(x1-x0),h/(y1-y0))
    it=ic.draw(f'{col} t {x-((x0+x1)/2-50)*k:.2f} {y-((y0+y1)/2-50)*k:.2f} {50*k:.2f} {t}',solid,LW); return place(it,50,50,100,turn) if turn else it
inkof=ic.inkof
def mono(names,bg,*ws):
    """a shape and words on it: (word, width, height[, x, y[, style[, turn]]])"""
    def f(solid):
        o=ic.draw(bg,solid,LW)
        for z in ws: t,w,h,*r=z; x,y=(r[0],r[1]) if len(r)>1 else (50,50); o+=word(t,w,h,x,y,r[2] if len(r)>2 else 'D',solid,r[3] if len(r)>3 else 0)
        return o
    for n in names.split(','): B[n.strip()]=f
SQ='B R 5 5 90 90 10'; SQ0='B R 4 4 92 92 2'; CI='B c 50 50 46'; HX='B p 50 3 91 26.500 91 73.500 50 97 9 73.500 9 26.500'; HXO='L8 p 50 6 88 28 88 72 50 94 12 72 12 28'; CIO='L8 c 50 50 42'
SHI='B p 50 4 92 18 86 74 50 96 14 74 8 18'
def ps(P): return ' '.join(f'{x:.1f} {y:.1f}' for x,y in P)
def ngon(n,r,x=50,y=50,a=0): return ps([(x+r*math.sin(math.radians(a+360*i/n)),y-r*math.cos(math.radians(a+360*i/n))) for i in range(n)])
def star(n,r,q,x=50,y=50,a=0): return ps([(x+(r if i%2==0 else q)*math.sin(math.radians(a+180*i/n)),y-(r if i%2==0 else q)*math.cos(math.radians(a+180*i/n))) for i in range(2*n)])
def ringdots(n,R,r,st='K',x=50,y=50,a=0): return ';'.join(f'{st} c {x+R*math.sin(math.radians(a+360*i/n)):.1f} {y-R*math.cos(math.radians(a+360*i/n)):.1f} {r}' for i in range(n))
# ---- words and letters on a shape
for n,t in dict(aftereffects='Ae',illustrator='Ai',photoshop='Ps',premierepro='Pr',xd='Xd',dreamweaver='Dw',coldfusion='Cf').items(): mono('lg_'+n,SQ,(t,66,56))
for n,t in dict(clion='CL',datagrip='DG',goland='GO',intellij='I_J',phpstorm='PS',pycharm='PC',rider='RD',rubymine='RM',webstorm='WS',dataspell='DS',jetbrains='JB',qodana='QD').items(): mono('lg_'+n,SQ0+'; D7 l 18 82 50 82',(t,58,40,46,42))
for n,t in dict(javascript='JS',tsconfig='TS',livescript='LS',django='dj',minitab='M',ejs='<%',elixirscript='ex',reasonml='RE',rescript='RS',nim_='N',visualbasic='VB',pfsense='pf',scalingo='S',keras='K',fortran='F',maya='M',nativescript='N',vuestorefront='V',foundation='F',sdl='SDL',cu='CU',asm='ASM',aarch64='A64',corejs='core',discordjs='d.js',devto='DEV',spss='SPSS',uml_='UML',odata='OD',pddl='PD',wgt='W',jeet='jt',haml='haml',nunjucks='nj',slim_='slim',shotgrid='SG',sanity='S',mongoose_='m',tomcat_='tc').items(): mono('lg_'+n,SQ,(t,70,54))
for n,t in dict(expressjs='ex',cypressio='cy',mongoose='m',djangorest='rest',dotnetcore='.NET',ecto='e',canva='C',rspec_='r',rstudio='R',slim='S',swiper='S',workplace='W',zigbee='Z',nextjs='N',karatelabs='K',codeac='ca',jule='ju',lumx='lx',grpc_='g',framermotion_='m',gatling='g',uwsgi='uw',renpy="Ren'Py",insta_='i',terminal_='$',simpleicons='i',crystalc='c',cairo='ca',vyper_='v').items(): mono('lg_'+n,CI,(t,62,50))
for n,t in {'c':'C','cpp':'C++','csharp':'C#','nodewebkit':'NW','hugo':'H','nginx':'N','carbon':'C','xamarin':'X','embeddedc_':'C'}.items(): mono('lg_'+n,HX,(t,58 if len(t)>1 else 44,46 if len(t)<3 else 34))
for n,t in {'appleios':'iOS','awk':'awk','babel':'Babel','csv_':'CSV','d3js':'D3','dotnet':'.NET','ejs_':'<%','framework7':'F7','gcc':'GCC','grpc':'gRPC','k3s_':'k3s','knexjs':'Knex','knockout':'KO','latex':'LaTeX','lodash_':'lo','logogist':'Gist','logogithub':'GitHub','moz':'moz://a','nano':'nano','nhibernate':'NH','objectivec_':'C','openal':'AL','ory':'ory','pyscript':'Py','rspec':'RSpec','subversion_':'svn','trpc_':'tRPC','unix':'UNIX','wii':'Wii','p5js':'p5*','vala':'Vala','vertx':'vert.x','ada':'Ada','ubisoft_':'U','faunadb':'fa','fastify':'fa','junit':'JU5','currencytwd':'元','toml_':'T','yaml':'YAML','yml':'YML','zend':'Z','zig':'Z','spack_':'S','hulu':'hulu','mitril_':'O','qwik_':'Q'}.items(): mono('lg_'+n,'',(t,94,74,50,50,'K'))
mono('lg_wiiu','',('Wii',66,60,34,50,'K')); add2=lambda n,bg,*w: mono('lg_'+n,bg,*w)
mono('lg_wiiu','B R 68 24 30 38 4',('Wii',60,56,32,54,'K'),('U',18,24,83,43))
mono('lg_abtesting','B R 3 20 46 60 5; L6 R 54 23 42 54 4',('A',30,36,26,50),('B',28,36,75,50,'K'))
mono('lg_objectivec','L9 l 24 14 8 14 8 86 24 86; L9 l 76 14 92 14 92 86 76 86',('C',44,46,50,50,'K')); mono('lg_toml','L9 l 24 14 8 14 8 86 24 86; L9 l 76 14 92 14 92 86 76 86',('T',44,46,50,50,'K'))
mono('lg_lodash','L9 l 12 88 88 88',('lo',80,62,50,40,'K')); mono('lg_xaml','L9 l 26 16 6 50 26 84; L9 l 74 16 94 50 74 84',('X',40,44,50,50,'K'))
mono('lg_msdos','B p 4 12 60 4 96 16 96 84 40 96 4 84',('MS',50,30,46,33),('DOS',66,30,52,68)); mono('lg_nintendo','B R 2 30 96 40 20',('Nintendo',80,22))
mono('lg_mocha','@coffee 50 54 92; L5 q 34 22 28 14 34 4; L5 q 54 22 48 14 54 4'); mono('lg_mobx','L9 l 24 14 8 14 8 86 24 86; L9 l 76 14 92 14 92 86 76 86',('m',50,40,50,50,'K'))
mono('lg_embeddedc','@chip',('C',26,28,50,50,'K')); mono('lg_unifiedmodelinglanguage','B p 50 4 94 24 94 76 50 96 6 76 6 24; D5 l 8 25 50 44 92 25',('UML',60,28,50,66))
mono('lg_handlebars','K d M50 40 C58 26 74 26 80 40 C86 52 96 48 98 40 C100 62 82 72 66 68 C58 66 52 60 50 54 C48 60 42 66 34 68 C18 72 0 62 2 40 C4 48 14 52 20 40 C26 26 42 26 50 40 Z')
mono('lg_androidstudio','B d M30 28 A20 18 0 0 1 70 28 Z; D c 42 20 2.5; D c 58 20 2.5; L4 l 36 12 31 3; L4 l 64 12 69 3; L9 l 44 32 16 95; L9 l 56 32 84 95; L7 a 50 34 42 230 310')
for n,t in dict(access='A',excel='X',word='W',powerpoint='P',onenote='N',outlook='O',teams='T',sharepoint='S').items():
    bg={'outlook':'L6 p 36 26 96 26 96 78 36 78; L6 l 38 28 66 54 94 28','teams':'K c 78 24 10; K d M64 40 H96 V66 A16 16 0 0 1 64 76 Z; K c 48 16 11','sharepoint':'K c 58 30 24; K c 78 58 18; K c 56 78 15'}.get(n,'L6 R 34 8 60 84 4; L5 l 62 32 92 32; L5 l 62 50 92 50; L5 l 62 68 92 68')
    mono('lg_ms'+n,bg+'; HB R 4 26 48 48 5',(t,30,30,28,50))
add('\n'.join('lg_'+l.strip() for l in f'''
adonisjs: B d M50 8 Q58 8 63 18 L94 78 Q98 90 86 91 H14 Q2 90 6 78 L37 18 Q42 8 50 8 Z; D p 50 34 72 76 28 76
akka: K d M6 74 C18 44 34 20 48 16 C58 34 70 62 94 72 C82 88 62 82 48 70 C34 60 18 62 6 74 Z
alpinejs: B p 74 28 98 52 74 76 50 52; B p 26 28 74 76 26 76 2 52
anaconda: B c 50 50 46; D c 50 50 27; {ringdots(12,37,4,'D')}
angularjs: {SHI}; D8 l 28 74 50 20 72 74; D7 l 37 56 63 56
angularmaterial: {SHI}; D6 l 24 34 50 48 76 34; D6 l 24 50 50 64 76 50; D6 l 28 66 50 78 72 66
ansible: {CI}; D7 l 30 76 50 26 72 76 40 52
antdesign: L9 l 66 22 50 6 6 50 50 94 66 78; L9 l 76 32 94 50 76 68; K c 50 50 11
apacheairflow: {';'.join(place_ for place_ in [f'K d M50 50 L{50+44*math.cos(math.radians(a)):.1f} {50+44*math.sin(math.radians(a)):.1f} Q{50+50*math.cos(math.radians(a+34)):.1f} {50+50*math.sin(math.radians(a+34)):.1f} {50+20*math.cos(math.radians(a+58)):.1f} {50+20*math.sin(math.radians(a+58)):.1f} Z' for a in (10,100,190,280)])}
apachekafka: L6 l 34 24 34 76; L6 l 38 48 70 32; L6 l 38 52 70 68; B c 34 16 12; B c 34 50 15; B c 34 84 12; B c 74 30 12; B c 74 70 12
apachespark: L9 p {star(5,46,20,50,52,12)}
appcelerator: B p 50 6 92 92 50 70 8 92
applefinder: B R 5 8 90 84 6; D5 q 56 10 44 34 42 54 56 54 58 90; D6 l 28 28 28 40; D6 l 74 28 74 40; D6 q 22 62 48 76 78 62
appwrite: B c 40 42 34; D c 40 42 14; K R 40 58 54 18 2; K R 66 32 28 18 2
argdown: L10 l 4 84 30 16 56 84; L8 l 14 60 46 60; L9 l 78 16 78 72; K p 78 92 98 64 58 64
argocd: B d M50 6 C74 6 88 22 88 44 C88 56 82 64 78 70 L80 94 H68 V80 H60 V94 H40 V80 H32 V94 H20 L22 70 C18 64 12 56 12 44 C12 22 26 6 50 6 Z; D c 34 42 13; D c 66 42 13; K c 36 42 5; K c 64 42 5; D5 a 50 58 9 200 340
astro: K d M38 6 H62 L88 80 C76 74 64 71 50 71 C36 71 24 74 12 80 Z M50 26 L38 60 C46 58 54 58 62 60 Z; K d M34 78 C44 84 56 84 66 78 C68 88 60 90 50 100 C48 92 32 92 34 78 Z
axios: L9 l 8 88 50 10 92 88; L9 l 28 66 50 50 72 66; L9 l 50 50 50 90
azure: B p 36 8 62 8 34 90 4 90; B p 66 8 96 90 46 90 30 72 58 72 50 48
azuredevops: B p 4 36 18 18 56 2 56 14 92 22 92 76 74 92 40 80 40 94 18 66 76 74 76 28 16 38 16 64 4 60
backbonejs: L8 p 12 8 50 28 88 8 88 46 50 66 12 46; L8 p 12 54 50 34 88 54 88 92 50 72 12 92
ballerina: K p 14 6 44 22 44 48 14 34; K p 14 42 44 56 44 94 14 78; K p 86 6 56 22 56 48 86 34; K p 86 42 56 56 56 94 86 78
bamboo: L13 a 48 54 34 175 365; K p 50 12 50 56 84 34
bazel: B p 28 6 50 28 28 50 6 28; B p 72 6 94 28 72 50 50 28; B p 50 34 72 56 50 78 28 56; K p 6 36 25 55 25 76 6 57; K p 94 36 75 55 75 76 94 57; K p 28 64 47 83 47 98 28 80; K p 72 64 53 83 53 98 72 80
beats: {CI}; D c 48 60 15; D8 l 35 24 35 62; K c 48 60 5
blackmesa: L7 c 50 50 43; K d M12 62 H26 V46 H34 V36 H62 V46 H70 V62 H88 A40 40 0 0 1 12 62 Z
blazor: L9 a 50 58 34 60 330; K d M46 4 C52 14 90 34 86 64 C84 76 74 78 70 70 C76 42 52 28 46 4 Z; B c 52 60 14
blendersoftware: B c 62 58 32; D c 62 58 20; K c 62 58 10; L9 l 4 76 58 28; L9 l 14 40 60 40; L9 l 34 14 70 36
bower: B d M8 50 C10 24 32 10 54 14 C66 16 72 22 74 28 L94 34 L74 42 L96 50 L72 56 L84 66 L62 66 C56 84 30 90 18 76 C10 68 8 60 8 50 Z; D c 56 30 7; K c 56 30 3
browserstack: {CI}; D e 50 52 36 26; K c 50 52 19; D c 57 45 6
bulma: B p 22 32 50 4 80 34 60 52 86 74 50 97 14 70
bun: B e 50 54 45 37; D c 32 58 5; D c 68 58 5; D d M41 64 H59 A9 9 0 0 1 41 64 Z; D5 q 48 18 38 24 34 32
cakephp: B d M4 34 C4 14 96 14 96 34 C96 44 74 50 50 50 C26 50 4 44 4 34 Z; B d M4 44 C10 54 28 60 50 60 V88 C24 88 4 82 4 72 Z; B d M96 44 C90 54 76 58 60 59 V80 L96 70 Z
capacitor: L11 l 8 38 58 88; L11 l 38 8 92 62; L9 l 26 56 10 90; L9 l 66 36 92 10
cassandra: B d M4 58 C22 30 78 30 96 58 C78 86 22 86 4 58 Z; D c 50 58 17; K p {star(8,13,6,50,58)}; L5 l 18 34 8 16; L5 l 36 26 30 6; L5 l 52 24 52 4; L5 l 68 26 74 8; L5 l 84 36 94 20
chuck: L11 l 6 34 56 34; L11 l 6 66 56 66; L11 l 62 14 94 50 62 86
circleci: L13 a 50 50 38 -155 155; K c 50 50 13
clarity: L8 p 50 6 88 28 88 72 50 94 12 72 12 28; K p 50 26 70 38 50 50 30 38; K p 28 46 47 57 47 78 28 66; K p 72 46 53 57 53 78 72 66
clojure: L7 c 50 50 42; L7 q 40 28 50 30 52 48 60 70; L7 q 48 44 38 56 36 70; L5 a 50 50 30 110 200; L5 a 50 50 30 -60 30
cloudflareworkers: L11 l 36 6 10 50 36 94; L11 l 44 6 72 50 44 94; L11 l 64 6 90 50 64 94
cmake: B p 50 4 97 95 3 95; D5 l 50 4 58 62 95 95; D5 l 4 94 58 62; D5 l 44 60 40 95
codecov: B d M4 56 A46 48 0 0 1 96 56 C86 46 74 46 66 56 C56 46 44 46 34 56 C26 46 14 46 4 56 Z; L8 d M50 50 V82 A9 9 0 0 1 32 82
codeclimate: L12 l 4 78 34 40 62 74; L12 l 38 40 62 14 96 56
codeigniter: K d M44 2 C54 22 38 30 42 40 C46 48 54 44 54 36 C74 50 84 62 78 80 C74 92 64 98 54 98 C64 90 66 80 58 74 C58 82 50 84 50 76 C48 66 52 62 50 58 C40 66 34 82 44 98 C28 96 18 84 20 68 C24 44 50 34 44 2 Z
commonlisp: L6 c 50 50 43; K d M50 7 A43 43 0 0 1 50 93 A21.500 21.500 0 0 1 50 50 A21.500 21.500 0 0 0 50 7 Z; K c 50 28 6; W c 50 72 6
composer: B c 34 26 16; K d M14 28 C10 8 34 -2 48 10 C52 18 44 22 38 16 C30 14 24 20 24 34 Z; B d M4 94 C4 66 16 48 36 48 L62 60 L80 40 L88 48 L66 74 L52 68 V94 Z; L4 l 80 46 96 14
consul: L12 a 44 50 34 45 315; K c 44 50 12; K c 82 40 5; K c 82 58 5; K c 95 50 4; K c 95 30 4; K c 95 70 4
cordova: B p 50 3 90 32 82 94 66 94 65 82 35 82 34 94 18 94 10 32; D R 28 44 44 24 2; K R 36 48 5 14; K R 59 48 5 14
cosmosdb: E 🪐 86 48 52; K p {star(4,13,3,84,14)}; K p {star(4,9,2,12,88)}
couchbase: {CI}; D d M20 44 Q28 40 34 46 V56 H66 V46 Q72 40 80 44 V66 Q80 72 74 72 H26 Q20 72 20 66 Z
dlang: {SQ}; D d M20 24 H42 C66 24 78 38 78 52 C78 68 66 78 42 78 H20 Z M32 34 V68 H42 C58 68 66 62 66 52 C66 42 58 34 42 34 Z; D c 74 26 9; D c 54 20 5
denojs: {CI}; D d M30 78 L40 44 C38 30 66 26 72 42 C78 58 74 70 76 82 Q66 90 58 90 L52 66 Q44 66 44 58 Q36 58 40 44 L46 88 Q36 86 30 78 Z; K c 60 42 3.500
devicon: L10 l 30 22 6 50 30 78; L10 l 70 22 94 50 70 78; L9 l 60 12 40 88
dlna: L10 a 34 50 28 60 300; L10 d M34 50 H58 Q70 50 74 36 Q78 24 94 24; L10 d M58 50 Q70 50 74 64 Q78 76 94 76
doctrine: B d M14 50 C14 28 34 20 50 22 L36 4 H54 C74 14 90 32 90 58 C90 82 72 96 52 96 C30 96 14 74 14 50 Z; D c 48 62 12
dolby: B R 3 14 94 72 2; D d M12 24 H20 A24 26 0 0 1 20 76 H12 Z; D d M88 24 H80 A24 26 0 0 0 80 76 H88 Z
dynamodb: @database 40 50 96; @@flash 78 62 64
eclipse: B c 56 50 40; D6 l 18 38 96 38; D6 l 16 50 96 50; D6 l 18 62 96 62; K d M44 10 A42 42 0 0 0 44 90 A50 50 0 0 1 44 10 Z
elasticsearch: K d M14 32 A40 40 0 0 1 86 32 Z; K R 6 41 62 18 8; K d M14 68 H86 A40 40 0 0 1 14 68 Z
electron: L5.5 e 50 50 43 17; L5.5 e 50 50 43 17 60; L5.5 e 50 50 43 17 120; K c 50 50 7; K c 86 38 5; K c 26 90 5; K c 28 12 5
elixir: B d M56 3 C58 26 86 44 86 68 C86 88 70 97 52 97 C32 97 16 86 16 62 C16 38 40 24 56 3 Z; D5 q 34 52 30 66 38 78
elm: K p 4 10 46 52 4 94; K p 12 4 54 4 72 22 30 22; K p 62 4 96 4 96 38; K p 50 48 32 30 68 30; K p 77 27 96 46 77 65 58 46; K p 50 58 88 96 12 96; K p 96 56 96 90 79 73
emacs: {CI}; D7 q 66 22 38 24 34 38 48 44 36 54 32 68 48 74 62 70 60 80 44 82
emby: B p 50 3 97 50 50 97 3 50; D p 42 30 72 50 42 70
envoy: B p 50 4 74 17 74 44 50 57 26 44 26 17; B p 25 52 46 63 46 86 25 97 4 86 4 63; B p 75 52 96 63 96 86 75 97 54 86 54 63
eslint: L10 p {ngon(6,42,a=90)}; K p {ngon(6,24,a=90)}
fastapi: {CI}; D p 56 16 30 56 48 56 44 84 70 44 52 44
favicon: K p {star(5,48,20,50,54)}
feathersjs: L7 c 50 50 42; @feather 52 48 62
feedly: B d M42 10 Q50 2 58 10 L94 46 Q100 54 92 62 L76 80 Q70 86 62 86 H38 Q30 86 24 80 L8 62 Q0 54 6 46 Z; D8 l 26 54 50 30 56 36; D8 l 38 64 56 46 62 52; D8 l 50 74 58 66
firebase: B p 14 76 32 6 48 32 58 18 86 76 50 97; D5 l 15 75 47 32; D5 l 15 76 74 32
folder_npm: {FOLD}; D R 24 44 52 28; K R 32 52 9 20; K R 48 52 6 14; K R 60 52 9 20
folder_config: {FOLD}; @?cog 50 57 50
folder_github: {FOLD}; @?octoface 50 57 50
folder_gdrive: {FOLD}; D p 44 36 58 36 78 72 70 78 58 58 ; D p 40 42 48 54 36 76 22 76
framermotion: K p 18 4 82 4 82 36 50 36; K p 18 36 50 36 82 68 18 68; K p 18 68 50 68 50 100
fsharp: B p 4 50 46 8 46 32 28 50 46 68 46 92; B p 96 50 54 8 54 32 72 50 54 68 54 92; B p 34 50 46 38 46 62
gatsby: {CI}; D d M18 46 L54 82 C36 84 18 68 18 46 Z; D8 a 50 50 30 20 125; D7 l 58 52 82 52
gazebo: B p 50 4 92 26 50 48 8 26; L8 l 11 34 11 74 50 94 89 74 89 34; L8 l 50 54 50 92
ghost_: K R 8 10 84 14; K R 8 34 54 14; K R 70 34 22 14; K R 8 58 84 14; K R 8 82 40 14
gitbook: B p 4 44 50 18 96 44 50 70; K d M4 54 L50 80 L88 58 V66 L50 92 L4 66 Z
githubactions: L8 c 26 26 18; K p 21 17 37 26 21 35; L8 l 26 44 26 68 50 68; L8 l 44 26 60 26 76 26 76 50; B c 74 72 22; D7 l 63 72 71 80 86 64
gitpod: L13 l 62 10 18 34 18 70 50 88 82 70 82 46 50 62
gmail: L12 l 11 84 11 24 50 54 89 24 89 84
gnu: B d M34 30 C14 34 2 22 8 10 C12 18 22 20 32 16 Q50 8 68 16 C78 20 88 18 92 10 C98 22 86 34 66 30 L74 46 L64 50 C66 66 58 82 50 96 C42 82 34 66 36 50 L26 46 Z; D c 42 38 4; D c 58 38 4; D5 q 42 66 50 70 58 66
go: L9 a 38 50 20 40 340; L9 l 58 52 42 52; L9 c 76 50 17; L6 l 2 36 14 36; L6 l 0 50 10 50; L6 l 4 64 12 64
gopher: B d M20 16 Q50 -8 80 16 Q96 12 94 28 L86 34 V82 Q86 98 50 98 Q14 98 14 82 V34 L6 28 Q4 12 20 16 Z; D c 34 34 13; D c 66 34 13; K c 38 36 5; K c 62 36 5; D e 50 54 11 7; D R 45 60 10 10
godot: B d M12 40 L6 30 L18 18 L28 24 L34 8 L46 10 L48 20 H52 L54 10 L66 8 L72 24 L82 18 L94 30 L88 40 V74 C88 90 70 96 50 96 C30 96 12 90 12 74 Z; D c 30 52 11; D c 70 52 11; K c 31 53 6; K c 69 53 6; D R 46 48 8 16 3; D5 l 14 72 30 74 32 82 42 82 43 76 57 76 58 82 68 82 70 74 86 72
googleads: L22 l 50 14 86 78; L22 l 50 14 26 56; K c 18 78 13
googleanalytics: B R 68 6 24 88 11; B R 38 36 24 58 11; K c 19 82 12
googleassistant: K c 32 34 27; K c 76 52 14; K c 82 26 7; K c 72 84 12
googlecircles: L8 c 50 50 42; L8 c 50 50 22; K c 50 50 8
googlecirclescommunities: {CI}; D c 50 30 11; D c 32 60 11; D c 68 60 11
googlecirclesextended: L8 c 50 50 24; K c 50 50 8; {ringdots(8,43,5)}
googlecirclesgroup: B c 26 50 20; D c 26 50 8; B c 74 50 20; D c 74 50 8; L6 l 40 50 60 50
googleclassroom: B R 4 10 92 78 6; D c 50 38 9; D d M32 66 Q32 52 50 52 Q68 52 68 66 Z; D c 26 44 6; D c 74 44 6; D R 60 76 24 8
googlecloud: L12 d M30 80 A20 20 0 0 1 22 42 A29 29 0 0 1 76 36 A22 22 0 0 1 72 80 Z
googledownasaur: K p 48 6 88 6 88 34 70 34 70 40 82 40 82 46 64 46 64 54 72 54 72 62 64 62 64 72 58 78 58 94 50 94 50 82 40 82 40 94 32 94 32 80 22 72 14 64 8 54 8 38 14 38 14 48 24 54 36 48 44 42; W R 56 13 6 6
googleearth: {CI}; D7 q 8 40 34 30 60 44 94 32; D7 q 8 60 36 50 62 64 92 54; D6 q 18 80 42 72 62 82 78 82
googlefit: L11 d M50 88 L14 52 C2 38 10 14 30 14 C42 14 50 26 62 38; L11 d M50 88 L86 52 C98 38 90 14 70 14 C58 14 50 24 38 38
googleglass: L7 d M4 34 V58 Q4 70 18 70 H30 Q42 70 42 58 V46 Q50 38 58 46 V58 Q58 70 70 70 H82 Q96 70 96 58 V34; K R 2 20 40 16 3; L7 l 40 26 96 26 96 36
googlehangouts: B d M50 4 C76 4 92 20 92 44 C92 66 76 82 56 98 V82 C28 84 8 68 8 44 C8 20 24 4 50 4 Z; D p 26 32 44 32 44 50 36 60 28 60 32 50 26 50; D p 54 32 72 32 72 50 64 60 56 60 60 50 54 50
googlehome: L9 l 6 48 50 8 94 48; L9 d M18 42 V90 H82 V42; K c 50 60 13
googlekeep: B d M14 6 H64 L88 30 V88 Q88 94 82 94 H18 Q12 94 12 88 V12 Q12 6 18 6 Z; D c 50 46 15; D R 43 58 14 8; D R 43 70 14 5
googlelens: L10 l 8 34 8 18 18 8 34 8; L10 l 66 8 82 8 92 18 92 34; L10 l 8 66 8 82 18 92 40 92; K c 50 50 17; K c 78 78 8
googlemaps: B R 4 20 76 76 7; D6 l 6 84 74 30; D6 l 40 56 78 92; HB d M74 2 A24 24 0 0 1 98 26 C98 44 82 50 74 72 C66 50 50 44 50 26 A24 24 0 0 1 74 2 Z; D c 74 25 8
googlenearby: B p 50 3 97 50 50 97 3 50; D p 50 26 74 50 50 74 26 50; K p 50 38 62 50 50 62 38 50
googlepodcast: L9 l 50 6 50 12; L9 l 50 30 50 70; L9 l 50 88 50 94; L9 l 28 22 28 44; L9 l 28 62 28 68; L9 l 72 32 72 38; L9 l 72 56 72 78; L9 l 7 46 7 54; L9 l 93 46 93 54
googlespreadsheet: {FILE}; D R 27 44 46 38; K5 l 27 57 73 57; K5 l 27 69 73 69; K5 l 48 44 48 82
grafana: B p {star(11,48,38,50,50)}; D7 q 74 52 70 34 54 28 36 34 30 50 36 66 52 70 60 62 58 50 50 48
grails: B d M18 8 H82 C82 40 72 52 56 56 V78 C66 82 74 86 76 94 H24 C26 86 34 82 44 78 V56 C28 52 18 40 18 8 Z; D5 l 24 20 76 20
graphql: L5.5 p 50 10 86 30 86 70 50 90 14 70 14 30; L5.5 p 50 10 86 70 14 70; {ringdots(6,40.5,9)}
groovy: B p {star(5,48,26,50,52)}; D4 l 28 56 40 46; D c 50 52 9
hacklang: K p 6 8 28 8 28 38 6 60; K p 6 68 28 46 28 92 6 92; K p 94 92 72 92 72 62 94 40; K p 94 32 72 54 72 8 94 8; K p 32 58 68 22 68 42 32 78
haskell: K p 2 14 20 14 44 50 20 86 2 86 26 50; K p 28 14 46 14 95 86 77 86 62 63 46 86 28 86 52 50; K p 70 58 62 46 98 46 98 58; K p 58 40 50 28 98 28 98 40
haxe: B p 50 4 96 50 50 96 4 50; D7 l 27 27 73 73; D7 l 73 27 27 73
heroku: {SQ}; D7 d M32 20 V52 Q48 42 60 46 Q68 50 68 60 V80; D p 32 62 46 72 32 82; D7 q 68 20 66 28 58 36
hibernate: B p 28 6 50 42 28 78 6 42; B p 60 22 94 22 72 58 60 40; B p 56 52 72 78 60 96 34 82
humblebundle: K d M30 8 C10 20 6 60 18 84 L30 92 C22 74 24 62 30 52 H54 L48 84 L70 92 C92 78 94 40 82 16 L68 8 C78 26 76 38 70 44 H46 L52 14 Z
ifttt: K R 4 30 16 40; K p 28 30 64 30 64 44 44 44 44 70 28 70; K p 72 30 96 30 96 70 80 70
influxdb: B p 40 5 80 14 96 52 68 92 26 86 5 48; D5 l 40 7 28 50 66 90; D5 l 28 50 78 16; D5 l 8 48 28 50 92 54
insomnia: L8 c 50 50 42; B c 50 50 27; D c 60 40 9
ionic: L9 a 50 50 40 70 400; K c 50 50 18; K c 84 16 9
jaegertracing: @lg_gopher 46 60 80; HK R 18 18 56 9 3; K d M28 20 V2 H64 V20 Z; L6 c 82 74 12
jamstack: {CI}; D d M54 50 V16 A34 34 0 0 1 84 50 Z; D6 d M46 56 V82 A33 33 0 0 1 20 56 Z; D6 d M56 56 H82 A30 30 0 0 1 56 82 Z
jasmine: L6 c 50 50 43; {';'.join(f'K e {50+20*math.sin(math.radians(a)):.1f} {50-20*math.cos(math.radians(a)):.1f} 5.500 14 {a}' for a in range(0,360,60))}
jest: B p 50 6 66 34 96 24 78 66 22 66 4 24 34 34; K c 50 88 11; K c 20 84 9; K c 80 84 9; L5 l 50 60 50 80; L5 l 30 62 20 78; L5 l 70 62 80 78
jetpackcompose: {HX}; D p 50 24 72 37 72 63 50 76 28 63 28 37; K p 50 38 61 44 61 57 50 63 39 57 39 44
jinja: K d M2 10 Q50 22 98 10 L94 26 Q50 32 6 26 Z; K R 14 40 72 9; K p 24 28 35 28 33 94 20 94; K p 76 28 65 28 67 94 80 94; K R 46 28 8 14
jiraalign: L10 l 10 34 50 6 90 34; L10 l 10 62 50 34 90 62; L10 l 10 90 50 62 90 90
jquery: L8 q 22 16 8 40 18 74 50 92 84 82; L8 q 40 12 30 36 40 60 62 72 86 64; L8 q 60 8 54 26 62 42 76 48 92 42
jupyter: K d M14 42 A37 30 0 0 1 86 42 C68 30 32 30 14 42 Z; K d M14 58 A37 30 0 0 0 86 58 C68 70 32 70 14 58 Z; K c 14 12 6; K c 84 14 5; K c 20 90 7
k3os: B R 4 24 92 52 26; D6 l 26 36 26 64; D6 l 42 38 28 50 42 64; D6 l 56 38 72 38 64 48 72 54 68 64 56 64
k3s: B p 50 4 92 26 92 74 50 96 8 74 8 26; D p 50 22 70 32 50 42 30 32; D p 26 44 45 54 45 76 26 66; D p 74 44 55 54 55 76 74 66
k6: B p 34 40 48 50 68 10 98 92 2 92; D6 d M58 58 L50 70 M54 64 A9 9 0 1 1 50 70; D6 l 28 56 28 84; D6 l 40 64 29 74 40 84
karma: L10 l 24 8 24 92; L10 l 80 10 28 54 60 74; K p 58 56 94 92 50 92
kibana: B d M12 4 H88 L50 46 C38 40 26 38 12 40 Z; B d M12 48 C26 46 36 50 46 54 L12 92 Z; B d M54 60 C74 70 84 82 88 97 H18 Z
kodi: B p 36 4 60 28 36 52 12 28; B p 72 34 94 56 72 78 50 56; B p 40 58 58 76 38 96 20 78; K p 4 36 4 74 20 56
kotlin: B p 6 6 94 6 50 50 94 94 6 94; D5 l 8 92 90 8
ktor: B p 34 8 62 36 34 64 6 36; HB p 64 36 94 66 64 96 34 66
labview: B p 14 6 94 50 14 94; D6 q 24 50 34 30 46 50 56 68 66 50; D5 l 24 66 24 80; D5 l 17 73 31 73
lastpass: K c 16 50 10; K c 42 50 10; K c 68 50 10; K R 86 22 8 56 3
liquibase: B e 50 18 38 13; B d M12 28 C20 40 80 40 88 28 V44 C76 60 40 48 12 62 Z; B d M12 74 C40 58 76 70 88 54 V80 C80 98 20 98 12 82 Z
litecoin: {CI}; D d M42 20 H54 L49 44 L58 41 L56 50 L47 53 L44 66 H70 L68 76 H30 L34 57 L26 60 L28 50 L36 48 Z
logstash: B d M14 6 H38 V52 H86 V94 H54 C30 94 14 78 14 54 Z; D5 l 38 53 84 53; D5 l 16 54 38 54 54 92
lua: B c 42 58 38; D c 56 42 11; K c 86 14 11; L4 a 46 54 48 -36 26
makefile: B R 5 5 90 90 10; D8 l 22 74 22 28 50 58 78 28 78 74
mapbox: {CI}; D e 54 46 27 24 -45; K p {star(4,18,7,58,42)}; D p 18 82 24 62 38 76
materialdesign: {CI}; D R 27 23 46 46; K p 27 23 73 23 50 69; D5 c 50 50 41
materializecss: K d M4 66 C22 60 26 26 52 24 C74 22 76 48 96 42 C84 62 70 60 58 50 C40 40 34 72 4 66 Z; K d M18 80 C40 82 44 58 60 64 C70 70 80 70 90 60 C80 84 62 82 54 78 C42 72 36 84 18 80 Z
materialui: K p 4 20 36 38 68 20 68 58 36 76 25 70 57 52 57 40 36 52 15 40 15 58 4 52; K p 78 32 89 26 89 14 100 8 100 34 78 46; K p 68 64 36 82 47 88 100 58 100 46
matlab: B d M2 56 L30 42 C46 36 52 6 58 6 C68 6 78 56 98 82 L78 66 C66 84 58 94 50 94 C44 78 38 68 26 70 Z; D5 l 30 44 50 62 58 10
matplotlib: L6 c 50 50 43; L4 l 50 8 50 92; L4 l 8 50 92 50; K p 50 50 90 38 90 58; K p 50 50 62 20 72 26; K p 50 50 20 30 28 20; K p 50 50 42 78 58 80; L4 c 50 50 24
mdo: L7 R 4 18 92 64 7; L8 l 18 66 18 34 32 52 46 34 46 66; K p 72 72 56 50 66 50 66 32 78 32 78 50 88 50
meteor: {';'.join(f'L{w} l {a} {b} {c} {d}' for a,b,c,d,w in((8,8,84,84,8),(36,8,90,62,6),(8,36,62,90,6),(62,10,88,36,5),(10,62,36,88,5)))}
bing: B p 18 4 38 11 38 72 60 60 48 54 40 34 84 50 84 70 38 97 18 86
dynamics365: B p 12 6 60 24 60 48 32 60 32 32 12 24; B p 12 94 88 62 88 36 66 28 66 52 12 72
msoffice: B p 14 24 64 4 86 11 86 89 64 96 14 76 62 82 62 20 32 28 32 68 14 76
onedrive: B d M24 82 A20 20 0 0 1 18 44 A27 27 0 0 1 66 30 A24 24 0 0 1 80 82 Z; D5 l 20 46 62 68; D5 q 36 54 52 40 66 32
sqlserver: @database; D5 l 24 60 40 60; D5 l 48 60 74 60
vscode: B p 72 3 97 15 97 85 72 97 28 58 11 71 3 66 19 50 3 34 11 29 28 42; D p 72 30 46 50 72 70
windowsclassic: K d M10 20 Q28 8 46 18 L41 46 Q24 36 5 47 Z; K d M52 21 Q72 30 92 20 L86 48 Q68 58 46 48 Z; K d M4 53 Q22 42 40 52 L35 80 Q18 70 0 82 Z; K d M45 55 Q66 64 85 54 L80 82 Q60 92 40 82 Z
xboxmenu: L7 c 50 50 42; L7 l 30 36 70 36; L7 l 30 50 70 50; L7 l 30 64 70 64
xboxview: L7 c 50 50 42; L6 R 28 32 28 24 2; HB R 42 44 30 24 2
minecraft: B R 4 4 92 92 1; D R 20 24 22 22; D R 58 24 22 22; D p 42 46 58 46 58 56 70 56 70 82 58 82 58 72 42 72 42 82 30 82 30 56 42 56
mithril: L8 c 34 50 27; L8 c 66 50 27
moleculer: L7 l 50 50 50 16; L7 l 50 50 20 72; L7 l 50 50 80 72; B c 50 50 16; K c 50 14 11; K c 18 74 11; K c 82 74 11
mongodb: B d M50 2 C54 14 76 28 76 54 C76 74 62 82 54 88 L52 98 H48 L46 88 C38 82 24 74 24 54 C24 28 46 14 50 2 Z; D5 l 50 28 50 90
moodle: L11 d M18 82 V56 A15 15 0 0 1 48 56 V82; L11 d M48 56 A15 15 0 0 1 78 56 V82; K p 2 30 50 14 66 24 20 40; L4 l 6 32 6 56
mootools: L9 q 8 74 20 30 34 70 46 30 58 72 70 44 84 44 90 58 82 72 70 70
mysql: E 🐬
neo4j: L6 l 28 66 48 30; L6 l 60 28 78 58; L6 l 36 74 72 72; B c 54 20 16; B c 22 76 18; B c 84 70 12
netlify: B p 50 3 97 50 50 97 3 50; D5 l 26 28 72 74; D5 l 6 50 94 50; D5 l 64 18 38 86; D c 58 40 7; D c 46 50 7
networkx: L5 l 50 50 18 20; L5 l 50 50 84 24; L5 l 50 50 20 80; L5 l 50 50 80 80; L5 l 18 20 20 80; L5 l 84 24 80 80; L5 l 18 20 84 24; K c 50 50 13; K c 18 20 9; K c 84 24 9; K c 20 80 9; K c 80 80 9
ngrx: {SHI}; D7 q 66 32 46 26 32 44 40 66 58 70 68 56; D6 q 28 70 46 78 62 72
nim: B p 4 26 20 40 34 22 50 34 66 22 80 40 96 26 84 66 50 78 16 66; K d M14 72 L50 84 L86 72 Q76 92 50 92 Q24 92 14 72 Z
nimble: B p 4 12 20 24 34 8 50 20 66 8 80 24 96 12 86 48 50 58 14 48; B p 50 64 80 72 80 90 50 98 20 90 20 72
gameboy: B d M20 3 H80 Q85 3 85 8 V80 Q85 97 68 97 H20 Q15 97 15 92 V8 Q15 3 20 3 Z; D R 25 13 50 34 2; D7 l 34 58 34 78; D7 l 24 68 44 68; D c 72 62 5; D c 60 70 5
switch: B d M46 5 H26 A21 21 0 0 0 5 26 V74 A21 21 0 0 0 26 95 H46 Z; D c 26 32 8; B d M54 5 H74 A21 21 0 0 1 95 26 V74 A21 21 0 0 1 74 95 H54 Z; D c 74 56 8
nodemon: {HX}; K p 14 24 4 2 30 14; K p 86 24 96 2 70 14; D7 l 32 72 32 44 50 34 68 44 68 72
nomad: {HX}; D7 l 36 66 36 38 64 62 64 34
norg: L9 l 14 88 14 34 50 80 50 14; L9 l 50 80 86 34 86 88; K c 14 14 6; K c 86 14 6
nuget: B R 34 28 60 66 16; D c 50 46 8; D c 74 72 13; K c 18 14 12
numpy: B p 27 16 48 27 27 38 6 27; B p 73 16 94 27 73 38 52 27; K p 50 4 71 15 50 26 29 15; K p 6 34 25 44 25 66 47 78 47 96 6 74; K p 94 34 75 44 75 66 53 78 53 96 94 74; K p 32 48 50 74 68 48 68 60 50 86 32 60
nuxt: L10 l 58 80 94 80 66 30 40 80 4 80 36 22 52 50
oauth: L9 c 50 50 41; L8 l 32 72 50 26 68 72; L7 l 38 58 62 58
oci: L10 l 88 10 12 10 12 90 88 90; L10 l 66 34 36 34 36 66 66 66; K R 78 26 12 48
ohmyzsh: L10 l 12 20 60 20 14 80 62 80; L8 q 66 44 74 36 82 44 92 42
okta: L20 c 50 50 34
onepassword: B c 50 50 46; D c 50 50 33; K R 42 28 16 44 5; D c 50 50 5
openapi: B c 40 58 36; D c 40 58 14; {ringdots(8,36,5,'D',40,58)}; HK c 84 16 13; L7 l 56 42 78 20
opencl: L8 e 50 38 42 28; L7 a 56 38 13 45 315; K R 72 22 7 34; L6 l 72 54 86 54; L6 q 8 62 30 86 70 86 92 62
opencv: L12 a 50 26 17 130 410; L12 a 25 72 17 10 290; L12 a 75 72 17 -170 110
opengl: L7 e 50 34 44 22; L6 q 6 56 28 76 72 76 94 56; L7 l 26 44 40 44; L7 q 42 30 28 24 22 36 30 46 42 44 42 36; L7 l 56 22 56 46 72 46
openstack: B p 6 6 94 6 94 34 70 34 70 28 30 28 30 34 6 34; K R 6 42 24 16; K R 70 42 24 16; B p 6 94 94 94 94 66 70 66 70 72 30 72 30 66 6 66
oracle: L16 R 10 28 80 44 22
origin: B c 50 52 28; D c 50 52 11; K d M58 4 C42 10 40 20 44 30 L28 34 C26 18 38 4 58 4 Z; K d M42 98 C58 94 60 84 56 74 L72 70 C74 86 62 98 42 98 Z
packer: B p 18 4 56 24 56 82 18 62; B p 62 30 84 42 84 72 62 60
pandas: K R 24 6 13 36; K R 24 56 13 38; K R 63 6 13 36; K R 63 56 13 38; K R 44 4 13 18; K R 44 28 13 14; K R 44 48 13 18; K R 44 76 13 20
phalcon: K d M4 30 C30 36 48 30 58 14 C60 30 78 34 96 24 C86 44 70 48 58 46 C54 64 44 76 26 86 C38 70 40 58 38 48 C24 48 12 42 4 30 Z
photonengine: L8 a 50 50 40 30 330; L8 a 50 50 24 60 300; K c 50 50 9; L8 l 58 50 94 50
pipeline: L8 l 10 50 90 50; B c 14 50 12; B c 50 50 12; B c 86 50 12
plan: L7 R 8 8 84 84 6; L6 l 22 30 48 30; L6 l 34 50 70 50; L6 l 52 70 78 70
plex: K p 26 6 56 6 84 50 56 94 26 94 54 50
plotly: K R 8 36 12 58 5; K R 34 58 12 36 5; K R 60 36 12 58 5; K R 84 20 12 74 5; K c 14 14 7; K c 40 36 7; K c 40 14 7; K c 66 14 7; K c 90 6 5
pnpm: K R 6 6 26 26; K R 37 6 26 26; K R 68 6 26 26; K R 37 37 26 26; K R 68 37 26 26; L5 R 9 71 20 20; K R 37 68 26 26; K R 68 68 26 26
poetry: K d M8 8 H92 C92 56 56 92 8 92 Z; W6 l 8 92 92 8; W5 q 8 50 34 44 50 8
polygon_: L10 p 30 26 52 38 52 62 30 74 8 62 8 38; L10 p 70 26 92 38 92 62 70 74 48 62 48 38
polymer: L12 l 30 18 10 50 30 82 70 18 90 50 70 82
portainer: L7 l 44 4 44 60; L7 l 10 26 92 26; L5 l 12 24 44 6 90 24; L5 l 80 26 80 44; B R 14 62 72 32 3; B R 66 44 28 14; D5 l 32 66 32 92; D5 l 50 66 50 92; D5 l 68 66 68 92
postcss: L7 c 50 50 42; L6 p 50 14 82 70 18 70; L6 c 50 52 14
postman: {CI}; D c 62 28 11; D6 l 58 40 34 70 24 76; D6 l 52 48 76 56; D6 l 40 64 54 78
prettier: K R 6 8 40 9; K R 54 8 24 9; K R 6 26 20 9; K R 34 26 48 9; K R 6 44 56 9; K R 70 44 24 9; K R 6 62 30 9; K R 44 62 20 9; K R 6 80 48 9
prisma: B p 54 3 92 74 30 97 6 66; D5 l 54 4 34 94
processing: L10 a 62 34 26 -120 100; L10 l 30 6 30 94; L10 l 62 60 44 60; L9 l 8 40 30 66 8 94
prometheus: {CI}; D d M50 14 C54 28 72 34 72 52 Q72 60 66 64 H34 Q28 60 28 52 C28 42 34 40 36 32 L44 44 C48 36 46 26 50 14 Z; D R 26 69 48 6; D R 36 80 28 6
protractor: B d M4 72 A46 46 0 0 1 96 72 V84 H4 Z; D d M26 66 A24 24 0 0 1 74 66 Z; {';'.join(f'D4 l {50-44*math.cos(math.radians(a)):.1f} {72-44*math.sin(math.radians(a)):.1f} {50-36*math.cos(math.radians(a)):.1f} {72-36*math.sin(math.radians(a)):.1f}' for a in range(30,170,30))}
pug: B d M16 16 Q30 8 50 10 Q70 8 84 16 L92 44 L80 46 V66 Q74 92 50 92 Q26 92 20 66 V46 L8 44 Z; D c 34 42 8; D c 66 42 8; D d M34 60 Q50 50 66 60 V72 Q50 84 34 72 Z; K e 50 60 8 5; K5 l 50 64 50 74
pulsar: L7 l 4 56 26 56 36 20 52 88 64 40 72 56 96 56; L6 a 50 50 44 200 340
pulumi: {';'.join(f'K e {x} {y} 9 15 -30' for x,y in((20,28),(50,14),(80,28),(20,60),(50,46),(80,60),(50,80)))}
puppet: B R 10 4 40 34; D R 22 14 16 14; B R 10 62 40 34; D R 22 72 16 14; B R 54 33 36 34; D R 66 43 12 14; L6 l 48 34 58 40; L6 l 48 66 58 60
puppeteer: B R 10 34 80 40 4; D R 22 46 56 16; L6 l 28 6 50 26 72 6; L6 l 50 26 50 34; B R 10 80 80 14 3
purescript: L9 l 26 26 6 46 26 66; L9 l 74 34 94 54 74 74; L9 l 32 26 60 26; L9 l 38 50 64 50; L9 l 40 74 68 74
putty: B R 4 6 40 32 3; D R 10 12 28 18; B R 56 56 40 32 3; D R 62 62 28 18; K p 62 14 30 52 48 52 38 84 74 42 54 42
pypi: B p 26 10 48 20 48 42 26 52 4 42 4 20; B p 74 10 96 20 96 42 74 52 52 42 52 20; B p 50 48 72 58 72 82 50 94 28 82 28 58; D4 l 6 22 26 31 46 22; D4 l 54 22 74 31 94 22; D4 l 30 60 50 69 70 60
pytest: K R 6 10 88 10 3; K R 16 26 13 32 3; K R 36 26 13 64 3; K R 56 26 13 46 3; K R 74 26 13 24 3
pytorch: L11 d M50 8 L26 32 A34 34 0 1 0 74 34; K c 66 22 6
quarkus: {HX}; D p 50 20 64 28 50 36 36 28; D p 32 34 47 43 47 62 32 52; D p 68 34 53 43 53 62 68 52; D6 l 30 66 50 78 70 66
quasar: B c 50 50 20; {';'.join(f'K d M{50+24*math.cos(math.radians(a)):.1f} {50+24*math.sin(math.radians(a)):.1f} L{50+46*math.cos(math.radians(a)):.1f} {50+46*math.sin(math.radians(a)):.1f} Q{50+50*math.cos(math.radians(a+30)):.1f} {50+50*math.sin(math.radians(a+30)):.1f} {50+44*math.cos(math.radians(a+50)):.1f} {50+44*math.sin(math.radians(a+50)):.1f} L{50+26*math.cos(math.radians(a+38)):.1f} {50+26*math.sin(math.radians(a+38)):.1f} Z' for a in range(0,360,60))}; D c 50 50 8
qwik: {HX}; D p 58 18 32 54 48 54 42 82 68 44 52 44
rabbitmq: K p 8 8 24 8 26 38 44 38 46 8 62 8 62 38 88 38 92 44 92 92 8 92; W R 64 58 16 16
rails: K d M4 92 C6 48 30 14 72 10 V22 C48 30 40 60 42 92 Z; K R 78 12 12 5; {';'.join(f'K R {x} {y} 9 9' for x,y in((4,44),(16,22),(36,6)))}; K R 56 46 38 9; K R 56 64 38 9; K R 56 83 38 9
railway: {CI}; D6 l 8 40 74 40; D6 l 6 54 82 54; D6 q 10 68 50 68 70 60 92 62; D6 l 30 28 86 28
reactnavigation: L5.5 e 50 50 43 17; L5.5 e 50 50 43 17 60; L5.5 e 50 50 43 17 120; K p 50 34 62 62 50 56 38 62
reactrouter: L8 l 30 72 50 46 70 72; K c 50 24 14; K c 22 76 14; K c 50 76 9; K c 78 76 14
readonly: @lock
readthedocs: {BOOK}; D6 l 30 22 66 22; D6 l 30 36 66 36; D6 l 30 50 54 50
realm: {CI}; D7 q 12 34 36 26 56 44 90 34; D7 q 8 56 34 50 56 68 90 60; D6 q 22 80 40 74 60 84
redis: B p 50 3 97 20 50 38 3 20; B p 3 30 50 48 97 30 97 42 50 60 3 42; B p 3 54 50 72 97 54 97 68 50 86 3 68; D4 l 34 18 52 22; D c 66 18 4
redux: L8 a 50 36 27 150 390; L8 a 34 66 27 60 300; L8 a 66 66 27 -120 120; K c 62 48 8; K c 34 46 8; K c 48 74 8
replit: B R 14 4 38 28 5; B R 52 36 38 28 5; B R 14 68 38 28 5
requirejs: B p 28 6 50 17 50 40 28 51 6 40 6 17; B p 72 6 94 17 94 40 72 51 50 40 50 17; B p 50 50 72 61 72 84 50 95 28 84 28 61
rocksdb: B p 24 30 46 8 78 14 96 44 84 84 44 94 10 76 4 48; D5 l 25 31 48 40 44 92; D5 l 48 40 76 16; D5 l 48 40 94 46
rollup: B d M16 4 H60 C82 12 88 36 76 52 L94 96 H18 Q46 60 46 34 Q30 60 12 88 Z; D5 q 30 82 52 50 54 26
ros: {';'.join(f'K c {x} {y} 10' for x in(18,50,82) for y in(18,50,82))}
rubyrough: B p 30 8 70 8 96 36 50 94 4 36; D5 l 6 36 94 36; D5 l 30 10 36 36 50 90 64 36 70 10; D5 l 36 36 50 10 64 36
rxjs: K d M92 36 C90 14 66 2 42 8 C46 14 42 18 34 18 C14 26 6 46 10 66 C16 86 36 98 58 94 C44 90 38 80 42 68 C52 74 66 70 64 58 C74 60 90 54 92 36 Z; W c 68 28 5
sbt: K d M30 8 H88 V20 H22 Q24 13 30 8 Z; K R 10 30 78 12 5; K R 20 52 78 12 5; K d M12 74 H78 Q76 82 70 86 H12 Z
scala: K d M16 12 C40 10 70 8 84 2 V26 C70 34 40 34 16 38 Z; K d M16 42 C40 40 70 38 84 32 V56 C70 64 40 64 16 68 Z; K d M16 72 C40 70 70 68 84 62 V86 C70 94 40 94 16 98 Z
scheme: L7 c 50 50 42; L8 q 38 24 48 28 54 48 66 76; L8 l 51 44 34 76
scikitlearn: B e 64 44 34 26 -40; HB e 22 62 18 14 40
selenium: B R 5 5 90 90 6; D7 l 60 30 70 40 90 14; D6 q 46 42 32 38 24 48 34 58 44 66 34 76 18 72
sema: L9 d M4 70 C16 16 26 16 38 60 C44 84 54 84 62 60 C74 16 84 16 96 70
sentry: L8 l 12 88 22 88 ; L8 d M24 88 C24 74 16 66 8 64 L44 8 H54 L94 88 H74 C74 60 58 42 40 36; L8 d M52 88 C52 68 40 56 26 52
sequelize: B p 50 3 91 26 91 74 50 97 9 74 9 26; D p 50 18 68 28 50 38 32 28; D p 50 44 68 34 68 50 50 60 32 50 32 34; D p 50 66 68 56 68 72 50 82 32 72 32 56
smarty: @lightbulb
smashingmagazine: B R 14 14 72 72 14; D8 q 64 34 46 30 38 42 50 50 62 58 54 70 36 66
socketio: L8 c 50 50 42; K p 66 22 34 46 46 46; K p 34 78 66 54 54 54
solidity: K p 32 4 50 34 32 64 14 34; K p 32 4 68 4 86 34 50 34; K p 50 40 68 66 86 40; W4 l 32 5 50 34 84 34; K p 68 38 86 68 68 98 50 68; K p 14 68 50 68 68 98 32 98
solidjs: B d M20 12 C40 4 74 14 94 34 L80 48 C60 34 34 28 10 34 Z; B d M10 52 C34 46 62 54 80 68 L66 90 C46 78 24 72 4 74 Z
sonarqube: L9 d M8 14 C52 14 88 50 88 94; L9 d M8 38 C38 38 62 62 62 94; L9 d M8 64 C24 64 34 76 34 94
spack: B p 50 3 90 24 90 74 50 97 10 74 10 24; D5 l 10 24 50 46 90 24; D5 l 50 46 50 96; D6 l 22 46 36 54; D6 l 22 62 36 70
splunk: K p 22 8 82 42 82 58 22 92 22 74 64 50 22 26
spring: B d M88 6 C98 40 92 94 50 95 C22 95 6 76 6 52 C6 28 24 10 48 10 C66 10 78 16 88 6 Z; D6 q 22 76 50 74 76 56 82 28
sqldeveloper: @database 42 50 94; @@play 78 72 56
sqlite: B R 6 10 62 82 6; HK d M96 2 C76 10 60 34 54 60 L48 96 L58 74 C78 70 92 40 96 2 Z
stata: L7 l 12 14 88 14; L7 l 12 86 88 86; L7 d M74 30 H34 Q22 30 22 40 Q22 50 34 50 H66 Q78 50 78 60 Q78 70 66 70 H26
streamlit: B p 50 30 74 44 50 76 26 44; B p 2 30 40 38 24 80; B p 98 30 60 38 76 80; K R 24 84 52 8
stylelint: B p 20 6 46 34 40 62 6 40; B p 80 6 54 34 60 62 94 40; K p 50 40 62 74 50 96 38 74
stylus: L8 q 10 70 26 80 40 62 34 44 44 26 62 28 60 42 50 50 62 62 78 60 92 40
sublime: B p 14 30 86 8 86 34 14 56; B p 14 44 86 68 86 92 14 70
supabase: B p 56 2 56 38 92 38 44 98 44 62 8 62
swagger: {CI}; D7 q 36 26 26 30 30 44 20 50 30 56 26 70 36 74; D7 q 64 26 74 30 70 44 80 50 70 56 74 70 64 74; D c 40 50 4; D c 50 50 4; D c 60 50 4
tauri: L9 c 62 36 25; L9 c 38 64 25; K c 62 36 7; K c 38 64 7
teamviewer: {CI}; D p 14 50 32 34 32 44 68 44 68 34 86 50 68 66 68 56 32 56 32 66
tensorflow: K p 44 4 44 96 28 86 28 34 6 47 6 28; K p 50 4 94 28 94 46 66 32 66 46 82 55 82 72 66 63 66 86 50 96
terraform: K p 6 6 32 21 32 51 6 36; K p 37 24 63 39 63 69 37 54; K p 94 24 68 39 68 69 94 54; K p 37 60 63 75 63 98 37 88
threejs: L6 p 6 6 94 32 28 94; L6 l 50 19 17 50 61 63 50 19; L5 l 28 12 33 34 12 28; L5 l 72 26 77 48 56 41; L5 l 39 56 44 78 23 72; L5 l 33 34 56 41 39 56 33 34
titaniumsdk: B p 50 4 92 28 50 52 8 28; L9 l 8 50 50 74 92 50; L9 l 8 70 50 94 92 70
todo: B R 6 6 88 88 10; D9 l 26 52 43 69 74 32
towergit: K p 26 6 40 6 40 16 46 16 46 6 54 6 54 16 60 16 60 6 74 6 74 28 66 34 72 86 82 96 18 96 28 86 34 34 26 28; W R 43 40 14 18
traefik: @lg_gopher 50 60 82; L6 l 10 96 90 96; K p 28 4 72 4 80 20 20 20
travis: B c 50 50 45; D R 20 24 60 9 3; D c 36 46 6; D c 64 46 6; D d M24 66 Q34 54 50 60 Q66 54 76 66 Q64 76 50 68 Q36 76 24 66 Z
trpc: {HX}; D7 p 50 26 66 35 66 52 50 61 34 52 34 35; D7 l 50 60 50 78; D7 l 34 62 50 78 66 62
twig: K d M46 96 C44 70 34 62 20 58 C6 52 4 34 8 18 C26 22 42 34 44 54 C46 30 58 12 88 4 C94 34 80 52 58 58 C54 70 54 80 56 96 Z
ubisoft: L9 a 50 52 41 -100 190; L8 a 46 54 26 60 330; K c 46 58 9
v8: B d M4 24 L26 12 L50 60 L74 12 L96 24 L62 92 H38 Z; D c 50 74 8; D5 l 20 24 44 72; D5 l 80 24 56 72
vagrant: B p 6 14 24 6 40 14 40 24 50 48 60 24 60 14 76 6 94 14 94 28 64 96 36 96 6 28
vault: B p 4 8 96 8 50 96; {';'.join(f'D R {x} {y} 8 8' for x,y in((30,22),(46,22),(62,22),(38,38),(54,38),(46,54)))}
vercel: K p 50 8 98 90 2 90
vite: B p 4 14 48 6 58 6 96 14 50 97; HK p 66 2 40 8 38 40 50 37 47 58 56 55 52 82 74 44 60 46 64 28 54 30
vitess: B p 4 10 30 10 50 54 70 10 96 10 58 92 42 92; K p 42 10 58 10 50 28
vitest: K p 58 2 26 54 46 54 42 98 76 42 56 42; L8 l 6 60 26 84; L8 l 74 80 94 50
vitruvian: L4.500 c 50 54 42; L4.500 R 14 12 72 74; K c 50 22 7; L7 l 50 32 50 60; L6 l 16 38 84 38; L6 l 22 26 50 38 78 26; L6 l 50 58 42 92; L6 l 50 58 58 92; L6 l 50 58 26 86; L6 l 50 58 74 86
vlang: K p 3 10 28 7 46 60 42 92; K p 97 10 72 7 38 92 58 92
vlc: B p 42 4 58 4 80 78 20 78; D p 37 24 63 24 67 38 33 38; D p 29 52 71 52 75 66 25 66; K d M6 76 H16 L20 86 H80 L84 76 H94 V92 Q94 97 88 97 H12 Q6 97 6 92 Z
vsphere: {CI}; D7 l 20 42 34 70 46 42; D7 l 54 70 54 44 68 58 80 44 80 70
vuetify: B p 4 12 46 12 50 24 62 52 50 92; K p 54 12 96 12 68 62 56 34
vyper: K p 50 30 66 58 50 86 34 58; K p 16 14 32 42 24 56 4 22; K p 84 14 68 42 76 56 96 22; K p 36 6 64 6 50 28
wasm: K d M4 6 H38 A12 12 0 0 0 62 6 H96 V96 H4 Z; W6 l 14 60 22 84 31 62 40 84 48 60; W6 l 54 84 68 60 82 84
weblate: L8 a 34 50 26 20 340; L8 a 66 50 26 -160 160
webpack: L6 p 50 5 91 28 91 72 50 95 9 72 9 28; B p 50 28 70 39 70 61 50 72 30 61 30 39; L5 l 50 6 50 28; L5 l 10 70 30 60; L5 l 90 70 70 60; D4 l 31 40 50 50 69 40; D4 l 50 50 50 70
webrtc: B c 28 32 21; B c 72 32 21; B c 82 60 16; B c 18 60 16; B c 50 70 22; HK c 50 46 22; W c 40 46 4; W c 50 46 4; W c 60 46 4
windows11: K R 5 5 42 42 2; K R 53 5 42 42 2; K R 5 53 42 42 2; K R 53 53 42 42 2
woocommerce: B d M14 16 H86 Q98 16 98 30 V60 Q98 74 86 74 H62 L68 92 L46 74 H14 Q2 74 2 60 V30 Q2 16 14 16 Z; D5 l 10 32 18 60 28 38 36 60 42 30; D6 e 58 46 9 14; D6 e 82 46 9 14
xcode: L8 l 26 88 62 24; L8 l 42 24 76 88; L8 l 12 68 88 68; HK p 56 4 92 22 86 34 72 28 48 74 38 68 62 24 50 16
yii: K d M4 24 C22 20 38 32 42 56 C30 58 10 48 4 24 Z; K d M40 4 C58 16 64 38 52 58 C38 44 34 22 40 4 Z; K d M94 16 C98 44 80 60 56 62 C56 44 72 24 94 16 Z; K d M46 62 L58 64 L54 98 H44 Z
youtubetv: L7 R 5 14 90 60 8; K p 40 28 66 44 40 60; L7 l 28 88 72 88
youtubegaming: B d M6 32 L28 20 L50 32 L72 20 L94 32 V64 L50 90 L6 64 Z; D7 l 28 40 28 60; D7 l 18 50 38 50; D c 70 42 5; D c 78 56 5
youtubestudio: {HX}; D c 50 50 26; K p 42 36 64 50 42 64
youtubesubscription: K R 24 6 52 8 3; K R 14 22 72 8 3; B R 5 38 90 56 6; D p 42 50 66 66 42 82
yugabytedb: B c 50 50 46; D9 l 28 26 50 52 74 26; D9 l 50 52 44 82
yunohost: L9 l 12 8 34 40 56 8; L9 l 34 40 34 62; L9 q 58 50 60 70 74 70 80 50 80 72 92 72; L7 q 14 80 34 92 54 82
zwave: L8 c 50 50 42; L8 l 32 36 62 36 36 66 68 66; L6 a 60 40 26 -10 80
appleicloud: @cloud_outline
youtubeplay: B R 3 16 94 68 18; D p 40 34 68 50 40 66
timecop: @clock_outline
deprecationcop: @shield_star
terminalpenguin: B R 3 8 94 84 6; D6 l 14 26 26 38 14 50; D6 l 32 54 46 54; @?lin_tux 72 56 46
terminalubuntu: B R 3 8 94 84 6; D6 l 14 26 26 38 14 50; D6 l 32 54 46 54; @?fa-ubuntu 72 56 44
terminaldebian: B R 3 8 94 84 6; D6 l 14 26 26 38 14 50; D6 l 32 54 46 54; @?fa-debian 72 56 46
meanpath: B R 5 5 90 90 10; D7 d M20 66 V40 Q20 32 28 32 Q36 32 36 40 V66 M36 40 Q36 32 44 32 Q52 32 52 40 V66 M64 82 V32 H72 Q82 32 82 48 Q82 64 72 64 H64
'''.strip().split('\n') if l.strip()))

# ---- which logo a name stands for
import json,re
NAMESALL=[b for a,b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nerd.json')))]
_z=lambda x:x.replace('_','')
FA={_z(n[3:]):n for n in PIC if n[:3]=='fa-'}; LIN={_z(n[4:]):'lin_'+n[4:] for n in PIC if n[:3]!='fa-'}; LG={_z(n[3:]):n for n in B if n[:3]=='lg_'}
OTHER={}
def also(t):
    for z in t.split(): a,b=z.split('='); OTHER[a]=b
also("""dart=fa-dart_lang r=fa-r_project languager=fa-r_project weibo=fa-weibo sinaweibo=fa-weibo wechat=fa-weixin wikipedia=fa-wikipedia_w sonyplaystation=fa-playstation quoracircle=lg_quoracircle quorasquare=lg_quorasquare unreal=fa-unreal_engine retweet=retweet
 markgithub=fa-github gitignore=fa-git_alt npmignored=fa-npm yc=fa-y_combinator ycsquare=lg_ycsquare linkedinsquare=fa-square_linkedin facebookofficial=fa-square_facebook googleplusofficial=fa-google_plus tripadvisor=lg_tripadvisor ge=fa-empire s15=bath tacos=lg_taco
 ie=fa-internet_explorer tailwind=fa-tailwind_css nix=lin_nixos opensourceinitiative=fa-osi applesafari=fa-safari languagejavascript=lg_javascript languagego=lg_go languagehaskell=lg_haskell languagekotlin=lg_kotlin languagelua=lg_lua languagec=lg_c languagecpp=lg_cpp languagecsharp=lg_csharp languagefortran=lg_fortran languagexaml=lg_xaml
 languagerubyonrails=lg_rails languagemarkdownoutline=lg_markdownoutline applekeyboardcommand=lg_command applekeyboardcontrol=lg_control applekeyboardoption=lg_option applekeyboardshift=lg_shift androidmessages=message_text antdesign=lg_antdesign apache=feather batterybluetoothvariant=battery_bluetooth bicep=lg_bicep bloggercircle=lg_bloggercircle bloggersquare=lg_bloggersquare
 clang=lg_c clojurealt=lg_clojure clojurescript=lg_clojure cplusplus=lg_cpp cl=lg_c coffeescript=coffee config=cog couchdb=sofa crystalembedded=lin_crystal csv=table_large db=database ceylon=lg_elephant dbeaver=lg_beaver default=file dotnetcore=lg_dotnetcore dropwizard=wizard_hat editorconfig=lg_mouse electronframework=lg_electron error=alert_circle express=lg_expressjs
 facebookgaming=lg_fbgaming facebookworkplace=lg_workplace fennel=lg_fennel folderoct=lg_folder_github foldergoogledrive=lg_folder_gdrive font=format_font githubcodespaces=codespaces go2=lg_gopher googlecardboard=virtual_reality googlecontroller=gamepad_variant googlemybusiness=storefront googlestreetview=google_street_view_ googletranslate=translate googlecontrolleroff=lg_controlleroff
 gradle=lg_elephant hadoop=lg_elephant ghostsmall=lg_ghost_ happenings=calendar_star hardhat=hard_hat harvester=lg_tractor helm=lg_wheel hex=hexagon_outline homebrew=beer html=fa-html5 ignored=eye_off info=information jabber=fa-xmpp jade=lg_pug javascriptalt=lg_javascript javascriptbadge=lg_javascript jekyllsmall=test_tube k3os=lg_k3os karatelabs=lg_karate karma=lg_karma krakenjsbadge=lg_octopus
 liquid=water livewire=lg_jellyfish llvm=lg_dragon lumen=lightbulb mariadb=lg_seal maven=feather metorfull=lg_meteor meteorfull=lg_meteor microsoftaccess=lg_msaccess microsoftexcel=lg_msexcel microsoftword=lg_msword microsoftpowerpoint=lg_mspowerpoint microsoftonenote=lg_msonenote microsoftoutlook=lg_msoutlook microsoftteams=lg_msteams microsoftsharepoint=lg_mssharepoint
 microsoftazure=lg_azure microsoftazuredevops=lg_azuredevops microsoftbing=lg_bing microsoftdynamics365=lg_dynamics365 microsoftoffice=lg_msoffice microsoftonedrive=lg_onedrive microsoftsqlserver=lg_sqlserver microsoftvisualstudiocode=lg_vscode microsoftwindowsclassic=lg_windowsclassic microsoftxboxcontroller=controller_classic microsoftxboxcontrolleroff=lg_xcoff
 microsoftxboxcontrollerbatteryalert=lg_xb_alert microsoftxboxcontrollerbatterycharging=lg_xb_charging microsoftxboxcontrollerbatteryempty=lg_xb_empty microsoftxboxcontrollerbatteryfull=lg_xb_full microsoftxboxcontrollerbatterylow=lg_xb_low microsoftxboxcontrollerbatterymedium=lg_xb_medium microsoftxboxcontrollerbatteryunknown=lg_xb_unknown microsoftxboxcontrollermenu=lg_xboxmenu microsoftxboxcontrollerview=lg_xboxview
 mootoolsbadge=lg_mootools mozilla=lg_moz nestjs=lg_cat newfile=file_plus nintendoswitch=lg_switch nintendogameboy=lg_gameboy nintendowii=lg_wii nintendowiiu=lg_wiiu nuxtjs=lg_nuxt ocaml=lg_camel opentelemetry=telescope orgmode=lg_unicorn pdf=file_pdf perl=lg_dromedary phoenix=fa-phoenix_framework platformio=lg_alien playarrow=play playwright=lg_masks podman=lg_seal polygon=lg_polygon_
 powershell=terminal_powershell professionalhexagon=lg_pro prolog=lg_owl qqchat=lg_penguin rancher=lg_cow reach=lg_reach reactbootstrap=lg_reactbootstrap rollupjs=lg_rollup rubyonrails=lg_rails search=magnify shell=console_line skypebusiness=fa-skype spyder=lg_web svn=lg_svn subversion=lg_svn terminal=console_line terminallinux=lg_terminalpenguin thealgorithms=lg_algo threedsmax=lg_threedsmax tomcat=lg_cat
 tortoisegit=lg_turtle traefikmesh=lg_traefik traefikproxy=lg_traefik vitejs=lg_vite vue=fa-vuejs wat=lg_wasm word=lg_msword xls=lg_msexcel youtubegaming=lg_youtubegaming zip=file_zip photonengine=lg_photonengine audio=volume_high checkboxunchecked=checkbox_blank_outline codesearch=codescan appletv=apple git=fa-git_alt insta=fa-instagram java=fa-java d=lg_dlang dlang=lg_dlang androidstudio=lg_androidstudio
 jaegertracing=lg_jaegertracing blender=lg_blendersoftware netflix=lg_netflix bsl=lg_onec cake=cake_variant flask=flask json=code_json mustache=lg_handlebars rect=lg_rect ssh=console_network xml=xml checkbox=checkbox_marked image=image license=license lock=lock notebook=notebook project=lg_project settings=cog svg=svg video=video text=text database=database cucumber=lg_cucumber filezilla=lg_filezilla home=home folderopen=folder_open foldergitbranch=lg_folder_branch bash=console ruby=ruby azuresqldatabase=lg_sqlserver sqlalchemy=lg_sqlalchemy sequelize=lg_sequelize branch=lg_branch lego=lego feedly=lg_feedly gog=lg_gog""")
pics('lg_elephant=🐘 lg_beaver=🦫 lg_mouse=🐁 lg_fennel=🌿 lg_tractor=🚜 lg_wheel=☸ lg_karate=🥋 lg_octopus=🐙 lg_jellyfish=🪼 lg_dragon=🐉 lg_seal=🦭 lg_cat=🐱 lg_camel=🐫 lg_dromedary=🐪 lg_unicorn=🦄 lg_alien=👽 lg_masks=🎭 lg_owl=🦉 lg_penguin=🐧 lg_cow=🐄 lg_turtle=🐢 lg_taco=🌮 lg_bicep=💪 lg_cucumber=🥒 lg_web=🕸 lg_apl=⍋ lg_command=⌘ lg_option=⌥ lg_shift=⇧')
add("""
lg_control: L9 l 18 58 50 26 82 58
lg_tripadvisor: L6 c 27 56 21; L6 c 73 56 21; K c 27 56 9; K c 73 56 9; L7 q 6 32 30 24 50 22 70 24 94 32; K p 42 76 58 76 50 88
lg_xcoff: @off_controller_classic
lg_controlleroff: @off_gamepad_variant
lg_markdownoutline: L7 R 3 20 94 60 7; L8 l 18 66 18 36 32 52 46 36 46 66; L8 l 70 34 70 62; L8 l 57 52 70 66 83 52
lg_branch: L9 l 30 6 30 94; L9 d M74 34 V42 Q74 58 54 60 Q30 62 30 78; B c 30 14 11; B c 30 86 11; B c 74 26 11
""")
for k,v in dict(alert='sg_alert',charging='sg_flash',unknown='sg_question').items(): add(f'lg_xb_{k}: @controller_classic 50 36 90; @@{v} 50 80 38')
for k,v in dict(empty=0,low=14,medium=26,full=40).items(): add(f'lg_xb_{k}: @controller_classic 50 34 86; L5 R 24 74 48 22 2; K R 73 80 5 10'+(f'; K R 28 78 {v} 14' if v else ''))
B['lg_quoracircle']=lambda s: frame('circle','fa-quora',True,.56); B['lg_quorasquare']=lambda s: frame('square','fa-quora',True,.62); B['lg_ycsquare']=lambda s: frame('square','fa-y_combinator',True,.62)
B['lg_bloggercircle']=lambda s: frame('circle','fa-blogger_b',True,.56); B['lg_bloggersquare']=lambda s: frame('square','fa-blogger_b',True,.62); B['lg_fbgaming']=lambda s: frame('square','gamepad_variant',True,.66)
mono('lg_pro',HX,('PRO',62,26)); mono('lg_reach','',('Reach',94,40,50,50,'K')); mono('lg_reactbootstrap','L7 p 26 8 74 8 88 50 74 92 26 92 12 50',('B',30,48,50,50,'K')); mono('lg_algo','L9 l 24 14 8 14 8 86 24 86; L9 l 76 14 92 14 92 86 76 86',('TA',58,40,50,50,'K'))
mono('lg_threedsmax',SQ,('3',50,64)); mono('lg_svn','K d M4 40 C20 14 62 6 96 12 C66 16 34 24 4 40 Z; K d M96 60 C80 86 38 94 4 88 C34 84 66 76 96 60 Z',('svn',76,28,50,50,'K')); mono('lg_sqlalchemy','B R 3 24 94 52 6',('SQLA',80,30)); mono('lg_gog','B R 4 4 92 92 12',('GOG',74,40)); mono('lg_iobroker','L8 a 50 50 42 -60 240',('io',46,50,50,50,'K')); mono('lg_onec','',('1C',94,70,50,50,'K')); mono('lg_filezilla',SQ,('Fz',64,54)); add(f'''
lg_rect: L8 R 8 22 84 56 4
lg_folder_branch: {FOLD}; @?source_branch 50 57 46
lg_netflix: K p 20 4 40 4 40 96 20 93; K p 60 4 80 4 80 93 60 96; HK p 20 4 40 4 80 93 60 97
lg_project: L7 R 8 8 84 84 6; K R 22 22 13 50 2; K R 44 22 13 30 2; K R 66 22 13 40 2
''')
LG={_z(n[3:]):n for n in B if n[:3]=='lg_'}
def logo(full):
    """the drawing that a full name stands for, or None"""
    p,n=full.split('-',1); base=re.sub(r'_(small|badge|full|alt|icon|inverted)$','',n); short=re.sub(r'^(language_|microsoft_|nintendo_|google_|git_|apple_)','',n)
    for q in (n,base,short):
        q=_z(q)
        for T in (OTHER,LIN if p=='linux' else FA,FA,LG,LIN):
            if q in T: return T[q]
    return None
