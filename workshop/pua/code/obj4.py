"""obj4.py - things, N to R and half of S"""
from obj3 import *
VAL='B R 14 6 72 88 5'
PENC='B p 70 6 94 30 34 90 6 94 10 66; D5 l 58 18 82 42; D5 l 14 66 34 86'
ROB='B R 14 28 72 60 9; K R 2 48 9 24 3; K R 89 48 9 24 3; L6 l 50 14 50 28; K c 50 10 7'
SCRIPT='B d M24 6 H82 Q94 6 94 18 V26 H80 V82 Q80 94 68 94 H18 Q6 94 6 82 V74 H18 V12 Q18 6 24 6 Z'
STAR='B p 50 4 63 36 98 38 71 60 80 94 50 75 20 94 29 60 2 38 37 36'
def quarters(t): return t
def persp(l): return l
POT='B d M8 40 H92 V84 Q92 92 84 92 H16 Q8 92 8 84 Z; K R 2 28 96 9 2; K R 40 16 20 10 3'
PLUG='B d M20 36 H80 V54 Q80 72 62 74 V80 H38 V74 Q20 72 20 54 Z; K R 30 8 11 26 2; K R 59 8 11 26 2; L8 l 50 78 50 96'
PRN='B R 24 5 52 22 2; B R 4 32 92 40 5; HB R 24 58 52 37 2; D c 82 44 4.6; D5 l 34 72 66 72; D5 l 34 84 66 84'
PUZ='B d M8 30 H34 C26 14 34 4 44 4 C54 4 62 14 54 30 H80 V52 C96 44 100 56 100 64 C100 74 94 84 80 76 V96 H8 V74 C22 82 30 74 30 64 C30 54 22 46 8 54 Z'
PROJ='K R 4 6 92 9 3; B R 10 16 80 54; L7 l 50 70 50 84; L7 l 30 95 50 82 70 95'
REC='B p 14 5 26 13 38 5 50 13 62 5 74 13 86 5 86 95 74 87 62 95 50 87 38 95 26 87 14 95'
SERV='B R 6 8 88 38 5; B R 6 54 88 38 5; D c 22 27 6; D c 22 73 6; D5 l 44 27 80 27; D5 l 44 73 80 73'
QR=';'.join(f'L7 R {x} {y} 26 26;K R {x+8} {y+8} 10 10' for x,y in((8,8),(66,8),(8,66)))+';'+';'.join(f'K R {x} {y} 9 9' for x,y in((46,8),(46,26),(8,46),(26,46),(46,46),(64,46),(82,46),(55,55),(73,64),(46,64),(55,73),(73,82),(46,82),(64,91),(82,91),(82,73)))
add(f'''
nail: B p 24 8 34 -2 58 22 48 32; B p 40 28 46 22 96 88 98 98 88 96
nas: B R 5 14 90 72 6; D R 15 26 14 48; D R 34 26 14 48; D R 53 26 14 48; D c 80 34 4.600; D c 80 50 4.600; D c 80 66 4.600; K R 14 86 14 6; K R 72 86 14 6
nature: B d M46 60 C24 60 10 48 10 34 C10 18 24 6 40 10 C52 0 72 6 72 22 C86 24 92 34 88 46 C84 58 70 60 58 60 V84 H46 Z; K R 6 84 88 9 2
nature_people: B d M62 54 C46 54 38 44 40 32 C40 20 50 14 58 16 C66 6 84 10 84 24 C94 28 96 38 92 46 C88 54 80 54 72 54 V84 H62 Z; B c 22 44 9; B d M10 58 H34 V74 H28 V86 H16 V74 H10 Z; K R 4 84 92 9 2
navigation: B p 50 4 86 90 50 74 14 90
navigation_variant: B p 90 8 60 92 46 54 8 40
near_me: B p 92 8 60 92 46 54 8 40
needle: B p 62 14 72 4 80 12 70 22; B p 48 14 86 52 80 58 42 20; B p 42 28 72 58 40 88 12 60; L6 l 25 74 4 96; L6 l 82 4 96 18; D5 l 46 42 58 54; D5 l 34 54 46 66
new_box: B R 3 18 94 64 6; D t 50 50 36 NEW
newspaper: B d M4 12 H80 V22 H96 V80 Q96 90 86 90 H14 Q4 90 4 80 Z; D R 14 24 26 24; D5 l 48 28 70 28; D5 l 48 42 70 42; D5 l 14 60 70 60; D5 l 14 74 70 74; D5 l 83 26 83 82
newspaper_variant: B R 4 10 92 80 5; D R 14 34 34 30; D7 l 14 22 86 22; D5 l 58 38 86 38; D5 l 58 50 86 50; D5 l 58 62 86 62; D5 l 14 76 86 76
newspaper_variant_multiple: B R 20 6 76 66 5; D R 30 30 26 26; D7 l 30 18 86 18; D5 l 64 34 86 34; D5 l 64 46 86 46; D5 l 64 58 86 58; L7 l 8 24 8 86 80 86
nfc: B R 6 6 88 88 8; D7 l 28 74 28 28 60 28; D7 l 72 26 72 72 40 72; D c 50 50 7
nfc_variant: B R 6 6 88 88 8; D7 l 60 74 28 74 28 26 40 26; D7 l 40 38 40 60 62 60 62 38; D7 l 40 26 72 26 72 74
nfc_tap: B R 30 34 60 60 6; D c 60 64 10; L7 a 34 38 20 80 190; L7 a 34 38 34 80 190
nfc_search_variant: @nfc_variant; @@sg_search 74 74 50
note: {NOTE}
note_text: {NOTE}; D6 l 22 26 78 26; D6 l 22 44 78 44; D6 l 22 62 52 62
note_multiple: B d M28 5 H90 Q95 5 95 10 V56 L74 78 H28 Q23 78 23 73 V10 Q23 5 28 5 Z; D5 l 74 76 74 56 94 56; L7 l 8 24 8 92 76 92
notebook: {NOTEBK}
notebook_multiple: B R 26 5 68 76 5; D5 l 42 6 42 80; L7 l 10 22 10 94 78 94; L6 l 18 20 34 20; L6 l 18 42 34 42; L6 l 18 64 34 64
notification_clear_all: L9 l 26 22 94 22; L9 l 16 50 84 50; L9 l 6 78 74 78
nuke: B d M28 48 C10 48 6 34 14 26 C12 10 32 4 40 12 C48 2 66 4 70 14 C86 10 96 24 86 34 C90 44 80 50 70 48 Z; B p 40 52 60 52 60 72 76 92 24 92 40 72; K R 26 56 48 7 2
null: L10 c 50 50 38; L10 l 14 90 86 10
numeric_positive_1: L9 l 8 50 42 50; L9 l 25 33 25 67; K t 70 50 60 1
nut: B p 50 5 90 28 90 72 50 95 10 72 10 28; D c 50 50 20; D5 c 50 50 28
nutrition: B d M40 28 C30 20 6 24 6 54 C6 78 22 96 40 90 C44 88 46 88 50 90 V34 C46 28 44 26 40 28 Z; L6 q 40 24 38 12 30 6; B R 60 6 34 88 5; D5 l 62 22 92 22; D5 l 68 38 86 38; D5 l 68 52 86 52; D5 l 68 66 86 66; D5 l 68 80 78 80
oar: B p 4 82 18 96 34 84 38 74 26 62 16 66; L8 l 32 68 84 16; L8 l 78 8 92 22
ocarina: B d M8 56 C8 32 34 24 52 30 L74 8 L86 20 L72 40 C96 44 98 84 64 88 C30 92 8 78 8 56 Z; D c 34 50 5; D c 50 46 5; D c 38 66 5; D c 56 62 5; D c 72 64 5
ocr: K t 50 50 50 OCR
octagon: B p 32 6 68 6 94 32 94 68 68 94 32 94 6 68 6 32
octahedron: B p 50 2 90 50 50 98 10 50; D5 l 12 50 50 64 88 50; D5 l 50 6 50 94
offer: B p 4 28 34 28 34 90 4 90; B p 66 90 96 90 96 28 66 28; B R 28 4 44 38 3; D6 l 36 16 64 16; D6 l 36 28 56 28; L7 l 34 52 50 62 66 52
office_building: B d M14 5 H86 V95 H60 V76 H40 V95 H14 Z; {';'.join(f'D R {26+20*i} {16+19*j} 9 10' for i in range(3) for j in range(3))}
oil: B d M4 42 L26 34 L42 46 H66 L92 26 L96 34 L74 78 H16 V54 L4 50 Z; L7 l 34 30 60 30; L7 l 47 30 47 44; K d M92 48 C96 56 100 60 100 65 A7 7 0 0 1 86 65 C86 60 88 56 92 48 Z
oil_lamp: B d M10 52 C18 40 34 44 44 44 H62 C76 44 84 38 94 34 C92 56 78 74 58 76 V84 H68 V92 H34 V84 H44 V76 C30 74 18 68 10 52 Z; L7 d M14 60 C-4 56 -2 40 14 44; K d M92 6 C98 16 100 20 100 24 A8 8 0 0 1 84 24 C84 18 88 14 92 6 Z; L6 l 40 34 62 34
oil_temperature: @thermometer 50 36 72; L7 q 4 80 18 72 32 80 46 88 60 80 74 72 90 80; L7 q 4 96 18 88 32 96 46 104 60 96 74 88 90 96
oil_level: @oil 50 38 88; L7 q 4 88 18 80 32 88 46 96 60 88 74 80 92 88
one_up: @mushroom_ ; HK t 78 78 36 1UP
mushroom_: B d M6 46 C6 20 26 5 50 5 C74 5 94 20 94 46 C94 56 84 58 76 58 H24 C16 58 6 56 6 46 Z; B d M28 60 H72 V80 Q72 94 58 94 H42 Q28 94 28 80 Z; D c 50 28 12; D c 18 38 6; D c 82 38 6
opacity: @circle_opacity_ ; L7 d M50 6 C70 34 84 48 84 64 A34 30 0 0 1 16 64 C16 48 30 34 50 6 Z
circle_opacity_: {';'.join(f'K R {x} {y} 11 11' for x,y in((50,24),(61,35),(50,46),(72,46),(61,57),(39,57),(50,68),(72,68),(28,68),(61,79),(39,79)))}
open_in_app: L7 d M36 82 H6 V14 H94 V82 H64; L6 l 6 28 94 28; L8 l 50 94 50 46; L8 l 34 60 50 44 66 60
open_in_new: L8 l 42 14 12 14 12 88 86 88 86 58; L9 l 44 56 86 14; L9 l 58 12 88 12 88 42
orbit: L7 a 50 50 40 -30 130; L7 a 50 50 40 150 310; B c 50 50 14; B c 82 24 10; B c 18 76 10
orbit_variant: L7 a 50 50 40 -30 130; L7 a 50 50 40 150 310; B c 50 50 14; B c 82 24 10; K c 18 76 7
order_alphabetical_ascending: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; K t 32 30 46 a; K t 32 74 46 z
order_alphabetical_descending: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; K t 32 30 46 z; K t 32 74 46 a
order_numeric_ascending: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; K t 32 28 42 1; K t 32 74 42 9
order_numeric_descending: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; K t 32 28 42 9; K t 32 74 42 1
order_bool_ascending: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; L7 R 14 10 30 30 3; K R 14 58 30 30 3; W7 l 20 74 27 81 39 67
order_bool_descending: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; K R 14 10 30 30 3; W7 l 20 26 27 33 39 19; L7 R 14 58 30 30 3
order_bool_ascending_variant: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; L8 l 14 14 40 40; L8 l 40 14 14 40; L9 l 12 74 24 86 44 60
order_bool_descending_variant: L8 l 78 10 78 86; L8 l 64 72 78 88 92 72; L9 l 12 26 24 38 44 12; L8 l 14 62 40 88; L8 l 40 62 14 88
ornament: B c 50 60 34; K R 40 14 20 14 2; L6 a 50 10 7 -30 210; D5 q 20 48 34 40 50 48 66 56 80 48; D5 q 20 70 34 62 50 70 66 78 80 70
ornament_variant: B c 50 60 34; K R 40 14 20 14 2; L6 a 50 10 7 -30 210; D p 50 40 56 54 70 60 56 66 50 80 44 66 30 60 44 54
outdoor_lamp: K R 8 10 9 80; L6 l 16 22 56 22 56 34; B p 34 40 78 40 86 54 26 54; B d M32 58 H80 L72 84 H40 Z; K R 46 84 20 7
overscan: L7 R 6 10 88 80 4; B p 50 18 60 30 40 30; B p 50 82 60 70 40 70; B p 14 50 26 40 26 60; B p 86 50 74 40 74 60
pac_man: B d M50 50 L88 24 A46 46 0 1 0 88 76 Z; D c 52 24 7; K c 78 50 7
package: B d M18 8 H82 L94 26 V88 Q94 94 88 94 H12 Q6 94 6 88 V26 Z; D5 l 8 28 92 28; D5 l 50 10 50 28
package_down: B d M18 8 H82 L94 26 V88 Q94 94 88 94 H12 Q6 94 6 88 V26 Z; D5 l 8 26 92 26; D8 l 50 38 50 78; D8 l 34 64 50 80 66 64
package_up: B d M18 8 H82 L94 26 V88 Q94 94 88 94 H12 Q6 94 6 88 V26 Z; D5 l 8 26 92 26; D8 l 50 82 50 42; D8 l 34 56 50 40 66 56
package_variant: B p 50 20 88 36 88 76 50 96 12 76 12 36; D5 l 14 37 50 54 86 37; D5 l 50 54 50 94; B p 50 20 32 4 0 22 12 36; B p 50 20 68 4 100 22 88 36
package_variant_closed: B p 50 4 92 26 92 74 50 96 8 74 8 26; D5 l 10 27 50 48 90 27; D5 l 50 48 50 94; D5 l 28 15 70 37
pail: B d M10 28 H90 L78 90 Q76 95 70 95 H30 Q24 95 22 90 Z; L6 a 50 28 38 0 180
palette_advanced: B p 28 6 94 6 72 72 6 72; D5 l 44 8 24 70; D5 l 62 8 42 70; D5 l 79 8 58 70; D5 l 20 28 86 28; D5 l 13 50 78 50; L8 l 6 88 72 88
palette_swatch: B p 50 8 74 2 92 82 66 90; B p 28 14 46 10 60 92 36 94; L7 l 18 26 6 30 16 80 24 88; D c 78 76 5; D c 46 80 5
palette_swatch_variant: B R 8 6 28 88 6; B p 42 30 62 10 84 32 42 74; B p 50 94 80 64 94 64 94 94; D c 22 80 5
pan: K p 50 4 66 22 34 22; K p 50 96 66 78 34 78; K p 4 50 22 34 22 66; K p 96 50 78 34 78 66; K c 50 50 10
pan_up: K p 50 6 74 36 26 36; K c 50 64 13
pan_down: K p 50 94 74 64 26 64; K c 50 36 13
pan_left: K p 6 50 36 26 36 74; K c 64 50 13
pan_right: K p 94 50 64 26 64 74; K c 36 50 13
pan_top_left: K p 8 8 46 8 8 46; K c 62 62 13
pan_top_right: K p 92 8 54 8 92 46; K c 38 62 13
pan_bottom_left: K p 8 92 46 92 8 54; K c 62 38 13
pan_bottom_right: K p 92 92 54 92 92 54; K c 38 38 13
pan_horizontal: K p 4 50 28 30 28 70; K p 96 50 72 30 72 70; K c 50 50 11
pan_vertical: K p 50 4 70 28 30 28; K p 50 96 70 72 30 72; K c 50 50 11
panorama: B R 4 16 92 68 6; D p 18 74 36 48 50 64 62 46 84 74
panorama_variant: B d M4 18 Q50 30 96 18 V82 Q50 70 4 82 Z; D p 20 68 36 48 50 62 62 46 82 68
panorama_horizontal: B d M4 14 Q50 34 96 14 V86 Q50 66 4 86 Z
panorama_vertical: B d M14 4 H86 Q66 50 86 96 H14 Q34 50 14 4 Z
panorama_wide_angle: B d M10 14 Q50 4 90 14 Q100 50 90 86 Q50 96 10 86 Q0 50 10 14 Z
panorama_fisheye: L7 c 50 50 43
panorama_sphere: B d M10 24 Q50 40 90 24 A46 46 0 0 1 90 76 Q50 60 10 76 A46 46 0 0 1 10 24 Z; L6 q 26 12 50 20 74 12; L6 q 26 88 50 80 74 88
paper_cut_vertical: L7 l 28 4 28 94 6 94; L7 l 50 4 50 14; L7 l 50 26 50 38; L6 l 56 44 90 78; L6 l 56 78 90 44; K c 94 86 7; K c 94 36 7
paper_roll: B d M30 6 H70 Q92 6 92 34 V94 H50 V62 H30 Q8 62 8 34 Q8 6 30 6 Z; D e 30 34 12 18; K e 30 34 4 7
paperclip: L8 d M74 26 V70 A24 24 0 0 1 26 70 V24 A16 16 0 0 1 58 24 V66 A8 8 0 0 1 42 66 V30
parking: K t 50 50 90 P
passport: B R 14 4 72 92 6; D5 c 50 40 18; D5 l 50 22 50 58; D5 l 32 40 68 40; D6 l 32 78 68 78
passport_biometric: B R 14 4 72 92 6; D5 R 28 34 44 28; D5 c 50 48 7; D6 l 32 78 68 78
patio_heater: B p 20 20 50 4 80 20 80 26 20 26; B R 38 28 24 16 2; K R 46 44 8 40; B R 28 84 44 10 3; L6 q 14 38 6 48 14 58; L6 q 86 38 94 48 86 58
pause: B R 14 10 24 80 2; B R 62 10 24 80 2
pause_circle: B c 50 50 45; D R 32 28 12 44; D R 56 28 12 44
pause_octagon: B p 32 6 68 6 94 32 94 68 68 94 32 94 6 68 6 32; D R 32 28 12 44; D R 56 28 12 44
pen: B p 70 4 96 30 32 94 4 96 6 68
pencil: {PENC}
pencil_box: B R 6 6 88 88 8; D p 62 20 80 38 42 76 22 80 26 58
pencil_box_multiple: B R 26 5 69 69 7; D p 70 16 84 30 54 60 38 63 41 46; L7 l 8 26 8 92 74 92
pencil_circle: B c 50 50 45; D p 60 22 78 40 44 74 24 78 28 56
pencil_ruler: B p 74 4 96 26 38 84 10 92 16 62; B p 4 24 24 4 46 26 26 46; B p 74 54 96 76 76 96 54 74; D5 l 16 18 24 26; D5 l 80 64 88 72
pentagon: B p 50 4 97 38 79 94 21 94 3 38
percent: L10 l 86 14 14 86; L8 c 24 24 14; L8 c 76 76 14
percent_box: B R 6 6 88 88 8; D8 l 72 28 28 72; D c 32 32 8; D c 68 68 8
percent_circle: B c 50 50 45; D8 l 70 30 30 70; D c 34 34 8; D c 66 66 8
periodic_table: B R 5 10 14 14; B R 81 10 14 14; {';'.join(f'B R {5+19*i:.0f} {29+19*j} 14 14' for i in range(5) for j in range(2))}; {';'.join(f'B R {24+19*i} 74 14 14' for i in range(4))}
perspective_less: L7 p 14 30 86 8 86 92 14 70; L6 l 50 20 50 80; L6 l 14 50 86 50
perspective_more: L7 p 26 38 74 6 74 94 26 62; L6 l 50 24 50 76; L6 l 26 50 74 50
ph: K t 50 50 60 pH
phone: {PH}
phone_bluetooth: @phone 46 54 88; @bluetooth 82 24 46
phone_forward: @phone 46 54 88; L7 l 58 24 92 24; L7 l 78 10 94 24 78 38
phone_incoming: @phone 46 54 88; L7 l 94 6 62 38; L7 l 60 12 60 40 88 40
phone_outgoing: @phone 46 54 88; L7 l 62 38 92 8; L7 l 66 6 94 6 94 34
phone_missed: @phone 46 58 84; L7 l 58 16 74 32 96 10; L7 l 58 34 58 14 76 14
phone_return: @phone 46 54 88; L7 l 92 24 60 24; L7 l 74 10 58 24 74 38
phone_paused: @phone 46 54 88; K R 62 8 11 32; K R 82 8 11 32
phone_lock: @phone 46 54 88; @sg_lock 78 24 46
phone_in_talk: @phone 46 54 88; L7 a 48 50 24 0 80; L7 a 48 50 42 0 80
phone_ring: @phone 46 54 88; L7 a 48 50 24 0 80; L7 a 48 50 42 0 80
phone_log: @phone 46 54 88; L6 l 56 10 94 10; L6 l 56 24 94 24; L6 l 56 38 94 38
phone_dial: @phone 46 54 88; {';'.join(f'K c {60+15*i} {8+14*j} 5' for i in range(3) for j in range(3))}
phone_hangup: B d M4 58 C16 36 84 36 96 58 L94 72 Q93 76 88 76 L72 70 Q69 69 69 65 V56 Q50 50 31 56 V65 Q31 69 28 70 L12 76 Q7 76 6 72 Z
phone_voip: B d M4 40 C16 20 84 20 96 40 L94 52 Q93 56 88 56 L72 50 Q69 49 69 46 V38 Q50 32 31 38 V46 Q31 49 28 50 L12 56 Q7 56 6 52 Z; L7 l 4 86 96 86; L7 l 50 60 50 78; B c 50 86 9
phone_classic: B d M4 28 C16 8 84 8 96 28 L94 40 Q93 44 88 44 L74 40 Q71 39 71 36 V30 Q50 24 29 30 V36 Q29 39 26 40 L12 44 Q7 44 6 40 Z; B d M34 36 H66 L86 74 V90 H14 V74 Z; D c 50 62 12; D5 c 50 62 12
phone_message: @phone 46 54 88; HB d M52 6 H96 V38 H66 L56 48 V38 H52 Z
phone_rotate_landscape: B p 34 6 62 34 34 62 6 34; L8 a 52 52 42 -60 30; K p 50 100 74 90 72 104; L8 a 52 52 40 -80 0
phone_rotate_portrait: B p 66 6 94 34 66 62 38 34; L8 a 48 52 40 180 260; K p 54 100 34 84 32 104
pi_hole: B c 50 60 32; L7 d M50 30 C40 10 24 8 14 8 C16 22 32 30 50 30 Z; D d M50 42 A18 18 0 1 0 50 78 A9 9 0 0 1 50 60 A9 9 0 0 0 50 42 Z
picture_in_picture_bottom_right: B R 4 12 92 76 5; D R 50 50 36 28
picture_in_picture_top_right: B R 4 12 92 76 5; D R 50 22 36 28
pier: K R 4 34 92 10; L8 l 18 44 18 84; L8 l 50 44 50 84; L8 l 82 44 82 84; L6 q 4 92 16 84 28 92 40 100 50 92 62 84 74 92 86 100 96 92
pier_crane: K R 4 60 92 9; L7 l 18 68 18 84; L7 l 82 68 82 84; L7 l 30 60 30 8; L6 l 10 20 90 20; L6 l 30 8 82 20; L6 l 76 20 76 34; B R 66 34 20 14; L6 q 4 94 16 86 28 94 40 102 50 94 62 86 74 94 86 102 96 94
piggy_bank: B d M10 40 C16 20 40 16 58 18 L78 8 V26 C84 30 88 38 90 44 H98 V62 L88 66 C86 72 82 76 78 80 V94 H62 V84 H38 V94 H22 V78 C10 70 6 56 10 40 Z; L6 q 10 40 2 40 2 28; D c 74 42 5; D6 l 36 28 56 26
pill: B d M16 60 L60 16 A17 17 0 0 1 84 40 L40 84 A17 17 0 0 1 16 60 Z; D5 l 38 38 62 62
pillar: K R 14 6 72 10 2; K R 22 18 56 8 2; B R 28 28 44 46; D5 l 43 30 43 72; D5 l 57 30 57 72; K R 22 76 56 8 2; K R 14 86 72 9 2
pin: B d M28 5 H72 V13 L66 18 V44 L80 56 V64 H20 V56 L34 44 V18 L28 13 Z; L7 l 50 62 50 96
pin_outline: L7 d M34 9 V45 L22 58 V62 H78 V58 L66 45 V9; L7 l 26 9 74 9; L7 l 50 62 50 96
pinwheel: B d M50 50 V6 C70 6 78 26 50 50 Z; B d M50 50 H94 C94 70 74 78 50 50 Z; B d M50 50 V94 C30 94 22 74 50 50 Z; B d M50 50 H6 C6 30 26 22 50 50 Z; HK c 50 50 6
pipe: B R 20 32 60 36; K R 6 22 14 56 2; K R 80 22 14 56 2; D5 l 22 46 78 46
pipe_disconnected: B R 6 32 26 36; K R 32 24 10 52 2; B R 68 32 26 36; K R 58 24 10 52 2; L6 l 50 4 50 20; L6 l 50 80 50 96
pipe_leak: B R 20 14 60 34; K R 6 6 14 50 2; K R 80 6 14 50 2; D5 l 48 26 54 34 48 42; B d M50 58 C58 70 64 74 64 82 A14 13 0 0 1 36 82 C36 74 42 70 50 58 Z
pipe_wrench: B d M58 6 H92 V40 H80 V30 H66 V16 H58 Z; B d M52 22 H64 V34 H76 V46 H64 L30 94 H8 V78 L52 40 Z; D5 l 54 30 62 30; D5 l 70 48 70 40
pipe_valve: B R 18 54 64 30; K R 4 46 14 46 2; K R 82 46 14 46 2; L8 l 50 54 50 24; K R 22 12 56 11 5
pistol: B d M4 20 H92 V42 H60 L52 58 H38 L30 88 H6 L14 46 L4 40 Z; D5 l 36 46 36 54 48 54 52 44
piston: B R 26 6 48 34 4; D5 l 26 18 74 18; D5 l 26 28 74 28; B p 42 42 58 42 62 74 38 74; B c 50 82 14; D c 50 82 5
pitchfork: L8 l 50 40 50 96; L7 d M22 6 V28 Q22 42 50 42 Q78 42 78 28 V6; L7 l 50 6 50 42
play: B p 18 6 90 50 18 94
play_circle: B c 50 50 45; D p 38 26 76 50 38 74
play_box: B R 6 6 88 88 8; D p 36 26 76 50 36 74
play_box_lock: @play_box; @@sg_lock 74 74 46
play_box_lock_open: @play_box; @@sg_lock_open 74 74 46
play_box_multiple: B R 26 5 69 69 7; D p 50 20 80 40 50 60; L7 l 8 26 8 92 74 92
play_pause: B p 6 14 52 50 6 86; B R 60 14 13 72 2; B R 82 14 13 72 2
play_protected_content: L7 l 90 46 90 14 6 14 6 86 48 86; K p 34 32 66 50 34 68; L9 l 54 76 68 90 96 60
play_network: B c 50 36 30; D p 40 20 68 36 40 52; L7 l 50 66 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
play_speed: L7 a 50 50 42 -90 90; L7 a 50 50 42 100 130; L7 a 50 50 42 150 180; L7 a 50 50 42 200 230; L7 a 50 50 42 245 262; K p 40 30 72 50 40 70
playlist_: L8 l 6 22 66 22; L8 l 6 44 66 44; L8 l 6 66 40 66
playlist_check: @playlist_; L9 l 50 74 66 90 96 58
playlist_plus: @playlist_; L8 l 76 54 76 94; L8 l 56 74 96 74
playlist_minus: @playlist_; L8 l 56 74 96 74
playlist_remove: @playlist_; L8 l 60 58 92 90; L8 l 92 58 60 90
playlist_play: @playlist_; K p 60 54 96 75 60 96
playlist_edit: @playlist_; @@sg_edit 72 68 54
playlist_star: @playlist_; @sg_star 74 74 58
playlist_music: @playlist_; B c 68 82 13; L7 l 78 82 78 40 96 40
pliers: L9 d M42 42 C32 56 16 62 20 94; L9 d M58 42 C68 56 84 62 80 94; B d M46 4 V34 L56 46 L46 54 C28 42 24 18 46 4 Z; B d M54 4 V30 L46 44 L56 54 C74 42 78 18 54 4 Z; D c 50 44 4
plus: L11 l 50 12 50 88; L11 l 12 50 88 50
plus_thick: L20 l 50 12 50 88; L20 l 12 50 88 50
plus_outline: L6 p 36 8 64 8 64 36 92 36 92 64 64 64 64 92 36 92 36 64 8 64 8 36 36 36
plus_box: B R 6 6 88 88 8; D10 l 50 24 50 76; D10 l 24 50 76 50
plus_circle: B c 50 50 45; D10 l 50 24 50 76; D10 l 24 50 76 50
plus_box_multiple: B R 26 5 69 69 7; D9 l 60 20 60 60; D9 l 40 40 80 40; L7 l 8 26 8 92 74 92
plus_circle_multiple: B c 60 50 36; D9 l 60 30 60 70; D9 l 40 50 80 50; L7 d M26 18 A40 40 0 0 0 26 82
plus_minus: L9 l 50 6 50 58; L9 l 24 32 76 32; L9 l 24 84 76 84
plus_minus_box: B R 6 6 88 88 8; D8 l 50 20 50 58; D8 l 31 39 69 39; D8 l 31 76 69 76
plus_minus_variant: L8 l 26 8 26 44; L8 l 8 26 44 26; L8 l 14 86 86 14; L8 l 56 76 92 76
plus_network: B c 50 36 30; D8 l 50 20 50 52; D8 l 34 36 66 36; L7 l 50 66 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
plus_lock: @plus 38 38 74; @@sg_lock 74 74 50
plus_lock_open: @plus 38 38 74; @@sg_lock_open 74 74 50
podium: B R 36 34 28 60; B R 6 52 28 42; B R 66 60 28 34; D t 50 52 28 1; D t 20 68 24 2; D t 80 76 22 3; K c 50 18 10
podium_gold: B R 6 58 28 36; B R 66 66 28 28; K R 36 34 28 60; K c 50 18 10
podium_silver: L6 R 36 34 28 60; K R 6 52 28 42; L6 R 66 66 28 28; K c 20 36 10
podium_bronze: L6 R 36 34 28 60; L6 R 6 52 28 42; K R 66 60 28 34; K c 80 44 10
point_of_sale: B R 24 5 52 34 4; D5 l 34 16 66 16; D5 l 34 27 54 27; L8 l 50 38 50 54; B p 14 52 86 52 96 78 4 78; K R 4 82 92 12 2; {';'.join(f'D c {32+18*i} {60+10*j} 3.6' for i in range(3) for j in range(2))}
pokeball: B c 50 50 45; D7 l 5 50 34 50; D7 l 66 50 95 50; D c 50 50 16; K c 50 50 8
pokemon_go: @map_marker_; B c 50 34 28; D6 l 22 34 40 34; D6 l 60 34 78 34; D c 50 34 10; L8 l 50 62 50 92; L6 q 28 78 6 86 30 94 50 98 72 94 94 86 72 78
map_marker_: K c 50 34 1
poker_chip: B c 50 50 46; D5 c 50 50 26; {';'.join(f'D8 l {50+30*math.cos(math.radians(a)):.0f} {50+30*math.sin(math.radians(a)):.0f} {50+48*math.cos(math.radians(a)):.0f} {50+48*math.sin(math.radians(a)):.0f}' for a in range(0,360,45))}
polaroid: B R 12 5 76 90 5; D R 22 15 56 50
police_badge: B d M50 4 C60 12 74 12 84 6 L94 22 C82 36 96 52 84 72 C76 84 60 86 50 96 C40 86 24 84 16 72 C4 52 18 36 6 22 L16 6 C26 12 40 12 50 4 Z; D p 50 28 56 42 71 42 59 52 64 67 50 58 36 67 41 52 29 42 44 42
police_station: B p 50 4 94 30 94 94 6 94 6 30; D p 50 24 55 36 68 36 58 44 62 57 50 50 38 57 42 44 32 36 45 36; D R 40 70 20 24
poll: K R 14 40 17 50 2; K R 42 10 17 80 2; K R 70 60 17 30 2
polo: B c 60 14 9; L9 l 58 26 44 44 66 54; L6 l 62 40 92 90; B d M4 46 L18 40 L40 50 H70 L82 64 V94 H72 V72 H40 L30 94 H20 L22 70 L16 58 L6 60 Z
pool: L8 d M34 62 V20 A10 10 0 0 1 54 20; L8 d M66 62 V20 A10 10 0 0 1 86 20; L6 l 34 34 66 34; L6 l 34 48 66 48; L7 q 4 76 18 68 32 76 46 84 60 76 74 68 92 76; L7 q 4 94 18 86 32 94 46 102 60 94 74 86 92 94
pool_thermometer: @thermometer 72 34 66; L8 d M20 62 V20 A10 10 0 0 1 40 20; L6 l 20 38 50 38; L7 q 4 76 18 68 32 76 46 84 60 76 74 68 92 76; L7 q 4 94 18 86 32 94 46 102 60 94 74 86 92 94
post: B R 5 10 90 80 7; D R 16 22 28 28; D6 l 54 28 84 28; D6 l 54 44 84 44; D6 l 16 62 84 62; D6 l 16 76 60 76
post_lamp: B d M30 14 H70 L64 40 H36 Z; K R 36 5 28 8 2; L7 l 50 40 50 92; L6 l 34 48 66 48; K R 32 88 36 8 2
postage_stamp: B p {' '.join(f'{8+7*i} {6 if i%2==0 else 12}' for i in range(13))} {' '.join(f'{94 if i%2==0 else 88} {6+7.3*i:.0f}' for i in range(13))} {' '.join(f'{92-7*i} {94 if i%2==0 else 88}' for i in range(13))} {' '.join(f'{6 if i%2==0 else 12} {94-7.3*i:.0f}' for i in range(13))}; D R 24 24 52 52
pot: {POT}
pot_steam: @pot 50 60 78; L6 q 32 22 26 14 32 4; L6 q 50 22 44 14 50 4; L6 q 68 22 62 14 68 4
pot_mix: B d M8 46 H92 V84 Q92 92 84 92 H16 Q8 92 8 84 Z; K R 2 36 96 9 2; L8 l 56 34 74 4
pound: L9 l 38 8 28 92; L9 l 72 8 62 92; L9 l 14 34 90 34; L9 l 10 66 86 66
pound_box: B R 6 6 88 88 8; D7 l 44 24 37 76; D7 l 65 24 58 76; D7 l 26 40 78 40; D7 l 23 60 75 60
power: L10 l 50 8 50 50; L10 a 50 54 38 -235 55
power_settings: L9 l 50 6 50 44; L9 a 50 44 32 -235 55; K c 26 94 5; K c 50 94 5; K c 74 94 5
power_cycle: L8 a 50 50 42 110 340; L8 a 50 50 42 -10 70; K p 84 12 100 34 74 34; L8 l 50 34 50 52; L8 a 50 54 16 -225 45
power_on: L10 l 50 10 50 90
power_off: L10 c 50 50 38
power_sleep: B d M36 8 A46 46 0 1 0 94 64 A38 38 0 0 1 36 8 Z
power_standby: L9 l 50 28 50 50; L9 c 50 50 42; L8 a 50 54 20 -225 45
power_plug: {PLUG}
power_socket: B R 6 6 88 88 9; D c 34 50 9; D c 66 50 9
power_socket_eu: B R 6 6 88 88 9; D5 c 50 50 28; D c 38 50 6; D c 62 50 6
power_socket_uk: B R 6 6 88 88 9; D R 44 22 12 22; D R 22 60 22 12; D R 56 60 22 12
power_socket_us: B R 6 6 88 88 9; D R 30 26 10 24; D R 60 26 10 24; D d M40 78 V68 A10 10 0 0 1 60 68 V78 Z
power_socket_au: B R 6 6 88 88 9; D p 28 28 37 24 46 46 37 50; D p 72 28 63 24 54 46 63 50; D R 45 58 10 22
power_socket_ch: B p 28 20 72 20 96 50 72 80 28 80 4 50; D c 30 50 6; D c 70 50 6; D c 50 62 6
power_socket_de: B c 50 50 45; D c 34 50 7; D c 66 50 7; D R 44 6 12 12; D R 44 82 12 12
power_socket_fr: B c 50 50 45; D c 34 54 7; D c 66 54 7; D c 50 28 6
power_socket_jp: B R 6 6 88 88 9; D R 32 32 10 36; D R 58 32 10 36
power_socket_it: B R 6 24 88 52 26; D c 26 50 6; D c 50 50 6; D c 74 50 6
prescription: L8 d M20 62 V10 H42 A14 14 0 0 1 42 38 H20; L8 l 40 38 84 92; L8 l 84 50 48 92
presentation: K R 4 6 92 9 3; B R 10 16 80 52; L7 l 50 68 34 94; L7 l 50 68 66 94
presentation_play: K R 4 6 92 9 3; B R 10 16 80 52; L7 l 50 68 34 94; L7 l 50 68 66 94; D p 42 26 64 42 42 58
printer: {PRN}
printer_alert: @printer 44 52 92; K R 86 16 10 44 2; K c 91 74 6
printer_wireless: @printer 44 60 84; L6 a 66 36 14 0 90; L6 a 66 36 28 0 90
printer_pos: B R 14 40 72 54 5; B R 26 6 48 40; D5 l 36 18 64 18; D5 l 36 30 56 30; {';'.join(f'D c {30+16*i} {60+16*j} 5' for i in range(4) for j in range(2) if i<3 or j<2)}
printer_3d: L7 R 5 5 90 90 5; K R 14 22 72 7; K p 40 28 60 28 60 42 50 52 40 42; B p 34 60 66 60 66 78 34 78; K R 18 80 64 6
printer_3d_nozzle: B p 26 6 74 6 74 40 58 60 58 72 42 72 42 60 26 40; D5 l 28 22 72 22; D5 l 28 36 72 36; L7 l 50 78 50 90 86 90
printer_3d_nozzle_alert: @printer_3d_nozzle 42 50 96; K R 84 20 10 40 2; K c 89 74 6
printer_3d_nozzle_heat: @printer_3d_nozzle 36 50 96; L6 q 78 20 70 32 78 44 86 56 78 68; L6 q 94 20 86 32 94 44 102 56 94 68
priority_high: K p 40 6 60 6 56 62 44 62; K c 50 82 9; L7 l 20 10 20 90; L7 l 80 10 80 90
priority_low: L8 l 50 20 50 88 26 88; L8 l 40 74 24 88 40 102; L7 l 66 20 94 20; L7 l 66 42 94 42; L7 l 66 64 94 64
progress_: L7 a 50 50 42 -90 90; L7 a 50 50 42 98 126; L7 a 50 50 42 140 168; L7 a 50 50 42 192 220; L7 a 50 50 42 234 262
progress_alert: @progress_; K R 45 24 10 30; K c 50 67 6
progress_check: @progress_; L9 l 30 52 44 66 70 36
progress_clock: @progress_; L7 l 50 26 50 52 66 60
progress_close: @progress_; L8 l 34 34 66 66; L8 l 66 34 34 66
progress_download: @progress_; K p 42 24 58 24 58 48 74 48 50 74 26 48 42 48
progress_upload: @progress_; K p 42 76 58 76 58 52 74 52 50 26 26 52 42 52
progress_pencil: @progress_; @?pencil 50 50 0.1
progress_question: @progress_; K t 50 50 50 ?
progress_star: @progress_; @!sg_star 50 50 60
progress_wrench: @progress_; @!wrench 50 50 48
projector: B R 4 30 92 44 6; D c 68 52 14; K c 68 52 7; D c 20 46 4.600; D c 34 46 4.600; K R 14 76 14 8; K R 72 76 14 8; L5 l 50 8 50 20; L5 l 74 8 70 20; L5 l 26 8 30 20
projector_screen: {PROJ}
projector_screen_variant: K R 4 6 92 9 3; B R 10 16 80 60; L7 l 50 76 50 90; K c 50 92 6
propane_tank: B d M14 48 Q14 34 34 34 H66 Q86 34 86 48 V80 Q86 92 72 92 H28 Q14 92 14 80 Z; L7 l 32 34 32 14 68 14 68 34; K R 42 20 16 14; D5 l 14 62 86 62
protocol: L7 l 6 20 94 20; L7 l 6 80 94 80; B c 22 50 12; B c 78 50 12; L6 l 34 50 66 50; L6 l 56 40 66 50 56 60
publish: L8 l 10 10 90 10; L10 l 50 94 50 36; L9 l 24 56 50 30 76 56
pulse: L8 l 4 54 24 54 36 14 56 90 70 40 78 54 96 54
pump: B d M10 40 A28 28 0 0 1 38 14 H94 V40 H66 A28 28 0 1 1 10 40 Z; D c 38 42 13; K R 14 80 48 10 2; L7 l 28 66 22 82; L7 l 48 66 54 82; K c 38 42 5
puzzle: {PUZ}
pyramid: B p 44 8 96 66 44 92 4 66; D5 l 44 10 44 90
qi: L8 c 40 46 27; L8 l 62 66 88 92; K t 78 26 40 i
qrcode: {QR}
qrcode_scan: L6 l 4 20 4 4 20 4; L6 l 80 4 96 4 96 20; L6 l 96 80 96 96 80 96; L6 l 20 96 4 96 4 80; @qrcode 50 50 62
quality_high: B R 5 12 90 76 7; D t 50 50 46 HQ
quality_low: B R 5 12 90 76 7; D t 50 50 46 LQ
quality_medium: B R 5 12 90 76 7; D t 50 50 46 MQ
racing_helmet: B d M8 60 C6 28 30 10 54 10 C80 10 96 30 94 56 L80 86 H28 C14 86 8 74 8 60 Z; D d M94 38 L52 34 Q42 36 44 48 Q46 56 56 56 L94 58 Z
radar: L7 c 50 50 42; L6 a 50 50 24 -200 60; K c 50 50 7; L8 l 50 50 80 20; K c 30 34 5
radiator: L7 l 6 26 94 26; {';'.join(f'B R {14+20*i} 14 12 70 4' for i in range(4))}; L7 l 6 74 94 74; L6 l 20 84 20 94; L6 l 80 84 80 94
radiator_disabled: @radiator; L8 l 74 58 96 80; L8 l 96 58 74 80
radio: B R 5 32 90 58 6; L6 l 14 32 82 8; D c 30 62 14; D5 l 54 46 84 46; D c 62 70 6; D c 80 70 6
radio_handheld: B R 26 26 48 70 5; K R 28 2 9 24 2; D R 36 36 28 16; {';'.join(f'D c {40+10*i} {64+10*j} 3.6' for i in range(3) for j in range(3))}
radio_tower: L7 l 50 34 26 94; L7 l 50 34 74 94; L6 l 36 70 64 70; B c 50 28 9; L6 a 50 28 20 -45 45; L6 a 50 28 20 135 225; L6 a 50 28 34 -45 45; L6 a 50 28 34 135 225
radio_am: @radio_handheld_; K t 50 50 40 AM
radio_fm: @radio_handheld_; K t 50 50 40 FM
radio_handheld_: L6 R 5 22 90 56 6
radiobox_marked: L7 c 50 50 43; K c 50 50 22
radiobox_blank: L7 c 50 50 43
radiology_box: B R 6 6 88 88 8; D5 l 50 20 50 82; D5 d M50 32 Q30 28 26 40; D5 d M50 32 Q70 28 74 40; D5 d M50 48 Q28 44 24 58; D5 d M50 48 Q72 44 76 58; D5 d M50 64 Q32 60 28 74; D5 d M50 64 Q68 60 72 74
radius: B c 50 50 45; D7 l 50 50 78 26; D c 50 50 7; D c 50 50 6
radius_outline: L7 c 50 50 43; L7 l 50 50 80 24; K c 50 50 9
railroad_light: L8 l 14 10 86 34; L8 l 86 10 14 34; L7 l 50 22 50 96; B R 6 46 88 28 14; D c 24 60 9; D c 76 60 9
rake: L8 l 50 4 50 62; L8 l 14 66 86 66; {';'.join(f'L7 l {16+17*i} 66 {16+17*i} 92' for i in range(5))}
raw: K t 50 50 50 RAW
ray_end: L8 l 6 50 66 50; B c 80 50 15
ray_start: B c 20 50 15; L8 l 34 50 94 50
ray_start_end: B c 16 50 13; L8 l 28 50 72 50; B c 84 50 13
ray_vertex: L8 l 4 50 36 50; B c 50 50 15; L8 l 64 50 96 50
ray_end_arrow: K p 4 50 26 34 26 66; L8 l 24 50 66 50; B c 80 50 15
ray_start_arrow: B c 20 50 15; L8 l 34 50 76 50; K p 96 50 74 34 74 66
ray_start_vertex_end: B c 13 50 11; L7 l 24 50 38 50; B c 50 50 11; L7 l 61 50 76 50; B c 87 50 11
razor_double_edge: B d M4 34 H20 Q24 24 34 24 H66 Q76 24 80 34 H96 V66 H80 Q76 76 66 76 H34 Q24 76 20 66 H4 Z; D c 50 50 8; D R 18 45 22 10; D R 60 45 22 10
read: K t 50 50 0.1 R; L8 l 6 22 40 22; L8 l 6 50 40 50; L8 l 6 78 40 78; L8 l 52 22 94 22; L8 l 52 50 94 50; L8 l 52 78 94 78
receipt: {REC}
receipt_text: {REC}; D6 l 28 32 72 32; D6 l 28 50 72 50; D6 l 28 68 58 68
receipt_text_: @receipt_text
record: K c 50 50 34
record_rec: B c 50 50 45; D t 50 50 38 REC
record_circle: B c 50 50 45; D c 50 50 21
record_player: B R 5 5 90 90 6; D c 42 54 28; K c 42 54 20; W c 42 54 6; D6 l 82 16 82 52 70 66
rectangle: B R 6 22 88 56
recycle_variant: L8 l 34 38 50 10 68 40; K p 78 52 56 42 80 28; L8 l 78 56 88 74 56 88; K p 44 86 66 72 66 100; L8 l 40 88 10 88 26 58; K p 34 44 14 56 38 68
redo: L9 d M88 44 H40 A24 24 0 0 0 40 90 H56; L9 l 68 22 90 44 68 66
redo_variant: B d M96 44 L66 14 V32 C30 32 10 54 6 86 C18 66 38 58 66 58 V74 Z
reflect_horizontal: L6 l 50 4 50 14; L6 l 50 26 50 36; L6 l 50 48 50 58; L6 l 50 70 50 80; L6 l 50 90 50 96; K p 36 20 36 80 6 80; L6 p 64 20 64 80 94 80
reflect_vertical: L6 l 4 50 14 50; L6 l 26 50 36 50; L6 l 48 50 58 50; L6 l 70 50 80 50; L6 l 90 50 96 50; K p 20 36 80 36 80 6; L6 p 20 64 80 64 80 94
refresh: L10 a 50 50 36 -30 250; K p 94 8 94 46 56 46
refresh_circle: B c 50 50 45; D7 a 50 50 23 -20 240; D p 78 22 78 48 52 48
refresh_auto: @refresh; K t 50 52 40 A
regex: K R 10 74 18 18; L8 l 66 10 66 58; L8 l 44 22 88 46; L8 l 88 22 44 46
reiterate: L8 a 40 44 28 20 330; L8 l 12 90 88 90; K p 62 40 90 40 76 62
relative_scale: B R 4 12 92 76 5; D8 l 24 30 24 70; D8 l 76 30 76 70; D c 50 38 5.6; D c 50 62 5.6
reload: L9 a 50 54 36 -60 220; K p 14 4 50 18 20 42
reload_alert: @reload; K R 45 34 10 24; K c 50 70 6
reminder: L7 l 50 88 50 60; B d M36 88 A14 10 0 0 0 64 88 Z; L6 d M20 70 H80 L70 58 V40 A20 20 0 0 0 30 40 V58 Z; B c 74 26 16; D t 74 26 22 1
remote: B R 32 26 36 70 6; D c 50 42 7; D c 42 60 3.600; D c 58 60 3.600; D c 42 74 3.600; D c 58 74 3.600; L6 a 50 26 14 35 145; L6 a 50 26 26 40 140
remote_desktop: {MON}; D7 l 32 28 46 41 32 54; D7 l 68 28 54 41 68 54
remote_tv: B R 32 4 36 92 6; D c 50 20 7; D c 42 42 3.600; D c 58 42 3.600; D c 42 56 3.600; D c 58 56 3.600; D c 42 70 3.600; D c 58 70 3.600
rename_box: B R 4 24 92 52 5; D p 24 62 24 52 54 34 62 44 34 62; D6 l 48 62 80 62
reorder_horizontal: L8 l 8 20 92 20; L8 l 8 40 92 40; L8 l 8 60 92 60; L8 l 8 80 92 80
reorder_vertical: L8 l 20 8 20 92; L8 l 40 8 40 92; L8 l 60 8 60 92; L8 l 80 8 80 92
repeat: L8 l 20 48 20 26 74 26; L8 l 80 52 80 74 26 74; K p 70 8 94 26 70 44; K p 30 56 6 74 30 92
repeat_once: @repeat; K t 50 50 34 1
repeat_variant: L8 l 8 48 8 28 78 28; L8 l 92 52 92 72 22 72; L8 l 64 12 80 28 64 44; L8 l 36 56 20 72 36 88
replay: L9 a 50 56 36 -240 60 ; K p 50 0 50 40 26 20
reply: B d M40 16 L4 50 L40 84 V62 C68 62 84 72 94 90 C92 58 76 40 40 38 Z
reply_all: B d M52 16 L18 50 L52 84 V62 C74 62 88 72 96 90 C94 58 82 40 52 38 Z; L8 l 30 20 2 50 30 80
reply_circle: B c 50 50 45; D d M46 24 L20 48 L46 72 V56 C62 56 72 62 80 74 C78 54 68 42 46 40 Z
reproduction: L7 c 34 28 20; L7 c 70 74 20; L7 l 50 40 64 54; K p 74 44 50 40 62 62; L7 l 20 44 20 90; L6 l 8 78 32 78
resistor: L8 l 2 50 16 50 24 22 38 78 50 22 62 78 76 22 84 50 98 50
resistor_nodes: @resistor 50 50 76; K c 6 50 7; K c 94 50 7
resize: L7 l 20 20 80 80; L7 l 18 46 18 18 46 18; L7 l 82 54 82 82 54 82; L6 l 90 40 90 10 60 10; L6 l 10 60 10 90 40 90
resize_bottom_right: L8 l 90 24 24 90; L8 l 90 56 56 90; K c 88 88 6
responsive: L7 l 6 78 6 14 86 14 86 28; B R 44 36 28 56 3; B R 80 46 18 46 3; K R 2 78 36 10
restart: L9 a 50 54 36 -240 60; K p 50 0 50 40 26 20
restore: @reload; L7 l 50 34 50 56 64 64
restore_alert: @reload; K R 45 34 10 24; K c 50 70 6
rhombus: B p 50 3 97 50 50 97 3 50
rhombus_medium: B p 50 20 80 50 50 80 20 50
rhombus_split: B p 50 3 71 24 50 45 29 24; B p 50 55 71 76 50 97 29 76; B p 24 29 45 50 24 71 3 50; B p 76 29 97 50 76 71 55 50
ribbon: B d M50 4 C68 4 74 18 66 34 L34 96 L16 82 L52 26 C54 18 46 18 48 26 L84 82 L66 96 L34 34 C26 18 32 4 50 4 Z
rickshaw: B d M20 60 V24 Q20 10 40 10 H74 V22 H56 V60 Z; B c 34 78 17; D c 34 78 7; L7 l 50 60 96 60; L7 l 74 60 62 86
rickshaw_electric: @rickshaw; K p 86 6 68 30 80 30 74 48 96 22 84 22
ring: L8 c 50 64 30; B p 36 4 64 4 74 18 50 36 26 18
rivet: B d M16 34 A34 30 0 0 1 84 34 V40 H16 Z; B d M34 44 H66 V94 H34 Z
road: B p 34 6 66 6 94 94 6 94; D7 l 50 14 50 30; D7 l 50 42 50 60; D7 l 50 72 50 92
road_variant: B p 34 6 66 6 94 94 6 94; D7 l 50 14 50 30; D7 l 50 42 50 60; D7 l 50 72 50 92
robber: {EM}; D d M8 38 H92 V56 Q74 66 62 56 Q50 46 38 56 Q26 66 8 56 Z; K c 32 48 5; K c 68 48 5; D7 q 34 74 50 82 66 74
robot: {ROB}; D c 34 50 8; D c 66 50 8; D7 l 32 74 68 74
robot_angry: {ROB}; D p 24 42 46 52 42 60 28 58; D p 76 42 54 52 58 60 72 58; D7 l 32 76 68 76
robot_confused: {ROB}; D c 34 50 8; D c 66 50 8; D7 l 32 78 68 70
robot_dead: {ROB}; D6 l 26 44 42 58; D6 l 42 44 26 58; D6 l 58 44 74 58; D6 l 74 44 58 58; D7 l 32 76 68 76
robot_excited: {ROB}; D6 l 24 54 34 44 44 54; D6 l 56 54 66 44 76 54; D7 q 32 70 50 80 68 70
robot_happy: {ROB}; D c 34 50 8; D c 66 50 8; D7 q 32 70 50 82 68 70
robot_love: {ROB}; @?sg_heart 34 50 42; @?sg_heart 66 50 42; D7 q 32 70 50 80 68 70
robot_vacuum: B c 50 50 45; D5 a 50 50 32 10 170; D c 50 42 9; D7 l 30 70 70 70
robot_vacuum_variant: B d M6 6 H94 V50 A44 44 0 0 1 6 50 Z; D5 l 8 22 92 22; D c 50 50 11
robot_mower: B d M4 62 C6 40 24 30 44 30 H80 Q94 32 96 62 V72 H4 Z; HB c 74 74 16; HB c 20 80 9; D6 l 40 44 60 44; K R 40 20 26 7 3
roller_shade: K R 6 6 88 10 3; B R 14 18 72 44; K R 12 62 76 7; L6 l 50 68 50 82; L6 l 14 60 14 94; L6 l 86 60 86 94; K c 50 86 5
roller_shade_closed: K R 6 6 88 10 3; B R 14 18 72 68; K R 12 86 76 8
rollerblade: B d M20 6 H56 V36 L78 46 Q86 50 86 62 V68 H20 Z; {';'.join(f'B c {18+22*i} 84 9' for i in range(4))}; D5 l 40 20 56 20; D5 l 44 32 56 32
rolodex: B R 14 28 72 46 4; K R 26 6 48 6; K R 20 16 60 7; D c 34 46 7; D d M22 66 C22 56 30 54 34 54 C38 54 46 56 46 66 Z; D5 l 56 44 76 44; D5 l 56 58 76 58; K R 6 80 88 12 3
room_service: B d M8 72 A42 42 0 0 1 92 72 Z; K R 4 78 92 9 2; K c 50 24 7; D6 q 24 62 28 46 42 42
rotate_360: L8 d M24 34 C-4 44 4 72 50 72 C96 72 104 44 76 34; K p 44 56 44 88 66 72; K t 50 26 28 360
rotate_3d: L7 e 50 50 44 18; L7 e 50 50 18 44; HK p 60 58 60 84 40 70; HK p 58 40 84 40 70 58
rotate_3d_variant: B p 50 20 76 34 76 66 50 80 24 66 24 34; D5 l 26 35 50 48 74 35; D5 l 50 48 50 78; L6 a 50 50 46 10 70; L6 a 50 50 46 190 250; K p 62 -2 62 18 78 8; K p 38 102 38 82 22 92
rotate_left: L9 a 50 54 36 -60 220; K p 14 4 50 18 20 42
rotate_right: L9 a 50 54 36 -40 240; K p 86 4 50 18 80 42
rotate_left_variant: L8 a 60 52 34 -90 160; B R 14 54 38 38; K p 14 38 42 38 28 14
rotate_right_variant: L8 a 40 52 34 20 270; B R 48 54 38 38; K p 58 38 86 38 72 14
rotate_orbit: L7 e 50 50 44 17; HL7 e 50 50 17 44; HK c 50 50 9
rounded_corner: L9 d M44 10 H64 Q90 10 90 36 V56; {';'.join(f'K R {x} {y} 9 9' for x,y in((8,6),(24,6),(8,24),(8,42),(8,60),(8,78),(26,86),(44,86),(62,86),(82,86),(86,70)))}
router: B c 50 50 45; D7 l 28 42 48 42; D7 l 72 58 52 58; D p 44 30 44 54 60 42; D p 56 46 56 70 40 58
router_wireless: B R 6 58 88 32 5; D c 22 74 5; D c 38 74 5; D c 54 74 5; L7 l 76 58 76 30; L6 a 76 34 16 20 160; L6 a 76 34 30 30 150
router_network: B R 10 14 80 40 5; D c 26 34 5; D c 42 34 5; D c 58 34 5; L7 l 50 54 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
routes: K R 45 4 10 92; HB p 14 12 74 12 88 24 74 36 14 36; HB p 86 46 26 46 12 58 26 70 86 70
routes_clock: @routes; @@clock 76 74 48
rss: K c 20 80 10; L10 a 10 90 42 0 90; L10 a 10 90 72 0 90
rss_box: B R 6 6 88 88 8; D c 30 70 7; D8 a 23 77 27 0 90; D8 a 23 77 47 0 90
rug: B R 14 14 72 72; {';'.join(f'L5 l {18+13*i} 2 {18+13*i} 12;L5 l {18+13*i} 88 {18+13*i} 98' for i in range(6))}; D5 R 26 26 48 48; D p 50 36 64 50 50 64 36 50
ruler: B p 4 72 72 4 96 28 28 96; D5 l 24 52 34 62; D5 l 38 38 52 52; D5 l 52 24 62 34; D5 l 66 12 78 24
ruler_square: B p 10 8 42 8 42 58 92 58 92 90 10 90; D5 l 12 24 26 24; D5 l 12 40 26 40; D5 l 12 56 26 56; D5 l 44 88 44 74; D5 l 60 88 60 74; D5 l 76 88 76 74
ruler_square_compass: B p 6 40 34 40 34 66 60 66 60 94 6 94; D5 l 8 54 18 54; D5 l 8 68 18 68; L7 l 66 22 40 90; L7 l 70 22 94 88; B c 68 14 10; L6 l 54 52 82 52
run_fast: @run 56 50 90; L6 l 2 26 22 26; L6 l 0 44 16 44; L6 l 2 62 18 62
rv_truck: B d M4 16 H72 V30 H88 L96 50 V72 H4 Z; D R 14 28 18 14; D R 40 28 18 14; D p 76 38 84 38 90 50 76 50; HB c 24 74 11; HB c 76 74 11
sack: B d M36 18 L28 6 H72 L64 18 Q92 48 92 72 Q92 94 72 94 H28 Q8 94 8 72 Q8 48 36 18 Z; D5 l 34 21 66 21
sack_percent: @sack; D t 50 62 40 %
safe: B R 5 8 90 78 5; D5 R 16 18 68 58; D c 50 47 13; D5 c 50 47 13; L6 l 50 38 50 56; K R 14 86 14 9; K R 72 86 14 9
safe_square: B R 5 8 90 78 5; D c 54 47 17; D5 c 54 47 17; D6 l 16 34 16 60; K c 54 47 5; K R 14 86 14 9; K R 72 86 14 9
safety_goggles: B d M10 30 H90 Q96 30 96 40 V56 Q96 72 80 72 H66 L56 62 H44 L34 72 H20 Q4 72 4 56 V40 Q4 30 10 30 Z; D p 18 40 40 40 40 56 32 60 18 60; D p 60 40 82 40 82 60 68 60 60 56
sail_boat: B p 48 4 48 62 12 62; B p 56 20 88 62 56 62; B d M6 70 H94 L82 92 H18 Z
sail_boat_sink: B p 44 6 82 34 38 58; B d M4 46 L34 66 L20 76 Z; L6 q 4 84 18 76 32 84 46 92 60 84 74 76 92 84
sale: B p {' '.join(f'{50+r*math.sin(i*math.pi/12):.1f} {50-r*math.cos(i*math.pi/12):.1f}' for i in range(24) for r in [48 if i%2==0 else 40])}; D7 l 68 32 32 68; D c 36 36 7; D c 64 64 7
satellite: B R 5 5 90 90 7; D p 16 78 36 52 50 68 62 52 84 78; D6 a 16 16 12 -90 0; D6 a 16 16 26 -90 0
saw_blade: B p {' '.join(f'{50+r*math.sin((i+d)*math.pi/8):.1f} {50-r*math.cos((i+d)*math.pi/8):.1f}' for i in range(16) for r,d in ((36,0),(47,.75)))}; D c 50 50 10
sawtooth_wave: L8 l 4 74 40 26 40 74 78 26 78 74 96 52
scale: K R 14 8 72 8 2; B R 14 24 72 68 6; D c 50 56 22; K R 47 38 6 20; L6 l 50 14 50 26
scale_bathroom: B R 8 8 84 84 10; D d M24 48 A26 26 0 0 1 76 48 Z; K p 48 48 58 26 62 28 54 48
scale_balance: L7 l 50 8 50 88; L7 l 14 22 86 22; L6 l 18 22 4 58 32 58 18 22; L6 l 82 22 68 58 96 58 82 22; B d M2 58 H34 A16 12 0 0 1 2 58 Z; B d M66 58 H98 A16 12 0 0 1 66 58 Z; K R 28 88 44 8 2
scale_unbalanced: L7 l 50 8 50 88; L7 l 14 32 86 12; B d M2 66 H34 A16 12 0 0 1 2 66 Z; B d M66 44 H98 A16 12 0 0 1 66 44 Z; L6 l 18 32 4 66; L6 l 18 32 32 66; L6 l 82 12 68 44; L6 l 82 12 96 44; K R 28 88 44 8 2
scan_helper: L10 l 5 28 5 5 28 5; L10 l 72 5 95 5 95 28; L10 l 95 72 95 95 72 95; L10 l 28 95 5 95 5 72
scanner: B R 4 58 92 32 5; L8 l 10 14 84 54; D c 20 74 5; D6 l 54 74 84 74
scatter_plot: B c 24 72 14; B c 48 30 18; B c 78 66 14
scent: L7 q 26 92 14 72 26 52 38 32 26 10; L7 q 50 92 38 72 50 52 62 32 50 10; L7 q 74 92 62 72 74 52 86 32 74 10
school: B p 50 10 98 36 50 62 2 36; L6 l 92 40 92 74; B d M20 54 L50 70 L80 54 V72 Q66 90 50 90 Q34 90 20 72 Z
scissors_cutting: @scissors_ 50 42 80; L6 l 4 92 20 92; L6 l 34 92 66 92; L6 l 80 92 96 92
scoreboard: B R 5 14 90 72 5; D5 l 50 18 50 84; D t 28 50 40 0; D t 72 50 40 3; K R 24 6 9 12; K R 67 6 9 12
screen_rotation: B p 34 14 86 66 66 86 14 34; L7 a 50 50 48 20 80; L7 a 50 50 48 200 260; D5 l 36 24 76 64
screen_rotation_lock: @screen_rotation; @@sg_lock 78 22 44
screw_flat_top: B p 14 6 86 6 62 28 38 28; B p 42 32 58 32 58 80 50 96 42 80; L6 l 34 48 66 40; L6 l 34 62 66 54; L6 l 34 76 66 68
screw_lag: B p 26 6 74 6 74 22 26 22; K R 18 24 64 7; B p 42 32 58 32 58 80 50 96 42 80; L6 l 34 50 66 42; L6 l 34 64 66 56; L6 l 36 78 64 70
screw_machine_flat_top: B p 14 6 86 6 62 28 38 28; B R 38 32 24 62; D5 l 38 50 62 44; D5 l 38 64 62 58; D5 l 38 78 62 72
screw_machine_round_top: B d M20 28 A30 24 0 0 1 80 28 Z; B R 38 32 24 62; D5 l 38 50 62 44; D5 l 38 64 62 58; D5 l 38 78 62 72
screw_round_top: B d M20 28 A30 24 0 0 1 80 28 Z; B p 42 32 58 32 58 80 50 96 42 80; L6 l 34 48 66 40; L6 l 34 62 66 54; L6 l 34 76 66 68
screwdriver: B p 66 4 96 34 58 60 40 42; L8 l 46 54 14 86; K p 18 76 24 82 10 96 4 90; D5 l 70 18 50 42; D5 l 82 30 58 50
script: {SCRIPT}
script_text: {SCRIPT}; D6 l 30 28 68 28; D6 l 30 46 68 46; D6 l 30 64 58 64
script_text_key: @script_text; @@sg_key 74 74 48
script_text_play: @script_text; @@sg_play 76 74 48
sd: B d M34 5 H78 Q84 5 84 11 V89 Q84 95 78 95 H22 Q16 95 16 89 V24 Z; D6 l 38 14 38 32; D6 l 50 14 50 32; D6 l 62 14 62 32; D6 l 73 14 73 32
seal: B c 50 36 30; HK p 32 60 48 66 40 96 32 86 18 90; HK p 68 60 52 66 60 96 68 86 82 90; D c 50 36 14
seal_variant: B p {' '.join(f'{50+r*math.sin(i*math.pi/10):.1f} {38-r*math.cos(i*math.pi/10):.1f}' for i in range(20) for r in [35 if i%2==0 else 29])}; HK p 32 66 48 72 40 98 32 90 18 92; HK p 68 66 52 72 60 98 68 90 82 92; D c 50 38 14
search_web: L6 c 40 40 31; L5 l 10 32 70 32; L5 l 10 50 70 50; L5 e 40 40 13 31; L11 l 65 65 92 92
seat: B d M24 8 H62 Q68 8 68 14 V54 H76 V74 H24 Z; K R 8 40 10 46 3; K R 82 40 10 46 3; K R 18 78 64 9
seat_outline: L7 d M28 12 H64 V56 H74 V72 H28 Z; K R 8 40 10 46 3; K R 82 40 10 46 3; K R 18 78 64 9
seat_flat: B c 16 46 11; B d M32 36 H78 Q94 36 94 52 V58 H32 Z; K R 4 64 92 9
seat_flat_angled: B c 18 30 11; K p 30 26 82 50 94 62 88 72 24 42; L8 l 4 46 92 86
seat_individual_suite: B c 28 40 10; L8 l 8 22 8 78 92 78; B d M20 54 H78 Q92 54 92 68 H20 Z
seat_legroom_extra: L9 d M20 8 V60 Q20 72 32 72 H50 L68 94 L96 84; K p 30 10 50 10 50 56 30 56
seat_legroom_normal: L9 d M20 8 V60 Q20 72 32 72 H66 V94 H84; K p 30 10 50 10 50 56 30 56
seat_legroom_reduced: L9 d M20 8 V60 Q20 72 32 72 H66 L52 94 H70; K p 30 10 50 10 50 56 30 56
seat_recline_extra: B c 20 16 10; L9 l 18 34 38 68 64 68 84 86; L8 l 10 44 30 84 60 84; L7 l 34 48 58 48
seat_recline_normal: B c 34 14 10; L9 l 32 32 40 66 66 66 82 86; L8 l 20 36 30 82 62 82; L7 l 42 46 64 46
seat_passenger: B c 34 16 11; B d M22 30 H42 L48 58 H70 L84 88 H70 L60 72 H32 Z; L7 l 14 34 24 84 54 84
seatbelt: B c 50 16 12; B d M22 34 H78 V94 H22 Z; D7 l 28 36 74 90; K c 0 0 0.1
security: B d M50 4 L88 18 V48 C88 72 70 88 50 96 C30 88 12 72 12 48 V18 Z; D d M50 14 V50 H78 C76 66 64 78 50 85 Z
security_network: B d M50 2 L78 12 V34 C78 52 66 62 50 68 C34 62 22 52 22 34 V12 Z; D7 l 36 34 46 44 66 22; L7 l 50 68 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
seed: B d M8 92 C-2 50 30 8 92 8 C96 60 60 96 8 92 Z; D5 q 28 74 40 46 70 32
seesaw: L8 l 4 60 96 34; B p 50 50 64 90 36 90; B c 14 42 9; B c 84 20 9
segment: L8 l 6 22 94 22; L8 l 34 50 94 50; L8 l 34 78 94 78
select: @select_all_
select_all_: {';'.join(f'K R {8+18.7*i:.0f} {y} 9 9' for i in range(5) for y in (8,83))}; {';'.join(f'K R {x} {8+18.7*i:.0f} 9 9' for i in range(1,4) for x in (8,83))}
select_all: @select_all_; B R 28 28 44 44
select_off: @off_select_all_
select_drag: L6 l 8 26 8 8 26 8; L6 l 40 8 58 8; L6 l 72 8 90 8 90 26; L6 l 8 40 8 58; L6 l 8 72 8 90 26 90; HL7 l 50 60 96 60; HL7 l 73 37 73 83; K c 73 60 5
select_inverse: L7 l 6 26 6 6 70 6; L7 l 94 30 94 94 30 94; K R 6 40 9 9; K R 6 58 9 9; K R 6 76 9 9; B p 80 6 94 6 94 20
select_compare: L6 R 8 8 60 60; HK R 40 40 52 52
select_color: L6 l 8 26 8 8 26 8; L6 l 40 8 58 8; L6 l 72 8 90 8 90 26; L6 l 8 40 8 58; L6 l 8 72 8 90 26 90; @eyedropper 66 66 60
select_group: @select_all_; K R 24 24 34 34; HK R 44 44 34 34
select_place: @select_all_; @map_marker 50 50 58
select_search: @select_all_; @@sg_search 72 72 56
select_marker: @select_all_; @@sg_marker 74 70 52
select_multiple: L6 l 26 24 26 8 42 8; L6 l 56 8 68 8; L6 l 80 8 94 8 94 24; L6 l 94 38 94 50; L6 l 94 62 94 76 80 76; L6 l 66 76 54 76; L6 l 40 76 26 76 26 62; L6 l 26 50 26 38; L7 l 8 26 8 94 76 94
select_multiple_marker: @select_multiple; @@sg_marker 74 66 52
select_remove: @select_all_; L8 l 34 34 66 66; L8 l 66 34 34 66
selection: L7 l 6 24 6 6 24 6; L7 l 42 6 58 6; L7 l 76 6 94 6 94 24; L7 l 94 42 94 58; L7 l 94 76 94 94 76 94; L7 l 58 94 42 94; L7 l 24 94 6 94 6 76; L7 l 6 58 6 42
selection_off: @off_selection
selection_drag: @selection; HL7 l 34 66 90 66 ; HL7 l 62 38 62 94
selection_search: @selection; @@sg_search 68 68 58
selection_marker: @selection; @map_marker 50 50 58
selection_remove: @selection; L8 l 34 34 66 66; L8 l 66 34 34 66
selection_multiple: @select_multiple
selection_multiple_marker: @select_multiple; @@sg_marker 60 42 52
selection_ellipse: {';'.join(f'L7 a 50 50 42 {a} {a+26}' for a in range(0,360,45))}
selection_ellipse_remove: @selection_ellipse; L8 l 36 36 64 64; L8 l 64 36 36 64
selection_ellipse_arrow_inside: @selection_ellipse; HL8 l 86 50 44 50; HL8 l 58 34 42 50 58 66
semantic_web: L6 l 50 24 24 72 76 72 50 24; B c 50 20 14; B c 22 74 14; B c 78 74 14
send: B p 4 10 97 50 4 90 4 58 66 50 4 42
send_circle: B c 50 50 45; D p 24 26 80 50 24 74 24 55 58 50 24 45
send_check: @send 46 42 88; @@sg_check 76 76 44
serial_port: B d M4 28 H96 L84 72 H16 Z; {';'.join(f'D c {24+13*i} 42 4' for i in range(5))}; {';'.join(f'D c {30+13*i} 57 4' for i in range(4))}
server: {SERV}
server_network: B R 14 4 72 26 4; B R 14 34 72 26 4; D c 27 17 5; D c 27 47 5; L7 l 50 60 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
server_security: @server; HB d M72 46 L96 56 V72 C96 86 86 94 72 100 C58 94 48 86 48 72 V56 Z
set_left_: K c 34 50 30
set_none: L6 c 34 50 30; L6 c 66 50 30
set_all: K c 34 50 32; K c 66 50 32; W5 a 34 50 29 -60 60; W5 a 66 50 29 120 240
set_center: L6 c 34 50 30; L6 c 66 50 30; K d M50 24 A30 30 0 0 1 50 76 A30 30 0 0 1 50 24 Z
set_left: K d M50 24 A30 30 0 1 0 50 76 A30 30 0 0 1 50 24 Z; L6 c 34 50 30; L6 c 66 50 30
set_right: K d M50 24 A30 30 0 1 1 50 76 A30 30 0 0 0 50 24 Z; L6 c 34 50 30; L6 c 66 50 30
set_left_center: K c 34 50 32; L6 c 66 50 30; W5 a 66 50 29 125 235
set_center_right: K c 66 50 32; L6 c 34 50 30; W5 a 34 50 29 -55 55
set_left_right: K d M50 24 A30 30 0 1 0 50 76 A30 30 0 0 1 50 24 Z; K d M50 24 A30 30 0 1 1 50 76 A30 30 0 0 0 50 24 Z
set_merge: L8 l 4 24 26 24 66 50; L8 l 4 76 26 76 66 50 92 50; L8 l 78 36 94 50 78 64
set_split: L8 l 4 50 30 50 66 22 92 22; L8 l 30 50 66 78 92 78; L7 l 80 10 94 22 80 34; L7 l 80 66 94 78 80 90
set_square: B p 10 8 92 90 10 90; D p 26 44 56 74 26 74
set_top_box: B R 4 32 92 36 5; D R 14 42 30 14; D c 62 50 5; D c 80 50 5; K R 14 70 14 7; K R 72 70 14 7
settings_helper: L6 e 50 24 0.1 0.1; K c 20 50 9; K c 50 50 9; K c 80 50 9
shaker: B p 34 4 66 4 70 22 30 22; B p 28 28 72 28 80 94 20 94; D c 42 13 3; D c 50 13 3; D c 58 13 3
shape: B p 26 10 48 48 4 48; B c 72 72 23; B R 8 56 36 36; B p 72 6 94 28 72 46 50 28
shape_plus: B p 28 6 52 46 4 46; B c 26 74 21; B R 58 54 38 38 2; L8 l 76 8 76 42; L8 l 59 25 93 25
shape_circle_plus: L7 c 42 50 36; L8 l 82 6 82 38; L8 l 66 22 98 22
shape_oval_plus: L7 e 44 58 38 24; L8 l 82 6 82 38; L8 l 66 22 98 22
shape_polygon_plus: L7 p 34 24 62 34 72 62 52 90 14 82 8 50; L8 l 80 4 80 36; L8 l 64 20 96 20
shape_rectangle_plus: L7 l 56 28 6 28 6 84 86 84 86 48; L8 l 80 4 80 36; L8 l 64 20 96 20
shape_square_plus: L7 l 52 20 10 20 10 90 80 90 80 48; L8 l 80 4 80 36; L8 l 64 20 96 20
shape_square_rounded_plus: L7 d M54 18 H28 Q10 18 10 36 V72 Q10 90 28 90 H64 Q82 90 82 72 V48; L8 l 80 4 80 36; L8 l 64 20 96 20
share: B d M60 16 L96 50 L60 84 V62 C32 62 16 72 6 90 C8 58 24 40 60 38 Z
share_all: B d M48 16 L82 50 L48 84 V62 C26 62 12 72 4 90 C6 58 18 40 48 38 Z; L8 l 70 20 98 50 70 80
share_circle: B c 50 50 45; D d M54 24 L80 48 L54 72 V56 C38 56 28 62 20 74 C22 54 32 42 54 40 Z
share_variant: B c 78 18 14; B c 22 50 14; B c 78 82 14; L7 l 34 43 66 25; L7 l 34 57 66 75
shark: B d M2 60 C16 40 34 34 48 34 L60 10 L66 34 C76 36 84 44 88 46 L98 30 V78 L86 62 C74 76 40 84 26 74 H46 L36 66 L30 72 L22 64 L16 70 Z; D c 22 52 4; L6 q 6 92 20 86 34 92 48 98 62 92 76 86 94 92
shark_fin: B d M20 72 C26 34 46 12 80 6 C70 24 72 50 86 72 Z; L7 q 4 80 18 72 32 80 46 88 60 80 74 72 94 80; L7 q 4 96 18 88 32 96 46 104 60 96 74 88 94 96
shield_account_variant: {SHIELD}; D c 50 36 12; D d M28 70 C28 54 42 52 50 52 C58 52 72 54 72 70 L60 82 H40 Z
shield_sword: {SHIELD}; D p 50 16 56 24 56 58 44 58 44 24; D7 l 34 60 66 60; D7 l 50 60 50 80
ship: @ferry
ship_wheel: L8 c 50 50 28; B c 50 50 9; {';'.join(f'L7 l {50+9*math.cos(math.radians(a)):.0f} {50+9*math.sin(math.radians(a)):.0f} {50+46*math.cos(math.radians(a)):.0f} {50+46*math.sin(math.radians(a)):.0f}' for a in range(0,360,45))}
shipping_pallet: B R 6 8 40 36 3; B R 54 8 40 36 3; B R 6 50 88 0.1; K R 4 58 92 9; K R 4 84 92 9; K R 8 66 14 20; K R 43 66 14 20; K R 78 66 14 20
shoe_cleat: B d M8 20 L20 28 L34 18 L66 46 C82 52 94 50 94 66 V74 H10 C6 60 4 36 8 20 Z; {';'.join(f'K p {14+20*i} 78 {24+20*i} 78 {19+20*i} 92' for i in range(4))}; D5 l 42 40 52 30; D5 l 54 50 64 40
shoe_print: B d M26 6 C40 6 44 24 42 40 L40 56 H18 C14 44 10 34 10 26 C10 14 16 6 26 6 Z; B d M20 62 H40 V72 C40 84 22 84 20 72 Z; B d M74 18 C84 18 90 28 90 38 C90 46 86 56 82 68 H60 L58 52 C56 36 60 18 74 18 Z; B d M60 74 H80 V84 C78 96 60 96 60 84 Z
shopping: B d M10 26 H90 V88 Q90 95 83 95 H17 Q10 95 10 88 Z; L7 a 50 26 18 0 180; D7 a 50 40 18 180 360
shopping_music: @shopping_; @?music_note 50 58 52
shopping_: B d M10 26 H90 V88 Q90 95 83 95 H17 Q10 95 10 88 Z; L7 a 50 26 18 0 180
shore: L7 q 4 50 18 42 32 50 46 58 60 50 74 42 94 50; L7 q 4 68 18 60 32 68 46 76 60 68; B p 60 94 96 60 96 94; B c 26 22 13
shovel: L8 l 70 30 40 60; L8 l 66 12 88 34; L8 l 76 22 70 30; B d M30 50 L50 70 L42 82 C30 96 12 96 4 96 C4 88 4 70 18 58 Z
shower: L8 d M14 94 V26 A18 18 0 0 1 50 26; B d M30 44 A20 18 0 0 1 70 44 Z; {';'.join(f'L6 l {34+16*i} {54+j*16} {34+16*i} {60+j*16}' for i in range(3) for j in range(3))}
shower_head: B d M16 46 A34 34 0 0 1 84 46 Z; L8 l 50 4 50 14; {';'.join(f'L6 l {24+17*i} {58+j*16} {24+17*i} {64+j*16}' for i in range(4) for j in range(3))}
shredder: B R 22 6 56 30; K R 6 40 88 22 3; {';'.join(f'K R {20+11*i} 66 6 28' for i in range(6))}; W c 82 51 4
shuffle: L8 l 6 22 20 22 74 78; L8 l 6 78 20 78 38 60; L8 l 52 44 74 22; L8 l 74 10 90 22 74 34 ; L8 l 74 66 90 78 74 90; L8 l 74 22 88 22; L8 l 74 78 88 78
shuffle_disabled: L8 l 6 28 88 28; L8 l 6 72 88 72; L8 l 74 14 90 28 74 42; L8 l 74 58 90 72 74 86
shuffle_variant: @shuffle
shuriken: B p 50 2 62 38 98 50 62 62 50 98 38 62 2 50 38 38; D c 50 50 8
sickle: B d M46 60 C96 60 96 10 40 4 C66 18 68 44 36 48 Z; L11 l 40 56 14 92
sign_caution: B R 4 22 92 28 3; D p 16 24 30 24 18 48 6 48; D p 44 24 58 24 46 48 32 48; D p 72 24 86 24 74 48 60 48; L7 l 22 50 22 94; L7 l 78 50 78 94; L6 l 22 72 78 72
sign_direction: L8 l 50 4 50 96; HB p 14 14 74 14 92 30 74 46 14 46
sign_pole: L8 l 50 50 50 96; B R 16 5 68 48 4
sign_real_estate: L8 l 16 4 16 96; L7 l 4 16 94 16; L5 l 36 18 36 34; L5 l 80 18 80 34; B R 28 34 62 44 3
sign_text: B R 6 6 88 50 4; D6 l 20 22 80 22; D6 l 20 38 60 38; L8 l 50 56 50 96
signature: L7 q 8 76 40 10 52 14 60 26 26 66 34 74 48 70 56 52 62 54 56 72 70 70 92 60; L6 l 6 92 94 92
signature_freehand: L7 q 8 76 40 10 52 14 60 26 26 66 34 74 48 70 56 52 62 54 56 72 70 70 92 60
signature_image: L6 l 6 92 94 92; L7 l 14 58 34 78; L7 l 34 58 14 78; B R 46 14 46 60 3; D p 52 64 64 44 74 56 80 48 86 64
signature_text: L6 l 6 92 94 92; L7 l 14 58 34 78; L7 l 34 58 14 78; L7 l 46 78 90 78; L7 l 10 16 90 16; L7 l 10 34 90 34
silo: B d M10 94 V30 A20 20 0 0 1 50 30 V94 Z; B d M56 94 V46 A18 18 0 0 1 92 46 V94 Z; D5 l 10 46 50 46; D5 l 10 62 50 62; D5 l 10 78 50 78; D5 l 56 62 92 62; D5 l 56 78 92 78
silverware_: L6 l 14 6 14 30; L6 l 25 6 25 30; L6 l 36 6 36 30; B d M10 28 H40 Q40 44 30 48 V94 H20 V48 Q10 44 10 28 Z
silverware: @silverware_fork_knife
silverware_fork: L7 l 36 6 36 34; L7 l 50 6 50 34; L7 l 64 6 64 34; B d M32 30 H68 Q68 48 56 52 V94 H44 V52 Q32 48 32 30 Z
silverware_fork_knife: @silverware_; B d M66 94 V6 C84 8 88 30 88 56 H76 V94 Z
silverware_spoon: B e 50 26 17 21; B R 45 44 10 50 4
silverware_variant: L7 l 26 40 88 96 ; L7 l 74 40 14 96; B e 78 24 13 18 40; L6 l 10 6 26 24; L6 l 20 2 32 20; L6 l 2 14 20 30; K c 28 34 11
silverware_clean: @silverware_fork_knife 40 56 84; K p 84 0 88 12 100 16 88 20 84 32 80 20 68 16 80 12
sim: B d M34 5 H78 Q84 5 84 11 V89 Q84 95 78 95 H22 Q16 95 16 89 V24 Z; D R 30 44 40 38; K c 0 0 0.1
sim_alert: B d M34 5 H78 Q84 5 84 11 V89 Q84 95 78 95 H22 Q16 95 16 89 V24 Z; D R 45 30 10 30; D c 50 74 6
sine_wave: L8 q 4 50 26 10 50 50 74 90 96 50
sitemap: B R 34 4 32 24 3; B R 4 72 26 22 3; B R 37 72 26 22 3; B R 70 72 26 22 3; L6 l 50 28 50 72; L6 l 17 72 17 50 83 50 83 72
skate: B d M22 6 H54 V38 L78 48 Q84 52 84 66 H22 Z; L6 l 32 66 32 82; L6 l 70 66 70 82; L7 d M14 82 H80 Q92 82 94 72
skateboarding: B c 62 12 10; L9 l 56 28 36 46 54 60 46 82; L8 l 56 30 72 44 88 40; L7 l 10 84 88 84; K c 24 94 6; K c 74 94 6
skew_less: L7 p 24 20 92 20 76 80 8 80; L6 l 18 50 84 50
skew_more: L7 p 8 20 76 20 92 80 24 80; L6 l 16 50 84 50
ski: B c 60 12 10; L9 l 54 28 38 48 58 62 46 80; L7 l 54 30 74 48 86 42; L7 l 4 72 78 96; L6 l 74 48 60 92
ski_cross_country: B c 56 12 10; L9 l 52 28 42 52 58 68 54 88; L8 l 44 56 28 86; L7 l 52 32 70 48; L6 l 72 34 80 90; L6 l 32 42 14 88; L7 l 4 94 92 94
ski_water: B c 56 14 10; L9 l 50 30 34 54 56 64 44 84; L8 l 50 32 74 44; L5 l 72 44 98 36; L7 l 14 86 78 92; L6 q 4 98 18 90 32 98 46 106 60 98
skip_forward: B p 6 14 46 50 6 86; B p 44 14 84 50 44 86; B R 84 14 11 72
skip_backward: B p 94 14 54 50 94 86; B p 56 14 16 50 56 86; B R 5 14 11 72
skip_next: B p 16 14 70 50 16 86; B R 72 14 13 72
skip_previous: B p 84 14 30 50 84 86; B R 15 14 13 72
skip_next_circle: B c 50 50 45; D p 32 30 62 50 32 70; D R 62 30 9 40
skip_previous_circle: B c 50 50 45; D p 68 30 38 50 68 70; D R 29 30 9 40
skull_scan: L7 l 5 24 5 6 24 6; L7 l 76 6 95 6 95 24; L7 l 95 76 95 94 76 94; L7 l 24 94 5 94 5 76; @skull 50 50 62
slash_forward: L10 l 70 8 30 92
slash_forward_box: B R 6 6 88 88 8; D9 l 64 24 36 76
sleep: K t 26 74 40 z; K t 52 48 52 Z; K t 80 22 34 z
slope_downhill: B p 6 20 94 90 6 90; L7 l 40 16 84 48; L7 l 84 26 86 50 62 50
slope_uphill: B p 94 20 94 90 6 90; L7 l 14 50 56 18; L7 l 34 16 58 16 56 40
slot_machine: B R 6 12 78 78 7; D R 15 30 60 32; D5 l 35 30 35 62; D5 l 55 30 55 62; L7 l 84 64 94 64 94 28; K c 94 20 8; K t 25 46 20 7; K t 45 46 20 7; K t 65 46 20 7
smart_card: B R 4 16 92 68 6; D R 14 34 24 22 3; D c 70 40 8; D d M56 70 C56 58 64 54 70 54 C76 54 84 58 84 70 Z
smart_card_reader: B R 22 5 56 90 6; D R 32 15 36 16; {';'.join(f'D c {36+14*i} {44+12*j} 4' for i in range(3) for j in range(2))}; D R 30 72 40 7
smog: L7 l 4 72 96 72; L7 l 14 88 86 88; B d M22 58 A17 17 0 0 1 22 26 A25 25 0 0 1 70 22 A19 19 0 0 1 78 58 Z
smoke: L7 d M28 92 C10 90 10 70 26 68 C16 54 32 40 44 46 C44 26 74 26 72 48 C88 46 92 62 80 70; L7 q 48 92 40 78 52 68; L6 q 72 92 66 84 74 78
smoke_detector: B R 6 6 88 88 8; D5 c 50 50 28; D c 50 50 12; D c 78 22 4
smoke_detector_variant: B d M8 14 H92 V28 Q92 50 70 50 H30 Q8 50 8 28 Z; K R 34 54 32 9 3; L6 q 26 70 18 80 26 92; L6 q 50 70 42 80 50 92; L6 q 74 70 66 80 74 92; D6 l 24 30 76 30
smoke_detector_variant_alert: @smoke_detector_variant
smoking: K R 4 74 62 14; K R 70 74 8 14; K R 84 74 8 14; L6 d M74 66 V58 Q74 46 58 46 H50 A14 14 0 0 1 50 16; L6 d M88 66 V52 Q88 32 72 30 Q80 20 72 10
smoking_pipe: B d M4 46 H44 V62 L70 30 H96 V38 H78 L52 80 Q44 92 30 92 H20 Q4 92 4 74 Z; L6 q 20 36 12 26 20 16 28 6; D5 l 6 56 40 56
snowboard: B d M80 4 A14 14 0 0 1 96 20 L20 96 A14 14 0 0 1 4 80 Z; D5 l 58 26 74 42; D5 l 26 58 42 74
snowmobile: B d M20 40 L52 32 L62 44 H80 L92 58 L74 70 H14 Q6 56 20 40 Z; L7 l 62 42 52 20 38 20; K R 6 76 50 13 6; L7 d M62 88 H88 Q98 88 98 78; L6 l 74 70 78 88
snowflake_variant: {';'.join(f'L7 l 50 50 {50+45*math.cos(math.radians(a)):.0f} {50+45*math.sin(math.radians(a)):.0f};L6 l {50+38*math.cos(math.radians(a-24)):.0f} {50+38*math.sin(math.radians(a-24)):.0f} {50+24*math.cos(math.radians(a)):.0f} {50+24*math.sin(math.radians(a)):.0f} {50+38*math.cos(math.radians(a+24)):.0f} {50+38*math.sin(math.radians(a+24)):.0f}' for a in range(30,390,60))}
snowflake_melt: @snowflake 50 38 76; K R 6 86 88 9 3; K d M50 72 C54 78 56 80 56 82 H44 C44 80 46 78 50 72 Z
snowflake_thermometer: @snowflake 34 50 70; @thermometer 78 50 90
snowshoeing: B c 56 12 10; L9 l 52 28 42 52 60 66 56 86; L7 l 52 32 70 46; L6 l 72 32 82 90; L8 l 42 54 30 84; K e 60 92 18 6; K e 26 90 16 6
soccer_field: B R 4 12 92 76 3; D5 l 50 14 50 86; D5 c 50 50 13; D5 l 6 32 20 32 20 68 6 68; D5 l 94 32 80 32 80 68 94 68
social_distance_2_meters: @human_male 16 44 74; @human_male 84 44 74; K t 50 36 34 2m; L6 l 30 92 70 92; L6 l 38 84 28 92 38 100; L6 l 62 84 72 92 62 100
social_distance_6_feet: @human_male 16 44 74; @human_male 84 44 74; K t 50 36 34 6'; L6 l 30 92 70 92; L6 l 38 84 28 92 38 100; L6 l 62 84 72 92 62 100
sofa: B d M16 40 V26 Q16 16 26 16 H74 Q84 16 84 26 V40 Q76 42 76 52 V60 H24 V52 Q24 42 16 40 Z; B d M4 54 Q4 46 11 46 Q18 46 18 54 V66 H82 V54 Q82 46 89 46 Q96 46 96 54 V82 H4 Z; L7 l 16 82 16 92; L7 l 84 82 84 92; D5 l 50 18 50 58
sofa_single: B d M24 40 V22 Q24 12 34 12 H66 Q76 12 76 22 V40 Q68 42 68 52 V60 H32 V52 Q32 42 24 40 Z; B d M10 54 Q10 46 17 46 Q24 46 24 54 V66 H76 V54 Q76 46 83 46 Q90 46 90 54 V82 H10 Z; L7 l 22 82 22 92; L7 l 78 82 78 92
solar_panel: B p 16 20 84 20 96 74 4 74; D5 l 10 46 90 46; D5 l 39 20 34 74; D5 l 61 20 66 74; L7 l 50 74 50 90; L7 l 30 92 70 92
solar_panel_large: B p 16 6 84 6 98 82 2 82; D5 l 13 30 87 30; D5 l 9 56 91 56; D5 l 39 6 34 82; D5 l 61 6 66 82; L7 l 50 82 50 94
solar_power: B c 50 18 0.1; B d M32 26 A18 18 0 0 1 68 26 Z; L6 l 8 24 20 24; L6 l 80 24 92 24; L6 l 18 4 26 12; L6 l 82 4 74 12; B p 18 40 82 40 96 94 4 94; D5 l 12 66 88 66; D5 l 50 40 50 94
solar_power_variant: B c 80 20 14; B p 22 36 78 36 92 84 4 84; D5 l 15 60 84 60; D5 l 50 38 48 82; L6 l 80 0 80 2
soldering_iron: B p 74 4 96 26 66 56 44 34; L7 l 52 48 26 74; K p 28 66 34 72 10 92; L6 q 14 62 6 50 14 40 22 30 14 20
solid: B c 50 50 0.1; L7 p 50 6 90 28 90 72 50 94 10 72 10 28; K p 50 50 88 30 88 70 50 92; L6 l 12 30 50 50 50 92
sort: L8 l 28 10 28 84; L8 l 12 26 28 10 44 26; L8 l 72 16 72 90; L8 l 56 74 72 90 88 74
sort_: L8 l 80 10 80 86; L8 l 66 72 80 88 94 72
sort_ascending: @sort_; L8 l 6 22 34 22; L8 l 6 48 44 48; L8 l 6 74 56 74
sort_descending: @sort_; L8 l 6 22 56 22; L8 l 6 48 44 48; L8 l 6 74 34 74
sort_variant: L9 l 8 24 92 24; L9 l 8 50 66 50; L9 l 8 76 38 76
sort_reverse_variant: L9 l 8 24 38 24; L9 l 8 50 66 50; L9 l 8 76 92 76
sort_alphabetical_variant: K t 26 50 60 A; K t 74 50 60 Z
sort_alphabetical_ascending: @sort_; K t 32 28 44 A; K t 32 72 44 Z
sort_alphabetical_descending: @sort_; K t 32 28 44 Z; K t 32 72 44 A
sort_alphabetical_ascending_variant: L8 l 80 90 80 14; L8 l 66 28 80 12 94 28; K t 32 28 44 A; K t 32 72 44 Z
sort_alphabetical_descending_variant: L8 l 80 90 80 14; L8 l 66 28 80 12 94 28; K t 32 28 44 Z; K t 32 72 44 A
sort_numeric_variant: K t 50 50 50 123
sort_numeric_ascending: @sort_; K t 32 28 44 1; K t 32 72 44 9
sort_numeric_descending: @sort_; K t 32 28 44 9; K t 32 72 44 1
sort_numeric_ascending_variant: L8 l 80 90 80 14; L8 l 66 28 80 12 94 28; K t 32 28 44 1; K t 32 72 44 9
sort_numeric_descending_variant: L8 l 80 90 80 14; L8 l 66 28 80 12 94 28; K t 32 28 44 9; K t 32 72 44 1
sort_bool_ascending: @sort_; L7 R 16 10 32 32 3; K R 16 56 32 32 3; W7 l 23 73 30 80 42 65
sort_bool_descending: @sort_; K R 16 10 32 32 3; W7 l 23 27 30 34 42 19; L7 R 16 56 32 32 3
sort_bool_ascending_variant: @sort_; L8 l 16 14 44 42; L8 l 44 14 16 42; L9 l 12 72 26 86 50 58
sort_bool_descending_variant: @sort_; L9 l 12 28 26 42 50 14; L8 l 16 60 44 88; L8 l 44 60 16 88
sort_calendar_ascending: @sort_; @calendar_blank_ 30 50 62
calendar_blank_: B R 6 14 88 80 6; D5 l 6 36 94 36; K R 22 4 11 18 2; K R 67 4 11 18 2
sort_calendar_descending: L8 l 80 90 80 14; L8 l 66 28 80 12 94 28; @calendar_blank_ 30 50 62
sort_clock_ascending: @sort_; B c 32 50 28; D6 l 32 32 32 52 44 58
sort_clock_descending: L8 l 80 90 80 14; L8 l 66 28 80 12 94 28; B c 32 50 28; D6 l 32 32 32 52 44 58
sort_variant_lock: @sort_variant; @@sg_lock 76 72 48
sort_variant_lock_open: @sort_variant; @@sg_lock_open 76 72 48
soundbar: B R 4 34 92 32 5; D c 18 50 7; D c 82 50 7; D5 l 34 50 66 50; K R 14 68 14 6; K R 72 68 14 6
source_branch: L8 l 28 26 28 74; L8 d M72 32 V40 Q72 56 50 58 Q28 60 28 74; B c 28 16 12; B c 28 84 12; B c 72 20 12
source_commit: L8 l 50 4 50 34; L8 l 50 66 50 96; B c 50 50 18
source_commit_end: L8 l 50 4 50 34; B c 50 50 18
source_commit_start: B c 50 50 18; L8 l 50 66 50 96
source_commit_local: L8 l 50 4 50 14; L8 l 50 22 50 32; B c 50 50 18; L8 l 50 68 50 78; L8 l 50 86 50 96
source_commit_end_local: L8 l 50 4 50 14; L8 l 50 22 50 32; B c 50 50 18
source_commit_next_local: L8 l 50 4 50 32; B c 50 50 18; L8 l 50 68 50 78; L8 l 50 86 50 96
source_commit_start_next_local: B c 50 50 18; L8 l 50 68 50 78; L8 l 50 86 50 96
source_fork: L8 d M22 26 V38 Q22 50 50 50 Q78 50 78 38 V26; L8 l 50 50 50 74; B c 22 16 12; B c 78 16 12; B c 50 84 12
source_merge: L8 l 26 26 26 74; L8 d M26 28 Q30 54 62 56; B c 26 16 12; B c 26 84 12; B c 74 58 12
source_pull: L8 l 22 26 22 74; L8 d M78 74 V38 Q78 22 60 22 H50; L8 l 62 8 48 22 62 36; B c 22 16 12; B c 22 84 12; B c 78 84 12
source_repository: B d M20 5 H86 V82 H26 Q15 82 15 78 V12 Q15 5 20 5 Z; D c 30 20 5; D c 30 34 5; D c 30 48 5; D5 l 16 66 84 66; HK p 30 80 52 80 52 100 41 92 30 100
source_repository_multiple: B d M34 5 H92 V66 H40 Q29 66 29 62 V12 Q29 5 34 5 Z; D c 42 18 4.6; D c 42 32 4.6; D5 l 30 52 90 52; HK p 40 64 58 64 58 82 49 75 40 82; L7 l 10 22 10 90 78 90
soy_sauce: B d M36 14 H60 L68 30 V88 Q68 94 62 94 H32 Q26 94 26 88 V30 Z; K R 40 4 18 9 2; L6 l 62 20 80 26; K c 86 38 5; D R 30 46 34 26
soy_sauce_off: @off_soy_sauce
spa: B d M50 92 C20 88 6 68 4 44 C20 44 32 50 40 58 C38 38 42 20 50 6 C58 20 62 38 60 58 C68 50 80 44 96 44 C94 68 80 88 50 92 Z; D5 l 50 88 42 60; D5 l 50 88 58 60
space_invaders: K p 12 6 24 6 24 18 36 18 36 30 64 30 64 18 76 18 76 6 88 6 88 18 76 18 76 30 88 30 88 42 100 42 100 78 88 78 88 54 82 54 82 78 70 78 70 90 54 90 54 78 70 78 70 66 30 66 30 78 46 78 46 90 30 90 30 78 18 78 18 54 12 54 12 78 0 78 0 42 12 42 12 30 24 30 24 18 12 18; W R 26 40 12 12; W R 62 40 12 12
space_station: B R 38 30 24 40 4; L7 l 22 50 38 50; L7 l 62 50 78 50; B R 4 14 20 72 2; B R 76 14 20 72 2; D5 l 14 14 14 86; D5 l 86 14 86 86; D5 l 4 50 24 50; D5 l 76 50 96 50; L6 l 50 30 50 10; L6 l 50 70 50 90
spade: K d M50 4 C66 26 90 40 90 58 C90 78 64 80 56 66 C56 80 60 90 68 96 H32 C40 90 44 80 44 66 C36 80 10 78 10 58 C10 40 34 26 50 4 Z
speaker: B R 20 4 60 92 6; D c 50 22 8; D c 50 62 20; K c 50 62 9
speaker_wireless: @speaker 34 50 92; L7 a 58 50 18 -45 45; L7 a 58 50 34 -45 45
speaker_bluetooth: @speaker 34 50 92; @bluetooth 82 50 58
speaker_multiple: @speaker 66 44 84; L7 l 14 20 14 92 64 92
spear: B p 96 4 88 34 76 32 66 22 64 10; L7 l 74 26 6 94
speedometer: B d M6 82 A46 46 0 1 1 94 82 Z; D7 l 50 62 76 34; D c 50 64 8; D c 20 58 4; D c 28 38 4; D c 48 28 4
speedometer_medium: B d M6 82 A46 46 0 1 1 94 82 Z; D7 l 50 62 50 26; D c 50 64 8; D c 20 58 4; D c 28 38 4; D c 72 38 4; D c 80 58 4
speedometer_slow: B d M6 82 A46 46 0 1 1 94 82 Z; D7 l 50 62 24 34; D c 50 64 8; D c 52 28 4; D c 72 38 4; D c 80 58 4
spellcheck: K t 34 30 40 abc; L9 l 34 74 52 92 94 48
sphere: B c 50 50 45; D5 q 8 50 50 72 92 50; D5 q 50 8 72 50 50 92
spirit_level: B R 4 32 92 36 4; D R 32 40 36 20 9; K c 50 50 6; D5 l 14 50 22 50; D5 l 78 50 86 50
spoon_sugar: B d M4 44 H56 A26 22 0 0 1 4 44 Z; L8 l 52 48 96 30; K p 20 38 30 22 40 38; B R 34 14 18 18; B R 14 22 16 16
spotlight: B d M10 26 L40 8 L58 40 L28 56 Q14 58 8 46 Q4 34 10 26 Z; L6 l 62 14 94 8; L6 l 68 34 96 46; L6 l 56 54 72 84; L6 l 24 60 24 92; K R 10 90 30 6
spotlight_beam: B d M14 8 L36 4 L44 30 L22 38 Q10 34 14 8 Z; B p 46 36 94 60 40 96 30 46
spray: B R 34 40 44 54 4; B p 44 24 68 24 74 38 38 38; K R 48 10 16 12; K c 32 14 5; K c 18 6 4.6; K c 18 20 4.6; K c 6 14 4
spray_bottle: B d M40 44 H70 Q84 58 84 74 V94 H26 V74 Q26 58 40 44 Z; B d M30 8 H76 V22 H66 V40 H44 V26 H30 Z; L6 l 32 24 24 38; L5 l 20 8 8 4; L5 l 20 16 6 16; L5 l 20 24 8 28
sprinkler: B p 38 40 62 40 66 94 34 94; K R 32 26 36 12 3; L6 q 28 26 18 12 4 22; L6 q 72 26 82 12 96 22; L6 q 36 18 28 2 14 4; L6 q 64 18 72 2 86 4
sprinkler_variant: K R 40 4 20 16; B R 28 22 44 14 3; {';'.join(f'L6 l {x} {y} {x2} {y2}' for x,y,x2,y2 in((50,44,50,54),(50,64,50,74),(50,84,50,94),(34,44,28,54),(24,62,18,72),(14,80,8,90),(66,44,72,54),(76,62,82,72),(86,80,92,90)))}
sprinkler_fire: K R 40 4 20 14; B R 26 20 48 10 3; L6 l 30 38 22 50; L6 l 50 38 50 48; L6 l 70 38 78 50; @fire 50 74 48
sprout: B d M46 94 V62 C22 66 8 48 6 26 C30 24 46 36 50 52 C54 28 70 12 94 12 C96 38 80 58 56 58 V94 Z
square: B R 8 8 84 84 4
square_edit_outline: L7 l 46 14 12 14 12 90 88 90 88 56; B p 74 4 94 24 58 60 36 66 40 42
square_medium: K R 28 28 44 44 2
square_small: K R 38 38 24 24 2
square_wave: L8 l 4 50 4 22 36 22 36 78 68 78 68 22 96 22 96 50
square_rounded: B R 6 6 88 88 24
square_rounded_badge: B R 6 16 76 76 20; HK c 82 18 15
square_circle: B R 6 6 88 88 8; D c 50 50 27
square_opacity: L7 R 8 8 84 84; {';'.join(f'K R {x} {y} 12 12' for x,y in((48,8),(60,20),(72,32),(48,32),(60,44),(72,56),(48,56),(60,68),(72,80),(48,80),(72,8)))}
squeegee: B R 6 8 88 14 3; B p 30 22 70 22 58 42 42 42; B R 42 44 16 50 6
ssh: B R 4 14 92 72 6; D t 50 50 39 SSH
stadium: B d M4 34 C4 18 96 18 96 34 V64 C96 82 4 82 4 64 Z; D e 50 40 30 9; K e 50 40 18 4; L6 l 16 20 16 6 28 10; L6 l 84 20 84 6 96 10
stadium_variant: B d M4 40 C4 20 96 20 96 40 V60 C96 80 62 80 62 80 V68 H38 V80 C38 80 4 80 4 60 Z; D e 50 40 30 8; L6 l 50 24 50 6 66 10
stairs: L9 l 6 92 6 74 28 74 28 54 50 54 50 34 72 34 72 14 94 14
stairs_up: @stairs 56 60 82; L7 l 26 46 26 8; L7 l 12 22 26 6 40 22
stairs_down: @stairs 56 60 82; L7 l 26 6 26 42; L7 l 12 30 26 46 40 30
stairs_box: B R 6 6 88 88 8; D7 l 20 76 20 66 36 66 36 54 52 54 52 42 66 42 66 30 82 30
stamper: B d M34 24 A16 16 0 1 1 66 24 C66 36 60 40 62 50 H80 Q90 50 90 60 V72 H10 V60 Q10 50 20 50 H38 C40 40 34 36 34 24 Z; K R 14 82 72 11 2
standard_definition: B R 5 12 90 76 7; D t 50 50 46 SD
star: {STAR}
star_half: K p 50 4 50 75 20 94 29 60 2 38 37 36
star_half_full: L6 p 50 4 63 36 98 38 71 60 80 94 50 75 20 94 29 60 2 38 37 36; K p 50 4 50 75 20 94 29 60 2 38 37 36
star_circle: B c 50 50 45; D p 50 18 58 40 81 40 63 54 69 77 50 64 31 77 37 54 19 40 42 40
star_box: B R 6 6 88 88 8; D p 50 18 58 40 81 40 63 54 69 77 50 64 31 77 37 54 19 40 42 40
star_box_multiple: B R 26 5 69 69 7; D p 60 14 66 32 84 32 70 43 75 61 60 50 45 61 50 43 36 32 54 32; L7 l 8 26 8 92 74 92
star_face: {STAR}; D c 40 48 5; D c 60 48 5; D6 q 38 60 50 68 62 60
star_four_points: B p 50 2 62 38 98 50 62 62 50 98 38 62 2 50 38 38
star_three_points: B p 50 6 60 46 94 86 50 70 6 86 40 46
star_shooting: @star 64 38 74; L7 l 32 60 4 88; L7 l 44 74 26 92; L7 l 24 50 8 66
state_machine: L6 c 22 26 14; L6 c 78 26 14; L6 c 50 78 14; L6 l 36 26 60 26; L6 l 54 18 64 26 54 34; L6 l 72 38 58 64; L6 l 42 64 28 38
steering: B c 50 50 46; D d M12 44 A38 36 0 0 1 88 44 Q50 34 12 44 Z; D d M14 60 L38 58 L44 87 A38 38 0 0 1 14 60 Z; D d M86 60 L62 58 L56 87 A38 38 0 0 0 86 60 Z
step_forward: B R 14 14 13 72; B p 40 14 88 50 40 86
step_backward: B R 73 14 13 72; B p 60 14 12 50 60 86
step_forward_2: B R 8 14 11 72; B R 28 14 11 72; B p 50 14 94 50 50 86
step_backward_2: B R 81 14 11 72; B R 61 14 11 72; B p 50 14 6 50 50 86
stethoscope: L7 d M24 8 H14 V34 A20 20 0 0 0 54 34 V8 H44; L7 d M34 54 V68 A22 22 0 0 0 78 68 V54; B c 78 44 11
sticker: B d M12 6 H88 Q94 6 94 12 V60 L60 94 H12 Q6 94 6 88 V12 Q6 6 12 6 Z; D5 d M60 92 V68 Q60 60 68 60 H92
sticker_circle_outline: L7 d M92 52 A42 42 0 1 0 52 92 L92 52 Z; L6 d M52 90 Q50 52 90 52
sticker_emoji: B d M12 6 H88 Q94 6 94 12 V60 L60 94 H12 Q6 94 6 88 V12 Q6 6 12 6 Z; D5 d M60 92 V68 Q60 60 68 60 H92; D c 34 32 6; D c 64 32 6; D6 q 28 48 42 60 56 52
sticker_text: B d M12 6 H88 Q94 6 94 12 V60 L60 94 H12 Q6 94 6 88 V12 Q6 6 12 6 Z; D5 d M60 92 V68 Q60 60 68 60 H92; D6 l 22 26 78 26; D6 l 22 44 78 44; D6 l 22 62 46 62
stomach: B d M44 4 H56 V20 C74 14 94 24 94 48 C94 74 70 90 46 84 C34 82 30 88 30 96 H16 C14 78 26 68 40 68 C54 68 58 58 52 50 C44 44 44 30 44 4 Z
stool: B d M20 8 H80 Q86 8 86 16 V24 H14 V16 Q14 8 20 8 Z; L8 l 28 24 18 94; L8 l 72 24 82 94; L6 l 24 60 76 60
stop: B R 14 14 72 72 3
stop_circle: B c 50 50 45; D R 32 32 36 36
storage_tank: B d M14 20 Q50 0 86 20 V94 H14 Z; D5 l 14 38 86 38; D5 l 14 56 86 56; D5 l 14 74 86 74
store: K R 10 8 80 9 2; B p 12 20 88 20 96 44 96 54 4 54 4 44; B d M10 56 H90 V92 H10 Z; D R 20 64 32 20; D R 64 64 16 28
store_24_hour: B d M8 30 H30 V10 H70 V30 H92 V94 H8 Z; D t 50 58 36 24; D5 l 44 16 56 16
storefront: B d M14 6 H86 L96 32 Q94 44 84 44 Q76 44 73 36 Q70 44 61 44 Q53 44 50 36 Q47 44 39 44 Q30 44 27 36 Q24 44 16 44 Q6 44 4 32 Z; B d M12 50 H88 V94 H12 Z; D R 24 60 30 34; D R 62 60 16 18
stove: B R 10 5 80 90 6; D5 l 10 28 90 28; D c 24 16 4.600; D c 38 16 4.600; D c 62 16 4.600; D c 76 16 4.600; D R 22 40 56 40; K R 30 46 40 6
strategy: L7 c 22 78 14; L7 l 10 14 32 36; L7 l 32 14 10 36; L7 d M34 66 C60 56 44 34 62 20 L84 14; K p 96 10 80 26 76 4; L7 l 66 66 88 88; L7 l 88 66 66 88
stretch_to_page: B R 6 6 88 88 6; D7 l 26 26 40 40; D7 l 74 26 60 40; D7 l 26 74 40 60; D7 l 74 74 60 60; D p 18 18 38 20 20 38; D p 82 18 62 20 80 38; D p 18 82 38 80 20 62; D p 82 82 62 80 80 62
string_lights: L6 q 4 20 50 44 96 20; B d M14 34 H26 Q30 44 20 58 Q10 44 14 34 Z; B d M44 42 H56 Q60 54 50 68 Q40 54 44 42 Z; B d M74 34 H86 Q90 44 80 58 Q70 44 74 34 Z
subdirectory_arrow_right: L9 l 14 10 14 62 82 62; L9 l 64 40 86 62 64 84
subdirectory_arrow_left: L9 l 86 10 86 62 18 62; L9 l 36 40 14 62 36 84
submarine: B d M4 62 A24 20 0 0 1 28 42 H40 V22 H58 V42 H74 A20 20 0 0 1 74 82 H28 A24 20 0 0 1 4 62 Z; L7 l 50 22 50 8 62 8; L7 l 97 44 97 80; D c 30 62 6; D c 48 62 6; D c 66 62 6
subtitles: B R 5 14 90 72 7; D6 l 16 52 30 52; D6 l 42 52 84 52; D6 l 16 70 58 70; D6 l 70 70 84 70
subway: B d M20 16 Q20 6 34 6 H66 Q80 6 80 16 V66 Q80 78 68 78 H32 Q20 78 20 66 Z; D R 28 20 18 24; D R 54 20 18 24; D c 34 62 6; D c 66 62 6; L7 l 32 80 20 94; L7 l 68 80 80 94
subway_variant: @subway
subway_alert_variant: @subway 42 50 94; K R 86 16 10 44 2; K c 91 74 6
summit: B p 4 92 40 34 58 60 68 48 96 92; L6 l 40 34 40 4; B p 40 4 64 12 40 20; D p 40 38 50 54 40 60 32 54
sun_snowflake: L6 l 50 2 50 98; @sun_half_; @snowflake_half_
sun_half_: K d M44 28 A22 22 0 0 0 44 72 Z; L6 l 44 6 44 16; L6 l 44 84 44 94; L6 l 4 50 14 50; L6 l 12 18 20 26; L6 l 12 82 20 74
snowflake_half_: L6 l 56 50 98 50; L6 l 56 40 84 12; L6 l 56 60 84 88; L5 l 74 40 86 50 74 60; L5 l 66 14 68 28 82 30; L5 l 66 86 68 72 82 70
sun_snowflake_variant: @sun_snowflake
sun_thermometer: @sun 38 50 80; @@thermometer 80 50 88
swap_horizontal: L8 l 24 32 92 32; L8 l 76 16 92 32 76 48; L8 l 76 68 8 68; L8 l 24 52 8 68 24 84
swap_horizontal_bold: K p 60 8 94 34 60 60 60 44 30 44 30 24 60 24; K p 40 40 6 66 40 92 40 76 70 76 70 56 40 56
swap_horizontal_variant: L9 l 14 40 86 40 60 14; L9 l 86 62 14 62 40 88
swap_horizontal_circle: B c 50 50 45; D6 l 30 40 72 40; D6 l 60 26 74 40 60 54 ; D6 l 70 64 28 64; D6 l 40 52 26 64 40 78
swap_vertical: L8 l 32 76 32 8; L8 l 16 24 32 8 48 24; L8 l 68 24 68 92; L8 l 52 76 68 92 84 76
swap_vertical_bold: K p 8 40 34 6 60 40 44 40 44 70 24 70 24 40; K p 40 60 66 94 92 60 76 60 76 30 56 30 56 60
swap_vertical_variant: L9 l 40 14 40 86 14 60; L9 l 62 86 62 14 88 40
swap_vertical_circle: B c 50 50 45; D6 l 38 70 38 28; D6 l 24 40 38 26 52 40; D6 l 62 30 62 72; D6 l 48 60 62 74 76 60
switch: B R 6 26 88 42 5; {';'.join(f'D R {16+18*i} 40 10 12' for i in range(4))}; L7 l 50 68 50 84; L7 l 14 88 86 88
symbol: L7 l 50 6 50 94; K t 26 30 34 @; K t 74 30 34 &; K t 26 72 34 %; K t 74 72 34 #
sync: L9 a 50 50 36 20 160; L9 a 50 50 36 200 340; K p 4 24 36 30 12 52; K p 96 76 64 70 88 48
sync_circle: B c 50 50 45; D7 a 50 50 24 20 160; D7 a 50 50 24 200 340; D p 20 28 42 32 26 50; D p 80 72 58 68 74 50
sync_alert: @sync; K R 45 32 10 22; K c 50 65 5.6
''')
