"""specimen.py OUT.png TITLE FONT[,FONT...] - one picture of a family in many scripts, conscripts included. A line is taken from the first file that has all its characters"""
import sys,uharfbuzz as hb,cairocffi as cairo; sys.path.insert(0,'/home/claude/w/pua'); import shape
RT=lambda s:''.join(chr(c) for c in s)
LEFT=[('Modern letters','Hwæt! We have heard of the glory',{}),('The same, with the old shapes switched on','Hwæt! We have heard of the glory',{'ss01':True}),('Icelandic','Þórður gleymdi níu ullarsokkum',{}),('Greek','Ὁ κυνηγὸς ᾤχετο ἅμα τῇ ἕῳ',{}),('Cyrillic','Фельдшер Щукин купил чайник',{}),('Georgian','მეფუნთუშე ზურაბმა იპოვა',{}),('Armenian','Դարբին Վահանը գտավ բանալի',{}),('Hebrew','הסנדלר מחיפה מצא בתוך מגף',{}),('Arabic','اشترى الخباز ثلاث مظلات صفراء',{}),('Devanagari','दर्ज़ी फ़िरोज़ ने नौ बटन ख़रीदे',{}),('Tamil','தையல்காரர் முருகன் தன் குடை',{})]
RIGHT=[('Thai','ลุงสมหมายเลี้ยงจระเข้ไว้ในอ่าง',{}),('Tibetan','ཨ་ཕས་ཉིན་ཞིག་ཁྲོམ་ནས་རྟ',{}),('Ethiopic','ዳቦ ጋጋሪው ከምድጃው ውስጥ',{}),('Cherokee','ᏂᎦᏓ ᎠᏂᏴᏫ ᏂᎨᎫᏓᎸᎾ',{}),('Korean','한국어를 배우는 고양이들',{}),('Japanese','ひらがなとカタカナのねこ',{}),('Chinese','永和九年歲在癸丑暮春之初',{}),
 ('Tengwar',RT([0xE003,0xE040,0xE011,0xE046,0x20,0xE010,0xE044,0xE013,0xE04A,0xE022,0x20,0xE025,0xE046,0xE000,0xE040,0xE008,0xE04C,0xE015]),{}),('Cirth',RT([0xE080,0xE0A8,0xE092,0xE0B0,0xE0C0,0xE09A,0xE088,0xE0A4,0xE0B8,0xE0C8,0xE08C,0xE09C,0xE0AC]),{}),('Klingon',RT([0xF8E4,0xF8D7,0xF8DC,0xF8D0,0xF8DB,0x20,0xF8D6,0xF8DD,0x20,0xF8D9,0xF8D7,0xF8D9,0xF8D0,0xF8DA,0xF8D8]),{}),('Sitelen Pona',RT([0xF196C,0xF1954,0xF1927,0xF1947,0xF1909,0xF1928,0xF1914,0xF190C,0xF1930]),{})]
def go(out,title,paths,size=58,w=2200):
    if 'Ringmend' in paths[0]: LEFT[1]=('With tails switched on','Hwæt! We have heard of the glory',{'ss01':True})
    if 'Wodewose' in paths[0]: LEFT[1]=('Old English','Hwæt! ƿe ᵹardena in ᵹeardaᵹum',{})
    F=[shape.setup(p) for p in paths]; h=int(size*1.95); n=max(len(LEFT),len(RIGHT)); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h*n+150); cr=cairo.Context(sf); cr.set_source_rgb(.985,.972,.94); cr.paint(); cr.set_source_rgb(.13,.1,.08)
    s=100/F[0].face.upem; shape.draw(cr,F[0],shape.line(F[0],title),50,110,s)
    for x0,L in((50,LEFT),(w//2+40,RIGHT)):
        for i,(lab,t,fe) in enumerate(L):
            y=150+h*i+h*.72
            f=next((g for g in F if not any(k.codepoint==0 for k in shape.line(g,t,fe).glyph_infos)),None)
            cr.set_source_rgb(.55,.42,.3); cr.set_font_size(19); cr.move_to(x0,y-size*.98); cr.show_text(lab); cr.set_source_rgb(.13,.1,.08)
            if f is None: print('no file has all of',lab); continue
            b=shape.line(f,t,fe); wd=sum(p.x_advance for p in b.glyph_positions); z=min(size/f.face.upem,(w/2-90)/wd); shape.draw(cr,f,b,x0,y,z)
    sf.write_to_png(out)
if __name__=='__main__': go(sys.argv[1],sys.argv[2],sys.argv[3].split(','))
