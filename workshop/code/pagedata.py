"""pagedata.py - facts the page needs: blocks, names, where each drawing came from, sample texts."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,gzip,base64,pickle,re
from collections import Counter
from ucd import *
O='/home/claude/w/out/'; P='/home/claude/w/page/'
from where import table; W,_=table(); core=pickle.load(open(O+'lgc_W.pkl','rb'))
seal=json.load(open(O+'seal_how.json')); jur={int(k):v for k,v in json.load(open(O+'jur_how.json')).items()}; egy={int(k):v for k,v in json.load(open(O+'egy_how.json')).items()}
geo=json.load(open(O+'geo_kind.json')); shand=set(json.load(open(O+'seal_hand.json')))
SRC=['drawn by hand for this font','built from hand-drawn letters','drawn by rule','Noto','GlyphWiki','original Hangul design','Kaiyuan Small Seal','assembled from seal parts','New Gardiner','Aegyptus','Fairfax HD','Bravura','SIL fonts','Unifont pixels','composed or drawn for this font','blank by definition',"David Corbett's Duployan program"]
REDRAWN=set(json.load(open(O+'redrawn1510.json')))      # signs of music and three others that were drawn anew, stroke by stroke, for version 1.510
def src(c):
    if c in REDRAWN: return 0
    if c not in W or c in(0x13441,0x13442): return 15
    s,k=W[c]
    if c==0x20: return 15
    if s=="core":
        z=core['G'][k][2]; return 0 if z in('drawn','mark') else 1 if z in('composed','derived') else 15 if z=='space' else (10 if c in FXL else 3)
    if s=='proc': return 15 if c==0x2800 else 2
    if s=='xkhi': return 4 if c in(0x18CD6,0x18CD7,0x18CD8,0x18CD9,0x18CDA,0x18CFF) else 3
    if s in('han','sini','kana'): return 4
    if s in('hangul','jamo'): return 5
    if s=='sealx': return 7 if str(c) in seal else 6
    if s=='xegy': return 8 if egy[c].startswith('New') else 9 if egy[c].startswith('Aeg') else 14
    if s=='xjur': return 13 if jur[c]=='Unifont' else 4
    if s=='xcomp': return 14
    if s=='xMusic': return 11
    if s in('xScheh','xKirat','xBeria'): return 12
    if s in('xfLeg','xfSym','xfChess'): return 10
    if s=='xgw': return 4
    if s=='Shorthand': return 16
    if s=='xgeo': return {'sign':0,'line':2,'letter':12,'people':3}.get(geo[str(c)],10)
    if s=='xpx': return 13
    return 3
from store import skb
FXL=set(skb('xfLet'))
S={c:src(c) for c in GRAPHIC}; cnt=Counter(SRC[v] for v in S.values()); json.dump(cnt,open(O+'sources.json','w'),indent=1); print(cnt)
PRIV={int(k,16):v for k,v in json.load(open('/home/claude/w/pua/names.json',encoding='utf8')).items()}; SRC.append('private use'); S.update({c:len(SRC)-1 for c in PRIV}); PCS=sorted(PRIV)      # characters outside Unicode: name, set, whether it is an accent
import csv
with open('/home/claude/w/docs/coverage-by-character.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(['code point','character','name','category','block','drawing comes from','detail','finished drawing compared with'])
    from witness import KIND; wit=json.load(open(O+'witness.json'))       # written by witness.py from the results of the comparing scripts
    for c in GRAPHIC:
        d=('drawn stroke by stroke' if c in REDRAWN else None) or seal.get(str(c)) or ('Kaiyuan seal, damaged part drawn again' if c in shand else None) or {'sign':'drawn stroke by stroke','line':'cell geometry','block':'Fairfax HD outline, painted whole','sprite':'Fairfax HD outline, painted whole','letter':'Scheherazade New, dots set apart','people':'Noto Emoji, hair and beards drawn here'}.get(geo.get(str(c))) or jur.get(c) or egy.get(c) or (W[c][0] if c in W else ''); w.writerow(['U+%04X'%c,chr(c),NAME[c],CAT[c],block(c),SRC[S[c]],d,KIND[wit[str(c)]]])
runs=[]
for c in list(GRAPHIC)+PCS:
    if runs and runs[-1][1]==c-1 and runs[-1][2]==S[c]: runs[-1][1]=c
    else: runs.append([c,c,S[c]])
B=[]
for c in GRAPHIC:
    b=block(c)
    if not B or B[-1][0]!=b: B.append([b,[]])
    r=B[-1][1]
    if r and r[-1][1]==c-1: r[-1][1]=c
    else: r.append([c,c])
PB={}
for c in PCS:
    r=PB.setdefault(PRIV[c][1],[])
    if r and r[-1][1]==c-1: r[-1][1]=c
    else: r.append([c,c])
B+=[['Private use: '+b,r] for b,r in PB.items()]
ALG=('CJK Ideograph','Hangul Syllable','Tangut Ideograph','Seal Character','Jurchen Character','Khitan Small Script Character')
T=[];last=-2
for c in GRAPHIC:
    n=NAME[c]
    if n.startswith(ALG) or n.startswith('<') or re.search(r'-[0-9A-F]{4,5}$',n): continue
    if c!=last+1: T.append('@%X'%c)
    T.append(n); last=c
for c in PCS:
    if c!=last+1: T.append('@%X'%c)
    T.append(PRIV[c][0]); last=c
mk=[]; 
for c in GRAPHIC:
    if CAT[c] in('Mn','Me'):
        if mk and mk[-1][1]==c-1: mk[-1][1]=c
        else: mk.append([c,c])
for c in PCS:
    if PRIV[c][2]:
        if mk[-1][1]==c-1: mk[-1][1]=c
        else: mk.append([c,c])
raw=json.dumps({'names':'\n'.join(T),'src':runs},separators=(',',':')).encode(); z=base64.b64encode(gzip.compress(raw,9,mtime=0)).decode(); print('names',len(T),len(raw),len(z))
old=[("Middle English","enm","Sumwhyle wyth wormeȝ he werreȝ, and with wolues als, sumwhyle wyth wodwos, þat woned in þe knarreȝ","Sir Gawain and the Green Knight, lines 720 to 721, where the wodwos live"),
("Early Middle English","enm","Nu, broþerr Wallterr, broþerr min affterr þe flæshess kinde","Orm to his brother, opening the Ormulum, doubled consonants and all"),
("Old English runes","ang-Runr","ᛣᚱᛁᛋᛏ ᚹᚫᛋ ᚩᚾ ᚱᚩᛞᛁ","The Ruthwell Cross: Christ was on the cross"),
("Old English","ang","Hwæt! Wē Gār-Dena in gēar-dagum, þēod-cyninga, þrym gefrūnon","Beowulf, opening"),
("Proto-Norse","und-Runr","ᛖᚲ ᚺᛚᛖᚹᚨᚷᚨᛊᛏᛁᛉ ᚺᛟᛚᛏᛁᛃᚨᛉ ᚺᛟᚱᚾᚨ ᛏᚨᚹᛁᛞᛟ","The golden horn of Gallehus, about 400: I, Hlewagastiz, of the wood or Holt’s son, made the horn"),
("Gothic","got","𐌰𐍄𐍄𐌰 𐌿𐌽𐍃𐌰𐍂 𐌸𐌿 𐌹𐌽 𐌷𐌹𐌼𐌹𐌽𐌰𐌼","Wulfila’s Lord’s Prayer"),
("Old High German charm","goh","ben zi bena, bluot zi bluoda, lid zi geliden, sose gelimida sin","The second Merseburg charm: bone to bone, blood to blood, limb to limb, as if they were glued"),
("Old Saxon","osx","Manega uuâron, the sia iro môd gespôn","The Heliand, opening"),
("Old High German","goh","Ik gihorta ðat seggen","Hildebrandslied, opening"),
("Old Norse","non","Deyr fé, deyja frændr, deyr sjálfr it sama","Hávamál"),
("Old Church Slavonic","cu","ⰻⱄⰽⱁⱀⰻ ⰱⱑ ⱄⰾⱁⰲⱁ","John 1:1 in Glagolitic"),
("Old Irish","sga","Messe ocus Pangur bán","A monk on himself and his white cat, ninth century"),
("Homeric Greek","grc","Μῆνιν ἄειδε θεὰ Πηληϊάδεω Ἀχιλῆος","Iliad, opening"),
("Mycenaean Greek","gmy","𐀴𐀪𐀡𐀆","ti-ri-po-de, a pair of tripods, on a tablet from Pylos"),
("Vedic Sanskrit","sa","अग्निमीळे पुरोहितं यज्ञस्य देवमृत्विजम्","Rigveda 1.1.1"),
("Hittite","hit","𒉡 𒃻𒀭 𒂊𒄑𒍝𒀜𒋼𒉌 𒉿𒀀𒋻𒈠 𒂊𒆪𒌓𒋼𒉌","nu NINDA-an ezzatteni, watar-ma ekutteni: now you will eat bread and drink water, the sentence that opened Hittite up in 1915"),
("Proto-Indo-European","ine","*h₂ówis h₁éḱwōs kʷe","The sheep and the horses, from the fable Schleicher made up in 1868"),
("Avestan","ae","𐬀𐬴𐬆𐬨 𐬬𐬊𐬵𐬏","aṣ̌əm vohū"),
("Old Persian","peo","𐎠𐎭𐎶 𐏐 𐎭𐎠𐎼𐎹𐎺𐎢𐏁","I am Darius"),
("Sumerian","sux","𒀭𒂗𒆤 𒈗 𒆳𒆳𒊏","Enlil, king of all the lands"),
("Egyptian","egy","𓇓𓏏\U00013430𓊵𓏙 𓊨\U00013430𓁹𓀭","An offering that the king gives to Osiris. The joiners in Unicode stack the signs"),
("Egyptian again","egy","𓋹𓍑𓋴","Life, prosperity, health"),
("Primitive Irish","pgl","᚛ᚋᚐᚊᚔ\u1680ᚋᚒᚉᚑᚔ᚜","maqi mucoi, son of the kindred, as on many ogham stones"),
("Old Turkic","otk","\U00010C45\U00010C07\U00010C3C\U00010C1A","türk, as on the Orkhon stones"),
("Tangut","txg","𗼇𗟲","the Tangut script, by its own name")]
M={}
for l in open('/home/claude/w/data/SealSources.txt',encoding='utf8'):
    if l.startswith('U+') and 'kSEAL_MCJK' in l: a=l.rstrip('\r\n').split('\t'); M.setdefault(int(a[2],16),int(a[0][2:],16))
def sealtext(t): return ''.join(chr(M[ord(x)]) if ord(x) in M else (x if x==' ' else '?') for x in t)
old.append(("Small Seal","lzh",sealtext("道可道非常道"),"Daodejing, opening")); print(old[-1],[x for x in "天地玄黃宇宙洪荒" if ord(x) not in M])
rac=[("English","en","raccoon"),("Powhatan","pim","ärähkun"),("German","de","Waschbär"),("Dutch","nl","wasbeer"),("Swedish","sv","tvättbjörn"),("Norwegian","no","vaskebjørn"),("Icelandic","is","þvottabjörn"),("French","fr","raton laveur"),("Spanish","es","mapache"),("Catalan","ca","ós rentador"),("Portuguese","pt","guaxinim"),("Italian","it","procione"),("Romanian","ro","raton"),("Finnish","fi","pesukarhu"),("Estonian","et","pesukaru"),("Hungarian","hu","mosómedve"),("Polish","pl","szop pracz"),("Czech","cs","mýval"),("Croatian","hr","rakun"),("Serbian","sr","ракун"),("Russian","ru","енот"),("Ukrainian","uk","єнот"),("Lithuanian","lt","meškėnas"),("Latvian","lv","jenots"),("Greek","el","ρακούν"),("Turkish","tr","rakun"),("Irish","ga","racún"),("Welsh","cy","racŵn"),("Basque","eu","mapatxe"),("Esperanto","eo","lavurso"),("Georgian","ka","ენოტი"),("Hebrew","he","דביבון"),("Arabic","ar","راكون"),("Persian","fa","راکون"),("Hindi","hi","रैकून"),("Thai","th","แรคคูน"),("Vietnamese","vi","gấu mèo"),("Chinese","zh","浣熊"),("Japanese","ja","アライグマ"),("Korean","ko","라쿤")]
aut=[("Armenian","hy","Հայերեն"),("Bengali","bn","বাংলা"),("Punjabi","pa","ਪੰਜਾਬੀ"),("Gujarati","gu","ગુજરાતી"),("Odia","or","ଓଡ଼ିଆ"),("Tamil","ta","தமிழ்"),("Telugu","te","తెలుగు"),("Kannada","kn","ಕನ್ನಡ"),("Malayalam","ml","മലയാളം"),("Sinhala","si","සිංහල"),("Lao","lo","ລາວ"),("Khmer","km","ខ្មែរ"),("Burmese","my","မြန်မာ"),("Tibetan","bo","བོད་སྐད"),("Amharic","am","አማርኛ"),("Cherokee","chr","ᏣᎳᎩ"),("Inuktitut","iu","ᐃᓄᒃᑎᑐᑦ"),("Mongolian","mn","ᠮᠣᠩᠭᠣᠯ"),("N’Ko","nqo","ߒߞߏ"),("Nuosu","ii","ꆈꌠꉙ"),("Meitei","mni","ꯃꯤꯇꯩ"),("Santali","sat","ᱥᱟᱱᱛᱟᱲᱤ"),("Dhivehi","dv","ދިވެހި"),("Syriac","syc","ܣܘܪܝܝܐ"),("Javanese","jv","ꦧꦱꦗꦮ"),("Balinese","ban","ᬩᬲᬩᬮᬶ"),("Tamazight","zgh","ⵜⴰⵎⴰⵣⵉⵖⵜ"),("Marathi","mr","मराठी"),("Urdu","ur","اردو"),("Yiddish","yi","ייִדיש"),("Nüshu","","𛆁𛈬"),("Pular","ff","𞤆𞤵𞤤𞤢𞤪"),("Cantonese","yue","粵語"),("Bopomofo","","ㄅㄆㄇㄈ")]
PN={n.lower():c for c,(n,_,_) in PRIV.items()}       # signs by their names
def abc(s,t): return ''.join(' ' if x==' ' else chr(PN[(s+' letter '+x).lower()]) for x in t.split('|'))
AU=dict(zip('abcdefghijklmnopqrstuvwxyz','Aurek Besh Cresh Dorn Esk Forn Grek Herf Isk Jenth Krill Leth Mern Nern Osk Peth Qek Resh Senth Trill Usk Vev Wesk Xesh Yirt Zerek'.split()))
sp=lambda t: ''.join(chr(PN['sitelen pona middle dot']) if x=='.' else chr(PN['sitelen pona ideograph '+x]) for x in t.split())
inv=[("Sitelen pona","tok",sp('mi kijetesantakalu . mi moku e ijo jaki lon tenpo pimeja'),"I am a raccoon. I eat dirty things at night. Toki Pona has some 130 words, and one of them is for raccoons"),
("Klingon","tlh",abc('Klingon','t|a|H| |p|a|gh| |t|a|H|b|e|Glottal Stop'),"To be or not to be. You have not read Shakespeare until you have read it in the original Klingon"),
("Tengwar","qya",chr(0xe010)+chr(0xe040)+chr(0xe011)+chr(0xe02c)+chr(0xe040)+chr(0xe020)+chr(0xe044)+chr(0xe02e)+chr(0xe046),"namárië, the farewell of Tolkien’s elves"),
("D’ni","",abc('D’ni','Sh|O|R|Ah'),"shorah, which says both hello and goodbye in the caves of Myst"),
("Aurebesh","en",''.join(' ' if x==' ' else abc('Aurebesh',AU[x]) for x in 'may the trash be with you'),"May the trash be with you. In a galaxy far, far away it is only another alphabet for English"),
("Standard Galactic","en",''.join(' ' if x==' ' else abc('Standard Galactic',x) for x in 'there is cheese under the floor'),"There is cheese under the floor. The alphabet comes from Commander Keen, and the enchanting table in Minecraft writes with it"),
("Zbalermorna","jbo",chr(0xf28a6)+chr(0xf28c8)+' '+chr(0xf28b4)+chr(0xf28c3)+chr(0xf28b1)+chr(0xf28c3),"coi rodo: hello, all of you, in Lojban, a language built on logic"),
("Solresol","",' '.join(''.join(chr(PN['solresol syllable '+x]) for x in w.split()) for w in ('do re','mi la si','do mi')),"dore milasi domi: I love you, in a language of seven notes from the 1820s. You can whistle it"),
("Voynich","",'\U000FF420\U000FF410\U000FF40C\U000FF40F\U000FF417\U000FF40A \U000FF417\U000FF422\U000FF410\U000FF41A \U000FF410\U000FF403 \U000FF410\U000FF423\U000FF410\U000FF400\U000FF400\U000FF401 \U000FF40D\U000FF40F\U000FF414\U000FF41A',"The first line of the Voynich manuscript. Nobody knows what it says"),
("On Beyond Zebra","",''.join(chr(c) for c in range(0xe630,0xe644)),"The letters that Dr. Seuss put after Z, from yuzz to vroo and hi"),
("Grawlixes","",'\uedf3\uedf0\uedf1\uedf2',"What was said when the lid came down on the tail")]
print([(a,len(c)) for a,b,c,d in inv])
TALLY={'GlyphWiki':'follow the stroke data that volunteers drew at GlyphWiki, mostly Han, Tangut and old kana','Noto':'trace the middle of the strokes in Google’s Noto fonts','original Hangul design':'are put together from an original set of Hangul parts','Kaiyuan Small Seal':'trace the seals of Kaiyuan Small Seal','New Gardiner':'trace the hieroglyphs of New Gardiner','built from hand-drawn letters':'are built from letters drawn by hand for these fonts','drawn by rule':'are drawn by rule, such as box drawing, braille and tally marks','Unifont pixels':'follow the pixels of GNU Unifont, because no other free drawing exists yet','Fairfax HD':'trace Fairfax HD','Aegyptus':'trace hieroglyphs of Aegyptus','drawn by hand for this font':'are drawn by hand, stroke by stroke','assembled from seal parts':'are missing seals, pieced together from the parts of other seals','SIL fonts':'trace fonts from SIL','composed or drawn for this font':'are odds and ends composed or drawn here','Bravura':'trace the music font Bravura',"David Corbett's Duployan program":'trace the shorthand letters that David Corbett’s Duployan program draws','blank by definition':'are blank, because Unicode says so'}
tally=[[v,TALLY[k]] for k,v in cnt.most_common()]
js='window.MIDDEN='+json.dumps({'blocks':B,'marks':mk,'sources':SRC,'old':old,'raccoon':rac,'autonyms':aut,'invented':inv,'tally':tally},ensure_ascii=False,separators=(',',':'))+';\nwindow.MIDDEN_Z="'+z+'";\n'
open(P+'data.js','w',encoding='utf8').write(js); print('data.js',len(js.encode()))
