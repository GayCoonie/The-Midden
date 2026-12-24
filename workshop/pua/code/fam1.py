"""fam1.py - icons that come in rows: arrows, chevrons, batteries, numbers, letters, dice, clocks, text alignment, signal strength, tables, borders, relations ..."""
from mods import *
DIR={'up':0,'top_right':45,'up_right':45,'right':90,'bottom_right':135,'down_right':135,'down':180,'bottom_left':225,'down_left':225,'left':270,'top_left':315,'up_left':315}
RD={'up':0,'right':90,'down':180,'left':270}
def turned(t,a,f=False): return lambda s: place(draw(t,s),50,50,100,a,f)
A_={'':'L9 l 50 90 50 14; L9 l 18 46 50 12 82 46','_bold':'K p 50 6 90 48 66 48 66 94 34 94 34 48 10 48','_thick':'L15 l 50 90 50 18; L15 l 16 48 50 14 84 48','_thin':'L5 l 50 92 50 10; L5 l 28 34 50 10 72 34','_drop':'K p 50 24 86 72 14 72'}
FAT='p 50 6 90 48 66 48 66 94 34 94 34 48 10 48'
@gen
def arrows(n):
    m=re.fullmatch(r'arrow_(%s)(_bold|_thick|_thin|_drop)?(_outline)?'%'|'.join(sorted(DIR,key=len,reverse=True)),n)
    if m and not(m[3] and m[2]!='_bold'):
        if m[1] in('down_left','down_right','up_left','up_right'):      # a bent arrow
            v,h=m[1].split('_'); w=13 if m[2] else 8; hw=17 if m[2] else 14
            t=f'L{w} l 26 10 26 66 80 66; L{w} l 58 {66-22} 82 66 58 {66+22}'
            return lambda s: place(place(draw(t,s),50,50,100,0,h=='left'),50,50,100,0) if v=='down' else [q for q in flipv(place(draw(t,s),50,50,100,0,h=='left'))]
        if m[3]: return turned(f'L6 {FAT}',DIR[m[1]])
        return turned(A_[m[2] or ''],DIR[m[1]])
    m=re.fullmatch(r'arrow_(left|right)_(top|bottom)(_bold)?',n)
    if m:
        w=13 if m[3] else 8; t=f'L{w} l 10 26 66 26 66 80; L{w} l {66-22} 58 66 82 {66+22} 58'
        return lambda s: (lambda it: it if m[2]=='bottom' else flipv(it))(place(draw(t,s),50,50,100,0,m[1]=='left'))
    m=re.fullmatch(r'arrow_u_(down|up|left|right)_(left|right|top|bottom)(_bold)?',n)
    if m:
        w=13 if m[3] else 8; t=f'L{w} d M26 88 V40 A22 22 0 0 1 70 40 V84; L{w} l 48 64 70 86 92 64'      # up, over to the right, down
        a,b=m[1],m[2]
        if a in('down','up'): return lambda s:(lambda it: it if a=='down' else flipv(it))(place(draw(t,s),50,50,100,0,b=='left'))
        return lambda s:(lambda it: place(it,50,50,100,0,a=='left'))((lambda z: z if b=='bottom' else flipv(z))(place(draw(t,s),50,50,100,270,True)))
    m=re.fullmatch(r'arrow_(up_down|left_right|top_left_bottom_right|top_right_bottom_left)(_bold)?(_outline)?',n)
    if m:
        a={'up_down':0,'left_right':90,'top_left_bottom_right':-45,'top_right_bottom_left':45}[m[1]]
        fat='p 50 2 86 34 64 34 64 66 86 66 50 98 14 66 36 66 36 34 14 34'
        if m[3]: return turned('L6 '+fat,a)
        return turned('K '+fat if m[2] else 'L8 l 50 8 50 92; L8 l 26 30 50 7 74 30; L8 l 26 70 50 93 74 70',a)
    m=re.fullmatch(r'arrow_(collapse|expand)_(up|down|left|right)',n)
    if m:
        t='L8 l 14 10 86 10; L8 l 50 92 50 28; L8 l 24 52 50 26 76 52' if (m[1]=='expand')else 'L8 l 14 90 86 90; L8 l 50 80 50 12; L8 l 24 36 50 10 76 36'
        return turned(t,RD[m[2]])
    m=re.fullmatch(r'arrow_(collapse|expand|split)_(horizontal|vertical)',n)
    if m:
        a=0 if m[2]=='vertical' else 90
        t={'collapse':'L7 l 10 43 90 43; L7 l 10 57 90 57; L7 l 50 4 50 30; L7 l 34 18 50 34 66 18; L7 l 50 96 50 70; L7 l 34 82 50 66 66 82','expand':'L7 l 10 6 90 6; L7 l 10 94 90 94; L7 l 50 18 50 82; L7 l 32 34 50 17 68 34; L7 l 32 66 50 83 68 66','split':'L7 l 10 50 90 50; L7 l 50 40 50 6; L7 l 32 24 50 6 68 24; L7 l 50 60 50 94; L7 l 32 76 50 94 68 76'}[m[1]]
        return turned(t,a)
def flipv(it): return place(place(it,50,50,100,0,True),50,50,100,180)
add('''
arrow_all: L7 l 50 6 50 94; L7 l 6 50 94 50; L7 l 36 20 50 6 64 20; L7 l 36 80 50 94 64 80; L7 l 20 36 6 50 20 64; L7 l 80 36 94 50 80 64
arrow_collapse_all: L6 l 50 4 50 36; L6 l 38 26 50 38 62 26; L6 l 50 96 50 64; L6 l 38 74 50 62 62 74; L6 l 4 50 36 50; L6 l 26 38 38 50 26 62; L6 l 96 50 64 50; L6 l 74 38 62 50 74 62
arrow_expand_all: L6 l 12 12 88 88; L6 l 88 12 12 88; L6 l 12 34 12 12 34 12; L6 l 66 12 88 12 88 34; L6 l 88 66 88 88 66 88; L6 l 34 88 12 88 12 66
arrow_collapse: L7 l 92 8 58 42; L7 l 58 16 58 42 84 42; L7 l 8 92 42 58; L7 l 16 58 42 58 42 84
arrow_expand: L7 l 56 44 90 10; L7 l 62 10 90 10 90 38; L7 l 44 56 10 90; L7 l 10 62 10 90 38 90
arrow_decision: L8 q 6 50 34 50 48 24 84 24; L8 q 34 50 48 76 84 76; L8 l 68 8 86 24 68 40; L8 l 68 60 86 76 68 92; HB p 32 36 46 50 32 64 18 50
arrow_decision_auto: @arrow_decision; HK c 78 50 15; W t 78 50 16 A
arrow_horizontal_lock: @arrow_left_right 50 36 100; @@sg_lock 50 74 42
arrow_vertical_lock: @arrow_up_down 34 50 100; @@sg_lock 74 60 42
arrow_projectile: L7 l 12 88 86 14; L7 l 60 14 86 14 86 40; L7 l 14 66 34 66 34 86; L7 l 24 56 44 56 44 76
arrow_projectile_multiple: L6 l 6 80 72 14; L6 l 50 12 74 12 74 36; L6 l 24 94 90 28; L6 l 70 26 92 26 92 48; L6 l 6 62 24 62 24 80; L6 l 38 94 38 76 22 76
''')
CH={'':'L12 l 18 68 50 34 82 68','double_':'L10 l 18 54 50 22 82 54; L10 l 18 84 50 52 82 84','triple_':'L8 l 18 42 50 12 82 42; L8 l 18 66 50 36 82 66; L8 l 18 90 50 60 82 90'}
@gen
def chevrons(n):
    m=re.fullmatch(r'chevron_(double_|triple_)?(up|down|left|right)',n)
    if m: return turned(CH[m[1] or ''],RD[m[2]])
BAT='B R 26 14 48 82 6; K R 39 3 22 9 3'
def bat(level,s,w=6):
    """level None: full black"""
    it=scene('k R 39 4 22 12 3; wk7 R 26 14 48 82 7')
    if level is None: return scene('k R 39 4 22 12 3; k R 26 12 48 84 7')
    h=70*level/100
    return it+(scene(f'k R 32 {90-h} 36 {h}') if h else [])
def bolt(it,x=50,y=55,size=62,w=5): return corner(it,get('sg_flash',True),size,x,y,w=w)
LV={'low':22,'medium':50,'high':78,'full':100,'empty':0}
@gen
def batteries(n):
    if not n.startswith('battery'): return
    r=n[8:]; lv=100
    if n=='battery': return lambda s: bat(None if s else 0,s)
    if r=='outline': return lambda s: bat(0,s)
    o=r.endswith('_outline') ; r=r[:-8] if o else r
    m=re.fullmatch(r'(?:charging_)?(wireless_?)?(\d+|low|medium|high|full|empty)?(_bluetooth)?',r.replace('charging_','') if r!='charging' else '')
    if r in('charging',) or r.startswith('charging'):
        z=r.replace('charging_wireless','').replace('charging','').strip('_'); wl='wireless' in r; al=z=='alert'; l=0 if o or al else 100 if z=='' and not wl else 100 if z=='' else LV.get(z) if z in LV else int(z) if z.isdigit() else None
        if l is None: return
        def f(s):
            it=bat(l,s) if l<100 else bat(None,s)
            if wl:
                it=place(it,34,50,100); w=scene('k7 a 60 50 16 -50 50; k7 a 60 50 31 -50 50'); it=[*it,*w]
                return it if not al else [*it,*scene('w c 34 55 12; k R 30 32 8 28 3; k c 34 74 5')]
            return bolt(it)
        return f
    if r in('unknown','unknown_bluetooth'):
        return lambda s:(lambda it: it if 'blue' not in r else sign(it,'bluetooth',s))([*bat(0,s),*place(get('sg_question'),50,55,44)])
    m=re.fullmatch(r'(\d+)(_bluetooth)?',r)
    if m: return lambda s:(lambda it: sign(it,'bluetooth',s,size=46) if m[2] else it)(bat(int(m[1]),s))
    if r in LV: return lambda s: bat(LV[r],s) if not(r=='high' and not o) else bat(100,s)
    if r=='alert': return lambda s: [*bat(None if not o else 0,s),*scene('%s R 45 30 10 32 3;%s c 50 76 6.6'%(('w','w') if not o else('k','k')))]
    if r=='alert_variant': return lambda s: sign(bat(0,s),'alert',s)
    if r in('negative','positive'): return lambda s:[*bat(None,s),*scene('w9 l 36 55 64 55'+('' if r=='negative' else ';w9 l 50 41 50 69'))]
    if r in('minus_variant','plus_variant'): return lambda s:[*bat(0,s),*scene('k8 l 38 55 62 55'+('' if r[0]=='m' else ';k8 l 50 43 50 67'))]
    if r=='heart': return lambda s:corner(bat(0,s),get('sg_heart'),46)
    if r=='heart_variant': return lambda s:[*bat(None,s),*place(inv(get('sg_heart')),50,55,34)]
NUM=lambda s:s.replace('_plus','+').replace('negative_','-')
def lab(t,h=None,x=50,y=50,c='K'):
    h=h or {1:86,2:62,3:44}.get(len(t),34); return f'{c} t {x} {y} {h} {t}'
@gen
def numbers(n):
    m=re.fullmatch(r'numeric_(\d+|negative_\d+)(_plus)?',n)
    if m: return lab(NUM(m[1])+('+' if m[2] else ''))
    m=re.fullmatch(r'alpha_([a-z])',n)
    if m: return lab(m[1].upper())
    m=re.fullmatch(r'roman_numeral_(\d+)',n)
    if m: 
        t=['','I','II','III','IV','V','VI','VII','VIII','IX','X'][int(m[1])]; return lab(t,{1:86,2:78,3:62}.get(len(t),46))
    m=re.fullmatch(r'dice_(\d)',n)
    if m:
        k=int(m[1]); P={1:[5],2:[1,9],3:[1,5,9],4:[1,3,7,9],5:[1,3,5,7,9],6:[1,3,4,6,7,9]}[k]
        return 'B R 8 8 84 84 14;'+';'.join(f'D c {[28,50,72][(p-1)%3]} {[28,50,72][(p-1)//3]} 8.6' for p in P)
add('''
numeric: K t 26 38 44 1; K t 50 60 44 2; K t 77 38 44 3
alpha: K t 24 34 46 A; K t 74 34 46 B; K t 50 76 46 C
dice_multiple: @dice_3 30 66 62; @@dice_5 68 34 62
dice_d4: B p 50 6 94 88 6 88; D5 l 50 8 68 86; D t 40 66 26 4
dice_d6: B p 50 4 90 26 90 74 50 96 10 74 10 26; D5 l 10 26 50 48 90 26; D5 l 50 48 50 94; D t 30 62 24 6
dice_d8: B p 50 3 92 62 50 97 8 62; D5 l 8 62 92 62; D t 50 44 28 8
dice_d10: B p 50 5 94 48 94 60 50 95 6 60 6 48; D5 l 6 52 26 62 50 72 74 62 94 52; D5 l 50 5 26 62; D5 l 50 5 74 62; D5 l 50 72 50 95; D t 50 48 20 10
dice_d12: B p 50 4 82 14 96 42 88 74 64 96 36 96 12 74 4 42 18 14; D4.6 p 50 24 76 43 66 74 34 74 24 43; D4.6 l 50 24 50 4; D4.6 l 76 43 95 42; D4.6 l 66 74 74 88; D4.6 l 34 74 26 88; D4.6 l 24 43 5 42; D t 50 52 20 12
dice_d20: B p 50 3 91 26 91 74 50 97 9 74 9 26; D4.6 p 50 24 74 66 26 66; D4.6 l 50 24 50 3; D4.6 l 74 66 91 74; D4.6 l 26 66 9 74; D4.6 l 50 24 91 26; D4.6 l 50 24 9 26; D4.6 l 50 97 26 66; D4.6 l 50 97 74 66; D4.6 l 91 26 74 66; D4.6 l 9 26 26 66; D t 50 54 16 20
''')
# ---- lines of text
def rows(ys,l,w=9): return ';'.join(f'L{w} l {a} {y} {b} {y}' for y,(a,b) in zip(ys,l))
F_=(8,92)
Y5=(12,31,50,69,88)
@gen
def formats(n):
    if not n.startswith('format_'): return
    r=n[7:]
    al={'align_left':[(8,92),(8,62),(8,92),(8,62),(8,92)],'align_right':[(8,92),(38,92),(8,92),(38,92),(8,92)],'align_center':[(8,92),(24,76),(8,92),(24,76),(8,92)],'align_justify':[F_]*5}
    if r in al: return rows(Y5,al[r])
    if r in('align_top','align_bottom','align_middle'):
        return {'align_top':'L9 l 10 12 90 12; L9 l 50 90 50 34; L9 l 28 54 50 32 72 54','align_bottom':'L9 l 10 88 90 88; L9 l 50 10 50 66; L9 l 28 46 50 68 72 46','align_middle':'L9 l 10 50 90 50; L8 l 50 4 50 32; L8 l 36 20 50 34 64 20; L8 l 50 96 50 68; L8 l 36 80 50 66 64 80'}[r]
    m=re.fullmatch(r'header_(\d|decrease|increase|equal|pound)',r)
    if m: return 'L11 l 12 18 12 82; L11 l 52 18 52 82; L11 l 12 50 52 50;'+(f'K t 80 66 38 {m[1]}' if m[1].isdigit() else {'decrease':'L9 l 90 48 70 66 90 84','increase':'L9 l 70 48 90 66 70 84','equal':'L9 l 66 58 94 58; L9 l 66 74 94 74','pound':'K t 80 66 38 #'}[m[1]])
    m=re.fullmatch(r'indent_(decrease|increase)',r)
    if m: return rows((12,88),[F_]*2)+';'+rows((37,63),[(44,92)]*2)+(';K p 28 32 8 50 28 68' if m[1][0]=='d' else ';K p 8 32 28 50 8 68')
    m=re.fullmatch(r'float_(left|right|center|none)',r)
    if m:
        a={'left':('K R 8 28 34 40',[(54,92)]*2),'right':('K R 58 28 34 40',[(8,46)]*2),'center':('K R 32 28 36 40',[]),'none':('K R 8 28 34 40',[])}[m[1]]
        return a[0]+';'+rows((10,88),[F_]*2)+(';'+rows((36,60),a[1]) if a[1] else '')
    m=re.fullmatch(r'(horizontal_align|vertical_align)_(center|left|right|bottom|top)',r)
    if m:
        t={'center':'L8 l 50 8 50 92; L7 l 4 50 32 50; L7 l 20 36 34 50 20 64; L7 l 96 50 68 50; L7 l 80 36 66 50 80 64','left':'L9 l 12 8 12 92; L8 l 90 50 30 50; L8 l 52 28 30 50 52 72'}
        return turned(t['center'],90 if m[1][0]=='v' else 0) if m[2]=='center' else turned(t['left'],{'left':0,'right':180,'top':90,'bottom':270}[m[2]])
    m=re.fullmatch(r'list_(\w+)',r)
    if m:
        k=m[1]; L=';'+rows((18,50,82),[(38,94)]*3)
        S={'bulleted':';'.join(f'K c 16 {y} 9' for y in(18,50,82)),'bulleted_square':';'.join(f'K R 8 {y-8} 16 16' for y in(18,50,82)),'bulleted_triangle':';'.join(f'K p 16 {y-10} 27 {y+9} 5 {y+9}' for y in(18,50,82)),'bulleted_type':'K p 16 6 27 26 5 26; K c 16 50 9.5; K R 7 74 18 18','numbered':'K t 15 18 24 1; K t 15 50 24 2; K t 15 82 24 3','numbered_rtl':'','checks':';'.join(f'L7 l 5 {y} 13 {y+8} 27 {y-9}' for y in(18,50,82)),'checkbox':'L6 R 6 8 20 20; L6 R 6 40 20 20; L6 R 6 72 20 20; L5 l 10 50 15 55 23 44','text':'K R 6 8 20 20; K R 6 40 20 20; K R 6 72 20 20','group':'L7 l 26 10 10 10 10 90 26 90'}
        if k=='numbered_rtl': return ';'.join(f'K t 86 {y} 24 {i+1}' for i,y in enumerate((18,50,82)))+';'+rows((18,50,82),[(6,62)]*3)
        if k in S: return S[k]+L
    m=re.fullmatch(r'text_rotation_(angle_up|angle_down|down|up|none|vertical|down_vertical)',r)
    if m:
        a={'angle_up':-45,'angle_down':45,'down':90,'up':-90,'none':0}.get(m[1])
        if a is not None: return turned('K t 50 36 50 A; L7 l 10 82 86 82; L7 l 72 68 88 82 72 96',a)
        return 'K t 32 28 36 A; K t 32 72 36 B; L7 l 76 8 76 88; L7 l 62 74 76 90 90 74' if m[1]=='vertical' else 'K t 64 28 36 A 90; K t 64 72 36 B 90; L7 l 24 8 24 88; L7 l 10 74 24 90 38 74'
    m=re.fullmatch(r'wrap_(inline|square|tight|top_bottom)',r)
    if m: return {'inline':'K p 26 26 44 64 8 64; L8 l 56 62 92 62;'+rows((10,88),[F_]*2),'square':rows((10,88),[F_]*2)+';K R 34 30 32 38; L8 l 6 36 24 36; L8 l 6 62 24 62; L8 l 76 36 94 36; L8 l 76 62 94 62','tight':rows((10,88),[F_]*2)+';K p 50 26 70 70 30 70; L8 l 6 36 32 36; L8 l 6 62 20 62; L8 l 68 36 94 36; L8 l 80 62 94 62','top_bottom':rows((10,88),[F_]*2)+';K p 50 26 70 70 30 70'}[m[1]]
    m=re.fullmatch(r'text_wrapping_(clip|overflow|wrap)',r)
    if m: return {'clip':'L8 l 78 8 78 92; L8 l 8 50 66 50; L8 l 8 26 66 26; L8 l 8 74 66 74','overflow':'L8 l 60 8 60 30; L8 l 60 70 60 92; L8 l 6 50 90 50; L8 l 74 34 92 50 74 66','wrap':'L8 l 90 8 90 92; L8 d M8 34 H60 A17 17 0 0 1 60 68 H34; L8 l 46 54 32 68 46 82'}[m[1]]
    m=re.fullmatch(r'letter_(ends_with|matches|starts_with)',r)
    if m: return {'ends_with':'L7 R 52 26 42 50; K t 73 51 32 A; K c 12 72 6; K c 34 72 6','starts_with':'L7 R 6 26 42 50; K t 27 51 32 A; K c 66 72 6; K c 88 72 6','matches':'L7 R 14 18 72 64; K t 50 50 42 A'}[m[1]]
add('''
format_bold: K t 50 50 80 B; K t 54 50 80 B; K t 46 50 80 B
format_italic: L10 l 62 12 38 88; L10 l 44 12 82 12; L10 l 18 88 56 88
format_underline: L11 d M24 8 V44 A26 26 0 0 0 76 44 V8; L9 l 14 92 86 92
format_underline_wavy: L11 d M24 6 V38 A26 26 0 0 0 76 38 V6; L8 q 8 90 22 82 36 92 50 84 64 92 78 82 92 90
format_overline: L11 d M24 28 V62 A26 26 0 0 0 76 62 V28; L9 l 14 9 86 9
format_strikethrough: K t 50 50 82 S; HL9 l 6 50 94 50
format_strikethrough_variant: K t 50 50 80 T; HL9 l 6 56 94 56
format_subscript: L10 l 8 14 54 74; L10 l 54 14 8 74; K t 80 76 36 2
format_superscript: L10 l 8 28 54 88; L10 l 54 28 8 88; K t 80 24 36 2
format_color_fill: B p 44 10 80 46 44 82 8 46; D6 l 14 46 74 46; L7 l 30 4 44 18; K d M88 56 C96 68 98 72 98 78 A10 10 0 0 1 78 78 C78 72 80 68 88 56 Z
format_paint: B R 8 6 66 26 5; L8 l 76 18 92 18 92 46 48 46 48 58; B R 38 58 20 38 4
format_paragraph,format_pilcrow: L9 l 52 10 52 94; L9 l 74 10 74 94; K d M58 6 H34 A24 24 0 0 0 34 56 H58 Z; L9 l 44 10 88 10
format_pilcrow_arrow_left: L8 l 54 6 54 66; L8 l 72 6 72 66; K d M58 4 H40 A18 18 0 0 0 40 42 H58 Z; L7 l 90 86 10 86; L7 l 24 74 10 86 24 98
format_pilcrow_arrow_right: L8 l 54 6 54 66; L8 l 72 6 72 66; K d M58 4 H40 A18 18 0 0 0 40 42 H58 Z; L7 l 90 86 10 86; L7 l 76 74 90 86 76 98
format_textdirection_l_to_r: @format_pilcrow_arrow_right
format_textdirection_r_to_l: @format_pilcrow_arrow_left
format_clear: K t 44 42 66 T; L8 l 54 60 90 96; L8 l 90 60 54 96
format_line_spacing: L8 l 20 14 20 86; L8 l 6 28 20 12 34 28; L8 l 6 72 20 88 34 72; L9 l 48 20 94 20; L9 l 48 50 94 50; L9 l 48 80 94 80
format_letter_spacing: K t 50 36 54 A; L7 l 10 84 90 84; L7 l 22 72 8 84 22 96; L7 l 78 72 92 84 78 96
format_letter_spacing_variant: K t 30 36 50 A; K t 70 36 50 V; L7 l 10 84 90 84; L7 l 22 72 8 84 22 96; L7 l 78 72 92 84 78 96
format_size: K t 34 50 40 T; K t 68 46 80 T
format_text: K t 34 50 60 T; K t 72 60 44 T
format_text_variant: K t 50 50 86 A
format_text_variant_outline: L5 p 38 8 62 8 94 92 72 92 64 70 36 70 28 92 6 92; L5 p 50 30 58 54 42 54
format_title: L14 l 12 16 88 16; L14 l 50 16 50 92
format_font: K t 34 46 66 A; K t 76 64 40 a
format_font_size_increase: K t 34 56 64 A; L9 l 80 14 80 50; L9 l 62 32 98 32
format_font_size_decrease: K t 34 56 64 A; L9 l 62 32 98 32
format_letter_case: K t 32 48 66 A; K t 76 60 46 a
format_letter_case_lower: K t 28 48 60 a; K t 74 48 60 b
format_letter_case_upper: K t 28 50 60 A; K t 74 50 60 B
format_line_style: L9 l 8 20 92 20; L9 l 8 46 36 46; L9 l 64 46 92 46; L9 l 8 74 16 74; L9 l 33 74 41 74; L9 l 59 74 67 74; L9 l 84 74 92 74
format_line_weight: L4 l 8 14 92 14; L8 l 8 34 92 34; L13 l 8 58 92 58; L18 l 8 86 92 86
format_annotation_plus: K t 34 50 70 A; L8 l 78 8 78 40; L8 l 62 24 94 24; L6 q 70 60 80 60 80 72 80 84 92 86
format_annotation_minus: K t 34 50 70 A; L8 l 62 24 94 24
format_color_text: K t 50 38 64 A; K R 8 82 84 14
format_color_highlight: B p 60 6 90 36 52 66 32 46; K p 28 52 46 70 30 78 18 74; K R 8 84 84 13
format_color_marker_cancel: B p 60 6 90 36 52 66 32 46; K p 28 52 46 70 30 78 18 74; K R 8 84 84 13; W19 l 6 10 90 94; L8 l 8 8 92 92
format_section: K t 50 50 90 §
format_rotate_90: L8 a 54 54 34 -90 180; K p 6 58 34 58 20 34; B p 56 30 80 54 56 78 32 54
format_page_break: L8 l 16 6 16 28 84 28 84 6; L8 l 16 94 16 72 84 72 84 94; L8 l 4 50 24 50; L8 l 40 50 60 50; L8 l 76 50 96 50
format_page_split: L8 l 16 4 16 36 84 36 84 4; L8 l 16 96 16 64 84 64 84 96
format_columns: L8 l 8 14 42 14; L8 l 8 38 42 38; L8 l 8 62 42 62; L8 l 8 86 42 86; L8 l 58 14 92 14; L8 l 58 38 92 38; L8 l 58 62 92 62; L8 l 58 86 92 86
format_textbox: L7 l 28 14 72 14; L7 l 28 86 72 86; L7 l 14 28 14 72; L7 l 86 28 86 72; B R 6 6 16 16; B R 78 6 16 16; B R 6 78 16 16; B R 78 78 16 16; K t 50 50 40 T
format_quote_close: B p 8 18 42 18 42 54 26 82 10 82 24 54 8 54; B p 56 18 90 18 90 54 74 82 58 82 72 54 56 54
format_quote_open: B p 92 82 58 82 58 46 74 18 90 18 76 46 92 46; B p 44 82 10 82 10 46 26 18 42 18 28 46 44 46
''')
@gen
def quotes(n):
    m=re.fullmatch(r'(format_quote_open|format_quote_close)_outline',n)
    if m: return lambda s: get(m[1],False)
# ---- borders
@gen
def borders(n):
    if not n.startswith('border_'): return
    r=n[7:]; v=r.endswith('_variant'); r=r[:-8] if v else r
    E={'top':'8 10 92 10','bottom':'8 90 92 90','left':'10 8 10 92','right':'90 8 90 92','horizontal':'8 50 92 50','vertical':'50 8 50 92'}
    S={'all':E,'none':[],'inside':['horizontal','vertical'],'outside':['top','bottom','left','right'],**{k:[k] for k in E}}
    if v: S={**S,'all':['top','bottom','left','right']}
    if r not in S: return
    on=S[r]; o=[]
    for k in E:
        if v and k in('horizontal','vertical'): continue
        if k in on: o.append(f'L9 l {E[k]}')
    p=set()
    for i in(10,30,50,70,90):
        for k,c in(('top',(i,10)),('bottom',(i,90)),('left',(10,i)),('right',(90,i)),('horizontal',(i,50)),('vertical',(50,i))):
            if k not in on and not(v and k in('horizontal','vertical')): p.add(c)
    for k in on: p={c for c in p if not((k=='top' and c[1]==10)or(k=='bottom' and c[1]==90)or(k=='left' and c[0]==10)or(k=='right' and c[0]==90)or(k=='horizontal' and c[1]==50)or(k=='vertical' and c[0]==50))}
    return ';'.join(o+[f'K R {x-4.5} {y-4.5} 9 9' for x,y in sorted(p)])
# ---- strengths
def cone(l,o=False):
    "wifi as a filled fan"
    f='d M50 92 L4 34 C30 10 70 10 96 34 Z'
    if l is None: return 'L6 '+f
    if l==4: return 'K '+f
    k=[0,.30,.52,.76][l]; return f'L6 {f}; K d M50 92 L{50-46*k:.0f} {92-58*k:.0f} C{50-20*k:.0f} {92-82*k:.0f} {50+20*k:.0f} {92-82*k:.0f} {50+46*k:.0f} {92-58*k:.0f} Z'
def tri(l):
    if l is None: return 'L7 p 92 8 92 92 8 92'
    if l==4: return 'K p 94 6 94 94 6 94'
    k=[0,.38,.6,.8][l]; x=8+84*k; return f'L7 p 92 8 92 92 8 92; K p 8 92 {x:.0f} {92-84*k:.0f} {x:.0f} 92'
@gen
def strengths(n):
    for p,f in(('wifi_strength_',cone),('network_strength_',tri)):
        if n.startswith(p):
            r=n[len(p):]
            if r in '1234': return f(int(r))
            if r=='outline': return f(None)
            if r=='off': return lambda s: off(draw(f(4),s))
            if r=='off_outline': return lambda s: off(draw(f(None),s))
            m=re.fullmatch(r'(\d_)?(alert|lock|lock_open|cog)(_outline)?',r)
            if m: return lambda s: sign(draw(f(int(m[1][0]) if m[1] else None),s),m[2],s,**(dict(x=80,y=74) if p[0]=='w' else dict(x=22,y=26)))
    m=re.fullmatch(r'signal_cellular_(\d|outline)',n)
    if m: k=0 if m[1]=='outline' else int(m[1]); return ';'.join((f'K R {8+30*i} {66-28*i} 24 {28+28*i}' if i<k else f'L6 R {11+30*i} {69-28*i} 18 {22+28*i}') for i in range(3))
    m=re.fullmatch(r'signal_(2g|3g|4g|5g|hspa|hspa_plus)',n)
    if m: return {'2g':'K t 50 50 58 2G','3g':'K t 50 50 58 3G','4g':'K t 50 50 58 4G','5g':'K t 50 50 58 5G','hspa':'K t 50 50 80 H','hspa_plus':'K t 50 50 64 H+'}[m[1]]
WI='L9 a 50 84 64 45 135; L9 a 50 84 42 45 135; L9 a 50 84 21 45 135; K c 50 84 7'
add(f'''
wifi: {WI}
wifi_star: {WI}; @@sg_star 78 76 42
signal: K R 6 66 14 28; K R 30 46 14 48; K R 54 26 14 68; K R 78 6 14 88
signal_variant: L8 a 14 86 26 0 90; L8 a 14 86 48 0 90; L8 a 14 86 70 0 90; K c 14 86 8
signal_distance_variant: L7 a 50 50 14 -50 50; L7 a 50 50 28 -50 50; L7 a 50 50 42 -50 50; L7 a 50 50 14 130 230; L7 a 50 50 28 130 230; L7 a 50 50 42 130 230; K c 50 50 6
network: B R 34 6 32 28 4; L7 l 50 34 50 66; B R 34 66 32 28 4; L7 l 4 80 34 80; L7 l 66 80 96 80
network_pos: @network
''')
@gen
def offy(n):
    if n=='network_off_outline': return lambda s: off(get('network',False))
# ---- clocks, dice for the hour
NW=['twelve','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve']
@gen
def clocks(n):
    m=re.fullmatch(r'clock_time_(\w+?)',n)
    if m and m[1] in NW[1:]:
        a=math.radians(30*NW.index(m[1],1)); return f'B c 50 50 44; D7 l 50 50 {50+20*math.sin(a):.1f} {50-20*math.cos(a):.1f}; D6 l 50 50 50 18'
add('''
clock: B c 50 50 44; D7 l 50 20 50 52 70 66
clock_outline: L7 c 50 50 43; L7 l 50 20 50 52 70 66
clock_digital: B R 4 20 92 60 7; D t 50 50 36 12:4
clock_end: L6 c 50 40 34; L6 l 50 18 50 42 64 52; L7 l 6 88 80 88; L7 l 66 76 80 88 66 100; L7 l 92 74 92 100
clock_start: L6 c 50 40 34; L6 l 50 18 50 42 64 52; L7 l 20 88 94 88; L7 l 80 76 94 88 80 100; L7 l 8 74 8 100
clock_in: L6 c 40 40 34; L6 l 40 20 40 42 54 52; L8 l 96 96 66 66; HL8 l 66 88 66 66 88 66
clock_out: L6 c 40 40 34; L6 l 40 20 40 42 54 52; L8 l 62 62 94 94; HL8 l 72 94 94 94 94 72
clock_fast: L7 c 62 50 33; L7 l 62 28 62 52 78 60; L7 l 6 28 26 28; L7 l 2 50 20 50; L7 l 6 72 26 72
''')
# ---- tables, views, pages, charts
def table(w=6): return 'B R 6 10 88 80 5; D5 l 6 34 94 34; D5 l 6 62 94 62; D5 l 36 34 36 90; D5 l 65 34 65 90'
add(f'''
table: {table()}
table_large: B R 6 6 88 88 5; D4.6 l 6 27 94 27; D4.6 l 6 50 94 50; D4.6 l 6 72 94 72; D4.6 l 28 6 28 94; D4.6 l 50 6 50 94; D4.6 l 72 6 72 94
table_border: L6 R 8 8 84 84; L6 l 36 8 36 92; L6 l 64 8 64 92; L6 l 8 36 92 36; L6 l 8 64 92 64
table_column: K R 34 6 32 88; L6 l 6 8 34 8; L6 l 6 36 34 36; L6 l 6 64 34 64; L6 l 6 92 34 92; L6 l 66 8 94 8; L6 l 66 36 94 36; L6 l 66 64 94 64; L6 l 66 92 94 92; W5 l 36 36 64 36; W5 l 36 64 64 64
table_row: K R 6 34 88 32; L6 l 8 6 8 34; L6 l 36 6 36 34; L6 l 64 6 64 34; L6 l 92 6 92 34; L6 l 8 66 8 94; L6 l 36 66 36 94; L6 l 64 66 64 94; L6 l 92 66 92 94; W5 l 36 36 36 64; W5 l 64 36 64 64
table_column_plus_after: B R 6 6 42 88 4; D5 l 6 35 48 35; D5 l 6 65 48 65; D5 l 27 6 27 94; L9 l 76 30 76 70; L9 l 58 50 94 50
table_column_plus_before: B R 52 6 42 88 4; D5 l 52 35 94 35; D5 l 52 65 94 65; D5 l 73 6 73 94; L9 l 24 30 24 70; L9 l 6 50 42 50
table_column_remove: B R 6 6 42 88 4; D5 l 6 35 48 35; D5 l 6 65 48 65; D5 l 27 6 27 94; L9 l 62 36 90 64; L9 l 90 36 62 64
table_column_width: B R 6 42 88 54 4; D5 l 6 69 94 69; D5 l 50 42 50 96; L6 l 8 18 92 18; L6 l 20 6 8 18 20 30; L6 l 80 6 92 18 80 30
table_row_plus_after: B R 6 6 88 42 4; D5 l 35 6 35 48; D5 l 65 6 65 48; D5 l 6 27 94 27; L9 l 30 76 70 76; L9 l 50 58 50 94
table_row_plus_before: B R 6 52 88 42 4; D5 l 35 52 35 94; D5 l 65 52 65 94; D5 l 6 73 94 73; L9 l 30 24 70 24; L9 l 50 6 50 42
table_row_remove: B R 6 6 88 42 4; D5 l 35 6 35 48; D5 l 65 6 65 48; D5 l 6 27 94 27; L9 l 36 62 64 90; L9 l 64 62 36 90
table_row_height: B R 42 6 54 88 4; D5 l 69 6 69 94; D5 l 42 50 96 50; L6 l 18 8 18 92; L6 l 6 20 18 8 30 20; L6 l 6 80 18 92 30 80
table_merge_cells: L7 R 8 10 84 80; L6 l 50 10 50 30; L6 l 50 70 50 90; L6 l 8 30 92 30; L6 l 8 70 92 70; L5 l 18 50 40 50; L5 l 32 42 40 50 32 58; L5 l 82 50 60 50; L5 l 68 42 60 50 68 58
table_split_cell: L7 R 8 10 84 80; L6 l 50 10 50 90; L6 l 8 30 92 30; L6 l 8 70 92 70; L5 l 40 50 18 50; L5 l 26 42 18 50 26 58; L5 l 60 50 82 50; L5 l 74 42 82 50 74 58
table_of_contents: L8 l 6 20 68 20; L8 l 6 50 68 50; L8 l 6 80 68 80; K c 88 20 7; K c 88 50 7; K c 88 80 7
table_pivot: L7 R 8 8 84 84; L6 l 34 8 34 92; L6 l 8 34 92 34; L6 l 50 78 74 78 74 50; L6 l 62 62 74 50 86 62; L6 l 62 66 50 78 62 90
table_headers_eye: L6 l 8 94 8 8 92 8 92 34; K R 8 8 84 22; L6 l 36 30 36 60; L6 l 8 52 30 52; @@eye 64 66 66
table_eye: L6 l 8 92 8 8 92 8 92 34; K R 8 8 84 18; L6 l 36 26 36 60; L6 l 8 52 30 52; @@eye 64 66 66
table_picnic: L8 l 8 26 92 26; L7 l 30 26 16 92; L7 l 70 26 84 92; L8 l 4 58 96 58
table_tennis: B c 40 40 34; B p 58 64 66 56 94 84 84 94; K c 84 20 9; D5 l 22 66 66 22
table_furniture: K R 4 26 92 12 3; L8 l 20 38 14 92; L8 l 80 38 86 92
table_chair: K R 40 44 56 9 2; L7 l 52 52 52 92; L7 l 86 52 86 92; L8 l 8 14 12 60 32 60; L7 l 12 60 8 92; L7 l 32 60 34 92
view_agenda: B R 8 8 84 38 6; B R 8 54 84 38 6
view_array: B R 28 14 44 72; B R 6 14 14 72; B R 80 14 14 72
view_carousel: B R 24 10 52 80; B R 2 24 14 52; B R 84 24 14 52
view_column: B R 5 14 27 72 2; B R 36.5 14 27 72 2; B R 68 14 27 72 2
view_week: B R 5 14 18 72 2; B R 29 14 18 72 2; B R 53 14 18 72 2; B R 77 14 18 72 2
view_dashboard: B R 8 8 38 48; B R 54 8 38 28; B R 8 64 38 28; B R 54 44 38 48
view_dashboard_variant: B R 8 8 26 84; B R 42 8 50 38; B R 42 54 50 38
view_dashboard_edit: B R 6 6 36 46; B R 50 6 36 26; B R 6 60 36 26; @@sg_edit 72 68 54
view_day: L8 l 8 10 92 10; B R 8 24 84 52 4; L8 l 8 90 92 90
view_grid: B R 8 8 37 37 2; B R 55 8 37 37 2; B R 8 55 37 37 2; B R 55 55 37 37 2
view_grid_plus: B R 8 8 37 37 2; B R 55 8 37 37 2; B R 8 55 37 37 2; L9 l 74 56 74 92; L9 l 56 74 92 74
view_headline: L9 l 8 16 92 16; L9 l 8 38.7 92 38.7; L9 l 8 61.3 92 61.3; L9 l 8 84 92 84
view_list: B R 6 10 16 22; B R 6 39 16 22; B R 6 68 16 22; B R 30 10 64 22; B R 30 39 64 22; B R 30 68 64 22
view_module: B R 5 12 26 34; B R 37 12 26 34; B R 69 12 26 34; B R 5 54 26 34; B R 37 54 26 34; B R 69 54 26 34
view_quilt: B R 5 12 26 76; B R 38 12 57 34; B R 38 54 25 34; B R 70 54 25 34
view_stream: B R 6 12 88 34; B R 6 54 88 34
view_parallel: B R 14 6 28 88; B R 58 6 28 88
view_sequential: B R 6 8 88 22 2; B R 6 39 88 22 2; B R 6 70 88 22 2
view_split_horizontal: B R 6 6 88 34; L8 l 4 50 96 50; B R 6 60 88 34
view_split_vertical: B R 6 6 34 88; L8 l 50 4 50 96; B R 60 6 34 88
view_comfy: {';'.join(f'B R {4+24*i} {14+26*j} 20 20' for i in range(4) for j in range(3))}
view_compact: {';'.join(f'B R {4+24*i} {24+28*j} 20 24' for i in range(4) for j in range(2))}
view_gallery: B R 6 8 88 54 3; B R 6 70 24 22; B R 38 70 24 22; B R 70 70 24 22
page_first: L11 l 80 14 44 50 80 86; L11 l 20 12 20 88
page_last: L11 l 20 14 56 50 20 86; L11 l 80 12 80 88
page_layout_body: L7 R 8 8 84 84; L6 l 8 26 92 26; L6 l 8 74 92 74; K R 30 36 40 28
page_layout_footer: L7 R 8 8 84 84; K R 8 68 84 24
page_layout_header: L7 R 8 8 84 84; K R 8 8 84 24
page_layout_header_footer: L7 R 8 8 84 84; K R 8 8 84 22; K R 8 70 84 22
page_layout_sidebar_left: L7 R 8 8 84 84; K R 8 8 28 84
page_layout_sidebar_right: L7 R 8 8 84 84; K R 64 8 28 84
page_next: B d M16 6 H56 L76 26 V50 H16 Z M16 62 V94 H76 V80; L8 l 34 62 92 62; L8 l 76 46 92 62 76 78
chart_bar: L7 l 8 6 8 92 94 92; K R 22 46 15 40; K R 45 20 15 66; K R 68 34 15 52
chart_histogram: L7 l 8 6 8 92 94 92; K R 20 60 14 26; K R 34 40 14 46; K R 48 18 14 68; K R 62 34 14 52; K R 76 56 14 30
chart_line: L7 l 8 6 8 92 94 92; L8 l 20 72 42 48 58 60 88 22
chart_line_variant: L10 l 6 80 36 48 56 64 94 20
chart_areaspline: L7 l 8 6 8 92 94 92; K d M18 84 V60 Q30 40 44 52 Q58 64 88 18 V84 Z
chart_areaspline_variant: K d M6 92 V60 Q26 30 44 46 Q62 62 94 10 V92 Z
chart_pie: B d M46 12 A40 40 0 1 0 88 54 H46 Z; B d M56 4 A40 40 0 0 1 96 44 H56 Z
chart_arc: B d M50 50 L14 26 A43 43 0 0 0 50 93 Z; B d M56 46 L20 20 A43 43 0 0 1 56 3 Z; B d M58 54 V93 A43 43 0 0 0 92 30 Z
chart_bubble: B c 30 64 24; B c 70 32 26; B c 74 78 14
chart_gantt: L7 l 8 6 8 92 94 92; K R 20 14 30 14 3; K R 38 38 32 14 3; K R 56 62 34 14 3
chart_timeline: L7 l 8 6 8 92 94 92; K R 20 20 34 14; K R 34 44 40 14; K R 22 68 22 14; K R 60 68 28 14
chart_timeline_variant: L7 l 12 72 34 46 54 60 88 26; B c 12 72 9; B c 34 46 9; B c 54 60 9; B c 88 26 9
chart_timeline_variant_shimmer: L7 l 12 78 34 56 54 68 86 40; B c 12 78 8; B c 34 56 8; B c 54 68 8; B c 86 40 8; K p 24 6 29 19 42 24 29 29 24 42 19 29 6 24 19 19; K p 66 4 69 13 78 16 69 19 66 28 63 19 54 16 63 13
chart_scatter_plot: L7 l 8 6 8 92 94 92; K c 28 66 7; K c 44 44 7; K c 58 70 7; K c 64 24 7; K c 82 46 7
chart_scatter_plot_hexbin: L7 l 8 6 8 92 94 92; K p 40 14 50 20 50 32 40 38 30 32 30 20; K p 64 14 74 20 74 32 64 38 54 32 54 20; K p 52 36 62 42 62 54 52 60 42 54 42 42; K p 28 58 38 64 38 76 28 82 18 76 18 64; K p 78 48 88 54 88 66 78 72 68 66 68 54
chart_bar_stacked: L7 l 8 6 8 92 94 92; K R 22 50 15 36; K R 45 44 15 42; K R 68 58 15 28; L5 R 24 30 11 14; L5 R 47 12 11 26; L5 R 70 32 11 20
chart_line_stacked: L7 l 8 6 8 92 94 92; L7 l 20 78 42 56 60 66 88 40; L7 l 20 54 42 30 60 40 88 12
chart_multiline: L7 l 8 6 8 92 94 92; L6 l 20 74 40 34 58 60 88 16; L6 l 20 42 44 64 66 24 88 54
chart_multiple: K R 6 50 14 42; K R 26 28 14 64; L7 l 52 8 52 40 94 40; L7 l 60 30 72 18 92 24; K c 74 74 20; W5 l 74 74 74 54; W5 l 74 74 92 82
chart_donut: L20 c 50 50 34; W6 l 50 50 50 4; W6 l 50 50 92 66; W6 l 50 50 14 72
chart_donut_variant: L20 a 50 50 34 100 260; L20 a 50 50 34 -20 80; L20 a 50 50 34 280 320
chart_bell_curve: L7 l 6 92 94 92; L8 q 8 82 26 74 38 36 50 16 62 36 74 74 92 82
chart_bell_curve_cumulative: L7 l 8 6 8 92 94 92; L8 q 14 82 36 76 52 48 66 22 90 16
chart_tree: K R 6 6 40 88 2; K R 54 6 40 40 2; K R 54 54 18 40 2; K R 78 54 16 40 2
chart_sankey: K d M6 6 C46 6 46 30 94 30 V52 C46 52 46 38 6 38 Z; K d M6 94 C46 94 46 64 94 62 V84 C50 84 40 94 34 94 Z
chart_sankey_variant: L7 d M6 14 C50 14 50 36 94 36; L7 d M6 34 C50 34 50 56 94 56; L7 d M6 88 C50 88 50 72 94 72; L7 d M6 62 C40 62 50 14 94 14
chart_ppf: L7 l 8 6 8 92 94 92; L8 d M8 24 C46 24 76 54 76 92; K c 42 44 7
chart_box: B R 6 6 88 88 8; D11 l 29 44 29 78; D11 l 50 22 50 78; D11 l 71 56 71 78
chart_box_plus_outline: L7 l 58 8 8 8 8 92 92 92 92 42; L10 l 29 46 29 76; L10 l 50 30 50 76; L10 l 71 58 71 76; L8 l 80 4 80 34; L8 l 65 19 95 19
chart_waterfall: L7 l 8 6 8 92 94 92; K R 18 56 14 28; K R 36 34 14 24; K R 54 16 14 20; K R 72 16 14 68
''')
@gen
def viewout(n):
    if n=='page_previous': return lambda s: place(get('page_next',s),50,50,100,0,True)
# ---- many to many
@gen
def relations(n):
    if not n.startswith('relation_'): return
    a,b=n[9:].split('_to_'); 
    def end(k,left):
        X=(lambda x:x) if left else (lambda x:100-x); o=[]
        if k=='many': o=[f'L6 l {X(6)} 26 {X(30)} 50 {X(6)} 74']
        elif k=='one': o=[f'L6 l {X(20)} 28 {X(20)} 72']
        elif k=='only_one': o=[f'L6 l {X(14)} 28 {X(14)} 72',f'L6 l {X(28)} 28 {X(28)} 72']
        elif k=='one_or_many': o=[f'L6 l {X(4)} 26 {X(24)} 50 {X(4)} 74',f'L6 l {X(33)} 28 {X(33)} 72']
        elif k=='zero_or_many': o=[f'L6 l {X(3)} 26 {X(18)} 50 {X(3)} 74',f'HL6 c {X(31)} 50 10']
        elif k=='zero_or_one': o=[f'L6 l {X(12)} 28 {X(12)} 72',f'HL6 c {X(31)} 50 10']
        return o
    e=end(a,True)+end(b,False); return 'L6 l 4 50 96 50;'+';'.join(e)
''
