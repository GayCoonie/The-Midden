"""obj7.py - icons that only the smaller sets have (Font Awesome, Codicons, Octicons, Font Awesome Extension, Pomicons)"""
from obj6 import *
RX=lambda s='': f'B R 6 14 88 72 6; {s}'
CR='D p 44 {0} 56 {0} 56 {1} 68 {1} 68 {2} 56 {2} 56 {3} 44 {3} 44 {2} 32 {2} 32 {1} 44 {1}'
def cross(x,y,s=36,st='D'): 
    a,b=s/2,s/6; return f'{st} p '+' '.join(f'{x+u:g} {y+v:g}' for u,v in((-b,-a),(b,-a),(b,-b),(a,-b),(a,b),(b,b),(b,a),(-b,a),(-b,b),(-a,b),(-a,-b),(-b,-b)))
E1='D c 33 40 6; D c 67 40 6'                           # dots
E2='D6 q 23 44 33 34 43 44; D6 q 57 44 67 34 77 44'      # beaming
E3='D6 l 24 33 42 41 24 49; D6 l 76 33 58 41 76 49'      # squinting
E4='D c 33 40 6; D6 q 57 42 67 36 77 42'                 # winking
M1='D7 q 28 60 50 80 72 60'; M2='D d M24 58 H76 A26 26 0 0 1 24 58 Z'; M3='D7 l 32 66 68 66'; M4='D7 q 30 76 50 58 70 76'; MK='D6 d M44 56 Q57 57 51 65 Q47 67 44 67 Q59 68 53 77 Q48 80 42 80'
HT='D d M{0} {1} m0 9 C-14 0 -10 -13 -4 -11 Q-1 -10 0 -6 Q1 -10 4 -11 C10 -13 14 0 0 9 Z'
def heart(x,y): return f'D d M{x} {y+10} C{x-15} {y-1} {x-11} {y-13} {x-5} {y-11} Q{x-1} {y-10} {x} {y-5} Q{x+1} {y-10} {x+5} {y-11} C{x+11} {y-13} {x+15} {y-1} {x} {y+10} Z'
def star5(x,y,r): return 'D p '+' '.join(f'{x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5):.1f} {y-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5):.1f}' for i in range(10))
TG='D d M40 62 H64 V76 A12 12 0 0 1 40 76 Z'; TR='K d M{0} 44 C{1} 56 {2} 60 {2} 65 A8 8 0 0 1 {3} 65 C{3} 60 {4} 56 {0} 44 Z'
F={'smile_wink':E4+';'+M1,'angry':'D c 33 46 6; D c 67 46 6; D6 l 20 30 42 40; D6 l 80 30 58 40;'+M4,'dizzy':'D6 l 24 32 42 48; D6 l 42 32 24 48; D6 l 58 32 76 48; D6 l 76 32 58 48; D c 50 70 9',
 'flushed':'D5 c 31 42 12; D c 31 42 5; D5 c 69 42 12; D c 69 42 5;'+M3.replace('66','72'),'frown_open':E1+'; D d M28 78 A22 20 0 0 1 72 78 Z','grimace':E1+'; D R 22 58 56 20 8; K5 l 22 68 78 68; K5 l 36 58 36 78; K5 l 50 58 50 78; K5 l 64 58 64 78',
 'grin':E1+';'+M2,'grin_wide':'D e 34 38 6 10; D e 66 38 6 10;'+M2,'grin_beam':E2+';'+M2,'grin_beam_sweat':E2+';'+M2+'; HB d M86 2 C92 12 98 16 98 22 A10 9 0 0 1 78 22 C78 16 82 12 86 2 Z','grin_hearts':heart(33,40)+';'+heart(67,40)+';'+M2,
 'grin_squint':E3+';'+M2,'grin_stars':star5(32,40,13)+';'+star5(68,40,13)+';'+M2,'grin_tongue':E1+';'+M1+';'+TG,'grin_tongue_squint':E3+';'+M1+';'+TG,'grin_tongue_wink':'D c 33 40 6; D5 c 67 40 11; D c 67 40 5;'+M1+';'+TG,'grin_wink':E4+';'+M2,
 'grin_tears':E2+';'+M2+'; HB d M22 48 C22 60 18 68 10 70 A9 9 0 0 1 2 58 C4 52 12 48 22 48 Z; HB d M78 48 C78 60 82 68 90 70 A9 9 0 0 0 98 58 C96 52 88 48 78 48 Z','grin_squint_tears':E3+';'+M2+'; HB d M22 48 C22 60 18 68 10 70 A9 9 0 0 1 2 58 C4 52 12 48 22 48 Z; HB d M78 48 C78 60 82 68 90 70 A9 9 0 0 0 98 58 C96 52 88 48 78 48 Z',
 'kiss':E1+';'+MK,'kiss_beam':E2+';'+MK,'kiss_wink_heart':E4+';'+MK+'; @@sg_heart 80 78 44','laugh':E1+'; D d M18 54 H82 A32 32 0 0 1 18 54 Z','laugh_beam':E2+'; D d M18 54 H82 A32 32 0 0 1 18 54 Z','laugh_squint':E3+'; D d M18 54 H82 A32 32 0 0 1 18 54 Z','laugh_wink':E4+'; D d M18 54 H82 A32 32 0 0 1 18 54 Z',
 'meh_blank':E1,'rolling_eyes':'D5 c 31 42 13; D c 31 35 6; D5 c 69 42 13; D c 69 35 6;'+M3.replace('66','72'),'sad_cry':'D7 l 22 42 42 42; D7 l 58 42 78 42; D R 26 44 9 34; D R 65 44 9 34; D c 50 68 8','sad_tear':E1+'; D7 l 44 72 66 68; D d M30 54 C36 62 38 64 38 69 A8 8 0 0 1 22 69 C22 64 24 62 30 54 Z',
 'smile_beam':E2+';'+M1,'surprise':E1+'; D c 50 68 11','tired':E3+'; D d M28 78 A22 20 0 0 1 72 78 Z'}
for k,v in F.items(): add(f'face_{k}: {EM}; {v}')
HBK='B d M20 5 H78 Q83 5 83 10 V90 Q83 95 78 95 H26 Q15 95 15 84 V12 Q15 5 20 5 Z; D5 d M17 84 Q18 77 27 77 H82'
US='B c 38 28 19; B d M4 92 V80 C4 66 18 58 38 58 C58 58 72 66 72 80 V92 Z'
MAN='B c 50 14 11'
TBOX='B R 5 10 90 80 7'
add(f'''
bowling_ball: B c 50 50 45; D c 40 26 6; D c 58 24 6; D c 52 42 6
chess: @chess_king 34 46 92; @@chess_pawn 74 64 64
broom_ball: @broom 56 46 92; B c 18 76 13
boxes_stacked: B R 28 4 44 42 3; B R 4 52 44 42 3; B R 52 52 44 42 3; D R 44 6 12 14; D R 20 54 12 14; D R 68 54 12 14
fire_flame_simple: B d M52 4 C56 26 84 40 84 64 A34 32 0 0 1 16 64 C16 44 40 34 52 4 Z; D d M50 54 C54 64 64 68 64 76 A14 12 0 0 1 36 76 C36 68 46 64 50 54 Z
capsules: B d M6 26 A14 14 0 0 1 34 26 V74 A14 14 0 0 1 6 74 Z; D5 l 6 50 34 50; B d M44 44 A15 15 0 0 1 66 24 L92 62 A15 15 0 0 1 66 80 Z; D5 l 56 62 80 42
person_dots_from_line: L8 l 14 4 14 96; {MAN.replace('50','62')}; B d M46 30 H78 V62 H70 V96 H54 V62 H46 Z; K c 28 22 5; K c 30 44 5; K c 26 66 5; K c 36 82 5; K c 92 40 5
cart_flatbed: L8 l 4 10 16 10 16 80 96 80; B R 28 22 58 46 3; D R 50 24 14 18; K c 30 92 6; K c 84 92 6
cart_flatbed_suitcase: L8 l 4 10 16 10 16 80 96 80; B R 28 30 58 38 4; L6 d M46 30 V18 H68 V30; D5 l 40 32 40 66; D5 l 74 32 74 66; K c 30 92 6; K c 84 92 6
file_medical: {FILE}; {cross(50,62,38)}
file_waveform: {FILE}; D6 l 20 62 36 62 44 46 54 78 62 62 80 62
kit_medical: B R 4 16 92 70 6; D5 l 22 16 22 86; D5 l 78 16 78 86; {cross(50,51,40)}
circle_h: B c 50 50 45; D9 l 36 28 36 72; D9 l 64 28 64 72; D9 l 36 50 64 50
square_h: B R 6 6 88 88 8; D9 l 34 26 34 74; D9 l 66 26 66 74; D9 l 34 50 66 50
notes_medical: {CLIP}; {cross(50,60,38)}
clipboard_user: @clipboard_account
prescription_bottle: K R 14 6 72 18 3; B R 20 30 60 64 6; D6 l 20 46 50 46; D6 l 20 62 50 62; D6 l 20 78 50 78
prescription_bottle_medical: K R 14 6 72 18 3; B R 20 30 60 64 6; {cross(50,62,40)}
pills: B d M6 26 A14 14 0 0 1 34 26 V74 A14 14 0 0 1 6 74 Z; D5 l 6 50 34 50; B c 70 58 25; D6 l 54 74 86 42
tablets: B c 30 32 25; D6 l 8 32 52 32; B c 70 68 25; D6 l 54 84 86 52
vials: L6 d M12 12 V76 A11 11 0 0 0 34 76 V12; L7 l 6 9 40 9; K d M12 52 H34 V76 A11 11 0 0 1 12 76 Z; L6 d M66 12 V76 A11 11 0 0 0 88 76 V12; L7 l 60 9 94 9; K d M66 40 H88 V76 A11 11 0 0 1 66 76 Z
vial: B d M64 6 L94 36 L88 42 L44 86 A20 20 0 0 1 14 56 L58 12 Z; D p 58 28 72 42 58 56 30 56
x_ray: K R 4 6 92 8; K R 4 86 92 8; B R 12 18 76 64; D5 l 50 24 50 76; D5 l 30 34 70 34; D5 l 26 48 74 48; D5 l 30 62 70 62
circle_dollar_to_slot: B c 50 32 27; D t 50 32 34 $; K d M10 62 H22 Q34 72 50 72 Q66 72 78 62 H90 Q95 62 95 67 V94 H5 V67 Q5 62 10 62 Z; W R 22 82 56 6
hands_holding: B d M4 28 H14 V56 L30 58 L46 74 V96 H22 L4 74 Z; B d M96 28 H86 V56 L70 58 L54 74 V96 H78 L96 74 Z; L6 l 26 54 40 68; L6 l 74 54 60 68
handshake_angle: @handshake_ 50 66 84; @hand_extended 50 40 0.1
handshake_: B d M2 30 L22 24 L44 30 L52 28 L78 26 L98 32 V66 L86 68 L62 88 Q56 92 50 86 L16 64 L2 64 Z; D5 l 44 30 34 48 44 52 56 44 80 66; D5 l 60 86 50 76
people_carry_box: B c 14 14 9; L9 l 16 30 18 58 8 94; L9 l 18 58 28 94; L8 l 18 34 34 48; B c 86 14 9; L9 l 84 30 82 58 92 94; L9 l 82 58 72 94; L8 l 82 34 66 48; B R 34 28 32 32 2
route: B d M24 44 C30 52 40 62 40 74 A16 16 0 0 1 8 74 C8 62 18 52 24 44 Z; D c 24 74 6; B d M74 2 C84 2 92 10 92 20 C92 32 80 42 74 52 C68 42 56 32 56 20 C56 10 64 2 74 2 Z; D c 74 20 6; L7 d M34 92 H76 A11 11 0 0 0 76 70 H62 A10 10 0 0 1 56 52 H72
sign_hanging: L8 l 14 4 14 96; L8 l 4 18 92 18; L5 l 40 20 40 34; L5 l 78 20 78 34; B R 28 34 64 48 3
tape: B c 46 46 40; D c 46 46 16; K c 46 46 8; K R 46 78 50 9
truck_ramp_box: K d M50 6 H96 V72 A14 14 0 0 1 68 72 L50 78 Z; HB c 82 78 11; B p 12 40 36 32 44 56 20 64; L7 l 4 90 66 70
user_astronaut: B c 50 32 28; D R 32 20 36 22 10; K R 16 24 8 16 3; K R 76 24 8 16 3; B d M12 96 V84 C12 72 26 66 50 66 C74 66 88 72 88 84 V96 Z; D R 34 80 32 0.1; D6 l 36 82 64 82
user_group: B c 68 32 15; B d M56 86 H98 V76 C98 62 86 54 70 54 C64 54 60 55 56 58 Z; HB c 34 30 18; HB d M2 88 V78 C2 62 16 56 34 56 C52 56 68 62 68 78 V88 Z
user_graduate: @account_school
user_ninja: B c 50 30 24; D p 28 24 72 24 70 38 30 38; K c 41 31 3.6; K c 59 31 3.6; K p 72 16 92 6 88 22 96 32 74 28; B d M12 94 V84 C12 68 28 60 50 60 C72 60 88 68 88 84 V94 Z; D5 l 30 64 60 94; D5 l 70 64 44 94
user_shield: @account 40 48 92; HB d M76 50 L98 58 V74 C98 86 88 94 76 100 C64 94 54 86 54 74 V58 Z
user_tag: @account 40 48 92; HB p 54 60 76 58 98 80 80 98 56 76; D c 64 68 3.600
user_tie: @account_tie
user_injured: @account_injury
user_secret: B d M30 20 Q50 -8 70 20 H88 V28 H12 V20 Z; B d M32 34 H68 A18 20 0 0 1 32 34 Z; D5 l 36 40 46 40; D5 l 54 40 64 40; B d M12 96 V84 L30 62 L50 74 L70 62 L88 84 V96 Z; D5 l 50 76 44 94; D5 l 50 76 56 94
user_nurse: B c 50 32 20; HK d M30 24 L34 4 H66 L70 24 Q50 14 30 24 Z; W4 l 50 5 50 15; W4 l 45 10 55 10; B d M12 94 V84 C12 68 28 60 50 60 C72 60 88 68 88 84 V94 Z; {cross(66,80,20)}
user_md: @doctor
users: @account_group
users_gear: @account_group 50 44 92; @@sg_cog 76 74 46
chalkboard: L7 R 8 10 84 66 3; K R 2 84 96 8 2; K R 56 74 24 10
chalkboard_user: L7 l 36 72 94 72 94 8 14 8 14 20; HB c 26 40 13; HB d M4 94 V80 C4 66 14 60 26 60 C38 60 50 66 50 80 V94 Z
coins: B e 38 22 32 13; B d M6 32 C12 46 64 46 70 32 V44 C64 58 12 58 6 44 Z; B d M6 54 C12 68 64 68 70 54 V66 C64 80 12 80 6 66 Z; B d M76 40 C90 44 96 48 96 54 C94 62 84 66 76 68 Z; B d M76 74 C88 72 94 68 96 64 V76 C94 84 70 92 46 90 C32 90 28 86 28 84 C50 88 68 84 76 78 Z
dice: B p 34 14 64 34 48 66 14 52; D c 32 34 4; D c 46 42 4; D c 34 50 4; B R 54 52 40 40 5; D c 66 64 4; D c 74 72 4; D c 82 80 4
divide: @division
gas_pump: @gas_station
ruler_combined: @ruler_square
ruler_horizontal: B R 2 30 96 40 4; {';'.join(f'D5 l {16+17*i} 32 {16+17*i} {52 if i%2==0 else 46}' for i in range(5))}
ruler_vertical: @ruler_horizontal 50 50 100 90
triangle_ruler: @set_square
bars_staggered: L9 l 6 20 80 20; L9 l 20 50 94 50; L9 l 6 80 80 80
stroopwafel: B c 50 50 45; D5 l 30 18 82 70; D5 l 18 30 70 82; D5 l 18 70 70 18; D5 l 30 82 82 30; D5 l 14 50 0.1 50 
archway: B R 4 6 92 12 2; B d M8 24 H92 V94 H70 V66 A20 20 0 0 0 30 66 V94 H8 Z
book_atlas: {HBK}; D5 c 49 41 21; D5 l 28 41 70 41; D5 e 49 41 9 21; D5 l 49 20 49 62
book_bible: {HBK}; D8 l 49 16 49 66; D8 l 33 33 65 33
book_quran: {HBK}; D d M56 20 A22 22 0 1 0 60 60 A24 24 0 0 1 56 20 Z; {star5(64,38,10)}
book_tanakh: {HBK}; D5 p 49 16 68 50 30 50; D5 p 49 62 68 28 30 28
book_journal_whills: {HBK}; D c 49 41 22; K p 49 20 54 46 49 60 44 46; K5 l 34 52 64 52
book_medical: {HBK}; {cross(49,41,40)}
book_open_reader: B c 50 20 16; B d M6 40 Q30 36 48 48 V94 Q30 82 6 86 Z; B d M94 40 Q70 36 52 48 V94 Q70 82 94 86 Z
award: B c 50 34 30; HB p 30 58 48 66 40 96 32 86 18 90; HB p 70 58 52 66 60 96 68 86 82 90; D c 50 34 13
bezier_curve: @vector_bezier
bong: B d M38 6 H58 V38 A30 30 0 1 1 38 38 Z; K R 32 2 32 8 2; L7 l 68 48 88 26; K p 78 20 94 36 88 40 74 26; D5 l 24 62 74 62
martini_glass: B d M6 8 H94 L56 54 V86 H74 V94 H26 V86 H44 V54 Z; D5 l 24 22 76 22
martini_glass_empty: B d M6 8 H94 L56 54 V86 H74 V94 H26 V86 H44 V54 Z
martini_glass_citrus: B d M4 22 H78 L46 58 V86 H62 V94 H20 V86 H36 V58 Z; B c 78 26 18; D5 l 66 14 90 38; D5 l 90 14 66 38; L6 l 32 40 46 4
bell_concierge: @room_service
cookie_bite: B d M52 4 A46 46 0 1 0 96 50 A16 16 0 0 1 80 36 A16 16 0 0 1 66 20 A16 16 0 0 1 52 4 Z; D c 34 34 6; D c 34 66 6; D c 60 58 6; D c 56 80 5
crop_simple: @crop
tachograph_digital: B R 4 18 92 64 6; D R 14 28 36 24; D5 l 60 32 86 32; D5 l 60 46 86 46; D5 l 14 68 86 68
drum_steelpan: B e 50 36 46 20; B d M4 44 C10 66 90 66 96 44 V62 C90 88 10 88 4 62 Z; D5 e 34 32 10 7; D5 e 66 32 10 7; D5 e 50 46 12 5
feather_pointed: @feather
file_contract: {FILE}; D5 l 28 24 48 24; D5 l 28 38 48 38; D6 q 26 78 34 58 40 72 48 82 54 68 60 78 74 76
file_invoice: {FILE}; D5 l 28 22 46 22; D R 28 44 44 20; D5 l 50 80 72 80
file_invoice_dollar: {FILE}; D5 l 28 22 46 22; D t 50 62 44 $
file_prescription: {FILE}; D6 d M36 74 V42 H48 A8 8 0 0 1 48 58 H36; D6 l 46 58 68 82; D6 l 68 62 50 82
fill: B p 44 14 88 58 50 92 10 52; D p 44 28 70 54 24 54; L8 l 28 4 54 30
fill_drip: B p 38 14 76 52 42 84 6 48; D p 38 28 60 50 20 50; L8 l 24 4 48 28; B d M86 58 C92 70 97 74 97 82 A11 11 0 0 1 75 82 C75 74 80 70 86 58 Z
grip: @dots_grid 50 50 100 90
grip_vertical: @dots_grid
grip_lines: L9 l 6 36 94 36; L9 l 6 64 94 64
grip_lines_vertical: L9 l 36 6 36 94; L9 l 64 6 64 94
highlighter: B p 60 6 94 40 58 74 26 42; K p 22 48 52 78 40 86 14 60; K R 4 88 66 8
hot_tub_person: @hot_tub
joint: B d M4 78 L38 56 H88 Q96 56 96 64 V72 Q96 80 88 80 H40 Z; D5 l 44 58 38 78; L6 q 62 46 52 36 62 24 72 14 62 4; L6 q 82 46 74 38 82 28
map_location: {MAPP.split(';')[0]}; D5 l 34 60 34 80; D5 l 66 60 66 90; @@map_marker 50 30 56
monument: B p 50 2 62 16 66 74 34 74 38 16; K R 18 82 64 12 2; D R 44 50 12 8
paint_roller: B R 6 8 74 28 4; L8 d M80 20 H92 V48 H50 V60; B R 42 60 16 34 3
pen_fancy: B p 90 4 96 12 50 58 40 48; B d M36 52 L48 64 L38 86 L6 94 L16 62 Z; D5 l 10 90 26 74
pen_nib: B p 66 4 96 34 84 46 54 16; B d M50 20 L80 50 L70 80 L10 92 L22 30 Z; D5 l 14 86 42 58; D c 46 54 7
plane_arrival: @airplane_landing
plane_departure: @airplane_takeoff
splotch: B d M34 12 Q42 0 52 12 Q60 24 74 18 Q92 12 90 30 Q88 42 96 50 Q100 62 84 64 Q70 66 70 78 Q66 96 52 86 Q44 78 32 86 Q14 94 14 76 Q16 64 8 58 Q-2 46 14 40 Q26 36 24 24 Q22 14 34 12 Z
stamp: @stamper
suitcase_rolling: @bag_suitcase
swatchbook: @palette_swatch
person_swimming: @swim
droplet_slash: @off_water
weight_hanging: @weight
wine_glass_empty: B d M28 4 H72 L76 34 C76 52 66 60 55 62 V86 H72 V95 H28 V86 H45 V62 C34 60 24 52 24 34 Z
wine_glass: B d M28 4 H72 L76 34 C76 52 66 60 55 62 V86 H72 V95 H28 V86 H45 V62 C34 60 24 52 24 34 Z; D p 34 12 66 12 68 26 32 26
spray_can_sparkles: @spray 46 50 92; K p 84 40 88 52 100 56 88 60 84 72 80 60 68 56 80 52
car_burst: @car_side 40 58 80; K p 80 4 84 20 98 14 90 28 104 34 90 40 98 52 84 48 80 62 74 48 62 52 68 40 56 34 68 28 62 14 74 20
charging_station: @ev_station
diamond_turn_right: @directions
laptop_code: @laptop; L6 l 42 26 34 35 42 44; L6 l 58 26 66 35 58 44
laptop_medical: @laptop; {cross(50,36,26,'K')}
layer_group: @layers_triple
oil_can: @oil
shapes: B c 26 74 21; B R 56 54 38 38 3; B p 50 6 74 44 26 44
star_of_life: B p 40 6 60 6 60 32 82 19 92 37 70 50 92 63 82 81 60 68 60 94 40 94 40 68 18 81 8 63 30 50 8 37 18 19 40 32
teeth: B d M22 14 H78 Q96 14 96 34 V66 Q96 86 78 86 H22 Q4 86 4 66 V34 Q4 14 22 14 Z; {';'.join(f'D R {17+17.2*i:.0f} {28 if 0<i<3 else 32} 13 {18 if 0<i<3 else 14} 3;D R {17+17.2*i:.0f} 54 13 {18 if 0<i<3 else 14} 3' for i in range(4))}
teeth_open: B d M22 8 H78 Q96 8 96 30 V44 H4 V30 Q4 8 22 8 Z; B d M4 58 H96 V70 Q96 92 78 92 H22 Q4 92 4 70 Z; {';'.join(f'D R {17+17.2*i:.0f} 24 13 18 3;D R {17+17.2*i:.0f} 60 13 18 3' for i in range(4))}
masks_theater: E 🎭
truck_monster: @car_lifted_pickup
rectangle_ad: B R 4 18 92 64 6; D t 50 50 40 AD
business_time: @briefcase_clock
comments: B d M40 6 C62 6 78 20 78 38 C78 56 62 70 40 70 C34 70 28 69 23 67 L4 76 L10 58 C5 53 2 46 2 38 C2 20 18 6 40 6 Z; K d M86 32 C94 38 98 46 98 56 C98 64 95 70 90 75 L96 92 L78 84 C62 90 42 86 32 78 C64 80 90 62 86 32 Z
comments_dollar: @comments; D t 40 38 36 $
envelope_open_text: B d M6 44 L16 36 V8 H84 V36 L94 44 V88 Q94 94 88 94 H12 Q6 94 6 88 Z; D5 l 28 22 72 22; D5 l 28 36 72 36; D5 l 8 48 50 74 92 48
gopuram: B p 40 4 60 4 66 22 74 24 78 44 86 46 90 94 60 94 60 74 40 74 40 94 10 94 14 46 22 44 26 24 34 22; D R 44 28 12 12; D R 42 50 16 12; D5 l 28 44 72 44
hamsa: B d M40 60 V20 A10 8 0 0 1 60 20 V60 Z; B d M36 44 V26 Q30 18 22 26 V52 L8 48 Q2 52 6 60 C14 82 34 94 50 96 C66 94 86 82 94 60 Q98 52 92 48 L78 52 V26 Q70 18 64 26 V44 Z; D d M30 66 Q50 48 70 66 Q50 84 30 66 Z; K c 50 66 6
bahai: B p {' '.join(f'{50+(47 if i%2==0 else 20)*math.sin(i*math.pi/9):.1f} {50-(47 if i%2==0 else 20)*math.cos(i*math.pi/9):.1f}' for i in range(18))}
jedi: L7 a 50 50 42 120 420; K p 50 6 57 60 50 92 43 60; K d M22 26 C20 50 30 66 48 68 C40 58 32 46 22 26 Z; K d M78 26 C80 50 70 66 52 68 C60 58 68 46 78 26 Z
landmark: @bank
landmark_dome: B d M24 40 A26 26 0 0 1 76 40 Z; L7 l 50 4 50 16; K R 10 44 80 8; K R 16 56 10 24; K R 38 56 10 24; K R 54 56 10 24; K R 74 56 10 24; K R 6 84 88 10
envelopes_bulk: @email_multiple
spaghetti_monster_flying: B e 50 56 26 18; B c 34 18 9; B c 66 18 9; L5 l 36 26 40 42; L5 l 64 26 60 42; L6 q 28 50 14 40 4 52; L6 q 72 50 86 40 96 52; L6 q 28 64 18 74 4 70; L6 q 72 64 82 74 96 70; L6 q 38 72 34 88 20 90; L6 q 62 72 66 88 80 90; K c 34 18 3; K c 66 18 3
place_of_worship: B p 50 20 70 40 70 94 58 94 58 74 42 74 42 94 30 94 30 40; L7 l 50 2 50 24; L6 l 42 10 58 10; B p 4 66 24 54 24 94 4 94; B p 96 66 76 54 76 94 96 94
square_poll_vertical: B R 6 6 88 88 8; D R 24 46 11 28; D R 45 24 11 50; D R 66 58 11 16
square_poll_horizontal: B R 6 6 88 88 8; D R 26 24 28 11; D R 26 45 50 11; D R 26 66 16 11
person_praying: B c 52 15 12; B d M36 34 Q52 28 60 40 L68 54 L86 46 L92 54 L66 68 L54 58 L50 70 L82 82 V94 H20 Q12 92 14 82 Z
magnifying_glass_dollar: @magnify; K t 40 40 32 $
magnifying_glass_location: @magnify; K d M40 24 A12 12 0 0 1 52 36 C52 44 44 50 40 58 C36 50 28 44 28 36 A12 12 0 0 1 40 24 Z
star_and_crescent: K d M62 14 A40 40 0 1 0 80 82 A42 42 0 0 1 62 14 Z; K p {' '.join(f'{74+(18 if i%2==0 else 7.5)*math.sin(i*math.pi/5):.1f} {48-(18 if i%2==0 else 7.5)*math.cos(i*math.pi/5):.1f}' for i in range(10))}
star_of_david: L8 p 50 6 90 74 10 74; L8 p 50 94 90 26 10 26
scroll_torah: B R 6 8 14 84 4; B R 80 8 14 84 4; B R 24 16 52 68; D5 p 50 28 66 58 34 58; D5 p 50 70 66 40 34 40
vihara: B p 50 2 78 22 72 34 92 48 84 60 96 70 90 78 90 94 58 94 58 74 42 74 42 94 10 94 10 78 4 70 16 60 8 48 28 34 22 22; D5 l 30 36 70 36; D5 l 20 62 80 62
campground: B p 50 14 98 90 2 90; D p 50 54 70 90 30 90; L7 l 38 4 58 32; L7 l 62 4 42 32
chair: L8 l 24 6 24 94; L8 l 24 10 60 10 60 48; L8 l 42 10 42 48; K R 18 48 64 13 3; L8 l 74 60 74 94
drumstick_bite: E 🍗
dungeon: B d M4 60 A46 50 0 0 1 96 60 V94 H4 Z; D d M26 94 V58 A24 26 0 0 1 74 58 V94 Z; L6 l 38 40 38 94; L6 l 50 34 50 94; L6 l 62 40 62 94; L5 l 28 68 72 68; D5 l 6 62 24 62; D5 l 76 62 94 62; D5 l 20 28 34 42; D5 l 80 28 66 42; D5 l 50 12 50 30
file_csv: {FILE}; D t 50 62 26 CSV
hand_fist: B d M14 36 Q14 26 22 26 Q26 18 34 22 Q42 14 50 20 Q60 14 66 22 Q78 18 80 32 V60 Q80 74 70 80 V96 H32 V80 Q14 72 14 56 Z; D5 l 32 26 32 44; D5 l 50 24 50 44; D5 l 66 26 66 44; D5 l 16 48 52 48 58 58 44 66
hat_wizard: @wizard_hat
house_chimney: {HOUSE}; K R 72 8 12 26
house_chimney_crack: {HOUSE}; K R 72 8 12 26; D5 l 50 38 42 56 58 64 48 92
house_chimney_medical: {HOUSE}; K R 72 8 12 26; {cross(50,62,36)}
hryvnia_sign: K t 50 50 86 ₴
tenge_sign: K t 50 50 86 ₸
mask: E 🎭
network_wired: B R 34 6 32 24 3; B R 6 70 32 24 3; B R 62 70 32 24 3; L7 l 50 30 50 50; L7 l 4 50 96 50; L7 l 22 50 22 70; L7 l 78 50 78 70
scroll: @script
scroll_: @script
slash: L10 l 8 10 92 92
toilet_paper: @paper_roll
vr_cardboard: @virtual_reality
wand_sparkles: @auto_fix
wind: L8 d M4 34 H52 A13 13 0 1 0 40 18; L8 d M4 52 H78 A15 15 0 1 0 64 32; L8 d M4 70 H56 A13 13 0 1 1 44 86
wine_bottle: B d M40 4 H60 V28 Q74 36 74 52 V88 Q74 95 67 95 H33 Q26 95 26 88 V52 Q26 36 40 28 Z; D R 28 56 44 22
cloud_: B d M24 56 A17 17 0 0 1 22 23 A24 24 0 0 1 68 17 A20 20 0 0 1 78 56 Z
cloud_meatball: @cloud_; K c 50 76 14; K c 18 74 6; K c 82 74 6; K c 36 92 4; K c 64 92 4
cloud_rain: @cloud_; L7 l 26 66 22 80; L7 l 50 66 46 90; L7 l 74 66 70 80
cloud_showers_heavy: @cloud_; L7 l 20 66 14 86; L7 l 38 66 32 94; L7 l 56 66 50 94; L7 l 74 66 68 86
cloud_moon_rain: B d M70 4 A24 24 0 0 0 98 36 A26 26 0 0 1 58 30 Z; @cloud_ 42 54 84; L6 l 26 74 20 92; L6 l 44 74 38 92; L6 l 62 74 56 92
cloud_sun_rain: B c 70 24 13; {rays(70,24,18,26,6)}; HB d M20 66 A14 14 0 0 1 18 40 A20 20 0 0 1 56 34 A17 17 0 0 1 66 66 Z; L6 l 26 74 20 92; L6 l 44 74 38 92; L6 l 62 74 56 92
democrat: B d M12 6 L18 22 L30 26 L34 40 H84 Q92 40 96 50 V66 H88 V94 H72 V74 H48 V94 H32 V58 L22 48 L10 54 L4 42 L12 28 Z; {star5(50,56,7)}; {star5(68,56,7)}
republican: B d M8 58 C8 26 28 14 50 14 H70 Q94 16 94 40 V72 Q96 84 84 86 V76 Q86 74 84 66 H74 V90 H58 V70 H36 V90 H20 V66 Q8 66 8 58 Z; {star5(30,40,7)}; {star5(48,40,7)}; {star5(66,40,7)}
flag_usa: B p 16 10 94 10 94 66 16 66; L8 l 12 4 12 96; D R 18 12 34 26; {';'.join(f'K c {26+9*i} {20+10*j} 2.6' for i in range(3) for j in range(2))}; D5 l 56 22 92 22; D5 l 56 36 92 36; D5 l 18 50 92 50
person_booth: L7 l 6 6 94 6; B d M6 10 H34 C30 40 34 70 34 94 H6 Z; B c 56 28 10; B d M46 42 H66 L88 50 V58 L66 56 V94 H48 Z
poo_storm: @emoticon_poop_ 50 38 76; K p 58 62 34 84 48 84 42 102 68 78 54 78
emoticon_poop_: E 💩
poo: E 💩
check_to_slot: B p 14 60 24 60 24 10 76 10 76 60 86 60 94 72 94 94 6 94 6 72; D9 l 36 34 46 46 64 22; D6 l 16 74 84 74
blog: K c 20 78 13; L9 l 14 10 14 74; L9 a 20 78 44 -4 90; L9 a 20 78 68 -4 90
candy_cane: L13 d M36 94 L68 44 A18 18 0 0 0 38 20 L30 32; W5 l 34 72 52 84; W5 l 50 48 68 60; W5 l 58 16 60 32
dumpster: B p 12 18 88 18 96 40 4 40; B p 8 46 92 46 88 82 12 82; K R 12 82 12 10; K R 76 82 12 10; D5 l 34 20 30 38; D5 l 66 20 70 38
dumpster_fire: @dumpster 42 58 84; @@fire 76 50 62
gifts: B R 4 46 44 48 3; B R 54 30 42 64 3; D6 l 26 48 26 92; D6 l 6 64 46 64; D6 l 75 32 75 92; D6 l 56 50 94 50; L6 d M26 44 C8 22 2 40 26 44 C44 22 50 40 26 44; L6 d M75 28 C57 4 50 24 75 28 C93 4 100 24 75 28
champagne_glasses: E 🥂
whiskey_glass: E 🥃
earth_europe: E 🌍
holly_berry: B d M46 50 C36 48 32 40 22 42 C20 32 10 30 6 20 C16 18 18 10 28 10 C36 12 42 20 46 28 C50 36 48 44 46 50 Z; B d M54 50 C64 48 68 40 78 42 C80 32 90 30 94 20 C84 18 82 10 72 10 C64 12 58 20 54 28 C50 36 52 44 54 50 Z; B c 34 70 13; B c 64 68 13; B c 50 88 11
heart_crack: B d M50 92 C20 68 4 52 4 32 C4 16 16 8 28 8 C38 8 46 14 50 22 C54 14 62 8 72 8 C84 8 96 16 96 32 C96 52 80 68 50 92 Z; D6 l 52 18 40 38 58 48 46 62 52 76
icicles: B d M4 6 H96 V30 L88 62 L80 32 L70 48 L62 32 L50 94 L40 32 L32 60 L24 32 L14 80 L4 30 Z
mug_hot: @coffee 50 60 82; L6 q 30 26 24 18 30 8; L6 q 52 26 46 18 52 8
radiation: E ☢
circle_radiation: B c 50 50 46; {';'.join(f'D d M{50+10*math.cos(math.radians(a)):.1f} {50+10*math.sin(math.radians(a)):.1f} L{50+34*math.cos(math.radians(a)):.1f} {50+34*math.sin(math.radians(a)):.1f} A34 34 0 0 1 {50+34*math.cos(math.radians(a+60)):.1f} {50+34*math.sin(math.radians(a+60)):.1f} L{50+10*math.cos(math.radians(a+60)):.1f} {50+10*math.sin(math.radians(a+60)):.1f} Z' for a in (0,120,240))}; D c 50 50 6
restroom: @human_male 22 50 90; L6 l 50 6 50 94; @human_female 78 50 90
person_skating: B c 76 12 10; L9 l 66 26 34 34 20 24; L9 l 60 28 48 52 60 66 54 88; L9 l 48 54 28 70 8 70; L6 l 40 94 70 94; L6 l 2 62 4 78
person_skiing_nordic: @ski_cross_country
sleigh: B d M8 12 H20 V34 Q24 48 40 48 H56 Q60 24 82 20 V56 Q82 68 70 68 H24 Q8 68 8 50 Z; L7 l 26 68 26 86; L7 l 64 68 64 86; L7 d M4 86 H82 Q96 86 96 70
comment_sms: B d M50 8 C76 8 96 24 96 45 C96 66 76 82 50 82 C42 82 34 80 28 78 L8 90 L14 70 C7 63 4 54 4 45 C4 24 24 8 50 8 Z; D t 50 46 32 SMS
snowplow: B d M28 14 H56 L66 48 H78 V64 H10 V48 H28 Z; D p 36 22 50 22 58 48 36 48; B d M16 70 H70 A11 11 0 0 1 70 92 H16 A11 11 0 0 1 16 70 Z; L8 d M88 34 C82 50 84 70 96 90; L6 l 78 58 86 58
cable_car: @gondola_; L6 l 4 16 96 4
gondola_: L6 l 50 10 50 34; B d M20 34 H80 Q88 34 88 44 V84 Q88 94 78 94 H22 Q12 94 12 84 V44 Q12 34 20 34 Z; D R 20 44 24 24; D R 56 44 24 24
fire_flame_curved: @fire
comment_medical: @chat; {cross(50,46,40)}
crutch: L8 l 26 94 14 82 24 72; L9 l 20 82 44 58; B p 44 32 68 56 56 68 32 44; L10 l 62 6 94 38; L8 l 66 12 44 34; L8 l 88 34 66 56
disease: B d M44 6 C58 4 62 16 74 18 C92 20 98 38 88 50 C84 58 88 66 80 76 C70 88 58 78 48 86 C34 96 16 88 16 72 C16 62 2 56 6 42 C8 32 20 34 26 24 C30 14 34 8 44 6 Z; D c 36 44 10; D c 62 38 6; D c 56 64 7
hand_middle_finger: B d M42 6 Q50 0 58 6 V40 L70 38 Q80 40 80 50 V70 Q78 94 56 96 H40 Q24 92 20 76 V54 Q22 44 32 46 L42 48 Z; D5 l 42 48 42 64; D5 l 58 42 58 62
helmet_safety: @hard_hat
hospital_user: B d M6 94 V12 Q6 6 12 6 H52 Q58 6 58 12 V40 V94 Z; {cross(32,26,24)}; D R 14 48 10 10; D R 36 48 10 10; HB c 76 50 13; HB d M52 94 V86 C52 74 62 70 76 70 C90 70 100 74 100 86 V94 Z
pager: B R 4 20 92 60 9; D R 16 32 68 20; D6 l 16 66 34 66; D6 l 46 66 64 66
pepper_hot: @chili_mild
bars_progress: B R 4 16 92 26 4; D R 56 24 32 10; B R 4 58 92 26 4; D R 34 66 54 10
person_biking: E 🚴
person_digging: @account_hard_hat_dig_
account_hard_hat_dig_: B c 24 14 10; L9 l 26 30 40 46 30 64 12 92; L9 l 30 62 42 92; L7 l 14 28 66 66; K p 52 92 98 92 82 66 70 66
icons: @sg_heart 24 26 56; @music_note 76 26 56; @camera 26 76 54; @flash 76 76 52
phone_flip: @phone 50 50 100 f
square_phone: B R 6 6 88 88 8; @?phone 50 50 62
square_phone_flip: B R 6 6 88 88 8; @?phone 50 50 62 f
photo_film: B R 24 6 72 56 5; D p 34 54 52 32 62 44 70 36 86 54; B d M6 36 H18 V66 H66 V92 Q66 94 64 94 H8 Q4 94 4 90 V40 Q4 36 6 36 Z; D R 12 76 8 9; D R 28 76 8 9; D R 44 76 8 9
hat_cowboy: B d M4 56 Q18 72 30 68 L38 24 Q50 14 62 24 L70 68 Q82 72 96 56 Q92 86 50 86 Q8 86 4 56 Z
hat_cowboy_side: B d M4 64 Q30 56 56 74 Q74 88 96 78 Q90 92 70 92 H24 Q4 88 4 64 Z; B d M22 58 L38 20 Q56 10 72 22 L88 72 Q76 82 62 72 Q42 56 22 58 Z
record_vinyl: B c 50 50 45; D5 a 50 50 32 20 80; D5 a 50 50 32 200 260; D c 50 50 16; K c 50 50 5
walkie_talkie: B R 24 28 52 66 6; K R 26 2 10 28 2; D R 34 38 32 16; D5 l 34 64 66 64; D5 l 34 76 66 76
money_bill_wave: B d M4 24 C24 40 36 8 50 14 C70 24 80 24 96 16 V74 C80 84 66 84 50 74 C36 66 22 88 4 80 Z; D c 50 46 13; D c 18 58 4; D c 82 38 4
diagram_project: B R 4 10 30 26 3; B R 66 10 30 26 3; B R 40 62 30 28 3; L7 l 34 22 66 22; L7 l 24 36 46 62
italic: L8 l 40 10 82 10; L9 l 62 12 38 88; L8 l 18 90 60 90
bold: K d M20 6 H54 C78 6 82 38 64 48 C90 56 86 94 54 94 H20 Z; W R 36 20 16 18; W R 36 56 18 22
text_height: L8 l 26 22 26 10 80 10 80 22; L8 l 40 88 66 88; L9 l 53 10 53 88; L7 l 8 18 8 82; L7 l 0 28 8 16 16 28; L7 l 0 72 8 84 16 72
text_width: L8 l 16 22 16 10 84 10 84 22; L8 l 38 62 62 62; L9 l 50 10 50 62; L7 l 14 84 86 84; L7 l 26 74 12 84 26 94; L7 l 74 74 88 84 74 94
list: {';'.join(f'K c 10 {20+30*i} 6;L9 l 28 {20+30*i} 94 {20+30*i}' for i in range(3))}
circle_half_stroke: @circle_half_full
clipboard_alt: @clipboard
gears: @cogs
hdd_o: B R 4 28 92 44 6; D5 l 4 52 94 52; D c 74 62 4; D c 86 62 0.1
globe: @web
up_down: @arrow_up_down_bold
left_right: @arrow_left_right_bold
language: B R 4 16 92 68 6; D5 l 50 18 50 82; D t 27 50 36 A; D6 l 58 38 86 38; D6 l 72 30 72 38; D6 q 80 40 74 58 60 68; D6 q 66 48 74 62 84 68
files_o: @content_copy
unsorted: @menu_swap
suitcase: B R 4 28 92 58 6; L8 d M34 28 V14 H66 V28; D5 l 20 30 20 84; D5 l 80 30 80 84
suitcase_medical: @medical_bag
utensils: @silverware_fork_knife
truck_medical: @ambulance
jet_fighter: B p 4 46 20 46 30 40 40 40 40 16 32 16 32 8 58 8 58 16 52 16 68 40 82 44 96 50 82 56 68 60 52 84 58 84 58 92 32 92 32 84 40 84 40 60 30 60 20 54 4 54
beer_mug_empty: B d M10 12 H70 V88 Q70 94 64 94 H16 Q10 94 10 88 Z; L8 d M72 30 H84 Q92 30 92 40 V62 Q92 72 72 78; D6 l 26 28 26 78; D6 l 40 28 40 78; D6 l 54 28 54 78
quote_left: B d M8 86 V50 C8 28 20 16 38 14 V26 C28 28 24 38 24 46 H42 V86 Z; B d M56 86 V50 C56 28 68 16 86 14 V26 C76 28 72 38 72 46 H90 V86 Z
quote_right: B d M44 14 V50 C44 72 32 84 14 86 V74 C24 72 28 62 28 54 H10 V14 Z; B d M92 14 V50 C92 72 80 84 62 86 V74 C72 72 76 62 76 54 H58 V14 Z
spinner: {';'.join(f'K c {50+38*math.cos(math.radians(a)):.0f} {50+38*math.sin(math.radians(a)):.0f} {r}' for a,r in zip(range(0,360,45),(5,6,7,8,9,10,8,5)))}
meh_o: @emoticon_neutral_outline
code_fork: @source_fork
superscript: K t 32 58 80 x; K t 82 26 46 2
subscript: K t 32 42 80 x; K t 82 76 46 2
unlock_keyhole: L9 d M30 44 V24 A20 20 0 0 1 68 16; B R 16 42 68 52 7; D c 50 64 8; D R 46 66 8 14
level_up: L10 l 20 90 62 90 62 24; K p 62 2 86 34 38 34
level_down: L10 l 20 10 62 10 62 76; K p 62 98 86 66 38 66
toggle_down: B R 6 6 88 88 8; D p 26 40 74 40 50 66
toggle_up: B R 6 6 88 88 8; D p 26 62 74 62 50 36
toggle_right: B R 6 6 88 88 8; D p 40 26 40 74 66 50
toggle_left: B R 6 6 88 88 8; D p 62 26 62 74 36 50
code_commit: L9 l 2 50 32 50; L9 l 68 50 98 50; L9 c 50 50 18
person_dress: @human_female
person: @human_male
space_shuttle: B d M4 40 H20 L30 14 H40 L58 38 H76 Q92 40 98 50 Q92 60 76 62 H58 L40 86 H30 L20 60 H4 Z; D5 l 12 50 70 50; D c 80 50 4
child: @human_child
cubes: B p 50 4 72 15 72 40 50 51 28 40 28 15; B p 26 46 48 57 48 82 26 94 4 82 4 57; B p 74 46 96 57 96 82 74 94 52 82 52 57; D5 l 30 17 50 27 70 17; D5 l 50 27 50 48; D5 l 6 59 26 69 46 59; D5 l 26 69 26 90; D5 l 54 59 74 69 94 59; D5 l 74 69 74 90
circle_o_notch: L10 a 50 50 38 -230 50
resistance: @hexagon_outline; @flare 50 50 50
heading: L10 l 20 8 20 92; L10 l 80 8 80 92; L10 l 20 50 80 50
paragraph: B d M86 6 V14 H76 V94 H64 V14 H54 V94 H42 V54 C22 54 12 44 12 30 C12 14 24 6 42 6 Z
sliders: @tune_vertical
share_nodes: @share_variant
square_share_nodes: B R 6 6 88 88 8; @?share_variant 50 50 66
tty: @phone_dial
plug: @power_plug
user_xmark: @account_remove
heartbeat: @heart_pulse
transgender: E ⚧
neuter: L8 c 50 34 26; L8 l 50 60 50 96
genderless: L9 c 50 50 28
mercury: E ☿
venus: E ♀
mars: E ♂
venus_double: E ⚢
mars_double: E ⚣
venus_mars: E ⚤
mars_stroke: E ⚦
mars_stroke_v: E ⚨
mars_stroke_right: E ⚩
hotel: @bed
hotel_building: @office_building
i_cursor: @cursor_text
object_group: L6 R 12 12 76 76; HB R 4 4 16 16; HB R 80 4 16 16; HB R 4 80 16 16; HB R 80 80 16 16; K R 26 28 32 26; K R 44 48 30 24
sticky_note: @note_ 
note_: B d M12 6 H88 Q94 6 94 12 V62 L62 94 H12 Q6 94 6 88 V12 Q6 6 12 6 Z; D p 62 90 62 62 90 62
scale_balanced: @scale_balance
hourglass: @timer_sand_full
hourglass_o: @timer_sand_empty
hourglass_start: L7 p 20 8 80 8 80 24 58 50 80 76 80 92 20 92 20 76 42 50 20 24; K p 26 12 74 12 74 24 50 48 26 24
hourglass_half: L7 p 20 8 80 8 80 24 58 50 80 76 80 92 20 92 20 76 42 50 20 24; K p 34 32 66 32 50 50; K p 28 90 34 76 66 76 72 90
hourglass_end: L7 p 20 8 80 8 80 24 58 50 80 76 80 92 20 92 20 76 42 50 20 24; K p 26 88 26 78 50 54 74 78 74 88
hand_rock_o: @hand_fist
hand_stop_o: E ✋
hand_scissors_o: E ✌
hand_spock_o: E 🖖
hand_pointer_o: @hand_pointing_up
hand_lizard_o: B d M4 34 Q4 22 18 22 H62 Q70 22 76 32 L94 60 V88 H68 V74 L50 62 H34 Q22 62 24 52 H50 V46 H18 Q4 46 4 34 Z
registered: B c 50 50 45; D t 50 50 52 R
industry: B d M6 94 V8 H26 V44 L50 28 V44 L74 28 V44 L96 28 V94 Z; D R 18 62 12 12; D R 44 62 12 12; D R 70 62 12 12
signs_post: L8 l 50 4 50 96; HB p 14 10 74 10 90 22 74 34 14 34; HB p 86 44 26 44 10 56 26 68 86 68
universal_access: B c 50 50 46; D c 50 23 7; D7 l 24 38 44 42 44 58 36 80; D7 l 76 38 56 42 56 58 64 80; D p 44 40 56 40 56 60 44 60
audio_description: B R 4 16 92 68 7; D t 34 50 34 A; D7 d M56 34 V66 H64 A16 16 0 0 0 64 34 Z
volume_control_phone: @phone_in_talk
hands_asl_interpreting: @hand_okay 28 38 62; @hand_okay 74 62 62 180
hard_of_hearing: @off_ear_hearing
ear_listen: @ear_hearing
signing: @hand_back_left 30 60 64; @hand_back_right 70 40 64
low_vision: @off_eye
address_book: B R 12 5 74 90 6; K R 88 14 8 16; K R 88 38 8 16; K R 88 62 8 16; D c 49 38 12; D d M26 76 C26 60 38 56 49 56 C60 56 72 60 72 76 Z
vcard: @account_card
user_circle: @account_circle
id_badge: @badge_account
thermometer_: L7 d M38 16 A12 12 0 0 1 62 16 V58 A21 21 0 1 1 38 58 Z; K c 50 76 12
thermometer_full: @thermometer_; L8 l 50 18 50 74
thermometer_three_quarters: @thermometer_; L8 l 50 30 50 74
thermometer_half: @thermometer_; L8 l 50 42 50 74
thermometer_quarter: @thermometer_; L8 l 50 54 50 74
thermometer_empty: @thermometer_
microchip: @chip
turn_down: L10 d M14 30 V14 H50 Q66 14 66 30 V74; K p 66 98 90 64 42 64
turn_up: L10 d M14 70 V86 H50 Q66 86 66 70 V26; K p 66 2 90 36 42 36
long_arrow_: @arrow_up
repo: @source_repository
repo_: B d M20 5 H86 V82 H26 Q15 82 15 78 V12 Q15 5 20 5 Z; D5 l 16 66 84 66
repo_push: @repo_; HL8 l 50 98 50 40; HL8 l 34 54 50 38 66 54
repo_pull: @repo_ 42 50 100; HL8 l 40 36 94 36; HL8 l 78 20 96 36 78 52
repo_clone: @repo_ 40 54 88; HL7 l 62 20 88 20; HB c 90 20 8; HB R 52 12 16 16 2
repo_force_push: @repo_; HL8 l 50 98 50 30; HL8 l 34 44 50 28 66 44; HL8 l 34 62 50 46 66 62
repo_template: L6 d M15 24 V14 Q15 6 24 6 H30; L6 l 42 6 56 6; L6 l 68 6 86 6 86 20; L6 l 86 32 86 46; L6 l 86 58 86 82 68 82; L6 l 15 36 15 48; L6 l 15 60 15 74; L6 l 15 66 86 66; HK p 30 80 52 80 52 100 41 92 30 100
repo_deleted: @repo_; HL8 l 40 74 66 98; HL8 l 66 74 40 98
repo_locked: @repo_; @@sg_lock 64 78 44
accessibility: B c 50 50 45; D c 50 24 7; D7 l 26 38 74 38; D7 l 50 40 50 58; D7 l 50 56 38 80; D7 l 50 56 62 80
issue_opened: L8 c 50 50 41; K c 50 50 10
issue_closed: L8 c 50 50 41; L8 l 32 52 45 65 68 38
issue_reopened: L8 a 50 50 40 -60 130; L8 a 50 50 40 170 270; K c 50 50 9; K p 4 28 30 28 14 50
issue_draft: {';'.join(f'L8 a 50 50 41 {a} {a+34}' for a in range(0,360,60))}; K c 50 50 9
issue_tracked_by: L8 a 50 50 41 60 330; K c 50 50 9; L7 l 58 10 94 10; L7 l 70 28 94 28
issue_tracks: L8 a 50 50 41 30 300; K c 50 50 9; L7 l 70 72 94 72; L7 l 58 90 94 90
issues: L8 c 44 50 36; K c 44 50 9; L7 a 56 50 40 -70 70
issues_: @issues
ruby: @diamond
comment_discussion: @forum
dot_fill: K c 50 50 20
square_fill: K R 26 26 48 48 3
list_ordered: K t 14 18 26 1; K t 14 50 26 2; K t 14 82 26 3; L8 l 34 18 94 18; L8 l 34 50 94 50; L8 l 34 82 94 82
versions: B R 48 12 46 76 5; L7 l 34 20 34 80; L7 l 18 28 18 72; L7 l 4 36 4 64
diff_added: B R 6 6 88 88 8; D9 l 50 28 50 72; D9 l 28 50 72 50
diff_removed: B R 6 6 88 88 8; D9 l 28 50 72 50
diff_modified: B R 6 6 88 88 8; D c 50 50 13
diff_renamed: B R 6 6 88 88 8; D8 l 24 50 72 50; D8 l 56 34 74 50 56 66
diff_ignored: B R 6 6 88 88 8; D9 l 30 70 70 30
diff: L8 l 50 8 50 60; L8 l 24 34 76 34; L8 l 24 84 76 84
diff_: @diff
horizontal_rule: L10 l 6 50 94 50
milestone: L8 l 46 4 46 96; HB p 10 18 78 18 94 34 78 50 10 50
checklist: L7 l 40 18 94 18; L7 l 40 50 94 50; L7 l 40 82 94 82; L7 l 4 18 12 27 26 8; L7 l 4 50 12 59 26 40; L7 l 4 82 12 91 26 72
meter: @gauge
file_binary: {FILE}; D t 40 48 22 01; D t 60 74 22 10
hubot: B d M10 36 Q10 14 32 14 H68 Q90 14 90 36 V84 H10 Z; D R 22 36 56 22 6; K p 32 42 42 42 38 54 28 54; K p 62 42 72 42 68 54 58 54; D6 l 32 72 68 72
git_compare: L7 l 20 78 20 30 ; L7 d M20 26 H40 Q50 26 50 40 V44; L7 l 80 22 80 70; L7 d M80 74 H60 Q50 74 50 60 V56; B c 20 82 11; B c 80 18 11; K p 20 12 34 26 20 40; K p 80 60 66 74 80 88
file_symlink_file: {FILE}; D7 d M26 82 Q28 58 52 58; D p 48 42 74 58 48 74
file_symlink_directory: {FOLD}; D7 d M24 76 Q28 56 50 56; D p 46 40 74 56 46 72
file_submodule: {FOLD}; HB d M40 50 H52 L58 56 H88 V84 H40 Z
unmute: @volume_high
browser: B R 5 12 90 76 6; D5 l 5 34 95 34; D c 18 23 4; D c 31 23 4; D c 44 23 4
fold: L8 l 50 4 50 32; L8 l 34 18 50 34 66 18; L8 l 50 96 50 68; L8 l 34 82 50 66 66 82; L7 l 6 50 18 50; L7 l 30 50 42 50; L7 l 58 50 70 50; L7 l 82 50 94 50
unfold: L8 l 50 40 50 8; L8 l 34 22 50 6 66 22; L8 l 50 60 50 92; L8 l 34 78 50 94 66 78; L7 l 6 50 18 50; L7 l 30 50 42 50; L7 l 58 50 70 50; L7 l 82 50 94 50
fold_up: L8 l 50 44 50 8; L8 l 34 22 50 6 66 22; L7 l 6 62 18 62; L7 l 30 62 42 62; L7 l 58 62 70 62; L7 l 82 62 94 62; L7 l 6 84 94 84
fold_down: L8 l 50 56 50 92; L8 l 34 78 50 94 66 78; L7 l 6 38 18 38; L7 l 30 38 42 38; L7 l 58 38 70 38; L7 l 82 38 94 38; L7 l 6 16 94 16
flame: @fire
law: @scale_balance
desktop_download: B R 5 18 90 54 6; K R 26 80 48 8 2; HL8 l 50 0 50 52; HL8 l 32 38 50 56 68 38
tasklist: @checklist
verified: @check_decagram
unverified: B p {' '.join(f'{50+r*math.sin(i*math.pi/10):.1f} {50-r*math.cos(i*math.pi/10):.1f}' for i in range(20) for r in [47 if i%2==0 else 38])}; D t 50 50 48 ?
grabber: L8 l 10 34 90 34; L8 l 10 66 90 66
gripper: @dots_grid
code_of_conduct: B d M50 94 C20 70 4 52 6 30 C8 8 36 2 50 24 C64 2 92 8 94 30 C96 52 80 70 50 94 Z; @?handshake_ 50 46 66
code_review: @message; D6 l 38 30 26 42 38 54; D6 l 62 30 74 42 62 54
code_square: B R 6 6 88 88 8; D7 l 40 32 22 50 40 68; D7 l 60 32 78 50 60 68
codescan: @magnify; L7 l 34 30 24 40 34 50; L7 l 46 30 56 40 46 50
codescan_checkmark: @magnify; L8 l 26 40 37 51 55 30
codespaces: B R 14 6 72 38 6; B R 6 54 88 40 6; D6 l 18 68 30 74 18 82; D6 l 44 82 70 82
columns: L7 R 6 10 38 80 4; L7 R 56 10 38 80 4
rows: L7 R 10 6 80 38 4; L7 R 10 56 80 38 4
command_palette: L8 l 8 20 34 46 8 72; L8 l 48 74 92 74; K c 66 34 0.1
container: B p 50 6 94 28 94 72 50 94 6 72 6 28; D5 l 8 29 50 50 92 29; D5 l 50 50 50 92; D5 l 20 40 20 74; D5 l 34 46 34 82; D5 l 66 46 66 82; D5 l 80 40 80 74
copilot: B d M22 12 Q36 8 50 18 Q64 8 78 12 Q90 18 88 42 L98 54 V70 C84 86 66 94 50 94 C34 94 16 86 2 70 V54 L12 42 Q10 18 22 12 Z; D R 22 22 22 22 8; D R 56 22 22 22 8; D R 24 56 52 22 8; K R 38 60 7 14 3; K R 55 60 7 14 3
copilot_error: @copilot; @@sg_remove 78 78 40
copilot_warning: @copilot; @@sg_alert 78 78 40
cross_reference: B d M12 8 H88 Q94 8 94 14 V68 Q94 74 88 74 H56 L36 94 V74 H12 Q6 74 6 68 V14 Q6 8 12 8 Z; D7 l 30 41 66 41; D7 l 52 27 68 41 52 55
dependabot: @hubot; L7 l 50 0 50 14; K R 0 44 7 22; K R 93 44 7 22
discussion_closed: @forum; D7 l 28 30 38 40 56 20
discussion_duplicate: @forum; D7 l 28 42 56 18
discussion_outdated: @forum; D6 l 42 16 42 32 54 38
dot: L8 c 50 50 26
file_added: {FILE}; D8 l 50 44 50 80; D8 l 32 62 68 62
file_removed: {FILE}; D8 l 32 62 68 62
file_moved: {FILE}; D8 l 28 62 66 62; D8 l 52 46 68 62 52 78
file_diff: {FILE}; D7 l 50 40 50 66; D7 l 37 53 63 53; D7 l 37 80 63 80
file_badge: {FILE}; HB c 28 62 15; HB p 20 74 36 74 38 98 28 90 18 98
fiscal_host: B p 50 6 94 34 6 34; K R 14 42 11 32; K R 45 42 11 32; K R 75 42 11 32; K R 6 82 88 10; D c 50 24 5
git_commit: @code_commit
git_branch: @source_branch
git_merge: @source_merge
git_pull_request: @source_pull
git_merge_queue: L8 l 22 28 22 74; B c 22 16 12; B c 22 84 12; L8 d M22 28 Q28 50 50 50; B c 64 50 12; K c 88 50 5; K c 86 22 5
git_pull_request_closed: L8 l 22 26 22 74; L8 l 78 52 78 74; L7 l 66 10 90 34; L7 l 90 10 66 34; B c 22 16 12; B c 22 84 12; B c 78 84 12
git_pull_request_draft: L8 l 22 26 22 74; B c 22 16 12; B c 22 84 12; B c 78 84 12; K c 78 16 7; K c 78 46 7
git_pull_request_create: L8 l 22 26 22 74; L8 d M78 52 V38 Q78 22 60 22 H50; L8 l 62 8 48 22 62 36; B c 22 16 12; B c 22 84 12; L8 l 78 62 78 98; L8 l 60 80 96 80
git_pull_request_go_to_changes: @source_pull 40 44 80; @@arrow_right_bold 78 76 44
git_pull_request_new_changes: @source_pull 40 44 80; K c 84 80 13
git_fetch: L8 l 50 4 50 36; B c 50 50 13; L8 l 50 64 50 92; L8 l 34 78 50 94 66 78
goal: @flag_variant 56 40 76; L7 l 4 92 96 92; L7 l 14 80 30 80
hash: @pound
iterations: L8 a 50 46 38 -80 240; L8 l 50 88 90 88; L8 l 76 74 92 88 76 102
kebab_horizontal: @dots_horizontal
kebab_vertical: @dots_vertical
move_to_top: L8 l 10 10 90 10; L8 l 50 92 50 32; L8 l 30 50 50 30 70 50
move_to_bottom: @move_to_top 50 50 100 180
move_to_start: @move_to_top 50 50 100 270
move_to_end: @move_to_top 50 50 100 90
multi_select: L8 l 8 20 14 27 26 12; L8 l 40 20 94 20; L8 l 8 50 14 57 26 42; L8 l 40 50 94 50; L8 l 40 80 94 80; K c 16 80 5
single_select: L7 R 8 8 84 84 8; K p 28 42 72 42 50 66
no_entry: B c 50 50 45; D R 22 42 56 16
north_star: L7 l 50 4 50 96; L7 l 4 50 96 50; L6 l 24 24 76 76; L6 l 76 24 24 76
number: L7 R 6 6 88 88 8; K t 50 50 52 1
package_dependencies: @package_variant_closed 40 46 80; HL7 l 98 78 64 78; HL7 l 76 64 62 78 76 92
package_dependents: @package_variant_closed 40 46 80; HL7 l 62 78 94 78; HL7 l 84 64 98 78 84 92
paper_airplane: @send
passkey_fill: B c 34 26 17; B d M4 88 V78 C4 62 18 54 34 54 C46 54 54 58 60 64 V88 Z; B c 78 38 16; B p 70 52 86 52 86 66 80 72 86 78 78 94 70 86; D c 78 34 5
people: @account_multiple
project: L7 R 6 6 88 88 8; K R 20 20 14 54 2; K R 43 20 14 28 2; K R 66 20 14 40 2
project_roadmap: L7 R 6 6 88 88 8; K R 18 22 36 11 2; K R 34 44 36 11 2; K R 50 66 34 11 2
project_symlink: @project 56 44 86; HL7 d M6 94 Q8 72 30 72; HK p 26 58 50 72 26 86
project_template: L6 l 8 24 8 8 24 8; L6 l 38 8 62 8; L6 l 76 8 92 8 92 24; L6 l 92 38 92 62; L6 l 92 76 92 92 76 92; L6 l 62 92 38 92; L6 l 24 92 8 92 8 76; L6 l 8 62 8 38; K R 22 24 13 50 2; K R 44 24 13 28 2; K R 66 24 13 38 2
rel_file_path: K c 16 74 8; L9 l 40 86 60 14; L9 l 68 86 88 14
report: @message_alert
sidebar_collapse: L7 R 5 10 90 80 5; L7 l 68 12 68 90; L7 l 28 34 44 50 28 66
sidebar_expand: L7 R 5 10 90 80 5; L7 l 68 12 68 90; L7 l 44 34 28 50 44 66
skip: L8 c 50 50 42; L8 l 30 70 70 30
skip_fill: K c 50 50 45; W8 l 30 70 70 30
sort_asc: L8 l 6 20 40 20; L8 l 6 44 48 44; L8 l 6 68 56 68; L8 l 76 90 76 28; L8 l 60 42 76 26 92 42
sort_desc: L8 l 6 20 56 20; L8 l 6 44 48 44; L8 l 6 68 40 68; L8 l 76 20 76 82; L8 l 60 68 76 84 92 68
sponsor_tiers: @sg_heart 50 32 62; L7 l 10 72 90 72; L7 l 24 92 76 92
stack: @layers
strikethrough: K t 50 50 92 S; HL7 l 2 50 98 50
tab_external: L7 l 6 80 14 80 24 20 76 20 86 80 94 80; L7 l 50 70 50 36; L7 l 38 48 50 34 62 48
typography: K t 34 50 66 A; K t 78 60 46 a
unread: @email; @@sg_dot 84 22 44
sg_dot: K c 50 50 34
workflow: B R 5 5 42 42 5; B R 53 53 42 42 5; L7 d M26 47 V66 Q26 74 34 74 H53
blocked: @block_helper
checkbox: @checkbox_outline
cache: @database_clock
blank: 
move_to: @move_to_top
type_hierarchy: B R 34 6 32 28 3; B R 6 64 32 28 3; B R 62 64 32 28 3; L6 l 50 34 50 48; L6 l 22 64 22 48 78 48 78 64
type_hierarchy_sub: @type_hierarchy
type_hierarchy_super: @type_hierarchy 50 50 100 180
record_keys: L7 R 5 20 90 60 6; K c 28 50 13; K R 52 44 30 12 2
person_add: @account_plus
organization: @account_group
circle_filled: K c 50 50 44
primitive_square: K R 14 14 72 72 3
vm: @monitor
vm_active: @monitor; @@sg_play 76 74 44
vm_outline: @monitor_outline
vm_running: @monitor; D p 40 26 64 41 40 56
vm_connect: @monitor; @@sg_link 76 74 50
symbol_event: @lightning_bolt
symbol_array: @code_brackets
symbol_namespace: @code_braces
symbol_method: @cube
symbol_boolean: B R 4 10 60 34 16; D c 22 27 9; B R 36 56 60 34 16; D c 78 73 9
symbol_structure: B R 5 14 34 28 3; B R 60 6 34 24 3; B R 60 38 34 24 3; B R 60 70 34 24 3; L6 l 39 28 60 18; L6 l 39 28 50 50 60 50; L6 l 50 50 50 82 60 82
symbol_parameter: L7 l 22 12 8 12 8 88 22 88; L7 l 78 12 92 12 92 88 78 88; L6 l 24 34 76 34; L6 l 24 50 76 50; L6 l 24 66 56 66
symbol_enum: L7 R 5 10 58 38 4; L6 l 18 22 50 22; L6 l 18 36 40 36; HB R 36 52 58 38 4; D6 l 48 64 82 64; D6 l 48 78 72 78
symbol_enum_member: L7 R 20 8 74 52 4; L6 l 34 24 80 24; L6 l 34 42 64 42; L7 l 6 34 6 88 72 88 72 74
symbol_class: B c 24 40 16; B R 62 14 26 26 3; B R 62 58 26 26 3; L7 l 40 40 50 40 50 27 62 27; L7 l 50 40 50 71 62 71
symbol_color: @palette
symbol_constant: L7 R 5 14 90 72 6; L7 l 24 40 76 40; L7 l 24 60 76 60
symbol_field: B p 42 12 92 34 92 66 58 88 8 64 8 32; D5 l 10 34 58 54 90 36; D5 l 58 54 58 86
symbol_interface: L8 c 26 50 18; L8 l 44 50 64 50; K c 78 50 15
symbol_keyword: L7 l 6 16 60 16; L7 l 74 16 94 16; L7 l 6 40 30 40; L7 l 44 40 94 40; L7 l 6 64 50 64; L7 l 64 64 80 64; L7 l 6 88 24 88; L7 l 38 88 70 88
symbol_misc: B p 28 6 50 44 6 44; B c 74 28 21; B R 8 56 36 36 3; L7 l 58 58 92 92; L7 l 92 58 58 92
symbol_operator: L7 l 26 8 26 44; L7 l 8 26 44 26; L7 l 60 26 94 26; L7 l 12 60 40 88; L7 l 40 60 12 88; L7 l 60 74 94 74; K c 77 60 4.600; K c 77 88 4.600
symbol_property: @wrench
symbol_snippet: L7 l 6 50 6 10 94 10 94 50; L6 l 6 66 6 88 22 88; L6 l 38 88 62 88; L6 l 78 88 94 88 94 66
symbol_string: @alphabetical_variant
go_to_file: {FILE}; @@arrow_right_bold 74 72 50
breakpoints_: K c 50 50 32
activate_breakpoints: B c 32 58 24; L7 a 62 40 24 -100 130
circle_small_filled: K c 50 50 17
circle_large: L8 c 50 50 42
circle_large_filled: K c 50 50 45
debug_stackframe: B p 14 24 58 24 88 50 58 76 14 76
debug_stackframe_active: B p 14 24 58 24 88 50 58 76 14 76; D c 44 50 10
debug_breakpoint_unsupported: L7 c 50 50 34; K R 45 30 10 24; K c 50 66 6
circuit_board: L7 R 6 6 88 88 7; L6 l 30 8 30 32; L6 c 30 42 9; L6 l 50 8 50 60 62 72; L6 c 68 78 8; L6 l 92 34 74 34; L6 c 66 34 8; L6 l 8 74 32 74
clear_all: L8 l 28 18 94 18; L8 l 28 42 78 42; L8 l 28 66 60 66; L7 l 4 72 26 94; L7 l 26 72 4 94
close_all: B R 24 6 70 70 6; L7 l 8 22 8 92 78 92; D8 l 44 26 74 56; D8 l 74 26 44 56
color_mode: L7 c 50 50 42; K d M50 8 A42 42 0 0 0 50 92 Z
dash: L10 l 20 50 80 50
dashboard: @speedometer
debug_continue: B R 8 12 13 76; B p 36 12 92 50 36 88
debug_reverse_continue: B R 79 12 13 76; B p 64 12 8 50 64 88
debug_disconnect: @power_plug_off
debug_console: @bug; HL8 l 58 78 72 88 58 98; HL8 l 78 98 98 98
debug: @bug; @@sg_play 24 76 46
debug_alt: @play 60 40 78; @@bug 32 70 56
debug_all: @play_ 60 44 70; @@bug 30 72 50
play_: @play
debug_step_back: L8 a 50 60 36 10 160; K p 2 24 8 58 34 36; K c 50 78 11
debug_restart_frame: @restart; K c 50 54 9
debug_line_by_line: @play 34 50 70; L7 l 72 20 96 20; L7 l 72 40 96 40; L7 l 72 60 96 60; L7 l 72 80 96 80
debug_coverage: @play 40 40 78; @@shield 74 72 52
discard: @undo
editor_layout: L7 R 5 12 90 76 5; L7 l 50 14 50 88; L7 l 5 30 94 30
empty_window: L7 l 60 12 6 12 6 88 94 88 94 52; L7 l 6 30 56 30; L8 l 82 4 82 36; L8 l 66 20 98 20
exclude: @eye_off
extensions: B R 6 38 34 34 3; B R 6 76 34 0.1; B R 6 56 38 38 3; B R 48 56 38 38 3; B R 54 6 38 38 3; B R 6 14 38 38 3
file_media: {FILE}; D p 26 84 42 56 54 72 62 62 74 84; D c 36 40 6
file_pdf: {FILE}; D t 50 62 26 PDF
file_zip: {FILE}; {';'.join(f'D R {50 if i%2 else 41} {10+9*i} 9 9' for i in range(6))}; D R 41 66 18 16
folder_active: {FOLD}; @@sg_dot 80 74 50
github_action: @play_circle
gist_secret: B R 14 5 72 90 6; HB R 32 46 36 28 3; D6 d M40 46 V38 A10 10 0 0 1 60 38 V46
json: @code_json
jersey: B p 34 8 66 8 94 22 88 42 74 38 74 92 26 92 26 38 12 42 6 22; D t 50 62 40 8
lightbulb_autofix: @lightbulb 42 50 96; @@sg_star 78 74 50
live_share: @share_variant
mention: @at
multiple_windows: @window_restore
no_newline: L8 c 50 50 41; L8 l 21 21 79 79
newline: L9 l 90 14 90 56 16 56; L9 l 36 36 14 56 36 76
octoface: B d M8 40 L14 10 L36 18 Q50 14 64 18 L86 10 L92 40 C96 74 74 90 50 90 C26 90 4 74 8 40 Z; D d M18 58 Q18 46 34 46 Q50 50 66 46 Q82 46 82 58 Q82 80 50 80 Q18 80 18 58 Z; K e 34 62 6 9; K e 66 62 6 9
open_preview: L7 R 5 12 90 76 5; L7 l 50 14 50 88; L6 c 72 42 10; L6 l 79 50 88 60
paintcan: @fill_drip
preserve_case: K t 26 34 46 A; K t 74 34 46 B; L7 l 8 74 92 74; L7 l 78 62 92 74 78 86
reactions: L7 c 46 54 38; K c 34 46 5.6; K c 58 46 5.6; L7 q 30 66 46 78 62 66; HL8 l 84 4 84 36; HL8 l 68 20 100 20
references: L7 l 6 14 60 14; L7 l 6 36 40 36; L7 l 6 58 34 58; L7 l 6 80 34 80; L8 l 44 58 90 58; L8 l 74 40 92 58 74 76
remote_explorer: @monitor; @@sg_remote 76 74 50
sg_remote: L10 l 8 22 40 50 8 78; L10 l 92 22 60 50 92 78
cod-remote: L9 l 10 20 40 50 10 80; L9 l 90 30 62 58 90 86
replace: L7 R 6 6 40 32 3; K R 52 60 42 34 3; L7 d M54 22 H72 V46; L7 l 60 36 72 48 84 36
replace_all: L7 R 6 6 32 24 3; L7 R 6 40 32 24 3; K R 52 70 42 26 3; L7 d M48 18 H72 V56; L7 l 60 46 72 58 84 46
request_changes: @message; D7 l 50 18 50 50; D7 l 34 34 66 34; D7 l 34 62 66 62
root_folder: {FOLD}; @?cog 50 57 48
root_folder_opened: @folder_open; HK c 50 62 0.1; @?cog 58 64 42
save_as: @content_save_edit
search_stop: @magnify; @@sg_remove 76 24 40
settings: @tune
sort_precedence: L8 l 6 18 46 18; L8 l 6 40 38 40; L8 l 6 62 30 62; L8 l 72 14 72 84; L8 l 54 66 72 86 90 66
split_horizontal: L7 R 5 12 90 76 5; L7 l 50 14 50 88
split_vertical: L7 R 12 5 76 90 5; L7 l 14 50 86 50
squirrel: E 🐿
text_size: K t 32 44 72 A; K t 78 62 44 A
three_bars: @menu
whitespace: K c 50 50 6; K c 28 50 6; K c 72 50 6; L7 l 6 34 6 66; L7 l 94 34 94 66
whole_word: L7 l 6 66 6 86 94 86 94 66; K t 50 40 40 ab
window: L7 R 5 12 90 76 5; K R 5 12 90 16
word_wrap: @wrap
list_filter: L9 l 8 24 92 24; L9 l 24 50 76 50; L9 l 38 76 62 76
list_flat: L8 l 6 20 94 20; L8 l 6 40 94 40; L8 l 6 60 94 60; L8 l 6 80 94 80
list_selection: L8 l 6 18 94 18; K R 6 34 88 18; L8 l 6 68 94 68; L8 l 6 86 94 86
list_tree: L8 l 6 18 60 18; L8 l 30 40 94 40; L8 l 30 62 94 62; L8 l 6 84 60 84; L5 l 14 24 14 62 24 62; L5 l 14 40 24 40
call_incoming: @phone_incoming
call_outgoing: @phone_outgoing
feedback: B R 26 6 68 48 5; HB c 24 48 13; HB d M4 94 V84 C4 72 12 68 24 68 C36 68 44 72 44 84 V94 Z; D5 l 42 22 80 22; D5 l 48 38 70 38
group_by_ref_type: L7 l 20 10 8 10 8 90 20 90; B R 28 14 26 26 3; B R 28 60 26 26 3; L7 l 66 27 94 27; L7 l 66 73 94 73
ungroup_by_ref_type: B R 8 14 26 26 3; B R 8 60 26 26 3; L7 l 48 27 94 27; L7 l 48 73 94 73
bell_dot: @bell 44 50 96; K c 82 24 14
bell_slash_dot: @off_bell; HK c 82 18 14
output: L7 R 5 12 90 76 5; L6 l 20 32 80 32; L6 l 20 50 80 50; L6 l 20 68 56 68
run_all: B p 6 12 46 40 6 68; B p 46 32 94 62 46 92
run_above: @play 36 60 64; L7 l 82 88 82 14; L7 l 68 28 82 12 96 28
run_below: @play 36 40 64; L7 l 82 12 82 86; L7 l 68 72 82 88 96 72
run_errors: @play 40 40 78; @@sg_alert 78 74 46
sync_ignored: @sync; L8 l 40 40 60 60; L8 l 60 40 40 60
pinned: @pin
pinned_dirty: @pin 40 50 96; K c 82 78 13
server_process: @server; @@sg_cog 76 74 50
server_environment: @server; @@sg_web 76 74 50
sg_web: @web_solid_
web_solid_: K c 50 50 46; W5 l 50 6 50 94; W5 l 6 50 94 50; W5 e 50 50 22 44
pass: L8 c 50 50 41; L8 l 32 52 45 65 68 38
combine: L7 R 5 8 40 34 3; L7 R 5 58 40 34 3; K R 60 34 34 32 3; L6 l 46 25 77 25 77 32; L6 l 46 75 77 75 77 68
notebook_template: L6 l 14 24 14 6 32 6; L6 l 46 6 60 6; L6 l 74 6 88 6 88 24; L6 l 88 38 88 58; L6 l 88 72 88 94 72 94; L6 l 58 94 44 94; L6 l 30 94 14 94 14 76; L6 l 14 62 14 38; L6 l 32 30 70 30; L6 l 32 48 60 48
debug_rerun: @play 42 60 70; L7 a 60 46 42 -20 130; K p 100 40 102 66 80 56
workspace_trusted: {SHIELD}; D9 l 32 50 45 63 69 35
workspace_untrusted: {SHIELD}; D8 l 34 34 66 66; D8 l 66 34 34 66
workspace_unknown: {SHIELD}; D t 50 48 46 ?
arrow_swap: @swap_horizontal
copy: @content_copy
inspect: L7 d M44 84 H6 V12 H94 V48; HK p 48 44 94 66 74 74 66 94
layers_dot: @layers; @@sg_dot 82 78 44
layers_active: @layers; @@sg_dot 82 78 50
compass_dot: @compass 46 46 90; @@sg_dot 82 80 44
compass_active: @compass 46 46 90; @@sg_dot 82 80 50
graph_line: @chart_line
graph_scatter: @chart_scatter_plot
bracket_dot: @code_brackets; K c 50 50 11
bracket_error: @code_brackets; L7 l 38 38 62 62; L7 l 62 38 38 62
lock_small: @lock 50 50 72
error_small: @close_circle 50 50 60
record_small: @record_circle 50 50 60
layout: L7 R 5 12 90 76 6; K R 6 30 26 58; L7 l 5 30 94 30; L7 l 36 62 94 62
comment_unresolved: @comment; HK c 82 18 14
comment_draft: L6 l 6 24 6 8 22 8; L6 l 36 8 50 8; L6 l 64 8 78 8; L6 l 94 14 94 30; L6 l 94 44 94 58; L6 l 94 74 78 74; L6 l 64 74 54 74 36 92 36 74 20 74; L6 l 6 74 6 58; L6 l 6 46 6 36
search_fuzzy: @magnify; K c 28 40 4.600; K c 40 40 4.600; K c 52 40 4.600
insert: L8 l 6 14 94 14; L8 l 6 86 94 86; L8 l 24 50 94 50; K p 4 38 4 62 22 50
mic: @microphone

chrome_close: @close
indent: @format_indent_increase
smaller: B p 74 10 24 50 74 90 74 74 44 50 74 26
bigger: B p 26 10 76 50 26 90 26 74 56 50 26 26
equal_bigger: L10 l 24 10 78 38 24 66; L10 l 24 90 78 90
snowing: @cloud_; @flake6 26 80 26; @flake6 52 84 26; @flake6 78 80 26
soda: B d M18 20 H82 L74 94 H26 Z; K R 12 14 76 9 2; L7 l 52 14 58 2 72 2; D d M24 46 H77 L76 62 H25 Z
soup: B d M4 48 H96 C94 74 76 90 50 90 C24 90 6 74 4 48 Z; L7 l 62 44 88 10; L6 q 28 40 22 30 28 20; L6 q 46 40 40 30 46 20
spermatozoon: B e 78 22 18 14 -45; L7 q 66 34 50 34 50 50 48 66 32 60 28 76 20 90 6 88
spin_double: L8 a 50 50 40 20 160; L8 a 50 50 40 200 340; L7 a 50 50 22 -70 70; L7 a 50 50 22 110 250
storm: @cloud_; K p 54 60 34 80 46 80 40 98 64 74 52 74
thin_close: L5 l 14 14 86 86; L5 l 86 14 14 86
uterus: B d M34 24 H66 V40 L58 60 V94 H42 V60 L34 40 Z; L7 d M34 28 C20 8 4 16 8 34; L7 d M66 28 C80 8 96 16 92 34; B e 12 46 8 11; B e 88 46 8 11
walking: @walk
telegram_circle: B c 50 50 46; D p 18 50 80 24 70 76 50 62 40 72 38 58 64 38 32 54
telegram: B p 4 48 96 10 80 88 52 66 36 82 34 60 74 26 24 54
shirt: @tshirt_crew
ruby_o: L6 p 26 12 74 12 96 40 50 92 4 40; L5 l 4 40 96 40; L5 l 26 12 36 40 50 90 64 40 74 12
medicine: @pill
milk_bottle: B d M38 4 H62 V24 Q74 36 74 48 V88 Q74 95 67 95 H33 Q26 95 26 88 V48 Q26 36 38 24 Z; D p 28 50 72 50 72 60 28 60; D5 l 38 14 62 14
palette_color: @palette
planet: E 🪐
plant: @sprout
poison: @bottle_tonic_skull
popsicle: B d M28 30 A22 24 0 0 1 72 30 V70 H28 Z; B R 43 74 14 22 4; D6 l 41 26 41 58; D6 l 59 26 59 58
raining: @cloud_rain
real_heart: E 🫀
refrigerator: @fridge
footprint: @foot_print
galaxy: E 🌀
galery: @image
glass: @wine_glass
gps: B c 50 50 28; L7 l 50 2 50 22; L7 l 50 78 50 98; L7 l 2 50 22 50; L7 l 78 50 98 50; D c 50 50 12
gut: B d M30 6 H44 V20 C70 14 92 20 92 34 C92 48 76 46 60 46 C76 48 92 52 92 64 C92 78 74 80 58 78 V94 H44 V74 C30 78 8 78 8 62 C8 50 22 48 36 48 C22 46 8 44 8 32 C8 22 20 20 30 20 Z; D5 l 30 34 76 34; D5 l 26 62 76 62
halter: @dumbbell
hat: B d M24 60 V24 Q24 14 34 14 H66 Q76 14 76 24 V60 Z; B e 50 70 46 12; D5 l 24 50 76 50
high_heel: E 👠
chess_horse: @chess_knight
chess_tower: @chess_rook
chilli: @chili_mild
cicling: E 🚴
cockroach: E 🪳
coffe_beans: B e 32 58 20 28 -24; D5 q 22 38 38 58 34 80; B e 70 40 18 26 24; D5 q 78 20 64 40 68 60
comb: B R 4 18 92 26 5; {';'.join(f'K R {6+9.2*i:.0f} 44 5 40' for i in range(10))}
comet: @meteor
cup_coffe: @coffee
disco: E 🪩
bath: @bathtub
benzene: L8 p 50 6 88 28 88 72 50 94 12 72 12 28; L6 c 50 50 22
bones: E 🦴
bread: E 🍞
carot: E 🥕
cherry: E 🍒
apple_fruit: @apple_
apple_whole: @apple_
apple_: E 🍎
chicken_thigh: E 🍗
injection: @needle
isle: E 🏝
loyalty_card: B R 4 18 92 64 6; D5 l 4 38 94 38; @?sg_star 26 60 34; D6 l 48 56 84 56; D6 l 48 68 70 68
meat: E 🥩
mountains: @image_filter_hdr
minimize: @arrow_collapse
maximize: @arrow_expand
checklist_o: @clipboard_list_outline
lips: E 👄
liver: B d M4 40 C6 18 34 12 60 16 C84 18 98 26 96 40 C92 54 76 56 66 66 C54 80 40 90 24 84 C10 78 2 58 4 40 Z; D5 q 58 18 50 40 60 64
lung: E 🫁
makeup_brushes: B p 20 4 38 4 34 40 24 40; K R 22 44 14 50 4; B d M72 4 C84 12 84 28 80 40 H64 C60 28 62 12 72 4 Z; K R 64 44 16 50 4
cc_cc: B c 50 50 45; D8 a 36 50 12 50 310; D8 a 66 50 12 50 310
cc_by: B c 50 50 45; D c 50 24 7; D d M38 36 H62 V58 H56 V80 H44 V58 H38 Z
cc_nc: B c 50 50 45; D t 50 50 52 $; D7 l 14 30 86 70
cc_nc_eu: B c 50 50 45; D t 50 50 52 €; D7 l 14 30 86 70
cc_nc_jp: B c 50 50 45; D t 50 50 52 ¥; D7 l 14 30 86 70
cc_nd: B c 50 50 45; D8 l 28 40 72 40; D8 l 28 62 72 62
cc_sa: B c 50 50 45; D8 a 50 50 21 -150 170; D p 18 44 42 44 30 60
cc_share: B c 50 50 45; D5 R 30 24 26 34; D5 R 44 42 26 34
cc_remix: B c 50 50 45; D6 l 20 54 42 44 78 58; D6 l 20 54 20 66 58 82 78 74 78 58; D6 l 42 44 42 32 58 28 78 38 78 58
cc_zero: B c 50 50 45; D8 e 50 50 15 24; D6 l 42 64 58 36
clean_code: B R 5 12 90 76 6; D5 l 5 30 94 30; D7 l 38 44 26 58 38 72; D7 l 62 44 74 58 62 72; K p 84 0 88 10 98 14 88 18 84 28 80 18 70 14 80 10
tomato_: B d M50 22 C78 12 96 30 94 56 C92 80 74 94 50 94 C26 94 8 80 6 56 C4 30 22 12 50 22 Z; HK p 50 8 58 18 74 16 64 26 70 38 50 28 30 38 36 26 26 16 42 18
pomodoro_done: @tomato_; D9 l 32 60 45 73 70 46
pomodoro_estimated: @tomato__outline
tomato__outline: L7 d M50 22 C78 13 93 30 91 56 C89 78 72 91 50 91 C28 91 11 78 9 56 C7 30 22 13 50 22 Z; HK p 50 8 58 18 74 16 64 26 70 38 50 28 30 38 36 26 26 16 42 18
pomodoro_ticking: @tomato_; D8 l 50 44 50 64 64 72
pomodoro_squashed: B d M50 54 C78 46 98 56 96 70 C94 84 74 90 50 90 C26 90 6 84 4 70 C2 56 22 46 50 54 Z; HK p 50 40 58 50 74 48 64 57 50 58 36 57 26 48 42 50; L6 l 10 30 20 40; L6 l 90 30 80 40; L6 l 34 18 38 32; L6 l 66 18 62 32
short_pause: @pause 50 50 66
long_pause: B R 4 12 22 76 3; B R 39 12 22 76 3; B R 74 12 22 76 3
away: @human_male 28 50 92; HL8 l 48 40 92 40; HL8 l 78 26 94 40 78 54
pair_programming: B c 28 22 14; B c 72 22 14; B d M4 66 V56 C4 44 16 40 28 40 C40 40 50 44 50 56 V66 Z; B d M50 66 V56 C50 44 60 40 72 40 C84 40 96 44 96 56 V66 Z; B R 14 72 72 20 3
internal_interruption: L7 c 50 50 42; K R 44 22 12 34; K c 50 70 7
external_interruption: @chat_alert
line: L6 l 50 0 50 100
chart_area: @chart_areaspline
''')
B['stroopwafel']=B['stroopwafel'].replace('; D5 l 14 50 0.1 50','')
add('''
comment_dollar: @comment; D t 50 40 44 $
filter_circle_dollar: @filter; HK c 74 74 24; W t 74 74 34 $
sack_dollar: @sack; D t 50 62 44 $
ellipsis_box_: L7 R 6 24 88 52 8; K c 28 50 6; K c 50 50 6; K c 72 50 6
flame_o_: @-fire
retweet: L9 l 22 78 22 30; L9 l 6 46 22 28 38 46; L9 l 40 22 78 22 78 70; L9 l 62 54 78 72 94 54; L9 l 22 78 60 78
person_snowboarding: K c 74 14 10; L10 l 62 28 40 44 54 60 40 80; L8 l 60 30 76 44 92 40; L8 l 56 32 34 28 22 40; HL8 l 10 74 20 84 70 92 84 86
google_street_view_: B c 50 18 14; B d M34 38 H66 V66 H60 V84 H40 V66 H34 Z; L7 d M26 66 C-6 74 2 94 50 94 C98 94 106 74 74 66
guitar: E 🎸
terminal_tmux: B R 5 12 90 76 5; D5 l 50 14 50 86; D5 l 52 50 94 50; K R 5 78 90 10
terminal_bash: L8 l 8 22 38 50 8 78; L8 l 46 82 92 82; K t 72 46 48 $
terminal_powershell: B p 20 14 96 14 80 86 4 86; D8 l 34 28 56 50 26 70; D8 l 54 72 72 72
''')
add('''
alphabet_aurebesh: L13 l 76 8 76 92; L13 l 18 10 74 50 18 90
money_check_dollar: B R 4 20 92 60 6; D t 24 46 34 $; D6 l 44 40 86 40; D6 l 44 54 86 54; D6 l 16 68 60 68
''')
add('''
bug: L6 l 26 46 9 36 5 20; L6 l 74 46 91 36 95 20; L6 l 24 63 2 63; L6 l 76 63 98 63; L6 l 28 78 11 86 7 98; L6 l 72 78 89 86 93 98; L6 l 42 14 34 2; L6 l 58 14 66 2; B d M31 32 A19 20 0 0 1 69 32 Z; B d M24 38 H76 V64 A26 30 0 0 1 24 64 Z; D5 l 50 40 50 92
''')
B['blank']=lambda s: []
_c=dict(up=0,right=90,down=180,left=270)
# parts of a window
LAY={'activitybar_left':'K R 5 12 16 76','activitybar_right':'K R 79 12 16 76','panel':'K R 5 60 90 28','panel_left':'K R 5 60 60 28; L5 l 66 62 66 88; L6 l 5 60 94 60','panel_right':'K R 35 60 60 28; L5 l 34 62 34 88; L6 l 5 60 94 60','panel_center':'K R 30 60 40 28; L6 l 5 60 94 60; L5 l 30 60 30 88; L5 l 70 60 70 88','panel_justify':'K R 5 60 90 28',
 'sidebar_left':'K R 5 12 32 76','sidebar_right':'K R 63 12 32 76','statusbar':'K R 5 74 90 14','menubar':'K R 5 12 90 16','centered':'K R 28 12 44 76','sidebar_left_off':'L6 l 36 14 36 88','sidebar_right_off':'L6 l 64 14 64 88','panel_off':'L6 l 5 60 94 60'}
for k,v in LAY.items(): add(f'layout_{k}: L7 R 5 12 90 76 6; {v}')
# breakpoints: full, and hollow while they are not verified
for n,s in {'conditional':('B c 50 50 34','D6 l 34 42 66 42; D6 l 34 58 66 58'),'data':('B p 34 18 66 18 84 50 66 82 34 82 16 50',''),'log':('B p 50 14 86 50 50 86 14 50',''),'function':('B p 50 16 86 80 14 80','')}.items():
    add(f'debug_breakpoint_{n}: {s[0]}; {s[1]}'.rstrip('; ')); add(f'debug_breakpoint_{n}_unverified: '+(s[0].replace('B ','L7 ')+'; '+s[1].replace('D6','L6')).rstrip('; '))
# white signs on a full circle
for n,k in dict(discussion='comment',forked='source_fork',heart='sg_heart',merged='source_merge',person='account',repo='repo',rocket='rocket',star='sg_star',tag='tag',trophy='trophy').items():
    B[f'feed_{n}']=(lambda k: lambda s: frame('circle',k,True,.56))(k)
