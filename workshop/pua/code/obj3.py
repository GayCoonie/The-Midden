"""obj3.py - things, F to M"""
from obj2 import *
EM='B c 50 50 45'
EY='D c 33 40 6.4; D c 67 40 6.4'
GH='B c 50 24 14'
JAR='B d M40 6 H60 V34 L88 84 Q92 94 82 94 H18 Q8 94 12 84 L40 34 Z'
PIN='B d M50 4 C70 4 84 18 84 37 C84 60 58 80 50 96 C42 80 16 60 16 37 C16 18 30 4 50 4 Z'
MAPP='B p 6 18 34 8 66 20 94 10 94 82 66 92 34 80 6 90; D5 l 34 10 34 80; D5 l 66 20 66 90'
FUN='B d M6 8 H94 V16 L62 52 V82 L38 96 V52 L6 16 Z'
SCR='B R 5 10 90 80 6'
NOTE='B d M12 6 H88 Q94 6 94 12 V66 L66 94 H12 Q6 94 6 88 V12 Q6 6 12 6 Z; D5 l 66 92 66 66 92 66'
PH='B d M22 6 L36 6 Q40 6 41 10 L45 28 Q46 32 43 35 L33 43 Q42 60 58 68 L66 58 Q69 55 73 56 L90 60 Q94 61 94 65 V80 Q94 92 82 92 C44 92 10 56 10 18 Q10 6 22 6 Z'
KEY='B c 26 50 21; D c 26 50 8; K p 44 43 96 43 96 57 88 57 88 68 76 68 76 57 44 57'
KBD='B R 4 20 92 60 6; '+'; '.join(f'D R {13+12.5*i} {30+13*j} 7.5 7.5' for i in range(6) for j in range(2))+'; D R 28 57 44 8'
BULB='B d M50 4 A32 32 0 0 1 82 36 C82 50 70 58 66 68 V74 H34 V68 C30 58 18 50 18 36 A32 32 0 0 1 50 4 Z; K R 35 79 30 7 2; K R 40 89 20 7 3'
MIC='B R 34 4 32 56 16; L8 d M18 44 A32 32 0 0 0 82 44; L8 l 50 76 50 90; K R 30 88 40 7 2'
MIV='B p 40 30 68 56 24 92 10 80; B c 68 28 23; D5 l 52 12 84 44'
MOV='B R 4 30 92 58 4; B p 4 22 90 4 94 18 6 36; D7 l 24 16 32 30; D7 l 46 12 54 26; D7 l 68 7 76 21'
NOTEBK='B R 14 5 74 90 6; D5 l 32 6 32 94; L6 l 6 22 22 22; L6 l 6 42 22 42; L6 l 6 62 22 62; L6 l 6 82 22 82'
SCREW='B R 40 4 20 40 6; K R 46 44 8 34; K p 42 78 58 78 54 96 46 96'
WR='B d M94 24 A24 24 0 0 1 62 48 L30 92 Q20 98 10 90 Q2 80 8 70 L52 38 A24 24 0 0 1 76 6 L62 20 L66 34 L80 38 Z; D c 20 80 5'
HEAD='B d M46 4 C74 4 88 20 88 44 C88 58 80 66 76 72 V96 H34 V82 H24 Q16 82 16 74 V60 L6 56 L16 38 C16 18 28 4 46 4 Z'
MSG=BUB
GM='R 6 6 88 88 8'
def emo(n,s): return f'emoticon_{n}: {EM}; {s}'
SM='D7 q 28 60 50 82 72 60'
add('\n'.join([emo('happy_',f'{EY}; D d M26 56 H74 A24 24 0 0 1 26 56 Z'),
 'emoticon: '+EM+'; '+EY+'; D d M26 56 H74 A24 24 0 0 1 26 56 Z',
 emo('happy',f'{EY}; {SM}'),emo('sad',f'{EY}; D7 q 28 76 50 54 72 76'),emo('frown',f'{EY}; D7 q 32 72 50 58 68 72'),emo('neutral',f'{EY}; D7 l 32 66 68 66'),
 emo('cool',f'D d M14 34 H86 L80 50 Q76 54 66 54 Q56 54 53 42 H47 Q44 54 34 54 Q24 54 20 50 Z; D7 q 32 66 50 80 68 66'),
 emo('devil',f'{EY}; {SM}; K p 14 24 6 2 34 10; K p 86 24 94 2 66 10; D6 l 24 28 42 36; D6 l 76 28 58 36'),
 emo('tongue',f'{EY}; D7 l 28 60 72 60; D d M46 62 H66 V76 A10 10 0 0 1 46 76 Z'),
 emo('angry',f'D c 34 44 6; D c 66 44 6; D7 l 22 28 44 38; D7 l 78 28 56 38; D7 q 30 76 50 58 70 76'),
 emo('cry',f'{EY}; D7 q 32 74 50 60 68 74; D d M74 50 C80 60 84 64 84 69 A10 9 0 0 1 64 69 C64 64 68 60 74 50 Z'),
 emo('dead',f'D6 l 24 32 42 48; D6 l 42 32 24 48; D6 l 58 32 76 48; D6 l 76 32 58 48; D7 q 30 76 50 58 70 76'),
 emo('excited',f'D6 l 24 44 33 34 42 44; D6 l 58 44 67 34 76 44; D d M26 56 H74 A24 24 0 0 1 26 56 Z'),
 emo('kiss',f'{EY}; D6 d M46 56 Q58 58 52 65 Q48 67 46 67 Q60 68 54 76 Q50 80 44 80'),
 emo('wink',f'D c 33 40 6.4; D6 l 58 42 76 38; {SM}'),
 emo('confused',f'{EY}; D7 l 32 72 68 62'),
 emo('lol',f'D6 l 24 32 42 42 24 48; D6 l 76 32 58 42 76 48; D d M26 56 H74 A24 24 0 0 1 26 56 Z'),
 emo('sick',f'{EY}; D7 q 26 68 34 60 42 68 50 76 58 68 66 60 74 68')]))
FM='B c 50 50 45; D d M14 44 C34 42 48 32 54 20 C62 32 74 40 88 40 A40 40 0 1 1 14 44 Z; K c 34 56 5; K c 66 56 5'
FW='B c 50 50 45; D d M12 40 C24 38 40 30 50 14 C60 30 76 38 88 40 C92 64 74 88 50 88 C26 88 8 64 12 40 Z; K c 34 56 5; K c 66 56 5'
FH={'file':FILE,'head':HEAD}
def fl(n,s): return f'file_{n}: {FILE}; {s}'
add(f'''
account_wrench: @account; @@wrench 76 74 50
advertisements: {SCR}; D t 50 50 40 AD
alert_octagram: B p {' '.join(f'{50+r*math.sin(i*math.pi/8):.1f} {50-r*math.cos(i*math.pi/8):.1f}' for i in range(16) for r in [48 if i%2==0 else 36])}; D p 44 26 56 26 54 56 46 56; D c 50 70 6
octagram: B p {' '.join(f'{50+r*math.sin(i*math.pi/8):.1f} {50-r*math.cos(i*math.pi/8):.1f}' for i in range(16) for r in [48 if i%2==0 else 36])}
arm_flex: B d M8 60 L24 10 H44 L46 22 L36 26 L34 44 C50 30 78 34 92 54 V78 C70 92 24 90 8 60 Z; D5 q 56 48 68 44 78 50
align_horizontal_center: L7 l 50 4 50 96; K R 16 20 68 22 2; K R 28 58 44 22 2
align_horizontal_left: L7 l 9 4 9 96; K R 18 20 72 22 2; K R 18 58 44 22 2
align_horizontal_right: L7 l 91 4 91 96; K R 10 20 72 22 2; K R 38 58 44 22 2
align_vertical_center: L7 l 4 50 96 50; K R 20 16 22 68 2; K R 58 28 22 44 2
align_vertical_top: L7 l 4 9 96 9; K R 20 18 22 72 2; K R 58 18 22 44 2
align_vertical_bottom: L7 l 4 91 96 91; K R 20 10 22 72 2; K R 58 38 22 44 2
align_horizontal_distribute: L7 l 9 8 9 92; L7 l 91 8 91 92; K R 36 20 28 60 3
align_vertical_distribute: L7 l 8 9 92 9; L7 l 8 91 92 91; K R 20 36 60 28 3
beehive: @beehive_outline
bicycle: L6 c 22 66 18; L6 c 78 66 18; L6 l 22 66 38 34 68 34 50 66 22 66; L6 l 50 66 36 28; L6 l 30 28 44 28; L6 l 78 66 64 22 76 22
bicycle_basket: @bicycle; B R 70 10 26 18 3
bicycle_electric: L6 c 22 74 16; L6 c 78 74 16; L6 l 22 74 38 46 68 46 50 74 22 74; L6 l 50 74 36 40; L6 l 30 40 44 40; L6 l 78 74 66 36 78 36; K p 56 0 40 20 50 20 44 34 64 14 54 14
bicycle_penny_farthing: L7 c 36 58 34; L7 c 82 80 13; L7 l 36 58 44 16 60 24 82 80; L7 l 34 14 52 14; K c 36 58 5
bicycle_cargo: L6 c 20 72 16; L6 c 80 72 16; L6 l 20 72 34 40 50 72 20 72; L6 l 50 72 80 72; L6 l 34 40 28 30; L6 l 20 30 38 30; B R 54 40 34 22 3
bike: @bicycle
bike_fast: @bicycle 58 50 80; L6 l 0 36 14 36; L6 l 0 52 10 52; L6 l 0 68 8 68
billboard: B R 6 12 88 48 4; L7 l 26 60 26 92; L7 l 74 60 74 92; L5 l 24 4 24 12; L5 l 50 4 50 12; L5 l 76 4 76 12; D6 l 20 28 60 28; D6 l 20 42 46 42
billiards: B c 50 50 45; D c 50 36 20; K t 50 36 28 8
billiards_rack: K c 50 18 11; K c 37 41 11; K c 63 41 11; K c 24 64 11; K c 50 64 11; K c 76 64 11; L6 p 50 -8 102 82 -2 82
bowl: B d M4 44 H96 C96 66 82 80 68 86 V92 H32 V86 C18 80 4 66 4 44 Z; L7 l 58 34 84 6
bowl_mix: B d M4 48 H96 C96 70 82 84 68 88 V94 H32 V88 C18 84 4 70 4 48 Z; L7 l 50 40 66 6; L7 l 62 40 80 10
cards_playing_club: B R 20 5 60 90 6; D c 50 36 10; D c 38 52 10; D c 62 52 10; D p 47 48 53 48 58 74 42 74
cards_playing_spade: B R 20 5 60 90 6; D d M50 24 C64 38 74 46 72 56 C68 66 58 64 54 60 L58 74 H42 L46 60 C42 64 32 66 28 56 C26 46 36 38 50 24 Z
cellphone_charging: {PHONE}; D p 56 24 36 52 48 52 44 72 64 44 52 44
checkbox_outline: L7 R 9 9 82 82 9; L11 l 26 52 43 69 75 34
checkbox_multiple_outline: L7 R 28 6 66 66 7; L9 l 42 40 55 53 80 26; L7 l 8 26 8 92 74 92
chili_alert: @chili_mild 42 50 90; K R 84 20 10 40 2; K c 89 74 6
coolant_temperature: L8 l 46 4 46 52; K c 46 58 10; L6 l 54 14 68 14; L6 l 54 28 68 28; L6 l 54 42 68 42; L7 q 4 74 18 66 32 74 46 82 60 74 74 66 90 74; L7 q 4 92 18 84 32 92 46 100 60 92 74 84 90 92
cosine_wave: L8 l 8 4 8 96; L8 q 8 16 26 24 38 50 56 86 72 60 92 22
counter: B R 5 22 90 56 6; D t 28 50 32 0; D t 72 50 32 1; D5 l 50 24 50 76
currency_eth: @sg_ethereum
dome_light: B d M12 34 H88 A38 36 0 0 1 12 34 Z; K R 6 24 88 9 2; L6 l 50 80 50 94; L6 l 20 72 12 84; L6 l 80 72 88 84
dots_square: {';'.join(f'K c {18+32*i} {18+32*j} 9' for i in range(3) for j in range(3) if (i,j)!=(1,1))}
dumbbell: B R 4 36 12 28 3; B R 16 24 16 52 4; K R 32 43 36 14; B R 68 24 16 52 4; B R 84 36 12 28 3
egg_easter: B d M50 4 C68 4 84 34 84 58 A34 36 0 0 1 16 58 C16 34 32 4 50 4 Z; D6 l 18 50 30 40 42 50 54 40 66 50 78 40 84 46; D c 34 70 5; D c 50 70 5; D c 66 70 5; D c 50 24 5
eiffel_tower: B p 47 4 53 4 56 32 62 32 62 40 58 40 66 66 74 66 74 74 70 74 82 96 64 96 50 78 36 96 18 96 30 74 26 74 26 66 34 66 42 40 38 40 38 32 44 32; K R 40 32 20 7; K R 30 66 40 8
eight_track: B R 6 14 88 72 5; D R 20 24 60 24; D c 32 66 8; D c 68 66 8
ellipse: B e 50 50 46 30
excavator: B p 6 52 40 52 40 26 58 26 58 66 6 66; B d M14 72 H56 A9 9 0 0 1 56 92 H14 A9 9 0 0 1 14 72 Z; L8 l 54 44 74 10 92 46; B p 80 44 100 52 92 70 74 66; D R 45 32 8 14
face_man: {FM}
face_woman: {FW}
face_man_shimmer: @face_man 44 54 88; K p 84 4 88 16 100 20 88 24 84 36 80 24 68 20 80 16
face_woman_shimmer: @face_woman 44 54 88; K p 84 4 88 16 100 20 88 24 84 36 80 24 68 20 80 16
face_man_profile: {HEAD}; D d M30 20 C40 34 60 34 78 28 C74 14 40 8 30 20 Z; D c 32 44 5; D7 l 22 66 36 66
face_woman_profile: B d M48 4 C80 4 90 26 90 50 V84 H70 V96 H36 V82 H24 Q16 82 16 74 V60 L6 56 L16 38 C16 18 28 4 48 4 Z; D d M26 26 C44 32 56 26 62 18 C64 36 60 60 62 76 H44 Q26 76 26 66 Z; K c 34 46 5
face_agent: {FM}; L7 d M8 58 V44 A42 42 0 0 1 92 44 V60; K R 2 46 13 22 4; K R 85 46 13 22 4; L6 q 90 68 86 84 58 88
face_mask: {EM}; D d M28 48 Q50 38 72 48 V68 Q62 84 50 84 Q38 84 28 68 Z; D5 l 8 42 28 50; D5 l 92 42 72 50; D c 32 32 5; D c 68 32 5; K R 36 56 28 5; K R 38 66 24 5
face_recognition: L7 l 5 24 5 6 24 6; L7 l 76 6 95 6 95 24; L7 l 95 76 95 94 76 94; L7 l 24 94 5 94 5 76; K c 34 36 6; K c 66 36 6; L6 l 50 34 50 54 44 54; L7 q 32 66 50 80 68 66
family_tree: B c 24 18 12; B c 76 18 12; B c 24 82 12; B c 76 82 12; L6 l 24 30 24 50 76 50 76 30; L6 l 50 50 50 60; L6 l 24 70 24 60 76 60 76 70
fan: B d M44 42 C24 34 26 6 48 6 C66 6 64 24 56 40 Z; B d M58 44 C66 24 94 26 94 48 C94 66 76 64 60 56 Z; B d M56 58 C76 66 74 94 52 94 C34 94 36 76 44 60 Z; B d M42 56 C34 76 6 74 6 52 C6 34 24 36 40 44 Z; HB c 50 50 9
fan_auto: @fan 42 44 84; HK t 80 78 40 A
fast_forward: B p 6 14 50 50 6 86; B p 50 14 94 50 50 86
rewind: B p 94 14 50 50 94 86; B p 50 14 6 50 50 86
fax: B R 4 34 22 56 4; B R 30 44 64 46 4; B p 38 6 70 6 84 20 84 44 38 44; D c 60 62 4.6; D c 74 62 4.6; D c 60 76 4.6; D c 74 76 4.6; D R 38 58 12 20; D5 l 48 24 74 24
feature_search: B R 5 14 62 56 5; D6 l 14 26 40 26; D6 l 14 40 30 40; HL7 c 60 56 20; HL9 l 74 70 92 90
fence: B p 6 24 16 10 26 24 26 94 6 94; B p 40 24 50 10 60 24 60 94 40 94; B p 74 24 84 10 94 24 94 94 74 94; K R 0 38 100 8; K R 0 70 100 8
fence_electric: @fence 50 58 88; HK p 56 -6 36 22 48 22 42 44 66 14 54 14
fencing: L6 l 6 6 80 80; L6 l 94 6 20 80; L6 a 78 78 14 -60 160; L6 a 22 78 14 20 240; L8 l 84 84 94 94; L8 l 16 84 6 94
ferry: B p 22 40 50 30 78 40 78 24 66 24 66 10 34 10 34 24 22 24; B d M8 48 L50 34 L92 48 L82 80 Q74 86 66 80 Q50 92 34 80 Q26 86 18 80 Z; L7 q 4 92 20 86 34 94 50 100 66 94 80 86 96 92; D5 l 50 38 50 76
file_chart: {FILE}; D R 28 62 10 20; D R 45 46 10 36; D R 62 54 10 28
file_delimited: {FILE}; D t 50 60 34 ,,
file_document: {FILE}; D6 l 28 44 70 44; D6 l 28 60 70 60; D6 l 28 76 54 76
text_box: B R 6 6 88 88 7; D7 l 22 30 78 30; D7 l 22 50 78 50; D7 l 22 70 58 70
file_excel: {FILE}; D7 l 34 44 64 80; D7 l 64 44 34 80
file_excel_box: B R 6 6 88 88 7; D9 l 30 26 70 74; D9 l 70 26 30 74
file_image: {FILE}; D p 26 84 42 56 54 72 62 62 74 84; D c 36 40 6
file_music: {FILE}; @?music_note 50 62 50
file_jpg_box: B R 6 6 88 88 7; D t 50 50 34 JPG
file_pdf_box: B R 6 6 88 88 7; D t 50 50 34 PDF
file_gif_box: B R 6 6 88 88 7; D t 50 50 34 GIF
file_png_box: B R 6 6 88 88 7; D t 50 50 34 PNG
file_powerpoint: {FILE}; D t 50 62 46 P
file_powerpoint_box: B R 6 6 88 88 7; D t 50 50 60 P
file_word: {FILE}; D t 50 62 42 W
file_word_box: B R 6 6 88 88 7; D t 50 50 56 W
file_presentation_box: B R 6 6 88 88 7; D6 R 20 28 60 44
file_send: {FILE}; HL8 l 50 74 90 74; HL8 l 76 60 92 74 76 88
file_code: {FILE}; D7 l 42 46 28 62 42 78; D7 l 58 46 72 62 58 78
file_hidden: L6 l 16 24 16 6 34 6; L6 l 44 6 60 6; L6 l 60 8 60 28 82 28; L6 l 68 14 84 30; L6 l 84 40 84 56; L6 l 84 68 84 94 70 94; L6 l 58 94 42 94; L6 l 30 94 16 94 16 80; L6 l 16 68 16 52; L6 l 16 42 16 32
file_tree: B R 4 6 36 22 3; B R 56 38 40 22 3; B R 56 72 40 22 3; L6 l 22 28 22 83 56 83; L6 l 22 49 56 49
file_restore: {FILE}; D6 a 50 62 17 -150 130; D p 26 58 48 54 38 74
file_undo: {FILE}; D7 l 32 58 58 58; D7 a 58 68 10 -90 90; D7 l 58 78 36 78; D p 40 44 40 72 22 58
file_cabinet: B R 14 5 72 90 5; D5 l 14 35 86 35; D5 l 14 65 86 65; D6 l 40 20 60 20; D6 l 40 50 60 50; D6 l 40 80 60 80
file_replace: B d M6 6 H46 L62 22 V60 H6 Z; HB d M40 34 H76 L94 52 V96 H40 Z; D5 l 74 36 74 54 92 54
file_cad: {FILE}; D t 50 62 24 CAD
file_cad_box: B R 6 6 88 88 7; D t 50 50 32 CAD
file_swap: {FILE}; D6 l 30 52 68 52; D6 l 56 40 70 52 56 64; D6 l 70 74 32 74; D6 l 44 62 30 74 44 86
file_table_box: B R 6 6 88 88 7; D5 R 20 22 60 56; D5 l 20 40 80 40; D5 l 20 60 80 60; D5 l 44 22 44 78
file_phone: {FILE}; @?phone 50 60 44
file_sign: {FILE}; L6 q 6 96 24 84 34 92 44 98 52 90; HB p 60 70 88 44 98 54 70 82 58 84
file_rotate_left: {FILE}; D6 a 50 62 17 -30 240; D p 24 58 46 52 38 74
file_rotate_right: {FILE}; D6 a 50 62 17 -60 210; D p 76 58 54 52 62 74
film: @filmstrip
filmstrip: B R 14 5 72 90 3; {';'.join(f'D R 20 {12+20*i} 9 10;D R 71 {12+20*i} 9 10' for i in range(4))}; D R 37 12 26 34; D R 37 54 26 34
filmstrip_box: B R 5 14 90 72 4; {';'.join(f'D R {12+20*i} 20 10 8;D R {12+20*i} 72 10 8' for i in range(4))}; D p 40 36 64 50 40 64
filter: {FUN}
filter_variant: L9 l 8 24 92 24; L9 l 24 50 76 50; L9 l 40 76 60 76
filter_menu: @filter 36 50 92; L6 l 74 62 98 62; L6 l 74 76 98 76; L6 l 74 90 98 90
finance: K R 8 52 14 40; K R 30 36 14 56; K R 52 58 14 34; K R 74 42 14 50; L6 l 8 32 34 12 56 34 92 8
find_replace: L7 c 30 30 20; L9 l 44 44 56 56; L6 a 60 62 28 -20 110; L6 l 84 62 90 50 98 64; B p 66 80 90 56 98 64 74 88 62 92
fingerprint: L6 d M24 82 C36 66 36 52 36 46 A14 14 0 0 1 64 46 C64 62 60 80 52 92; L6 l 50 46 50 54; L6 q 50 54 48 72 38 88; L6 d M14 68 C20 58 20 48 20 44 A30 30 0 0 1 80 44 C80 60 78 70 74 82; L6 q 26 12 50 4 76 14
fire: B d M54 4 C58 24 82 36 82 62 A32 33 0 0 1 18 62 C18 46 28 38 30 26 C38 32 42 40 42 46 C50 36 56 22 54 4 Z; D d M52 50 C54 62 66 64 66 76 A15 13 0 0 1 36 76 C36 66 48 64 52 50 Z
fire_circle: B c 50 50 45; D d M52 16 C56 32 74 40 74 60 A24 24 0 0 1 26 60 C26 48 34 42 36 32 C42 38 44 42 44 46 C50 40 54 30 52 16 Z
fire_hydrant: B d M32 36 V28 A18 18 0 0 1 68 28 V36 Z; B R 26 36 48 9 2; B R 34 45 32 40; B R 26 85 48 10 2; B R 14 52 20 16 3; B R 66 52 20 16 3; D c 50 60 8
fire_extinguisher: B d M34 40 Q34 26 52 26 Q70 26 70 40 V90 Q70 95 65 95 H39 Q34 95 34 90 Z; K R 46 14 12 12; L7 l 52 14 82 6; L7 l 52 14 82 22; L7 d M46 18 Q18 20 18 56; D R 42 52 20 18
fireplace: B d M4 6 H96 V18 H90 V94 H72 V40 H28 V94 H10 V18 H4 Z; K d M52 44 C54 56 66 60 66 74 A16 15 0 0 1 34 74 C34 64 42 62 44 54 C48 58 48 60 48 62 C52 56 53 52 52 44 Z; K R 28 90 44 5
fireplace_off: @off_fireplace
firewire: K c 50 88 8; L7 l 50 88 50 12; K p 50 0 62 20 38 20; L6 l 50 70 26 50 26 38; K c 26 32 8; L6 l 50 60 76 42 76 32; K R 68 18 16 14
fishbowl: B d M28 8 H72 V18 A42 40 0 1 1 28 18 Z; D5 l 14 46 86 46; D d M34 66 Q46 54 58 64 L68 56 V76 L58 70 Q46 80 34 66 Z
fit_to_page: B R 6 6 88 88 6; D7 l 50 18 50 40; D7 l 50 60 50 82; D7 l 18 50 40 50; D7 l 60 50 82 50; D6 l 40 28 50 17 60 28; D6 l 40 72 50 83 60 72; D6 l 28 40 17 50 28 60; D6 l 72 40 83 50 72 60
fit_to_screen: B R 4 14 92 72 6; D R 26 34 48 32; D6 l 14 32 14 24 24 24; D6 l 76 24 86 24 86 32; D6 l 86 68 86 76 76 76; D6 l 24 76 14 76 14 68
flag: B p 18 10 54 10 58 20 90 20 90 64 58 64 54 54 18 54; L8 l 18 6 18 96
flag_variant: B p 18 8 90 8 74 32 90 56 18 56; L8 l 18 6 18 96
flag_triangle: B p 22 6 88 32 22 58; L8 l 22 6 22 96
flag_checkered: B p 18 10 90 10 90 60 18 60; L8 l 18 6 18 96; D R 36 14 18 15; D R 72 14 14 15; D R 22 29 14 15; D R 54 29 18 15; D R 36 44 18 12; D R 72 44 14 12
flare: L6 l 50 2 50 98; L6 l 2 50 98 50; L6 l 24 24 76 76; L6 l 76 24 24 76; HK c 50 50 14
flash: B p 62 4 20 54 44 54 34 96 82 38 54 38
flash_auto: @flash 34 50 92; HK t 80 34 42 A
flash_red_eye: @flash 74 28 52; L6 d M4 66 Q38 30 72 66 Q38 102 4 66 Z; K c 38 66 11
flask: {JAR}; K R 34 2 32 8 2
flask_empty: {JAR}; K R 34 2 32 8 2
flask_round_bottom: B d M40 6 H60 V34 A32 32 0 1 1 40 34 Z; K R 34 2 32 8 2; D d M26 60 H74 A24 24 0 0 1 26 60 Z
flask_round_bottom_empty: B d M40 6 H60 V34 A32 32 0 1 1 40 34 Z; K R 34 2 32 8 2
flip_horizontal: L7 l 50 4 50 96; B p 38 18 38 82 6 82; L6 p 62 18 62 82 94 82
flip_vertical: L7 l 4 50 96 50; B p 18 38 82 38 82 6; L6 p 18 62 82 62 82 94
flip_to_back: L7 R 34 6 60 60; L7 l 22 34 6 34 6 94 66 94 66 80; K R 34 6 60 9
flip_to_front: B R 34 6 60 60 4; {';'.join(f'K R 6 {30+22*i} 8 12;K R {6+22*i} 86 12 8' for i in range(3))}
floor_lamp: B d M34 6 H66 L78 38 H22 Z; L8 l 50 38 50 88; K R 28 88 44 8 2
floor_lamp_dual: B p 6 14 34 4 42 26 14 36; B p 94 14 66 4 58 26 86 36; L7 l 34 30 50 44 66 30; L7 l 50 44 50 90; K R 30 88 40 8 2
floor_lamp_torchiere: B d M22 8 H78 L62 26 H38 Z; L7 l 50 26 50 90; K R 30 88 40 8 2
floor_lamp_torchiere_variant: B d M22 8 H78 A28 20 0 0 1 22 8 Z; L7 l 50 26 50 90; K R 30 88 40 8 2
floor_plan: L7 R 6 6 88 88; L7 l 6 44 34 44; L7 l 50 44 50 6; L7 l 50 62 50 94; L7 l 50 62 72 62; L6 l 34 44 48 58
floppy: @content_save
floppy_variant: B d M6 6 H94 V94 H16 L6 84 Z; D R 24 14 52 32; D R 30 62 40 30; K R 36 66 12 22
flower_pollen: @flower; K c 10 86 5; K c 90 86 5; K c 10 14 5
focus_auto: L7 l 6 26 6 6 26 6; L7 l 74 6 94 6 94 26; L7 l 94 74 94 94 74 94; L7 l 26 94 6 94 6 74; K t 50 50 52 A
focus_field: L7 l 6 30 6 14 22 14; L7 l 78 14 94 14 94 30; L7 l 94 70 94 86 78 86; L7 l 22 86 6 86 6 70; K c 50 50 9
focus_field_horizontal: L7 l 16 22 6 22 6 78 16 78; L7 l 84 22 94 22 94 78 84 78; L8 l 26 50 74 50
focus_field_vertical: L7 l 22 16 22 6 78 6 78 16; L7 l 22 84 22 94 78 94 78 84; L8 l 50 26 50 74
folder_image: {FOLD}; D p 18 78 38 48 52 66 62 54 80 78
folder_multiple_image: @folder 56 44 86; D p 32 70 48 46 60 60 68 50 82 70; L7 l 6 32 6 92 82 92
folder_zip: {FOLD}; {';'.join(f'D R {62 if i%2 else 70} {30+9*i} 8 9' for i in range(5))}
folder_pound: {FOLD}; D t 50 57 42 #
folder_swap: {FOLD}; D6 l 28 48 72 48; D6 l 60 36 74 48 60 60; D6 l 72 70 28 70; D6 l 40 58 26 70 40 82
folder_music: {FOLD}; @?music_note 50 57 46
folder_hidden: L7 l 5 36 5 15 20 15; L7 l 28 15 38 15 48 26 58 26; L7 l 70 26 95 26 95 40; L7 l 95 52 95 66; L7 l 95 78 95 87 80 87; L7 l 66 87 48 87; L7 l 34 87 18 87; L7 l 5 87 5 74; L7 l 5 62 5 48
folder_wrench: {FOLD}; @?wrench 50 57 46
food: B d M4 56 H52 L48 94 H10 Z; L6 l 34 54 42 18 56 14; B d M58 46 A20 14 0 0 1 98 46 Z; B R 58 52 38 8 3; B d M58 66 H96 V78 Q96 86 88 86 H66 Q58 86 58 78 Z
food_fork_drink: L6 l 14 6 14 30; L6 l 24 6 24 30; L6 l 34 6 34 30; B d M10 28 H38 Q38 44 28 48 V94 H20 V48 Q10 44 10 28 Z; B d M54 24 H92 L86 94 H60 Z; L6 l 74 24 80 4 92 4
food_halal: B c 50 50 44; D t 50 48 40 ح
food_kosher: B c 50 50 44; D t 50 50 50 K
food_variant: B d M6 44 H94 A44 44 0 0 1 72 82 V92 H28 V82 A44 44 0 0 1 6 44 Z; L6 l 34 38 26 6; L6 l 50 38 70 4; L6 l 60 38 84 10
foot_print: B d M28 6 C42 6 46 22 44 38 C43 48 40 52 38 58 L20 60 C18 50 12 44 12 30 C12 16 18 6 28 6 Z; B d M20 66 L38 64 C40 76 34 82 30 82 C24 82 20 76 20 66 Z; B d M72 20 C82 20 88 30 88 44 C88 58 82 64 80 74 L62 72 C60 66 57 62 56 52 C54 36 58 20 72 20 Z; B d M62 78 L80 80 C80 90 76 96 70 96 C66 96 60 90 62 78 Z
football_helmet: B d M6 56 C6 24 28 8 52 8 C76 8 92 24 94 46 H64 L58 74 H30 C16 74 6 68 6 56 Z; L7 l 60 60 92 60 86 86 58 86 56 74; L6 l 74 60 72 86; D c 40 54 6
forest: @tree_evergreen_ 30 46 74; @tree_evergreen_ 72 52 70
tree_evergreen_: B p 50 2 74 34 64 34 82 60 70 60 90 84 10 84 30 60 18 60 36 34 26 34; K R 43 84 14 14
forklift: B d M22 34 H48 L56 58 V80 H10 V54 H22 Z; D p 30 42 43 42 49 58 30 58; HB c 20 82 10; HB c 46 82 9; L7 l 66 14 66 88 92 88; B R 72 60 22 22
form_dropdown: B R 5 10 90 24 3; D p 72 18 86 18 79 28; L6 R 5 42 90 50; L6 l 18 56 66 56; L6 l 18 76 54 76
form_select: B R 5 28 90 44 5; D p 66 42 86 42 76 58; D6 l 16 50 50 50
form_textarea: L7 R 5 10 90 80 4; L6 l 18 26 60 26; L6 l 18 42 48 42; L6 l 80 80 88 72; L6 l 66 82 88 60
form_textbox: L7 l 62 24 95 24 95 76 62 76; L7 l 38 24 5 24 5 76 38 76; L7 l 50 8 50 92; L6 l 40 8 60 8; L6 l 40 92 60 92; K t 24 50 30 A
form_textbox_password: L7 l 70 28 95 28 95 72 70 72; L7 l 50 28 5 28 5 72 50 72; L7 l 60 10 60 90; K c 20 50 6; K c 38 50 6
form_textbox_lock: @form_textbox; @@sg_lock 78 72 46
forum: B d M12 6 H72 Q78 6 78 12 V48 Q78 54 72 54 H24 L6 70 V12 Q6 6 12 6 Z; K d M86 24 H90 Q95 24 95 30 V95 L78 80 H30 Q24 80 24 74 V66 H86 Z
forward: B d M56 14 L96 48 L56 82 V60 C30 60 14 70 4 88 C8 58 24 38 56 34 Z
fountain: B d M10 74 H90 L82 94 H18 Z; L7 l 50 26 50 70; L6 q 50 26 34 8 20 30 18 44; L6 q 50 26 66 8 80 30 82 44; L6 q 50 34 38 30 34 44 34 56; L6 q 50 34 62 30 66 44 66 56
fountain_pen: B p 70 4 96 30 56 72 16 86 4 98 14 84 28 44; D5 l 14 86 44 56; D c 47 53 6
fountain_pen_tip: B d M50 4 L70 42 L62 70 H38 L30 42 Z; B R 36 76 28 18 3; D5 l 50 10 50 44; D c 50 48 6
fraction_one_half: K t 26 26 44 1; L7 l 14 88 86 12; K t 76 74 44 2
frequently_asked_questions: K t 50 32 40 FAQ; L7 l 10 60 90 60; L7 l 10 78 60 78
fridge: B R 20 4 60 90 6; D5 l 20 38 80 38; D6 l 32 18 32 28; D6 l 32 48 32 64
fridge_top: B d M26 4 H74 Q80 4 80 10 V38 H20 V10 Q20 4 26 4 Z; L6 l 20 38 20 94 80 94 80 38; D6 l 32 18 32 28; L6 l 32 48 32 64
fridge_bottom: B d M20 38 H80 V88 Q80 94 74 94 H26 Q20 94 20 88 Z; L6 l 20 38 20 6 80 6 80 38; D6 l 32 50 32 66; L6 l 32 18 32 28
fridge_industrial: B R 10 6 80 82 4; D5 l 50 6 50 88; D6 l 40 38 40 56; D6 l 60 38 60 56; D5 l 12 18 88 18; L6 l 20 88 20 96; L6 l 80 88 80 96
fridge_variant: B R 14 6 72 84 5; D5 l 50 6 50 64; D5 l 14 64 86 64; D6 l 40 30 40 46; D6 l 60 30 60 46; D6 l 42 74 58 74; L6 l 24 90 24 96; L6 l 76 90 76 96
fuel: @gas_station
fuel_cell: B R 8 20 84 60 5; D9 l 26 50 44 50; D9 l 35 41 35 59; D9 l 58 50 76 50; K R 20 10 14 10; K R 66 10 14 10; K c 50 86 5
fullscreen: L9 l 10 36 10 10 36 10; L9 l 64 10 90 10 90 36; L9 l 90 64 90 90 64 90; L9 l 36 90 10 90 10 64
fullscreen_exit: L9 l 32 6 32 32 6 32; L9 l 68 6 68 32 94 32; L9 l 94 68 68 68 68 94; L9 l 6 68 32 68 32 94
function: L8 d M70 10 Q54 4 50 22 L38 80 Q34 96 18 90; L7 l 28 40 66 40
function_variant: K t 50 50 60 f(x)
furigana_horizontal: K t 50 62 60 漢; L6 l 22 14 78 14
furigana_vertical: K t 40 52 60 漢; L6 l 86 24 86 80
fuse: L8 l 50 2 50 98; B R 28 22 44 56 6; D5 l 28 34 72 34; D5 l 28 66 72 66
fuse_blade: B R 20 8 60 38 5; L10 l 34 46 34 94; L10 l 66 46 66 94; D7 q 34 24 50 12 66 24
gamepad: B p 34 6 66 6 66 34 94 34 94 66 66 66 66 94 34 94 34 66 6 66 6 34 34 34
gamepad_variant: B R 4 24 92 52 26; D8 l 30 38 30 62; D8 l 18 50 42 50; D c 62 58 6; D c 76 42 6
gamepad_circle: B c 50 50 45; D p 43 24 57 24 57 43 76 43 76 57 57 57 57 76 43 76 43 57 24 57 24 43 43 43
gamepad_round: B p 36 6 64 6 64 24 50 38 36 24; B p 36 94 64 94 64 76 50 62 36 76; B p 6 36 6 64 24 64 38 50 24 36; B p 94 36 94 64 76 64 62 50 76 36
{chr(10).join(f"gamepad_circle_{d}: L7 c 50 50 42; L6 p 43 24 57 24 57 43 76 43 76 57 57 57 57 76 43 76 43 57 24 57 24 43 43 43; K p {q}" for d,q in dict(up='43 24 57 24 57 43 50 50 43 43',down='43 76 57 76 57 57 50 50 43 57',left='24 43 24 57 43 57 50 50 43 43',right='76 43 76 57 57 57 50 50 57 43').items())}
{chr(10).join(f"gamepad_round_{d}: L6 p 36 6 64 6 64 24 50 38 36 24; L6 p 36 94 64 94 64 76 50 62 36 76; L6 p 6 36 6 64 24 64 38 50 24 36; L6 p 94 36 94 64 76 64 62 50 76 36; K p {q}" for d,q in dict(up='36 6 64 6 64 24 50 38 36 24',down='36 94 64 94 64 76 50 62 36 76',left='6 36 6 64 24 64 38 50 24 36',right='94 36 94 64 76 64 62 50 76 36').items())}
gamepad_square: B R 5 5 90 90 12; D8 l 30 38 30 62; D8 l 18 50 42 50; D c 62 58 6; D c 76 42 6
gantry_crane: L8 l 12 94 26 18 94 18; L8 l 74 18 88 94; L6 l 4 18 96 18; L6 l 50 18 50 48; B R 38 48 24 20; K R 42 8 16 10
garage: B d M50 6 L94 32 V94 H78 V50 H22 V94 H6 V32 Z; K R 28 56 44 7; K R 28 69 44 7; K R 28 82 44 7
garage_open: B d M50 6 L94 32 V94 H78 V50 H22 V94 H6 V32 Z; @car 50 74 44
garage_variant: B d M50 6 L94 26 V94 H82 V40 H18 V94 H6 V26 Z; K R 24 46 52 7; K R 24 58 52 7; @car 50 82 28
gas_burner: L6 q 30 36 22 22 32 8; L6 q 52 36 44 22 54 8; L6 q 74 36 66 22 76 8; K R 16 42 68 9 2; B R 6 56 88 34 4; D c 30 73 7; D c 70 73 7
gas_cylinder: B d M28 34 Q28 24 50 24 Q72 24 72 34 V88 Q72 95 64 95 H36 Q28 95 28 88 Z; K R 43 12 14 12; L6 l 34 8 66 8; D5 l 28 46 72 46
gas_station: B d M10 94 V12 Q10 5 17 5 H49 Q56 5 56 12 V94 Z; L7 d M56 54 H64 Q70 54 70 60 V78 A9 9 0 0 0 88 78 V36 L72 20; D R 20 15 26 24
gate: L8 l 8 10 8 94; L8 l 92 10 92 94; L6 l 8 30 92 30; L6 l 8 80 92 80; {';'.join(f'L6 l {22+14*i} 22 {22+14*i} 88' for i in range(5))}
gate_open: L8 l 8 10 8 94; L8 l 92 10 92 94; L6 l 8 28 34 40 34 92 8 80; L6 l 92 28 66 40 66 92 92 80; L6 l 21 34 21 86; L6 l 79 34 79 86
gate_and: B d M22 14 H50 A36 36 0 0 1 50 86 H22 Z; L7 l 2 32 22 32; L7 l 2 68 22 68; L7 l 86 50 98 50
gate_nand: B d M22 14 H46 A36 36 0 0 1 46 86 H22 Z; L7 l 2 32 22 32; L7 l 2 68 22 68; B c 89 50 6
gate_or: B d M18 14 H40 C62 14 78 32 86 50 C78 68 62 86 40 86 H18 C32 62 32 38 18 14 Z; L7 l 2 32 26 32; L7 l 2 68 26 68; L7 l 86 50 98 50
gate_nor: B d M18 14 H38 C58 14 74 32 81 50 C74 68 58 86 38 86 H18 C32 62 32 38 18 14 Z; L7 l 2 32 26 32; L7 l 2 68 26 68; B c 89 50 6
gate_xor: B d M28 14 H46 C64 14 78 32 86 50 C78 68 64 86 46 86 H28 C42 62 42 38 28 14 Z; L6 d M14 14 C28 38 28 62 14 86; L7 l 86 50 98 50; L7 l 0 32 20 32; L7 l 0 68 20 68
gate_xnor: B d M28 14 H44 C60 14 74 32 81 50 C74 68 60 86 44 86 H28 C42 62 42 38 28 14 Z; L6 d M14 14 C28 38 28 62 14 86; B c 89 50 6; L7 l 0 32 20 32; L7 l 0 68 20 68
gate_not,gate_buffer_: B p 20 12 78 50 20 88; L7 l 0 50 20 50; B c 88 50 7
gate_buffer: B p 20 12 82 50 20 88; L7 l 0 50 20 50; L7 l 82 50 98 50
gate_arrow_right: @gate 40 50 84; HL8 l 50 50 94 50; HL8 l 80 36 96 50 80 64
gate_arrow_left: @gate 60 50 84; HL8 l 50 50 6 50; HL8 l 20 36 4 50 20 64
gavel: B p 40 6 68 34 56 46 28 18; B p 14 32 42 60 30 72 2 44; B p 34 24 50 40 36 54 20 38; B p 48 48 56 40 96 80 86 90; K R 6 86 46 9 2
gender_male_female: L8 c 40 56 22; L8 l 40 78 40 98; L8 l 28 90 52 90; L8 l 56 40 82 12; L8 l 62 10 84 10 84 32
gender_male_female_variant: L7 c 30 40 19; L7 l 30 59 30 92; L7 l 18 78 42 78; L7 c 66 54 19; L7 l 78 40 94 22; L7 l 78 20 96 20 96 38
gender_non_binary: L8 c 50 70 23; L8 l 50 47 50 4; L7 l 36 10 64 32; L7 l 64 10 36 32
gesture: L8 d M8 28 C14 8 32 10 30 28 C28 46 10 58 12 74 C14 90 34 86 42 66 C50 46 60 34 72 38 C86 44 76 78 60 90; L8 l 74 60 96 56
gesture_tap: B d M38 96 L16 66 Q20 54 34 62 L40 66 V28 Q47 18 54 28 V52 L80 58 Q90 62 88 74 L80 96 Z; L6 a 47 28 20 -20 200
gesture_double_tap: @gesture_tap; L6 a 47 28 33 -10 190
gesture_two_tap: B d M34 96 L12 66 Q16 54 28 62 L34 66 V30 Q40 20 47 30 V34 Q54 24 61 34 V52 L82 58 Q92 62 90 74 L82 96 Z; L6 a 47 30 26 0 180
gesture_two_double_tap: @gesture_two_tap; L6 a 47 30 39 0 180
gesture_tap_hold: @gesture_tap; L6 c 47 28 20
gesture_tap_button: B R 4 8 92 34 8; HB d M42 96 L24 74 Q27 64 38 70 V40 Q45 32 52 40 V60 L74 66 Q82 70 80 78 L74 96 Z
gesture_tap_box: L7 l 30 56 6 56 6 6 94 6 94 56 78 56; HB d M42 96 L22 72 Q25 60 38 68 V32 Q45 22 52 32 V56 L76 62 Q84 66 82 76 L76 96 Z
gesture_pinch: @gesture_two_tap 50 62 78; L7 l 6 6 26 24; L7 l 10 24 28 26 26 8; L7 l 94 6 74 24; L7 l 90 24 72 26 74 8
gesture_spread: @gesture_two_tap 50 62 78; L7 l 28 28 8 8; L7 l 6 24 6 6 24 6; L7 l 72 28 92 8; L7 l 94 24 94 6 76 6
gesture_swipe: @gesture_tap_ 50 60 80; L7 l 10 16 88 16; L7 l 24 4 10 16 24 28; L7 l 76 4 90 16 76 28
gesture_tap_: B d M38 96 L16 66 Q20 54 34 62 L40 66 V18 Q47 8 54 18 V52 L80 58 Q90 62 88 74 L80 96 Z
gesture_swipe_horizontal: @gesture_swipe
gesture_swipe_vertical: @gesture_tap_ 60 58 80; L7 l 12 12 12 88; L7 l 0 24 12 10 24 24; L7 l 0 76 12 90 24 76
gesture_swipe_left: @gesture_tap_ 50 60 80; L7 l 86 16 14 16; L7 l 28 4 12 16 28 28
gesture_swipe_right: @gesture_tap_ 50 60 80; L7 l 14 16 86 16; L7 l 72 4 88 16 72 28
gesture_swipe_up: @gesture_tap_ 60 58 80; L7 l 12 88 12 14; L7 l 0 26 12 10 24 26
gesture_swipe_down: @gesture_tap_ 60 58 80; L7 l 12 12 12 86; L7 l 0 74 12 90 24 74
gift_open: B R 8 46 84 16 3; B R 14 66 72 28 3; K R 45 46 10 48; B p 8 30 86 10 90 24 12 44; L6 q 48 22 26 12 32 4 40 2 50 20; L6 q 50 20 58 0 72 2 70 12 50 20
glass_fragile: B d M20 6 H80 C80 36 74 54 56 58 V86 H74 V94 H26 V86 H44 V58 C26 54 20 36 20 6 Z; D6 l 56 8 44 24 58 34 48 48
glass_pint_outline: L7 d M22 6 H78 L72 94 H28 Z; L6 l 25 30 75 30
glass_stange: B d M32 6 H68 V94 H32 Z; D R 40 14 20 12
glass_tulip: B d M24 4 H76 C70 20 82 32 74 48 C70 56 58 60 55 64 V88 H72 V95 H28 V88 H45 V64 C42 60 30 56 26 48 C18 32 30 20 24 4 Z; D R 34 12 32 10
glasses: B c 24 58 18; B c 76 58 18; D c 24 58 10; D c 76 58 10; L6 q 42 54 50 48 58 54; L6 l 6 54 14 20 24 18; L6 l 94 54 86 20 76 18
globe_light: B c 50 58 36; K R 36 8 28 14 2; L7 l 50 0 50 10; D6 q 30 58 32 42 46 36
globe_model: L6 a 52 42 40 -120 60; B c 48 42 28; L7 l 50 82 50 90; K R 28 90 44 7 2; D5 d M44 18 C36 28 52 34 42 44 C34 50 28 46 24 48; L6 l 84 74 76 68
go_kart: B d M4 66 L20 52 H44 L50 34 H62 V58 L94 64 V78 H4 Z; HB c 20 76 12; HB c 80 76 12; L6 l 56 34 76 46; B c 40 30 10
go_kart_track: L10 d M20 86 A14 14 0 0 1 8 70 V30 A16 16 0 0 1 40 30 V56 A8 8 0 0 0 56 56 V24 A18 18 0 0 1 92 24 V70 A16 16 0 0 1 76 86 Z; W4 l 24 80 24 92; W4 l 30 80 30 92
gold: B p 26 12 74 12 82 40 18 40; B p 10 50 42 50 48 84 2 84; B p 58 50 90 50 98 84 52 84
golf: L7 l 42 4 42 80; B p 42 6 84 22 42 38; K e 46 86 36 7; K c 76 74 6
golf_tee: B c 50 26 21; B p 28 52 72 52 56 66 54 96 46 96 44 66; D c 44 20 3; D c 56 20 3; D c 50 30 3
gradient_horizontal: L7 R 6 6 88 88 4; {';'.join(f'K R {x} {y} 11 11' for x,y in [(83-11,6+11*j) for j in range(8)]+[(61,6+22*j) for j in range(4)]+[(50,17+22*j) for j in range(4)]+[(39,28),(39,61)])}
gradient_vertical: L7 R 6 6 88 88 4; {';'.join(f'K R {y} {x} 11 11' for x,y in [(83-11,6+11*j) for j in range(8)]+[(61,6+22*j) for j in range(4)]+[(50,17+22*j) for j in range(4)]+[(39,28),(39,61)])}
grain: {';'.join(f'K c {x} {y} 8' for x,y in((26,14),(64,14),(10,36),(46,36),(84,36),(26,60),(64,60),(10,84),(46,84),(84,84)))}
graph: K c 18 26 12; K c 74 16 12; K c 48 58 13; K c 84 78 12; K c 16 86 10; L6 l 18 26 48 58 74 16; L6 l 48 58 84 78; L6 l 48 58 16 86
grass: B d M50 92 C50 60 44 40 30 14 C52 28 58 50 58 92 Z; B d M46 92 C42 66 30 50 8 38 C14 60 24 74 30 92 Z; B d M62 92 C62 64 74 44 92 30 C90 56 82 72 78 92 Z; L6 l 6 94 94 94
grave_stone: B d M20 88 V38 A30 30 0 0 1 80 38 V88 Z; K R 8 88 84 8; D t 50 44 24 RIP; D5 l 34 64 66 64
grease_pencil: B d M74 6 Q84 2 92 12 Q98 20 92 28 L34 82 L8 92 L18 66 Z; D5 l 24 64 38 78; D5 l 64 20 80 36
greenhouse: B p 50 6 94 32 94 94 6 94 6 32; D5 l 50 6 50 94; D5 l 6 34 94 34; D5 l 28 20 28 94; D5 l 72 20 72 94; D5 l 6 64 94 64
grid: L7 R 6 6 88 88 4; L6 l 35 6 35 94; L6 l 65 6 65 94; L6 l 6 35 94 35; L6 l 6 65 94 65
grid_large: L7 R 6 6 88 88 4; L7 l 50 6 50 94; L7 l 6 50 94 50
grill: B d M8 38 H92 C92 58 76 70 50 70 C24 70 8 58 8 38 Z; K R 4 28 92 8 2; L7 l 34 68 20 94; L7 l 66 68 80 94; L6 l 26 84 72 84; L6 q 36 20 28 12 36 4; L6 q 52 20 44 12 52 4; L6 q 68 20 60 12 68 4
group: L6 R 14 14 72 72; HB R 6 6 16 16; HB R 78 6 16 16; HB R 6 78 16 16; HB R 78 78 16 16; K R 28 28 30 26; K R 44 48 28 24
guitar_pick: B d M50 94 C36 90 8 44 8 24 C8 10 26 6 50 6 C74 6 92 10 92 24 C92 44 64 90 50 94 Z
guy_fawkes_mask: B d M10 8 H90 V46 C90 74 66 94 50 96 C34 94 10 74 10 46 Z; D6 q 20 34 30 28 42 36; D6 q 58 36 70 28 80 34; D d M50 60 Q34 52 22 62 Q36 68 50 62 Q64 68 78 62 Q66 52 50 60 Z; D p 47 72 53 72 50 90
hail: B c 60 16 11; B d M48 32 H72 L80 60 L70 64 V94 H60 V68 H56 V94 H46 V48 L36 58 L22 28 L30 24 L38 40 Z; L6 l 12 30 6 22; L6 l 18 18 14 8
hair_dryer: B d M4 14 H18 V22 Q30 8 52 8 A24 24 0 0 1 60 56 L68 94 H50 L44 58 Q26 56 18 48 V54 H4 Z; D c 52 33 9; L6 l 86 20 98 14; L6 l 88 34 100 34; L6 l 86 48 98 54
hammer_screwdriver: @hammer 40 50 88; HL7 l 14 14 56 56; HB p 60 50 92 82 82 92 50 60
hand_back_left: B d M20 62 V34 Q25 28 30 34 V20 Q36 12 42 20 V12 Q48 4 54 12 V18 Q60 12 66 20 V52 L78 42 Q90 40 88 50 L68 78 V94 H30 V80 Q20 74 20 62 Z
hand_back_right: @hand_back_left 50 50 100 f
hand_front_left: B d M20 62 V34 Q25 28 30 34 V20 Q36 12 42 20 V12 Q48 4 54 12 V18 Q60 12 66 20 V52 L78 42 Q90 40 88 50 L68 78 V94 H30 V80 Q20 74 20 62 Z; D5 q 34 66 46 56 58 66; D5 l 32 36 32 46; D5 l 43 24 43 44; D5 l 55 24 55 44
hand_front_right: @hand_front_left 50 50 100 f
hand_extended: B p 2 52 16 52 16 92 2 92; B d M22 52 H36 L60 62 Q66 68 58 72 H44 L64 74 L88 62 Q98 62 96 70 L62 94 L22 86 Z
hand_coin: @hand_extended 50 52 100; B c 66 26 18; D5 l 66 18 66 34
hand_heart: @hand_extended 50 52 100; @sg_heart 66 28 50
hand_water: @hand_extended 50 52 100; B d M64 4 C72 18 80 24 80 34 A16 16 0 0 1 48 34 C48 24 56 18 64 4 Z
hand_okay: B d M46 96 L30 70 V24 Q36 16 42 24 V48 V14 Q48 6 55 14 V46 V20 Q62 12 68 20 V54 Q72 82 66 96 Z; L8 c 24 58 14
hand_peace: B d M34 94 L16 66 Q18 54 30 60 L36 64 L22 14 Q28 4 36 12 L48 46 L56 8 Q66 2 70 12 L64 48 L78 54 Q86 60 82 72 L72 94 Z
hand_peace_variant: B d M34 94 L16 66 Q18 54 30 60 L36 64 L22 14 Q28 4 36 12 L48 46 L56 8 Q66 2 70 12 L64 48 L78 54 Q86 60 82 72 L72 94 Z; D5 l 50 58 50 74; D5 l 62 58 62 74
hand_pointing_up: @gesture_tap_
hand_pointing_right: @gesture_tap_ 50 50 100 90
hand_pointing_down: @gesture_tap_ 50 50 100 180
hand_pointing_left: @gesture_tap_ 50 50 100 270
hand_saw: B p 4 78 74 14 96 14 96 36 82 48 70 44; D p 78 22 88 22 88 32 80 38 76 32; L5 l 8 90 18 78 24 86 30 72 38 78 44 66 52 70
hand_wash: B d M4 60 Q24 50 40 56 L66 62 Q72 68 64 73 H50 L70 74 L88 66 Q98 68 94 76 L66 94 H4 Z; L6 d M40 30 V12 H70 V22; L6 l 60 28 60 34; L6 l 72 30 72 36; L6 l 66 42 66 50
handcuffs: L8 c 26 62 21; L8 c 74 62 21; L6 l 38 42 46 24 54 24 62 42; K c 26 38 6; K c 74 38 6
hands_pray: B d M48 6 V60 L36 94 H8 L16 60 L40 6 Q44 0 48 6 Z; B d M52 6 V60 L64 94 H92 L84 60 L60 6 Q56 0 52 6 Z
hanger: L7 d M50 34 V26 A10 10 0 1 0 40 16; L8 p 50 34 96 72 96 78 4 78 4 72
hard_hat: B d M12 62 A38 38 0 0 1 36 28 V22 H64 V28 A38 38 0 0 1 88 62 Z; K R 4 68 92 11 4; D5 l 38 32 38 52; D5 l 62 32 62 52
harddisk: B d M14 10 H86 L94 58 V84 Q94 90 88 90 H12 Q6 90 6 84 V58 Z; D5 l 6 60 94 60; D c 78 75 6
hazard_lights: L7 p 50 10 94 88 6 88; L7 p 50 42 68 74 32 74
hdr: K t 50 50 46 HDR
head: {HEAD}
head_dots_horizontal: {HEAD}; D c 32 42 5.6; D c 50 42 5.6; D c 68 42 5.6
head_question: {HEAD}; D t 52 42 44 ?
head_cog: {HEAD}; @?cog 52 42 50
head_lightbulb: {HEAD}; @?lightbulb 52 42 50
head_heart: {HEAD}; @?sg_heart 52 42 60
head_flash: {HEAD}; D p 58 14 36 46 50 46 44 70 70 36 54 36
head_check: {HEAD}; D9 l 34 42 47 55 70 30
head_plus: {HEAD}; D9 l 52 24 52 60; D9 l 34 42 70 42
head_minus: {HEAD}; D9 l 34 42 70 42
head_remove: {HEAD}; D9 l 38 28 66 56; D9 l 66 28 38 56
head_alert: {HEAD}; D R 47 20 10 28; D c 52 60 5.6
head_snowflake: {HEAD}; D5 l 52 18 52 66; D5 l 31 30 73 54; D5 l 31 54 73 30
head_sync: {HEAD}; D6 a 52 42 17 20 170; D6 a 52 42 17 200 350
headphones: L9 d M14 62 V48 A36 36 0 0 1 86 48 V62; B R 8 56 20 34 5; B R 72 56 20 34 5
headset: L8 d M14 58 V44 A36 36 0 0 1 86 44 V58; B R 8 50 20 30 5; B R 72 50 20 30 5; L7 d M84 78 Q84 92 66 92 H52; K R 42 87 16 10 4
headset_dock: @headset 50 40 80; K R 10 86 80 10 3
heart: @sg_heart_
sg_heart_: B d M50 92 C20 68 4 52 4 32 C4 16 16 8 28 8 C38 8 46 14 50 22 C54 14 62 8 72 8 C84 8 96 16 96 32 C96 52 80 68 50 92 Z
heart_half: K d M50 92 C20 68 4 52 4 32 C4 16 16 8 28 8 C38 8 46 14 50 22 Z
heart_half_full: L7 d M50 92 C20 68 4 52 4 32 C4 16 16 8 28 8 C38 8 46 14 50 22 C54 14 62 8 72 8 C84 8 96 16 96 32 C96 52 80 68 50 92 Z; K d M50 92 C20 68 4 52 4 32 C4 16 16 8 28 8 C38 8 46 14 50 22 Z
heart_half_outline: L7 d M50 90 C20 66 6 52 6 32 C6 16 16 9 28 9 C38 9 46 14 50 22 Z
heart_pulse: @sg_heart_; D7 l 0 50 28 50 38 32 54 68 64 50 100 50
heart_flash: @sg_heart_; D p 56 20 36 50 48 50 44 74 66 42 52 42
heart_circle: B c 50 50 45; @?sg_heart_ 50 52 54
heat_pump: B R 5 12 90 76 6; D5 c 38 50 23; @?fan 38 50 30; D5 l 72 26 86 26; D5 l 72 40 86 40; D5 l 72 54 86 54
heat_wave: L8 q 22 92 8 72 22 52 36 32 22 10; L8 q 52 92 38 72 52 52 66 32 52 10; L8 q 82 92 68 72 82 52 96 32 82 10
heating_coil: L7 l 4 50 14 50 22 20 34 80 46 20 58 80 70 20 80 50 96 50; L6 l 20 4 20 10; L6 l 50 4 50 10; L6 l 80 4 80 10
help: K t 50 50 84 ?
help_circle: B c 50 50 45; D t 50 50 60 ?
help_box: B R 6 6 88 88 8; D t 50 50 60 ?
help_rhombus: B p 50 3 97 50 50 97 3 50; D t 50 50 48 ?
help_network: B c 50 36 30; D t 50 36 42 ?; L7 l 50 66 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
hexadecimal: K t 50 50 60 0x
hexagon: B p 50 4 91 27 91 73 50 96 9 73 9 27
hexagon_multiple: B p 34 6 60 20 60 50 34 64 8 50 8 20; L6 p 74 44 94 55 94 78 74 90 54 78 54 66
high_definition: K t 50 50 60 HD
high_definition_box: B R 5 12 90 76 7; D t 50 50 46 HD
highway: B p 34 6 66 6 92 94 8 94; D7 l 50 12 50 28; D7 l 50 40 50 58; D7 l 50 70 50 92
history: L8 a 56 50 38 -150 150; K p 2 44 34 44 18 66; L7 l 56 28 56 52 74 62
hockey_puck: B d M6 38 C6 18 94 18 94 38 V62 C94 82 6 82 6 62 Z; D5 d M6 40 C6 60 94 60 94 40
hockey_sticks: L8 l 22 6 66 86 94 86; L8 l 78 6 34 86 6 86; K e 50 94 8 4
hololens: B d M8 30 C24 16 76 16 92 30 V48 C76 40 24 40 8 48 Z; B d M16 52 C30 46 70 46 84 52 L74 72 L58 72 L50 64 L42 72 H26 Z
home_modern: B p 6 38 60 10 94 34 94 92 6 92; D R 18 46 26 18; D R 56 52 18 40
home_map_marker: {HOUSE}; D d M50 36 A16 16 0 0 1 66 52 C66 64 54 72 50 82 C46 72 34 64 34 52 A16 16 0 0 1 50 36 Z; K c 50 52 6
home_automation: {HOUSE}; D c 50 74 5; D6 a 50 74 16 35 145; D6 a 50 74 29 35 145
home_group: @home 26 32 48; @home 74 32 48; @home 50 74 50
home_analytics: {HOUSE}; D R 30 58 9 26; D R 45 42 9 42; D R 61 52 9 32
home_thermometer: {HOUSE}; @?thermometer 50 60 58
home_roof: B p 50 14 96 56 84 56 50 26 16 56 4 56; K R 72 18 11 18; L6 l 16 90 16 66; L6 l 84 90 84 66; L6 l 16 90 84 90
home_floor_: {HOUSE}
home_lightbulb: {HOUSE}; @?lightbulb 50 60 54
home_switch: @home 36 40 68; HL6 l 50 78 92 78; HL6 l 80 66 94 78 80 90; HL6 l 40 92 6 92
home_lightning_bolt: {HOUSE}; D p 56 34 34 62 48 62 42 84 68 54 52 54
hook: L8 d M50 18 V52 Q72 56 72 72 A20 20 0 0 1 32 74; K p 32 60 44 78 22 78; L7 c 50 12 8
hoop_house: B d M6 90 V52 A44 44 0 0 1 94 52 V90 Z; D5 l 50 10 50 90; D5 d M28 88 V52 A22 38 0 0 1 72 52 V88; D5 l 8 60 92 60
hops: B d M50 14 C70 16 80 30 78 46 C82 60 70 86 50 96 C30 86 18 60 22 46 C20 30 30 16 50 14 Z; L6 l 50 14 50 2; D5 q 24 44 38 54 50 40 62 54 76 44; D5 q 26 62 38 72 50 58 62 72 74 62
horizontal_rotate_clockwise: L6 l 50 4 50 34; L7 d M26 38 C0 46 4 70 34 74; L7 d M74 38 C100 46 96 70 66 74; K p 34 60 34 90 54 75; L6 l 50 90 50 98
horizontal_rotate_counterclockwise: L6 l 50 4 50 34; L7 d M26 38 C0 46 4 70 34 74; L7 d M74 38 C100 46 96 70 66 74; K p 66 60 66 90 46 75; L6 l 50 90 50 98
horse_human: @horse 50 62 80; HB c 48 10 10; HL8 l 46 20 44 46
horse_variant: @horse
horse_variant_fast: @horse 58 50 86; L6 l 0 40 14 40; L6 l 0 56 10 56; L6 l 0 72 8 72
horseshoe: B d M10 8 L28 8 C22 30 22 74 50 74 C78 74 78 30 72 8 L90 8 C100 40 96 94 50 94 C4 94 0 40 10 8 Z; D c 18 34 3.6; D c 82 34 3.6; D c 20 56 3.6; D c 80 56 3.6; D c 34 76 3.6; D c 66 76 3.6
hospital: @plus_thick
hospital_box: B R 6 6 88 88 8; D p 40 22 60 22 60 40 78 40 78 60 60 60 60 78 40 78 40 60 22 60 22 40 40 40
hospital_marker: {PIN}; D9 l 50 20 50 54; D9 l 33 37 67 37
hot_tub: B c 24 34 10; B d M4 54 H96 V84 Q96 92 88 92 H12 Q4 92 4 84 Z; L7 l 28 44 46 54; D5 l 28 64 28 82; D5 l 50 64 50 82; D5 l 72 64 72 82; L6 q 56 42 48 30 56 18; L6 q 74 42 66 30 74 18
hours_24: K t 50 50 54 24; L6 a 50 50 46 -10 60; L6 a 50 50 46 170 240
human: {GH}; B d M34 42 H66 Q74 42 74 50 V70 H64 V96 H36 V70 H26 V50 Q26 42 34 42 Z
human_child: B c 50 34 13; B d M36 52 H64 Q70 52 70 58 V76 H62 V94 H38 V76 H30 V58 Q30 52 36 52 Z
human_male: B c 50 14 11; B d M34 30 H66 Q74 30 74 38 V60 H64 V96 H36 V60 H26 V38 Q26 30 34 30 Z
human_female: B c 50 14 11; B d M42 30 H58 L76 66 H62 V96 H38 V66 H24 Z
human_male_female: @human_male 27 50 86; @human_female 74 50 86
human_male_female_child: @human_male 20 46 80; @human_female 80 46 80; @human_child 50 62 66
human_male_boy: @human_male 32 50 88; @human_child 74 60 72
human_male_girl: @human_male 32 50 88; @human_girl_ 74 60 72
human_male_child: @human_male_boy
human_girl_: B c 50 34 13; B d M43 52 H57 L72 80 H62 V94 H38 V80 H28 Z
human_female_boy: @human_female 32 50 88; @human_child 74 60 72
human_female_girl: @human_female 32 50 88; @human_girl_ 74 60 72
human_female_female: @human_female 27 50 86; @human_female 74 50 86
human_pregnant: B c 48 12 11; B d M38 28 H54 L58 44 A16 16 0 0 1 60 72 V96 H38 Z
human_handsup: B c 50 16 11; L9 l 18 10 32 38 68 38 82 10; B d M34 34 H66 V96 H54 V68 H46 V96 H34 Z
human_handsdown: B c 50 14 11; L9 l 12 58 34 34 66 34 88 58; B d M34 30 H66 V96 H54 V64 H46 V96 H34 Z
human_greeting: B c 50 14 11; L9 l 34 36 16 14; L9 l 66 36 80 58; B d M34 32 H66 V96 H54 V64 H46 V96 H34 Z
human_greeting_variant: @human_greeting 40 52 92; L6 a 24 14 0.1 0 1; L6 q 74 6 82 14 76 24; L6 q 86 0 96 14 88 30
human_greeting_proximity: @human_male 20 50 84; @human_male 80 50 84; L6 l 38 50 62 50; L6 l 46 42 38 50 46 58; L6 l 54 42 62 50 54 58
human_scooter: B c 46 12 10; L9 l 44 28 40 54 56 66 60 88; L8 l 44 34 60 44 74 38; L7 l 78 26 88 88; L7 l 70 26 80 26; L7 l 26 90 78 90; K c 22 90 7; K c 90 90 7
human_baby_changing_table: B c 26 14 10; B d M14 28 H38 V94 H14 Z; L8 l 36 36 60 50; K R 46 62 50 8; B c 84 46 8; B R 54 46 22 12 5; L6 l 70 70 70 94
human_wheelchair: B c 38 12 10; L8 l 38 26 38 56 64 56 74 82 86 80; L7 a 40 68 24 110 340; L7 l 38 38 58 38
human_edit: @human_male 34 50 96; @@sg_edit 72 64 54
human_queue: @human_male 18 50 84; @human_male 50 50 84; @human_male 82 50 84
human_cane: B c 40 12 10; B d M30 28 H52 V62 L58 94 H46 L40 68 L36 94 H24 L30 60 Z; L8 l 50 34 68 52; L7 l 72 96 72 50
human_white_cane: B c 34 12 10; B d M24 28 H46 V62 L52 94 H40 L34 68 L30 94 H18 L24 60 Z; L8 l 44 34 60 50; L6 l 60 48 92 94
human_capacity_decrease: @human_male 24 34 60; @human_male 70 34 60; L7 l 80 84 20 84; L7 l 34 72 18 84 34 96
human_capacity_increase: @human_male 24 34 60; @human_male 70 34 60; L7 l 20 84 80 84; L7 l 66 72 82 84 66 96
human_non_binary: B c 50 14 11; B d M40 30 H60 L74 62 H62 V96 H38 V62 H26 Z; D6 l 42 42 58 54; D6 l 58 42 42 54
human_dolly: B c 26 14 10; B d M16 28 H36 V60 L44 94 H32 L26 68 L20 94 H8 L16 60 Z; L7 l 34 36 52 48; L7 l 48 34 66 90 94 84; B R 62 44 28 26; K c 66 90 6
human_male_board: B R 40 8 56 54 4; HB c 18 28 11; HB d M6 44 H36 L56 36 L60 44 L38 58 V94 H6 Z
human_male_board_poll: @human_male_board; D6 l 58 52 58 38; D6 l 70 52 70 26; D6 l 82 52 82 32
human_male_height: @human_male 66 50 92; L7 l 18 10 18 90; L7 l 6 22 18 8 30 22; L7 l 6 78 18 92 30 78
human_male_height_variant: @human_male 60 50 92; L7 l 6 6 26 6; L7 l 6 94 26 94; L6 l 16 6 16 94
hvac: B R 5 5 90 90 6; D6 c 34 50 15; @?fan 34 50 24; D6 q 66 28 60 42 66 56 72 66 66 76; D6 q 80 28 74 42 80 56 86 66 80 76
hydraulic_oil_level: L7 l 8 12 8 90 92 90 92 12; L6 q 14 40 28 32 42 40 56 48 70 40 78 34 86 40; B d M50 50 C58 60 62 64 62 70 A12 12 0 0 1 38 70 C38 64 42 60 50 50 Z
hydraulic_oil_temperature: L7 l 8 12 8 90 92 90 92 12; L6 q 14 40 28 32 42 40 56 48 70 40 78 34 86 40; @@thermometer 50 60 58
hydro_power: L7 c 38 62 24; {rays(38,62,8,24,8,0,360,6)}; L6 q 4 14 24 8 44 14 64 20 84 14 90 12 96 14; L7 d M70 26 Q84 30 84 50 V92; K c 38 62 6
hydrogen_station: @gas_station; W R 18 13 30 32; K t 33 27 26 H2
id_card: B R 5 20 90 66 6; B R 42 8 16 18 3; D c 30 48 9; D d M16 74 C16 62 24 60 30 60 C36 60 44 62 44 74 Z; D6 l 56 46 84 46; D6 l 56 62 76 62
identifier: K c 24 34 13; K d M4 76 C4 60 14 54 24 54 C34 54 44 60 44 76 Z; L7 l 56 28 94 28; L7 l 56 50 94 50; L7 l 56 72 80 72; L6 l 4 94 94 94; L6 l 4 6 94 6
ideogram_cjk_variant: E 字
image_: B R 5 8 90 84 7
image: B R 5 8 90 84 7; D p 16 80 38 46 52 66 62 54 84 80; D c 68 30 8
image_album: B R 14 5 72 90 6; D p 46 6 70 6 70 42 58 34 46 42; D p 24 86 42 60 54 74 62 66 76 86
image_area: L7 l 6 24 6 8 24 8; L7 l 38 8 62 8; L7 l 76 8 94 8 94 24; L7 l 94 40 94 60; L7 l 94 76 94 92 76 92; L7 l 62 92 38 92; L7 l 24 92 6 92 6 76; L7 l 6 60 6 40; K p 18 78 40 44 54 64 64 52 84 78
image_area_close: L7 l 6 60 6 8 94 8 94 60; K p 18 60 38 28 52 48 62 36 82 60; L8 l 36 92 50 76 64 92
image_broken: B d M5 8 H95 V44 L76 60 L58 44 L38 62 L22 48 L5 62 Z; B d M5 76 L22 62 L38 76 L58 58 L76 74 L95 58 V92 H5 Z
image_broken_variant: B d M5 8 H95 V40 H66 V62 H46 V92 H5 Z; D p 14 80 34 50 44 66 44 80; B p 60 92 60 74 78 74 78 54 95 54 95 92
image_filter_black_white: L7 R 6 6 88 88 6; K d M50 6 H94 V94 L50 48 Z; K p 16 84 50 44 50 84
image_filter_center_focus: L7 l 6 28 6 6 28 6; L7 l 72 6 94 6 94 28; L7 l 94 72 94 94 72 94; L7 l 28 94 6 94 6 72; K c 50 50 16
image_filter_center_focus_weak: L7 l 6 28 6 6 28 6; L7 l 72 6 94 6 94 28; L7 l 94 72 94 94 72 94; L7 l 28 94 6 94 6 72; L7 c 50 50 15
image_filter_center_focus_strong: L7 l 6 28 6 6 28 6; L7 l 72 6 94 6 94 28; L7 l 94 72 94 94 72 94; L7 l 28 94 6 94 6 72; K c 50 50 24
image_filter_center_focus_strong_outline: L7 l 6 28 6 6 28 6; L7 l 72 6 94 6 94 28; L7 l 94 72 94 94 72 94; L7 l 28 94 6 94 6 72; L7 c 50 50 22
image_filter_drama: @cloud; D6 q 24 72 26 54 42 54 58 56 56 76
image_filter_frames: L7 p 6 24 36 24 50 8 64 24 94 24 94 92 6 92; K R 24 40 52 36
image_filter_hdr: B p 2 80 28 44 40 60 64 24 98 80
image_filter_none: L7 R 26 6 68 68; L7 l 6 26 6 94 74 94
image_filter_tilt_shift: L7 a 50 50 42 10 80; L7 a 50 50 42 100 170; L7 a 50 50 42 190 260; L7 a 50 50 42 280 350; K c 50 50 13; L6 a 50 50 26 20 70; L6 a 50 50 26 110 160; L6 a 50 50 26 200 250; L6 a 50 50 26 290 340
image_filter_vintage: {';'.join(f'B e {50+27*math.cos(math.radians(a)):.1f} {50+27*math.sin(math.radians(a)):.1f} 19 13 {a}' for a in range(0,360,60))}; HK c 50 50 13
image_frame: L7 R 6 6 88 88; L5 R 20 20 60 60; K p 26 74 42 50 54 64 60 58 74 74
image_text: B R 24 6 70 60 5; D p 34 58 50 34 60 48 66 40 84 58; L7 l 6 24 6 94; L6 l 24 78 94 78; L6 l 24 92 70 92
image_auto_adjust: L7 d M62 12 H12 V88 H88 V40; K p 24 78 40 54 52 68 60 60 76 78; K p 80 0 86 14 100 20 86 26 80 40 74 26 60 20 74 14
image_move: @image; @@arrow_all 74 74 50
image_size_select_actual: B R 5 10 90 80 5; D p 16 80 38 46 52 66 62 54 84 80
image_size_select_large: L7 l 6 26 6 10 22 10; L7 l 36 10 58 10; L7 l 72 10 94 10 94 24; L7 l 94 38 94 58; L7 l 94 72 94 90 80 90; B R 6 38 62 54 4; D p 14 82 28 62 38 72 46 64 60 82
image_size_select_small: L7 l 6 26 6 10 22 10; L7 l 36 10 58 10; L7 l 72 10 94 10 94 24; L7 l 94 38 94 58; L7 l 94 72 94 90 80 90; L7 l 66 90 54 90; L7 l 6 40 6 46; B R 6 58 38 34 3
import: L8 l 38 12 10 12 10 88 90 88 90 62; L9 l 90 10 42 58; L9 l 40 28 40 60 72 60
inbox: B d M14 8 H86 L94 58 V86 Q94 92 88 92 H12 Q6 92 6 86 V58 Z; D p 18 18 82 18 88 56 68 56 62 70 38 70 32 56 12 56
inbox_arrow_down: @inbox; HL7 l 50 14 50 44; HL7 l 38 34 50 47 62 34
inbox_arrow_up: @inbox; HL7 l 50 50 50 20; HL7 l 38 30 50 17 62 30
inbox_full: @inbox; HK R 26 24 48 7; HK R 24 38 52 7
incognito: B d M28 8 Q50 16 72 8 L80 40 H20 Z; K R 4 42 92 8 3; B c 26 72 17; B c 74 72 17; L6 q 42 68 50 63 58 68
incognito_circle: B c 50 50 46; D d M34 18 Q50 24 66 18 L71 40 H29 Z; D R 18 42 64 6; D5 c 35 62 10; D5 c 65 62 10; D5 l 45 60 55 60
incognito_circle_off: @off_incognito_circle
induction: B R 6 16 88 12 3; L6 q 24 78 16 62 24 48 30 38 24 32; L6 q 50 78 42 62 50 48 56 38 50 32; L6 q 76 78 68 62 76 48 82 38 76 32; K R 6 84 88 10 3
information: B c 50 50 45; D c 50 27 7; D R 43 42 14 34
information_variant: K c 50 14 9; K d M34 34 H58 V82 H68 V92 H34 V82 H44 V44 H34 Z
instrument_triangle: L8 l 60 88 14 88 50 14 90 88; L7 l 72 20 40 62
invert_colors: L7 d M50 6 C70 34 84 48 84 64 A34 30 0 0 1 16 64 C16 48 30 34 50 6 Z; K d M50 6 C30 34 16 48 16 64 A34 30 0 0 0 50 94 Z
ip: K t 50 50 64 IP
ip_network: B R 14 6 72 58 6; D t 50 35 40 IP; L7 l 50 64 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
ipod: B R 20 4 60 92 8; D R 30 14 40 26; D c 50 66 16; K c 50 66 6
iron: B d M4 80 C6 52 26 40 50 40 H72 L64 24 H34 V12 H72 Q80 12 82 20 L94 80 Z; D5 l 20 66 88 66
iron_board: L8 d M4 34 Q8 26 20 26 H92 V34 Z; L7 l 26 36 74 92; L7 l 74 36 26 92; @iron 74 14 34
iv_bag: B d M26 10 H74 Q80 10 80 16 V56 Q80 68 66 68 H34 Q20 68 20 56 V16 Q20 10 26 10 Z; L6 l 40 2 60 2; L7 l 50 68 50 82; L6 q 50 82 50 94 66 94 78 94 78 78; D5 l 22 36 78 36
jeepney: B d M4 24 H78 L82 46 H92 Q96 46 96 52 V76 H4 Z; D R 12 32 16 14; D R 34 32 16 14; D R 56 32 16 14; HB c 24 78 11; HB c 74 78 11; K R 2 16 80 7
jump_rope: L6 d M24 18 C0 60 24 96 50 96 C76 96 100 60 76 18; B R 18 2 13 24 3; B R 69 2 13 24 3
kabaddi: B c 66 16 10; L9 l 60 28 40 42 20 34; L9 l 60 28 74 46 92 42; L9 l 50 40 58 64 38 74 42 94; L9 l 58 64 80 72 88 92
keg: B d M20 12 H80 V22 H86 V34 H82 V48 H86 V60 H82 V76 H86 V88 H80 V96 H20 V88 H14 V76 H18 V60 H14 V48 H18 V34 H14 V22 H20 Z; K R 40 2 20 10; D5 l 18 41 82 41; D5 l 18 68 82 68
kettle: B d M28 24 H72 L86 84 Q86 92 78 92 H22 Q14 92 14 84 Z; L7 d M18 62 Q4 58 2 36; L7 d M34 22 Q34 6 50 6 Q66 6 66 22; D5 l 24 42 76 42
kettle_steam: @kettle 50 60 78; L6 q 30 18 24 10 30 2; L6 q 72 18 66 10 72 2
kettle_pour_over: B p 24 6 76 6 60 34 40 34; K R 18 38 64 7; B d M30 50 H70 L80 84 Q80 92 72 92 H28 Q20 92 20 84 Z; D5 l 26 72 74 72
kettlebell: L10 d M34 38 C20 20 30 8 50 8 C70 8 80 20 66 38; B d M50 32 C76 32 86 50 86 64 C86 82 76 92 72 94 H28 C24 92 14 82 14 64 C14 50 24 32 50 32 Z
key: {KEY}
key_change: @key 50 28 80; L7 l 14 72 88 72; L7 l 76 60 90 72 76 84; L7 l 26 84 12 96 26 108
key_variant: B c 68 32 28; D c 76 24 7; B p 42 44 58 60 34 82 34 90 24 90 24 98 4 98 4 84
key_wireless: @key 50 70 90; L6 a 24 38 14 20 160; L6 a 24 38 28 30 150
key_link: @key 50 30 86; @link 50 78 60
key_arrow_right: @key 50 32 88; L8 l 30 80 80 80; L8 l 66 66 84 80 66 94
key_chain: L7 c 50 26 20; B d M34 44 H46 V94 H30 V84 H36 V76 H30 V66 H34 Z; B d M54 44 H66 V94 H56 Z
key_chain_variant: L7 c 34 28 22; B c 62 60 13; D c 62 60 5; L8 l 70 70 92 92; L7 l 82 82 90 74
keyboard: {KBD}
keyboard_backspace: L9 l 94 50 14 50; L9 l 36 28 12 50 36 72
keyboard_return: L9 l 90 18 90 56 14 56; L9 l 36 34 12 56 36 78
keyboard_tab: L9 l 4 50 74 50; L9 l 54 28 78 50 54 72; L9 l 92 20 92 80
keyboard_tab_reverse: L9 l 96 50 26 50; L9 l 46 28 22 50 46 72; L9 l 8 20 8 80
keyboard_caps: L9 l 16 54 50 20 84 54; L9 l 14 80 86 80
keyboard_close: @keyboard 50 34 88; L8 l 36 82 50 96 64 82
keyboard_space: L9 l 8 40 8 64 92 64 92 40
keyboard_variant: B R 5 34 90 32 5; {';'.join(f'D R {13+13*i} 42 7 7' for i in range(6))}; D R 26 54 48 6
knife: B d M6 94 L62 38 L70 46 Z; B d M4 90 C20 50 50 20 80 4 C96 20 84 44 62 58 L52 48 Z; B R 60 60 0.1 0.1
knife_military: B d M4 96 C16 62 44 34 66 24 L76 34 C66 56 38 84 4 96 Z; L8 l 58 16 84 42; B p 74 20 90 4 96 10 80 26
label: B d M12 18 H66 Q70 18 73 21 L96 50 L73 79 Q70 82 66 82 H12 Q4 82 4 74 V26 Q4 18 12 18 Z
label_variant: B d M6 18 H70 L94 50 L70 82 H6 L28 50 Z
label_percent: @label; D t 42 50 40 %
lamp: B p 32 6 68 6 84 54 16 54; L8 l 50 54 50 84; K R 28 84 44 10 3
lamps: B p 16 6 40 6 52 40 4 40; L6 l 28 40 28 90; K R 12 88 32 7; B p 64 34 84 34 94 62 54 62; L6 l 74 62 74 90; K R 60 88 28 7
lan: B R 36 6 28 22 2; B R 6 72 28 22 2; B R 66 72 28 22 2; L6 l 50 28 50 72; L6 l 20 72 20 50 80 50 80 72
lan_connect: B R 6 6 38 30 3; B R 56 64 38 30 3; L7 l 24 36 24 79 56 79; L7 l 76 64 76 50 40 50
lan_disconnect: B R 6 6 38 30 3; B R 56 64 38 30 3; L8 l 60 16 88 44; L8 l 88 16 60 44; L7 l 24 36 24 79 42 79
lan_pending: B R 6 6 38 30 3; B R 56 64 38 30 3; K R 20 44 9 9; K R 20 60 9 9; K R 20 76 9 9; K R 38 76 9 9
lan_check: @lan_disconnect_ ; L9 l 58 28 70 40 94 14
lan_disconnect_: B R 6 6 38 30 3; B R 56 64 38 30 3; L7 l 24 36 24 79 56 79
land_fields: L7 R 6 6 88 88; L6 l 50 6 50 94; L6 l 6 50 94 50; L5 l 28 8 28 48; L5 l 17 8 17 48; L5 l 39 8 39 48; L5 l 52 72 92 72; L5 l 52 61 92 61; L5 l 52 83 92 83
land_plots: B p 50 6 92 28 50 50 8 28; L6 l 8 46 50 68 92 46; L6 l 8 66 50 88 92 66
land_plots_circle: B p 4 60 44 40 54 60 24 88; B p 60 56 92 60 96 84 52 90; L6 l 70 50 70 26; B c 70 18 14
land_plots_circle_variant: B p 4 66 44 48 54 66 24 90; B p 60 62 92 66 96 86 52 92; HB d M66 6 C78 6 84 14 84 24 C84 36 70 46 66 56 C62 46 48 36 48 24 C48 14 54 6 66 6 Z; D c 66 24 6
land_rows_horizontal: L7 R 6 6 88 88; L6 l 6 24 94 24; L6 l 6 41 94 41; L6 l 6 59 94 59; L6 l 6 76 94 76
land_rows_vertical: L7 R 6 6 88 88; L6 l 24 6 24 94; L6 l 41 6 41 94; L6 l 59 6 59 94; L6 l 76 6 76 94
landslide: B p 4 22 30 14 58 62 94 70 94 92 4 92; B p 50 10 70 8 76 26 60 34 48 24; B p 74 40 90 40 92 54 78 58 70 50
laptop: B R 16 14 68 54 4; K R 2 74 96 12 4; D R 25 23 50 36
laptop_account: @laptop; HK c 50 36 9; K d M34 60 C34 48 44 48 50 48 C56 48 66 48 66 60 Z
laptop_off: @off_laptop
laser_pointer: B p 4 78 60 34 72 50 16 94; L6 l 72 36 84 26; K c 88 20 6; L5 l 88 4 88 10; L5 l 98 20 104 20; L5 l 76 10 80 14; L5 l 98 32 96 30; D c 46 58 4
lasso: L7 e 50 36 42 28; L7 d M22 56 C10 66 20 78 34 74 C44 72 42 60 32 60; L7 q 34 74 30 90 14 94
latitude: L7 c 50 50 42; L6 l 10 40 90 40; L6 l 10 60 90 60; L6 l 22 22 78 22; L6 l 22 78 78 78
longitude: L7 c 50 50 42; L6 l 50 8 50 92; L6 e 50 50 20 42
launch: L8 l 42 14 12 14 12 88 86 88 86 58; L9 l 44 56 86 14; L9 l 58 12 88 12 88 42
lava_lamp: B d M36 20 H64 L76 70 H24 Z; B p 38 6 62 6 64 16 36 16; B p 28 76 72 76 64 94 36 94; D c 46 58 7; D c 54 42 5; D c 50 30 4
layers: B p 50 6 94 40 50 74 6 40; K p 50 96 6 62 14 56 50 84 86 56 94 62
layers_triple: B p 50 4 94 32 50 60 6 32; K p 50 78 6 50 14 45 50 68 86 45 94 50; K p 50 96 6 68 14 63 50 86 86 63 94 68
lead_pencil: B p 66 6 94 34 34 92 8 94 8 66; D5 l 56 16 84 44; D5 l 16 60 40 84; D5 l 28 72 74 26
leak: L8 l 50 4 50 34; B c 50 50 13; L6 a 50 50 26 -40 40; L6 a 50 50 26 140 220; L6 a 50 50 41 -40 40; L6 a 50 50 41 140 220; B d M50 72 C56 80 60 84 60 88 A10 9 0 0 1 40 88 C40 84 44 80 50 72 Z
lecturn: B p 14 24 86 12 92 30 20 42; B p 38 42 64 38 66 86 36 86; K R 24 88 52 8 2; L6 q 28 20 30 6 42 4
led_outline: L7 d M28 62 V34 A22 22 0 0 1 72 34 V62; L7 l 20 64 80 64; L7 l 40 64 40 96; L7 l 60 64 60 86
led_off: K d M28 58 V34 A22 22 0 0 1 72 34 V58 H80 V68 H20 V58 Z; L7 l 40 66 40 96; L7 l 60 66 60 86
led_on: K d M32 58 V38 A18 18 0 0 1 68 38 V58 H76 V68 H24 V58 Z; L7 l 42 66 42 96; L7 l 58 66 58 86; L6 l 50 4 50 12; L6 l 14 14 22 22; L6 l 86 14 78 22; L6 l 4 44 16 44; L6 l 96 44 84 44
led_variant_outline: L7 d M26 72 V38 A24 24 0 0 1 74 38 V72 Z; L7 l 40 74 40 96; L7 l 60 74 60 90
led_variant_off: K d M26 72 V38 A24 24 0 0 1 74 38 V72 Z; L7 l 40 74 40 96; L7 l 60 74 60 90
led_variant_on: K d M32 68 V40 A18 18 0 0 1 68 40 V68 Z; L7 l 42 70 42 96; L7 l 58 70 58 90; L6 l 50 4 50 14; L6 l 16 16 24 24; L6 l 84 16 76 24; L6 l 6 48 18 48; L6 l 94 48 82 48
led_strip: B p 4 58 82 14 94 34 16 78; D c 24 60 6; D c 44 49 6; D c 64 38 6; L6 l 4 90 14 80
led_strip_variant: L9 d M4 70 C20 40 40 40 50 60 C60 80 82 78 96 44; L5 l 18 34 14 20; L5 l 34 32 36 16; L5 l 54 40 62 26; L5 l 70 56 78 40
leek: B d M18 94 C4 88 8 72 20 68 L52 36 L64 48 L32 80 C28 92 24 96 18 94 Z; B d M52 36 C50 18 62 8 74 4 C74 14 74 20 72 26 C80 20 88 18 96 18 C94 34 82 50 64 48 Z; D5 l 30 72 44 58
library: B p 50 4 94 28 94 38 6 38 6 28; K R 14 44 10 34; K R 34 44 10 34; K R 56 44 10 34; K R 76 44 10 34; K R 6 82 88 12
library_shelves: L7 R 6 6 88 88; L6 l 6 50 94 50; K R 16 14 9 32; K R 28 20 9 26; K R 40 14 9 32; K p 56 18 64 14 78 44 70 48; K R 16 58 9 32; K R 28 58 9 32; K R 60 64 9 26; K R 72 58 9 32
license: B c 50 34 28; B p 32 60 68 60 68 96 50 86 32 96; D p 50 16 55 29 69 29 58 38 62 51 50 43 38 51 42 38 31 29 45 29
lifebuoy: B c 50 50 46; D c 50 50 17; D6 l 38 6 44 34; D6 l 62 6 56 34; D6 l 38 94 44 66; D6 l 62 94 56 66; D6 l 6 38 34 44; D6 l 6 62 34 56; D6 l 94 38 66 44; D6 l 94 62 66 56
light_flood_down: B p 18 6 82 6 74 34 26 34; L6 l 50 44 50 94; L6 l 30 44 16 88; L6 l 70 44 84 88
light_flood_up: B p 18 94 82 94 74 66 26 66; L6 l 50 56 50 6; L6 l 30 56 16 12; L6 l 70 56 84 12
light_recessed: L7 l 4 14 22 14 22 34 78 34 78 14 96 14; K d M30 42 H70 A20 20 0 0 1 30 42 Z; L6 l 50 70 50 92; L6 l 26 66 14 82; L6 l 74 66 86 82
light_switch: B R 18 5 64 90 6; D R 38 26 24 48 3; K R 43 31 14 19 2; K c 50 16 0.1
lightbulb: {BULB}
lightbulb_outline: L7 d M50 5 A32 32 0 0 1 82 36 C82 50 70 58 66 68 V74 H34 V68 C30 58 18 50 18 36 A32 32 0 0 1 50 5 Z; K R 35 79 30 7 2; K R 40 89 20 7 3
lightbulb_on: @lightbulb 50 58 74; L6 l 50 0 50 12; L6 l 12 14 20 22; L6 l 88 14 80 22; L6 l 2 46 14 46; L6 l 98 46 86 46
lightbulb_cfl: L8 l 30 56 30 12 40 12 40 50 60 50 60 12 70 12 70 56; B R 24 56 52 14 3; B R 34 70 32 12; K R 42 84 16 10 3
lightbulb_cfl_spiral: L7 l 28 14 72 22; L7 l 28 26 72 34; L7 l 28 38 72 46; L7 q 72 22 84 28 72 34; L7 q 28 14 16 20 28 26; L7 q 28 26 16 32 28 38; B R 28 54 44 16 3; B R 36 72 28 12; K R 42 86 16 8 3
lightbulb_group: @lightbulb 26 34 58; @lightbulb 74 34 58; @@lightbulb 50 60 68
lightbulb_multiple: @lightbulb 64 40 78; @@lightbulb 34 60 78
lightbulb_spot: B p 34 6 66 6 66 26 82 58 18 58 34 26; L6 l 50 68 50 92; L6 l 26 66 14 86; L6 l 74 66 86 86
lightbulb_auto: {BULB}; D t 50 38 38 A
lightbulb_variant: B d M50 4 A32 32 0 0 1 82 36 C82 50 70 58 66 68 V74 H34 V68 C30 58 18 50 18 36 A32 32 0 0 1 50 4 Z; K R 35 79 30 7 2; K R 40 89 20 7 3; D5 l 40 68 36 42 44 48 50 40 56 48 64 42 60 68
lightbulb_fluorescent_tube: B p 14 74 74 14 86 26 26 86; L7 l 8 80 20 92; L7 l 80 8 92 20; D5 l 24 64 36 76; D5 l 64 24 76 36
lightbulb_alert: {BULB}; D R 45 18 10 24; D c 50 54 5.6
lightbulb_question: {BULB}; D t 50 38 40 ?
lightbulb_night: @lightbulb 42 50 92; HK d M86 58 A20 20 0 1 0 98 82 A17 17 0 0 1 86 58 Z
lighthouse: B p 40 34 60 34 68 92 32 92; B R 38 14 24 18; B p 36 14 50 2 64 14; K R 24 90 52 7; D p 37 54 63 48 64 58 36 66; D p 34 78 66 70 67 82 33 88
lighthouse_on: @lighthouse; L6 l 4 14 28 20; L6 l 4 34 28 28; L6 l 96 14 72 20; L6 l 96 34 72 28
lightning_bolt: B p 60 4 18 56 46 56 38 96 82 42 54 42
lightning_bolt_circle: B c 50 50 45; D p 56 14 28 54 46 54 40 86 72 44 54 44
line_scan: L7 l 4 50 96 50; L7 l 16 32 16 10 38 10; L7 l 62 10 84 10 84 32; L7 l 84 68 84 90 62 90; L7 l 38 90 16 90 16 68
lingerie: B d M10 8 L16 24 Q34 14 50 26 Q66 14 84 24 L90 8; B d M12 24 Q32 12 50 28 Q68 12 88 24 V34 Q70 50 50 36 Q30 50 12 34 Z; B d M12 58 H88 V66 Q66 70 58 90 H42 Q34 70 12 66 Z
link: L9 d M44 30 H28 A20 20 0 0 0 28 70 H44; L9 d M56 30 H72 A20 20 0 0 1 72 70 H56; L9 l 32 50 68 50
link_variant: L9 d M44 56 A20 20 0 0 1 44 28 L58 14 A20 20 0 0 1 86 42 L76 52; L9 d M56 44 A20 20 0 0 1 56 72 L42 86 A20 20 0 0 1 14 58 L24 48
link_variant_off: @off_link_variant
link_box: B R 6 6 88 88 8; @?link 50 50 66
link_box_variant: B R 6 6 88 88 8; @?link_variant 50 50 62
liquid_spot: B d M46 14 C62 6 66 24 76 26 C94 30 88 46 84 54 C82 64 94 72 80 80 C68 86 60 76 50 84 C38 94 30 80 28 74 C22 66 6 66 10 50 C12 38 26 40 30 32 C34 24 36 18 46 14 Z; K c 14 18 6; K c 92 92 5
liquor: B d M12 20 H20 V4 H34 V20 H40 Q46 24 46 32 V94 H6 V32 Q6 24 12 20 Z; D R 6 48 40 20; B d M58 48 H94 L88 74 H80 V88 H90 V95 H62 V88 H72 V74 H64 Z
list_status: L7 l 6 20 64 20; L7 l 6 44 64 44; L7 l 6 68 40 68; L6 c 80 20 9; L6 c 80 44 9; L9 l 52 78 66 92 94 62
loading: L9 a 50 50 38 -80 90
location_enter: L8 d M54 8 H90 V92 H54; L9 l 4 50 62 50; L9 l 44 30 64 50 44 70
location_exit: L8 d M46 8 H10 V92 H46; L9 l 36 50 92 50; L9 l 74 30 94 50 74 70
locker: B R 22 5 56 90 4; D5 l 36 20 64 20; D5 l 36 32 64 32; D7 l 64 52 64 66
locker_multiple: B R 5 5 90 90 4; D5 l 50 5 50 95; D5 l 14 20 38 20; D5 l 14 32 38 32; D5 l 62 20 86 20; D5 l 62 32 86 32; D7 l 38 52 38 66; D7 l 86 52 86 66
login: L8 d M42 8 H92 V92 H42; L9 l 6 50 66 50; L9 l 46 30 68 50 46 70
logout: L8 d M58 8 H8 V92 H58; L9 l 36 50 92 50; L9 l 74 30 94 50 74 70
logout_variant: L8 d M58 28 V8 H8 V92 H58 V72; L9 l 28 50 90 50; L9 l 72 32 92 50 72 68
looks: L7 a 50 76 44 0 180; L7 a 50 76 30 0 180; L7 a 50 76 16 0 180
lotion: B R 26 30 48 64 6; K R 42 14 16 16; L7 l 50 14 50 6 26 6 26 14; D R 36 50 28 24
lotion_plus: B R 26 30 48 64 6; K R 42 14 16 16; L7 l 50 14 50 6 26 6 26 14; D9 l 50 46 50 78; D9 l 34 62 66 62
loupe: B d M50 5 A45 45 0 1 0 50 95 H88 Q95 95 95 88 V50 A45 45 0 0 0 50 5 Z; D9 l 50 28 50 72; D9 l 28 50 72 50
mace: L9 l 6 94 54 46; B c 68 32 20; K p 68 0 74 14 62 14; K p 100 32 86 26 86 38; K p 92 8 86 22 78 14; K p 92 56 86 42 78 50; K p 44 8 58 14 50 22; D c 68 32 5
magazine_pistol: B p 34 6 70 6 76 90 28 94; D c 46 24 4; D c 47 40 4; D c 48 56 4; D c 48 72 4
magazine_rifle: B d M28 6 H66 C66 40 74 66 92 82 L64 98 C40 76 28 44 28 6 Z; D5 l 36 22 58 22; D5 l 38 38 60 38; D5 l 44 54 64 50; D5 l 52 70 72 62
magic_staff: L9 l 6 94 60 40; K p 70 6 76 22 94 28 76 34 70 52 64 34 46 28 64 22; K p 90 50 93 58 100 61 93 64 90 72 87 64 80 61 87 58
magnet_on: @magnet 50 58 84; K p 20 0 8 14 16 14 12 24 26 10 18 10; K p 84 0 72 14 80 14 76 24 90 10 82 10
magnify: L9 c 40 40 29; L13 l 63 63 90 90
magnify_plus: {MAG}; D8 l 40 24 40 56; D8 l 24 40 56 40
magnify_minus: {MAG}; D8 l 24 40 56 40
magnify_plus_outline: @magnify; L7 l 40 27 40 53; L7 l 27 40 53 40
magnify_minus_outline: @magnify; L7 l 27 40 53 40
magnify_plus_cursor: @magnify_plus_outline 38 38 74; HK p 58 52 96 84 78 86 86 100 78 104 70 90 58 100
magnify_minus_cursor: @magnify_minus_outline 38 38 74; HK p 58 52 96 84 78 86 86 100 78 104 70 90 58 100
magnify_remove_cursor: @magnify_remove_outline 38 38 74; HK p 58 52 96 84 78 86 86 100 78 104 70 90 58 100
magnify_remove_outline: @magnify; L7 l 31 31 49 49; L7 l 49 31 31 49
magnify_close: @magnify; L7 l 31 31 49 49; L7 l 49 31 31 49
magnify_scan: L6 l 5 20 5 5 20 5; L6 l 80 5 95 5 95 20; L6 l 95 80 95 95 80 95; L6 l 20 95 5 95 5 80; L8 c 44 44 20; L10 l 60 60 78 78
magnify_expand: L8 c 50 50 22; L6 l 6 26 6 6 26 6; L6 l 74 6 94 6 94 26; L6 l 94 74 94 94 74 94; L6 l 26 94 6 94 6 74; L6 l 6 6 22 22; L6 l 94 6 78 22; L6 l 94 94 78 78; L6 l 6 94 22 78
mail: @email
mailbox: B d M24 22 H76 A20 20 0 0 1 96 42 V72 H44 V42 A20 20 0 0 0 24 22 Z; B d M4 72 V42 A20 20 0 0 1 38 42 V72 Z; L9 l 50 72 50 96; D5 l 12 52 30 52; L7 l 70 40 70 8 86 8
mailbox_open: @mailbox
mailbox_open_up: @mailbox; K R 70 4 20 14
map: {MAPP}
map_legend: {MAPP}; D c 20 34 4; D c 20 52 4; D c 20 70 4; D5 l 74 34 84 32; D5 l 74 50 84 48
map_marker: {PIN}; D c 50 37 13
map_marker_circle: B c 50 50 46; D d M50 16 A21 21 0 0 1 71 37 C71 54 56 66 50 82 C44 66 29 54 29 37 A21 21 0 0 1 50 16 Z; K c 50 37 8
map_marker_multiple: B d M38 4 C54 4 66 16 66 32 C66 52 44 70 38 84 C32 70 10 52 10 32 C10 16 22 4 38 4 Z; D c 38 32 11; L7 d M70 10 C82 14 90 22 90 34 C90 54 68 72 62 86
map_marker_radius: @map_marker 50 40 78; L6 q 26 72 4 80 26 92 50 98 74 92 96 80 74 72
map_marker_distance: @map_marker 22 34 50; @map_marker 78 62 50; L6 l 22 66 22 94 40 94; K c 52 94 4; K c 64 94 4; K c 76 94 4
map_marker_path: @map_marker 74 30 54; L7 d M74 62 V72 H28 A9 9 0 0 1 28 54 H44; K c 20 88 8; L7 l 28 88 74 88
map_marker_down: {PIN}; D8 l 50 16 50 52; D8 l 36 40 50 54 64 40
map_marker_up: {PIN}; D8 l 50 56 50 20; D8 l 36 32 50 18 64 32
map_marker_left: {PIN}; D8 l 70 37 32 37; D8 l 44 23 30 37 44 51
map_marker_right: {PIN}; D8 l 30 37 68 37; D8 l 56 23 70 37 56 51
map_marker_star: {PIN}; D p 50 14 56 30 73 30 59 40 64 57 50 47 36 57 41 40 27 30 44 30
map_marker_account: {PIN}; D c 50 26 9; D d M32 54 C32 42 42 39 50 39 C58 39 68 42 68 54 Z
map_marker_alert: {PIN}; D R 45 16 10 26; D c 50 53 5.600
map_marker_question: {PIN}; D t 50 38 40 ?
map_marker_check: {PIN}; D9 l 32 38 45 51 68 26
map_marker_plus: {PIN}; D9 l 50 18 50 56; D9 l 31 37 69 37
map_marker_minus: {PIN}; D9 l 31 37 69 37
map_marker_remove: {PIN}; D9 l 36 23 64 51; D9 l 64 23 36 51
map_marker_remove_variant: @map_marker; @@sg_remove 78 78 42
margin: L7 l 6 94 48 6 90 94; L6 l 24 58 74 58; K p 48 24 66 66 30 66
marker: B p 60 4 86 22 52 72 40 74 28 66 26 54; B p 24 72 36 80 28 88 14 86; K R 50 86 44 9
marker_check: @marker; @@sg_check 74 72 42
marker_cancel: @marker; @@sg_cancel 74 70 42
math_compass: L8 l 46 22 18 92; L8 l 54 22 82 92; B c 50 14 10; L7 q 24 62 50 78 78 60; L6 l 50 4 50 0
math_cos: K t 50 50 46 cos
math_sin: K t 50 50 46 sin
math_tan: K t 50 50 46 tan
math_log: K t 50 50 46 log
math_norm: L7 l 24 12 24 88; L7 l 12 12 12 88; L7 l 76 12 76 88; L7 l 88 12 88 88; K t 50 50 40 x
math_norm_box: B R 5 5 90 90 8; D5 l 28 24 28 76; D5 l 19 24 19 76; D5 l 72 24 72 76; D5 l 81 24 81 76; D t 50 50 34 x
math_integral: K t 50 50 90 ∫
math_integral_box: B R 5 5 90 90 8; D t 50 50 66 ∫
matrix: L8 l 28 8 10 8 10 92 28 92; L8 l 72 8 90 8 90 92 72 92; K c 36 34 7; K c 64 34 7; K c 36 66 7; K c 64 66 7
medical_bag: B R 8 28 84 60 8; L8 d M34 28 V12 H66 V28; D10 l 50 40 50 76; D10 l 32 58 68 58
medical_cotton_swab: L6 l 18 82 82 18; K e 14 86 14 8 -45; K e 86 14 14 8 -45; B d M10 6 L18 14; L6 l 18 18 82 82; K e 14 14 14 8 45; K e 86 86 14 8 45
memory: B R 20 20 60 60 5; D R 38 38 24 24 2; {';'.join(f'L6 l {36+28*i} 6 {36+28*i} 20;L6 l {36+28*i} 80 {36+28*i} 94;L6 l 6 {36+28*i} 20 {36+28*i};L6 l 80 {36+28*i} 94 {36+28*i}' for i in range(2))}
menu: L9 l 8 22 92 22; L9 l 8 50 92 50; L9 l 8 78 92 78
menu_down: B p 24 36 76 36 50 66
menu_up: B p 24 64 76 64 50 34
menu_left: B p 64 24 64 76 34 50
menu_right: B p 36 24 36 76 66 50
menu_swap: B p 26 40 74 40 50 14; B p 26 60 74 60 50 86
menu_open: L9 l 6 20 62 20; L9 l 6 50 50 50; L9 l 6 80 62 80; L9 l 92 28 70 50 92 72
menu_close_: @menu
merge: L9 l 50 6 50 44 16 90; L9 l 50 44 84 90; L9 l 34 20 50 4 66 20
message: {BUB}
message_text: {BUB}; D6 l 20 26 80 26; D6 l 20 42 80 42; D6 l 20 58 60 58
message_alert: {BUB}; D R 45 18 10 28; D c 50 60 5.600
message_draw: {BUB}; D p 26 62 26 50 56 20 68 32 38 62; D6 l 52 60 78 60
message_image: {BUB}; D p 20 64 38 36 50 52 60 42 78 64
message_processing: {BUB}; D c 28 42 6; D c 50 42 6; D c 72 42 6
message_reply: @message 50 50 100 f
message_reply_text: @message_text 50 50 100 f
message_video: {BUB}; D R 22 28 36 28; D p 60 40 78 28 78 56 60 44
message_star: {BUB}; D p 50 16 57 34 76 34 61 45 66 63 50 52 34 63 39 45 24 34 43 34
message_bulleted: {BUB}; D c 24 26 4.600; D c 24 42 4.600; D c 24 58 4.600; D6 l 36 26 80 26; D6 l 36 42 80 42; D6 l 36 58 66 58
message_bulleted_off: @off_message_bulleted
message_badge: {BUB}; HK c 88 14 15
message_fast: @message 58 50 82; L6 l 0 30 10 30; L6 l 0 46 8 46; L6 l 0 62 8 62
message_text_fast: @message_text 58 50 82; L6 l 0 30 10 30; L6 l 0 46 8 46; L6 l 0 62 8 62
message_flash: {BUB}; D p 58 12 36 44 48 44 44 70 68 36 54 36
message_bookmark: {BUB}; D p 36 8 64 8 64 58 50 46 36 58
message_question: {BUB}; D t 50 42 46 ?
message_arrow_left: {BUB}; D8 l 76 42 30 42; D8 l 44 26 28 42 44 58
message_arrow_right: {BUB}; D8 l 24 42 70 42; D8 l 56 26 72 42 56 58
meteor: B c 34 66 27; K p 58 48 96 4 66 36; K p 44 36 70 4 34 40; K p 66 58 98 32 62 68; D c 28 60 5; D c 40 74 5; D c 40 58 4
meter_electric: B d M16 6 H84 V72 H16 Z; B R 28 74 44 20 3; D R 28 18 44 14; D p 54 36 40 52 50 52 46 66 62 48 52 48
meter_gas: B R 14 24 72 62 8; K R 26 6 12 18; K R 62 6 12 18; D R 26 34 48 14; D c 38 66 7; D c 62 66 7
metronome: B p 34 6 66 6 82 94 18 94; D6 l 50 74 78 14; D5 l 24 74 76 74
metronome_tick: B p 34 6 66 6 82 94 18 94; D6 l 50 74 50 16; D5 l 24 74 76 74; D R 42 34 16 10
micro_sd: B d M24 5 H62 V24 L70 32 V40 L78 48 V90 Q78 95 73 95 H24 Q19 95 19 90 V10 Q19 5 24 5 Z; D6 l 31 14 31 30; D6 l 42 14 42 30; D6 l 53 14 53 30
microphone: {MIC}
microphone_variant: {MIV}
microphone_question: @microphone 40 50 96; HK t 80 28 46 ?
microwave: B R 4 14 92 68 5; D R 13 24 52 48; D c 80 32 4; D c 80 46 4; D c 80 60 4; K R 14 82 14 7; K R 72 82 14 7; K c 0 0 0.1
middleware: B R 40 5 20 90 3; L7 l 4 50 32 50; L7 l 20 38 34 50 20 62; L7 l 66 50 94 50; L7 l 82 38 96 50 82 62
midi: K t 50 50 40 MIDI
midi_port: B c 50 50 45; D c 24 52 6; D c 32 32 6; D c 50 24 6; D c 68 32 6; D c 76 52 6; D R 42 78 16 12
mine: B d M42 88 L30 72 L60 30 L72 38 Z; L8 q 34 10 66 16 92 50; L8 l 62 26 16 90
mini_sd: B d M24 5 H76 Q80 5 80 10 V46 H86 V90 Q86 95 81 95 H19 Q14 95 14 90 V46 H20 V10 Q20 5 24 5 Z; D6 l 32 14 32 30; D6 l 44 14 44 30; D6 l 56 14 56 30; D6 l 68 14 68 30
minidisc: B R 6 6 88 88 5; D c 46 46 27; K c 46 46 9; D R 70 72 14 14
minus: L11 l 12 50 88 50
minus_thick: L20 l 12 50 88 50
minus_box: B R 6 6 88 88 8; D10 l 26 50 74 50
minus_circle: B c 50 50 45; D10 l 26 50 74 50
minus_box_multiple: B R 26 5 69 69 7; D9 l 42 40 78 40; L7 l 8 26 8 92 74 92
minus_circle_multiple: B c 60 50 36; D9 l 42 50 78 50; L7 d M26 18 A40 40 0 0 0 26 82
minus_network: B c 50 36 30; D8 l 34 36 66 36; L7 l 50 66 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
mirror: B e 50 48 38 44; D5 l 34 56 60 24; D5 l 44 68 70 36
mirror_rectangle: B R 18 5 64 90 5; D5 l 32 50 58 20; D5 l 40 70 68 38
mirror_variant: B d M18 40 A32 34 0 0 1 82 40 V86 H18 Z; K R 10 86 80 9 2; D5 l 34 54 58 24; D5 l 42 70 68 38
mixed_martial_arts: B d M20 60 V26 Q26 16 34 24 Q40 12 50 20 Q58 12 66 22 Q78 20 78 34 V52 L70 72 V78 H28 V72 Z; B R 24 80 52 14 3; D5 l 34 26 34 44; D5 l 50 22 50 44; D5 l 66 24 66 44; D5 q 78 46 56 46 52 56
mixed_reality: B d M4 28 H96 V72 H64 L56 58 H44 L36 72 H4 Z; D c 30 48 9; D c 70 48 9; L6 a 50 22 14 20 160
molecule: B p 50 4 74 18 74 46 50 60 26 46 26 18; L7 l 50 60 50 78; B c 50 88 10; L7 l 26 46 12 54; L7 l 74 46 88 54; D p 50 18 62 25 62 39 50 46 38 39 38 25
molecule_co2: K t 40 50 52 CO; K t 86 66 32 2
molecule_co: K t 50 50 60 CO
monitor: {MON}
monitor_cellphone: B R 5 8 74 54 5; K R 34 62 16 14; K R 22 76 40 8 2; HB R 66 36 30 58 4; D5 l 66 80 96 80
monitor_cellphone_star: @monitor_cellphone; @?sg_star 38 34 40
monitor_dashboard: {MON}; D R 14 19 32 20; D R 14 45 32 18; D R 54 19 32 12; D R 54 38 32 25
monitor_star: {MON}; @?sg_star 50 41 52
monitor_screenshot: {MON}; D5 l 22 34 22 24 34 24; D5 l 66 24 78 24 78 34; D5 l 78 48 78 58 66 58; D5 l 34 58 22 58 22 48
monitor_speaker: B R 4 14 60 48 4; K R 26 62 16 16; K R 14 78 40 8 2; B R 70 10 26 78 3; D c 83 26 6; D c 83 60 9
monitor_shimmer: {MON}; D p 40 20 45 34 59 39 45 44 40 58 35 44 21 39 35 34; D p 72 34 75 43 84 46 75 49 72 58 69 49 60 46 69 43
monitor_eye: {MON}; D d M18 41 Q50 8 82 41 Q50 74 18 41 Z; K c 50 41 9
monitor_share: {MON}; D7 l 38 54 38 40 60 40; D p 58 26 58 54 78 40
monitor_small: B R 16 16 68 50 5; K R 42 66 16 12; K R 30 78 40 8 2
monitor_arrow_down: {MON}; D8 l 50 18 50 58; D8 l 34 44 50 60 66 44
monitor_arrow_down_variant: @monitor_arrow_down
monitor_account: {MON}; D c 50 30 9; D d M30 62 C30 48 42 44 50 44 C58 44 70 48 70 62 Z
moped: B d M4 62 V52 Q4 46 10 46 H40 V62 Z; L8 l 40 54 58 74 76 74 70 26; L7 l 58 26 76 26; HB c 22 76 13; HB c 82 76 13; D c 22 76 5; D c 82 76 5; K R 14 36 24 8 3
moped_electric: @moped 50 58 84; K p 40 -4 24 18 34 18 28 34 48 12 38 12
more: B d M28 14 H96 V86 H28 L4 50 Z; D c 38 50 6; D c 58 50 6; D c 78 50 6
mortar_pestle: B d M8 42 H92 V52 C92 72 74 80 68 82 V94 H32 V82 C26 80 8 72 8 52 Z; L10 l 54 40 84 6
mortar_pestle_plus: @mortar_pestle; D8 l 50 48 50 74; D8 l 37 61 63 61
mother_heart: B c 40 18 14; B d M12 94 V60 C12 44 26 38 40 38 C54 38 66 44 66 56 L52 70 V94 Z; @@sg_heart 74 72 44
mother_nurse: B c 42 18 14; B d M12 94 V60 C12 44 28 38 42 38 C56 38 70 44 70 60 V94 Z; HB c 52 60 11; HB d M22 70 H62 V84 H22 Z
motion: K c 34 50 25; L6 a 34 50 0.1 0 1; L7 a 40 50 34 -60 60; L7 a 44 50 46 -55 55
motion_outline: L7 c 34 50 23; L7 a 40 50 34 -60 60; L7 a 44 50 46 -55 55
motion_play: B c 50 50 45; D p 38 26 78 50 38 74; D5 l 12 38 26 38; D5 l 8 52 26 52; D5 l 12 66 26 66
motion_pause: B c 50 50 45; D R 36 28 11 44; D R 58 28 11 44; D5 l 10 40 26 40; D5 l 10 58 26 58
motion_sensor: B c 26 22 10; B d M16 36 H36 V62 L44 94 H32 L26 68 L20 94 H8 L16 60 Z; L7 a 56 50 0.1 0 1; L7 a 40 40 24 -45 45; L7 a 40 40 38 -45 45; L7 a 40 40 52 -40 40
motorbike: B d M26 44 H56 L66 30 L74 40 L82 60 H58 L48 74 H34 L26 60 L8 52 Z; HB c 20 72 15; HB c 80 72 15; D c 20 72 6; D c 80 72 6; L6 l 58 24 72 24
motorbike_electric: @motorbike 50 58 84; K p 36 -4 20 18 30 18 24 34 44 12 34 12
mouse: B d M50 5 A32 32 0 0 1 82 37 V64 A32 32 0 0 1 18 64 V37 A32 32 0 0 1 50 5 Z; D5 l 18 42 82 42; D5 l 50 6 50 42
mouse_variant: B d M50 24 A26 26 0 0 1 76 50 V70 A26 26 0 0 1 24 70 V50 A26 26 0 0 1 50 24 Z; L6 d M50 24 V14 Q50 4 62 4 H84; D6 l 50 34 50 48
mouse_move_up: @mouse 36 50 92; L7 l 84 80 84 26; L7 l 72 38 84 24 96 38
mouse_move_down: @mouse 36 50 92; L7 l 84 20 84 74; L7 l 72 62 84 76 96 62
mouse_move_vertical: @mouse 36 50 92; L7 l 84 24 84 76; L7 l 73 34 84 22 95 34; L7 l 73 66 84 78 95 66
mouse_bluetooth: @mouse 36 50 92; @bluetooth 84 50 56
move_resize: L7 R 6 6 88 88; L7 l 28 72 72 28; L7 l 52 28 72 28 72 48; L7 l 28 52 28 72 48 72
move_resize_variant: L7 l 6 30 6 6 94 6 94 94 70 94; L7 l 20 80 60 40; L7 l 40 38 62 38 62 60; L7 l 18 60 18 82 40 82
movie: B p 4 14 96 14 96 86 4 86; D p 14 14 26 14 34 30 22 30; D p 38 14 50 14 58 30 46 30; D p 62 14 74 14 82 30 70 30
movie_open: {MOV}
movie_roll: B c 44 46 40; D c 44 24 8; D c 44 68 8; D c 22 46 8; D c 66 46 8; D c 44 46 4; L7 l 44 86 96 86
movie_filter: @movie; D p 40 40 46 54 60 60 46 66 40 80 34 66 20 60 34 54; D p 74 40 77 48 85 51 77 54 74 62 71 54 63 51 71 48
movie_star: @movie; @?sg_star 50 60 52
movie_play: @movie; D p 42 42 66 58 42 74
movie_open_star: {MOV}; @?sg_star 50 60 50
movie_open_play: {MOV}; D p 42 44 66 58 42 72
mower: B d M6 60 L14 46 H56 V38 H70 V50 L82 60 V72 H6 Z; HB c 22 78 12; HB c 66 78 11; L7 l 56 46 82 12 96 12
mower_bag: @mower_bag_ ; B p 74 48 96 40 96 74 78 74
mower_bag_: B d M4 60 L12 46 H46 V38 H60 V50 L70 60 V72 H4 Z; HB c 18 78 12; HB c 56 78 11; L7 l 48 46 78 8 92 8
multicast: B R 4 38 24 24 3; B R 70 6 24 22 3; B R 70 39 24 22 3; B R 70 72 24 22 3; L6 l 28 50 70 50; L6 l 28 50 48 50 48 17 70 17; L6 l 48 50 48 83 70 83
multiplication: L11 l 22 22 78 78; L11 l 78 22 22 78
multiplication_box: B R 6 6 88 88 8; D9 l 32 32 68 68; D9 l 68 32 32 68
music: @music_note_sixteenth_
music_note_sixteenth_: B e 22 80 17 13 -20; B e 74 72 17 13 -20; L7 l 36 78 36 14 88 6 88 70; L10 l 38 28 88 20
music_note: B e 34 80 21 15 -20; K p 47 6 55 6 55 78 47 78; K d M47 6 H80 V24 H55 Z
music_box: B R 6 6 88 88 8; @?music_note 50 50 64
music_circle: B c 50 50 45; @?music_note 50 50 60
music_note_off: @off_music_note
music_note_bluetooth: @music_note 34 50 92; @bluetooth 80 48 56
music_note_bluetooth_off: @off_music_note_bluetooth
music_note_quarter: K e 40 80 19 13 -20; L7 l 56 76 56 6
music_note_half: L7 e 40 80 17 11 -20; L7 l 56 76 56 6
music_note_whole: L9 e 50 50 32 20
music_note_eighth: K e 38 80 19 13 -20; L7 l 54 76 54 6; L7 q 54 8 62 26 78 34 74 54
music_note_sixteenth: K e 38 80 19 13 -20; L7 l 54 76 54 6; L7 q 54 8 62 22 78 30 74 46; L7 q 54 26 62 40 78 48 74 62
music_note_quarter_dotted: @music_note_quarter 44 50 100; K c 84 80 7
music_note_half_dotted: @music_note_half 44 50 100; K c 84 80 7
music_note_whole_dotted: @music_note_whole 42 50 100; K c 90 64 7
music_note_eighth_dotted: @music_note_eighth 44 50 100; K c 84 80 7
music_note_sixteenth_dotted: @music_note_sixteenth 44 50 100; K c 84 84 7
cellphone_settings,cellphone_cog_: @cellphone 44 46 92; @@cog 74 74 46
mail_: @email
''')
ALIASES={}
B['sg_cog']=lambda s: get('cog',True)
B['sg_wrench']=lambda s: get('wrench',True)
