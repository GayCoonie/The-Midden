"""obj5.py - things, T to Z"""
from obj4 import *
TAG='B p 6 8 50 6 95 52 52 95 6 50; D c 25 26 7'
TAGC='B p 6 8 50 6 95 52 52 95 6 50'
TV='B R 4 12 92 64 6; K R 32 80 36 9 2'
TIM='L8 c 50 58 36; L8 l 36 5 64 5; L8 l 82 20 89 27'
TIMB='B c 50 58 40; K R 34 3 32 9 2; K p 82 16 92 26 87 32 77 22'
TOOL='B d M12 6 H88 Q94 6 94 12 V70 Q94 76 88 76 H64 L50 94 L36 76 H12 Q6 76 6 70 V12 Q6 6 12 6 Z'
THM='B d M36 16 A14 14 0 0 1 64 16 V56 A24 24 0 1 1 36 56 Z; D c 50 74 13; D6 l 50 30 50 70'
TRK='B R 2 18 60 54 3; B d M64 34 H82 L97 54 V72 H64 Z; HB c 24 76 12; HB c 76 76 12; D c 24 76 4.6; D c 76 76 4.6'
TREE='B d M46 60 C24 60 10 48 10 34 C10 18 24 6 40 10 C52 0 72 6 72 22 C86 24 92 34 88 46 C84 58 70 60 58 60 V94 H46 Z'
UMB='B d M4 48 A46 44 0 0 1 96 48 Q88 40 80 48 Q72 40 64 48 Q57 40 50 48 Q43 40 36 48 Q28 40 20 48 Q12 40 4 48 Z; L7 d M50 48 V80 A10 10 0 0 1 30 80'
VOL='B p 4 34 24 34 48 10 48 90 24 66 4 66'
VID='B R 5 22 64 56 7; B p 72 42 95 26 95 74 72 58'
VP=lambda x,y,s=14: f'B R {x-s/2:g} {y-s/2:g} {s} {s} 2'
WAL='B d M10 16 H80 Q86 16 86 22 V32 H90 Q95 32 95 37 V82 Q95 88 89 88 H12 Q5 88 5 80 V24 Q5 16 10 16 Z'
WASH='B R 12 5 76 90 6; D5 l 12 24 88 24; D c 26 14 4.600; D c 40 14 4.600'
WEB='L6 c 50 50 43; L5 l 50 7 50 93; L5 e 50 50 20 43; L5 l 12 32 88 32; L5 l 12 68 88 68'
WAT='B d M50 4 C70 32 84 46 84 64 A34 31 0 0 1 16 64 C16 46 30 32 50 4 Z'
WIN='L7 R 6 8 88 84 4; L7 l 50 8 50 92'
add(f'''
tab: L7 R 5 14 90 72 4; K R 46 14 49 24
tab_unselected: {';'.join(f'K R {5+20*i} {y} 11 8' for i in range(5) for y in (14,79))}; {';'.join(f'K R {x} {y} 8 11' for x in (5,88) for y in (30,48,63))}; K R 46 14 49 22
tablet: B R 4 14 92 72 7; D R 17 23 66 54; D c 90 50 3
tablet_android: B R 18 4 64 92 7; D R 26 14 48 64; D5 l 42 87 58 87
tablet_cellphone: B R 4 8 66 56 5; D R 12 16 50 40; HB R 60 34 34 60 5; D5 l 62 82 92 82
tablet_dashboard: B R 4 14 92 72 7; D R 14 24 34 22; D R 14 54 34 22; D R 56 24 30 14; D R 56 46 30 30
tag: {TAG}
tag_faces: B p 34 14 94 14 94 86 34 86 4 50; D c 48 40 5; D c 74 40 5; D6 q 44 58 61 72 78 58
tag_multiple: B p 4 14 40 12 78 50 42 88 4 50; D c 20 28 6; L8 l 54 12 94 52 60 88
tag_text: {TAG}; D6 l 36 54 52 38; D6 l 48 66 64 50
tag_heart: {TAG}; @?sg_heart 54 54 44
tag_arrow_up: {TAG}; @@arrow_up_bold 76 74 44
tag_arrow_down: {TAG}; @@arrow_down_bold 76 74 44
tag_arrow_left: {TAG}; @@arrow_left_bold 76 74 44
tag_arrow_right: {TAG}; @@arrow_right_bold 76 74 44
tally_mark_1: L9 l 50 14 50 86
tally_mark_2: L9 l 38 14 38 86; L9 l 62 14 62 86
tally_mark_3: L9 l 26 14 26 86; L9 l 50 14 50 86; L9 l 74 14 74 86
tally_mark_4: L9 l 17 14 17 86; L9 l 39 14 39 86; L9 l 61 14 61 86; L9 l 83 14 83 86
tally_mark_5: L9 l 20 14 20 86; L9 l 40 14 40 86; L9 l 60 14 60 86; L9 l 80 14 80 86; L9 l 4 70 96 30
tangram: L6 R 6 6 88 88; L6 l 6 94 94 6; L6 l 6 6 50 50; L6 l 50 94 94 50; L6 l 72 72 50 50; L6 l 28 28 28 72 50 50
tank: B d M20 48 L30 32 H60 L68 40 H98 V48 H70 L74 54 H20 Z; B d M12 58 H86 A14 14 0 0 1 86 86 H14 A14 14 0 0 1 12 58 Z; D c 22 72 5; D c 40 72 5; D c 58 72 5; D c 76 72 5
tanker_truck: B d M4 34 Q4 24 14 24 H52 Q62 24 62 34 V60 Q62 70 52 70 H14 Q4 70 4 60 Z; B d M66 36 H82 L97 54 V72 H66 Z; HB c 22 78 11; HB c 78 78 11; D5 l 20 26 20 66; D5 l 42 26 42 66
tape_drive: B R 5 14 90 72 6; D R 16 26 68 34; K c 34 43 9; K c 66 43 9; D5 l 20 74 60 74; D c 78 74 4
tape_measure: B d M8 60 V34 Q8 8 34 8 Q60 8 60 34 V70 H20 Q8 70 8 60 Z; D c 34 34 11; B R 60 56 36 14; L6 l 92 70 92 84; D5 l 72 58 72 64; D5 l 82 58 82 64
target: L7 c 50 50 30; L8 l 50 4 50 34; L8 l 50 66 50 96; L8 l 4 50 34 50; L8 l 66 50 96 50
target_variant: L7 c 50 50 36; L6 c 50 50 19; K c 50 50 7; L7 l 50 4 50 14; L7 l 50 86 50 96; L7 l 4 50 14 50; L7 l 86 50 96 50
target_account: L7 l 6 26 6 6 26 6; L7 l 74 6 94 6 94 26; L7 l 94 74 94 94 74 94; L7 l 26 94 6 94 6 74; B c 50 36 13; B d M26 78 C26 62 40 56 50 56 C60 56 74 62 74 78 Z
tea: B d M8 14 H76 V58 Q76 74 60 74 H24 Q8 74 8 58 Z; L8 d M76 22 H84 A12 12 0 0 1 84 48 H76; K R 4 82 78 10 2; D5 l 38 16 38 34; D R 30 34 16 20
telescope: B p 8 54 70 14 84 36 20 74; B p 74 8 86 2 98 24 88 32; L7 l 46 60 26 94; L7 l 50 58 72 94; K c 48 58 6; D5 l 34 40 46 58
television: {TV}
television_classic: B R 4 28 92 62 6; L7 l 28 6 50 26 72 6; D R 14 38 52 42 5; D c 81 46 5; D c 81 62 5
television_guide: {TV}; D6 l 16 30 40 30; D6 l 16 44 40 44; D6 l 16 58 40 58; D R 52 28 32 32
television_box: B R 4 14 92 72 6; D R 14 24 58 52; D c 84 32 4.600; D c 84 48 4.600
television_play: {TV}; D p 40 26 66 44 40 62
television_pause: {TV}; D R 34 28 11 32; D R 55 28 11 32
television_stop: {TV}; D R 35 29 30 30
television_shimmer: {TV}; D p 42 22 47 37 62 42 47 47 42 62 37 47 22 42 37 37; D p 72 40 75 49 84 52 75 55 72 64 69 55 60 52 69 49
television_ambient_light: B R 14 26 72 48 5; {';'.join(f'L6 l {20+20*i} 4 {20+20*i} 14' for i in range(4))}; L6 l 0 34 7 36; L6 l 100 34 93 36; L6 l 0 56 7 56; L6 l 100 56 93 56; K R 34 78 32 9 2
temperature_celsius: L7 c 18 24 11; K t 66 52 70 C
temperature_fahrenheit: L7 c 18 24 11; K t 66 52 70 F
temperature_kelvin: K t 50 52 76 K
test_tube: B d M30 8 H70 V74 A20 20 0 0 1 30 74 Z; K R 24 4 52 9 2; D R 38 22 24 22
test_tube_empty: L7 d M32 10 V74 A18 18 0 0 0 68 74 V10; K R 22 4 56 9 2
text: L8 l 8 18 92 18; L8 l 8 39 92 39; L8 l 8 60 92 60; L8 l 8 81 60 81
text_short: L9 l 8 38 92 38; L9 l 8 62 60 62
text_long: L8 l 8 18 92 18; L8 l 8 39 92 39; L8 l 8 60 92 60; L8 l 8 81 60 81
text_shadow: K R 8 12 50 11; K R 28 12 11 60; L6 l 66 34 92 34; L6 l 82 34 82 90; L6 l 48 40 48 60
text_recognition: L7 l 5 24 5 6 24 6; L7 l 76 6 95 6 95 24; L7 l 95 76 95 94 76 94; L7 l 24 94 5 94 5 76; K R 24 28 52 11; K R 44 28 12 48
text_to_speech: B R 34 8 24 46 12; L7 d M22 38 A24 24 0 0 0 70 38; L7 l 46 62 46 78; K R 30 78 32 7; L7 l 78 88 94 88; L7 l 78 72 94 72
text_search: L8 l 6 20 70 20; L8 l 6 44 40 44; L8 l 6 68 34 68; HL7 c 62 60 19; HL9 l 76 74 92 90
text_account: L8 l 6 18 94 18; L8 l 6 38 50 38; L8 l 6 58 40 58; L8 l 6 78 40 78; HB c 72 50 13; HB d M48 92 V86 C48 74 60 68 72 68 C84 68 96 74 96 86 V92 Z
texture: L7 l 8 34 34 8; L7 l 8 64 64 8; L7 l 8 92 92 8; L7 l 36 92 92 36; L7 l 66 92 92 66
texture_box: L7 R 6 6 88 88 5; L6 l 10 40 40 10; L6 l 10 66 66 10; L6 l 10 90 90 10; L6 l 34 90 90 34; L6 l 60 90 90 60
theme_light_dark: B p 40 14 53 26 70 28 68 44 78 56 66 66 64 82 48 80 36 92 26 78 10 74 14 58 6 44 20 36 24 20; HB d M62 6 A34 34 0 0 1 78 70 A38 38 0 0 0 62 6 Z
thermometer: {THM}
thermometer_lines: @thermometer 40 50 96; L6 l 66 18 88 18; L6 l 66 32 82 32; L6 l 66 46 88 46
thermometer_high: @thermometer 40 50 96; L7 l 84 48 84 12; L7 l 72 24 84 10 96 24
thermometer_low: @thermometer 40 50 96; L7 l 84 10 84 46; L7 l 72 34 84 48 96 34
thermometer_water: @thermometer 38 50 96; B d M82 10 C90 24 96 30 96 38 A14 13 0 0 1 68 38 C68 30 74 24 82 10 Z
thermometer_bluetooth: @thermometer 36 50 96; @bluetooth 80 34 56
thermometer_probe_: @thermometer
thermostat: B c 50 50 45; D c 50 50 29; K t 50 50 28 72
thermostat_box: B R 6 6 88 88 8; D c 50 50 31; K t 50 50 28 72
thought_bubble: B d M30 72 C10 72 4 58 10 46 C2 30 16 16 32 20 C42 4 66 4 72 18 C90 16 100 32 92 46 C98 62 84 74 68 70 C58 80 40 80 30 72 Z; B c 22 84 7; B c 10 95 5
thumb_up: B R 4 42 18 52 3; B d M28 44 L48 6 Q60 6 60 20 L56 38 H86 Q96 40 94 52 L86 86 Q84 94 74 94 H36 Q28 94 28 86 Z
thumb_down: @thumb_up 50 50 100 180
thumbs_up_down: @thumb_up 30 32 58; @thumb_down 70 68 58
ticket: B d M8 20 H92 Q96 20 96 24 V40 A10 10 0 0 0 96 60 V76 Q96 80 92 80 H8 Q4 80 4 76 V60 A10 10 0 0 0 4 40 V24 Q4 20 8 20 Z
ticket_confirmation: @ticket; D7 l 50 26 50 36; D7 l 50 45 50 55; D7 l 50 64 50 74
ticket_percent: @ticket; D7 l 66 34 34 66; D c 38 38 6; D c 62 62 6
ticket_account: @ticket; D c 50 40 9; D d M32 70 C32 58 42 54 50 54 C58 54 68 58 68 70 Z
tilde: L10 q 8 58 22 40 36 42 50 50 64 58 78 60 92 42
timelapse: L7 c 50 50 43; K d M50 50 V22 A28 28 0 1 1 30 70 Z
timeline: L7 l 10 70 34 42 58 60 88 26; B c 10 70 9; B c 34 42 9; B c 58 60 9; B c 88 26 9
timeline_: L7 l 18 4 18 96; HB c 18 50 13
timeline_text: @timeline_; B p 34 18 94 18 94 82 34 82 34 60 24 50 34 40; D6 l 46 36 82 36; D6 l 46 50 82 50; D6 l 46 64 68 64
{chr(10).join(f"timeline_{n}: @timeline_; B p 34 18 94 18 94 82 34 82 34 60 24 50 34 40; {t}" for n,t in dict(alert='D R 59 28 10 28; D c 64 68 5.600',plus='D8 l 64 32 64 68; D8 l 46 50 82 50',minus='D8 l 46 50 82 50',remove='D8 l 50 36 78 64; D8 l 78 36 50 64',check='D8 l 47 50 60 63 82 38',help='D t 64 50 44 ?',clock='D6 l 64 32 64 52 76 60').items())}
timer: {TIM}; L8 l 50 36 50 60
timer_outline: {TIM}; L8 l 50 36 50 60
timer_3: K t 50 50 60 3s
timer_10: K t 50 50 60 10
{chr(10).join(f"timer_{n}: {TIMB}; {t}" for n,t in dict(alert='D R 45 34 10 28; D c 50 74 5.600',cancel='D8 l 30 58 70 58',check='D8 l 32 58 45 71 68 44',minus='D8 l 32 58 68 58',plus='D8 l 50 40 50 76; D8 l 32 58 68 58',remove='D8 l 36 44 64 72; D8 l 64 44 36 72',pause='D R 36 42 10 32; D R 54 42 10 32',play='D p 40 40 66 58 40 76',stop='D R 37 45 26 26',star='@?sg_star 50 58 56',music='@?music_note 50 58 48',marker='D d M50 34 A14 14 0 0 1 64 48 C64 60 54 68 50 78 C46 68 36 60 36 48 A14 14 0 0 1 50 34 Z; K c 50 48 5',edit='@@sg_edit 74 72 50',lock='@@sg_lock 76 76 44',lock_open='@@sg_lock_open 76 76 44',refresh='D7 a 50 58 20 -20 240; D p 74 30 74 54 50 54',sync='D7 a 50 58 20 20 170; D7 a 50 58 20 200 350',cog='@@sg_cog 76 76 46',settings='@@sg_cog 76 76 46').items())}
timer_sand: B p 20 6 80 6 80 24 58 50 80 76 80 94 20 94 20 76 42 50 20 24; D p 32 14 68 14 68 22 32 22; D p 50 58 66 80 34 80
timer_sand_full: B p 20 6 80 6 80 24 58 50 80 76 80 94 20 94 20 76 42 50 20 24
timer_sand_empty: L7 p 20 8 80 8 80 24 58 50 80 76 80 92 20 92 20 76 42 50 20 24
timer_sand_complete: L7 p 20 8 80 8 80 24 58 50 80 76 80 92 20 92 20 76 42 50 20 24; K p 28 90 28 80 50 64 72 80 72 90
timer_sand_paused: L7 p 14 8 66 8 66 24 48 50 66 76 66 92 14 92 14 76 32 50 14 24; L8 l 78 34 78 66; L8 l 94 34 94 66
timetable: B R 4 8 72 66 5; D5 l 6 26 74 26; {';'.join(f'D R {14+16*i} {34+14*j} 9 7' for i in range(3) for j in range(2))}; HB c 72 72 24; D6 l 72 56 72 74 84 78
tire: L6 c 50 50 45; L6 c 50 50 27; {';'.join(f'L6 l {50+27*math.cos(math.radians(a)):.0f} {50+27*math.sin(math.radians(a)):.0f} {50+44*math.cos(math.radians(a+12)):.0f} {50+44*math.sin(math.radians(a+12)):.0f}' for a in range(0,360,30))}; K c 50 50 8
toaster: B d M14 82 V44 Q14 32 28 32 H72 Q86 32 86 44 V82 Z; B p 28 10 72 10 72 30 28 30; K R 4 50 9 10; K R 18 84 12 7; K R 70 84 12 7; D c 72 62 5; D5 l 26 48 74 48
toaster_oven: B R 4 18 92 62 5; D R 13 28 52 34; K R 18 42 42 5; D c 80 34 5; D c 80 50 5; K R 12 80 14 7; K R 74 80 14 7
toaster_off: @off_toaster
toggle_switch: B R 2 26 96 48 24; D c 74 50 15
toggle_switch_off: B R 2 26 96 48 24; D c 26 50 15
toggle_switch_variant: B R 22 5 56 90 28; D c 50 32 18
toggle_switch_variant_off: B R 22 5 56 90 28; D c 50 68 18
toilet: B d M14 6 H40 V46 H86 C86 66 74 74 66 76 L70 94 H30 V72 C18 66 14 54 14 40 Z; D5 l 20 46 80 46; D5 l 28 16 28 24
toolbox: B R 4 32 92 56 5; L8 d M34 32 V16 H66 V32; D5 l 6 56 94 56; D R 24 50 10 14; D R 66 50 10 14
tools: @wrench 50 50 92; HL9 l 14 14 58 58; HB p 58 48 94 84 84 94 48 58
tooltip: {TOOL}
tooltip_text: {TOOL}; D6 l 20 24 80 24; D6 l 20 40 80 40; D6 l 20 56 60 56
tooltip_image: {TOOL}; D p 18 62 38 34 50 50 60 40 82 62; D c 68 24 6
tooltip_account: {TOOL}; D c 50 26 10; D d M28 62 C28 46 42 42 50 42 C58 42 72 46 72 62 Z
tooltip_edit: {TOOL}; D p 28 60 28 48 60 16 72 28 40 60
tooltip_plus: {TOOL}; D8 l 50 20 50 62; D8 l 29 41 71 41
tooltip_minus: {TOOL}; D8 l 29 41 71 41
tooltip_remove: {TOOL}; D8 l 34 25 66 57; D8 l 66 25 34 57
tooltip_check: {TOOL}; D8 l 30 42 44 56 70 28
tooltip_cellphone: B d M34 6 H90 Q95 6 95 12 V54 Q95 60 90 60 H60 L48 74 V60 H34 Q28 60 28 54 V12 Q28 6 34 6 Z; HB R 6 34 36 60 5; D5 l 8 80 40 80
tooth: B d M50 14 C62 4 88 2 90 28 C92 50 80 60 78 80 C76 98 64 98 62 82 C60 68 56 62 50 62 C44 62 40 68 38 82 C36 98 24 98 22 80 C20 60 8 50 10 28 C12 2 38 4 50 14 Z
toothbrush: L8 l 4 84 74 40; B R 66 24 0.1 0.1; B p 66 38 88 22 96 34 74 50; {';'.join(f'L5 l {66+6*i} {36-4.4*i:.0f} {58+6*i} {24-4.4*i:.0f}' for i in range(5))}
toothbrush_electric: B R 30 38 26 56 8; L8 l 43 38 43 16; B R 36 5 34 14 3; D c 43 54 5; L5 l 74 4 74 20; L5 l 82 4 82 20
toothbrush_paste: B p 14 6 40 6 46 74 8 74; B R 18 76 18 14 2; L8 l 74 96 74 40; B R 66 8 14 32 3; D5 l 14 24 40 24
toslink: B d M20 14 H80 V72 L66 86 H34 L20 72 Z; D c 50 46 14; K c 50 46 6; K R 34 88 32 8
tournament: L7 l 6 14 34 14 34 40 6 40; L7 l 6 60 34 60 34 86 6 86; L7 l 34 27 62 27 62 73 34 73; L7 l 62 50 94 50
tow_truck: B p 4 58 44 58 44 30 66 30 84 50 96 54 96 74 4 74; D p 52 38 62 38 74 50 52 50; L7 l 40 58 10 22 10 38; HB c 24 78 12; HB c 76 78 12
tower_beach: B p 22 22 50 4 78 22; B R 28 26 44 26; D5 l 30 38 70 38; L7 l 34 52 18 96; L7 l 66 52 82 96; L6 l 30 66 72 84; L6 l 70 66 28 84
tower_fire: B p 22 22 50 4 78 22; B R 28 26 44 22; L7 l 34 48 22 96; L7 l 66 48 78 96; L6 l 30 62 74 78; L6 l 70 62 26 78; D R 40 32 20 10
town_hall: B p 50 4 74 22 74 34 94 40 94 94 6 94 6 40 26 34 26 22; D c 50 28 6; D R 16 52 10 14; D R 74 52 10 14; D R 34 46 9 12; D R 57 46 9 12; D R 42 68 16 26
toy_brick: B R 6 30 88 60 4; K R 18 16 22 16 2; K R 60 16 22 16 2
track_light: K R 4 8 92 9; L7 l 34 16 34 30; B p 14 34 48 28 58 60 20 68; L6 l 64 30 82 26; L6 l 70 50 88 50; L6 l 60 74 72 88; L6 l 34 76 34 92
trackpad: B R 6 12 88 76 6; D5 l 8 66 92 66; D5 l 50 68 50 86
tractor: B d M14 42 H40 V14 H70 L74 42 H92 V64 H14 Z; D p 48 22 64 22 67 42 48 42; HB c 30 66 24; D c 30 66 9; HB c 82 76 14; D c 82 76 5; L6 l 84 42 84 22
tractor_variant: B d M6 40 H44 L48 14 H78 V44 H86 V62 H6 Z; D p 54 22 70 22 70 42 52 42; HB c 72 66 24; D c 72 66 9; HB c 18 76 14; D c 18 76 5; L6 l 18 40 18 20
traffic_cone: B p 44 5 56 5 82 86 18 86; K R 6 84 88 10 2; D p 36 32 64 32 69 48 31 48; D p 26 62 74 62 78 76 22 76
traffic_light: B R 30 4 40 92 7; D c 50 22 9; D c 50 50 9; D c 50 78 9; K p 28 14 28 30 10 14; K p 28 42 28 58 10 42; K p 28 70 28 86 10 70; K p 72 14 72 30 90 14; K p 72 42 72 58 90 42; K p 72 70 72 86 90 70
train: B d M18 16 Q18 5 32 5 H68 Q82 5 82 16 V66 Q82 78 70 78 H30 Q18 78 18 66 Z; D R 27 18 46 24; D c 34 62 6; D c 66 62 6; L7 l 30 80 18 95; L7 l 70 80 82 95; L6 l 28 88 72 88
train_car: B R 4 22 92 48 5; D R 14 32 16 18; D R 42 32 16 18; D R 70 32 16 18; HB c 22 76 9; HB c 40 76 9; HB c 60 76 9; HB c 78 76 9
train_car_passenger: B R 4 18 92 56 5; D R 13 28 13 18; D R 32 28 13 18; D R 55 28 13 18; D R 74 28 13 18; HB c 22 80 8; HB c 40 80 8; HB c 60 80 8; HB c 78 80 8
train_car_passenger_door: B R 4 18 92 56 5; D R 12 28 16 18; D R 72 28 16 18; D R 38 26 11 46; D R 51 26 11 46; HB c 22 80 8; HB c 78 80 8
train_car_passenger_door_open: B R 4 18 92 56 5; D R 12 28 14 18; D R 74 28 14 18; D R 40 24 20 50; D5 l 34 26 34 72; D5 l 66 26 66 72; HB c 22 80 8; HB c 78 80 8
train_car_passenger_variant: B R 4 18 92 56 5; D R 14 28 72 18; HB c 22 80 8; HB c 40 80 8; HB c 60 80 8; HB c 78 80 8
tram: B d M22 26 Q22 18 32 18 H68 Q78 18 78 26 V70 Q78 80 68 80 H32 Q22 80 22 70 Z; L6 l 30 5 70 5; L6 l 50 5 50 18; D R 30 28 40 22; D c 50 66 6; L7 l 32 82 22 95; L7 l 68 82 78 95
tram_side: B R 4 28 92 46 7; L6 l 28 8 72 8; L6 l 60 8 44 28; D R 13 38 16 16; D R 36 38 28 16; D R 71 38 16 16; HB c 24 80 9; HB c 76 80 9
transcribe: B R 5 10 90 80 6; D p 50 72 58 64 72 50 80 58 66 72; D6 l 18 72 38 72; D6 l 18 30 82 30; D6 l 18 50 52 50
transcribe_close: @transcribe; @@sg_remove 78 22 40
transfer: L8 l 34 10 34 24; L8 l 50 10 50 24; L8 l 66 10 66 24; B R 26 30 48 16; B p 22 54 78 54 50 94
transfer_down: B R 34 8 32 10; B R 34 24 32 10; B p 34 40 66 40 66 56 84 56 50 92 16 56 34 56
transfer_up: @transfer_down 50 50 100 180
transfer_left: @transfer_down 50 50 100 90
transfer_right: @transfer_down 50 50 100 270
transit_connection: B c 50 50 15; L8 l 50 4 50 35; L8 l 50 65 50 96; D c 50 50 6
transit_connection_variant: B c 30 50 13; B c 74 50 13; L8 l 30 4 30 37; L8 l 30 63 30 96; L8 l 74 4 74 37; L8 l 74 63 74 96; L8 l 43 50 61 50
transit_connection_horizontal: B c 50 50 15; L8 l 4 50 35 50; L8 l 65 50 96 50; D c 50 50 6
transit_detour: K c 16 50 9; K c 84 50 9; L8 d M16 50 C24 10 76 10 84 50; K R 34 46 8 8; K R 48 46 8 8; K R 62 46 0.1 0.1; L7 l 40 66 60 86; L7 l 60 66 40 86
transit_skip: K c 50 60 10; L8 a 50 64 40 20 160; K p 96 34 90 64 70 44; K c 50 88 0.1
transit_transfer: @human_male 24 50 92; L7 l 50 34 90 34; L7 l 78 22 92 34 78 46; L7 l 92 68 52 68; L7 l 64 56 50 68 64 80
transition: B c 34 50 28; L6 c 66 50 25
transition_masked: B d M34 22 A28 28 0 0 0 34 78 A34 34 0 0 1 34 22 Z; L6 c 34 50 26; L6 c 66 50 25
translate: B d M8 8 H50 L60 74 H8 Z; B d M52 26 H92 V92 H62 L58 78 L66 74 Z; D t 30 38 36 A; D6 l 62 42 86 42; D6 l 74 36 74 42; D6 q 82 44 76 60 64 70; D6 q 68 52 74 62 84 70
translate_off: @off_translate
transmission_tower: L6 l 50 4 30 94; L6 l 50 4 70 94; L6 l 12 26 88 26; L6 l 20 46 80 46; L5 l 12 26 12 36; L5 l 88 26 88 36; L5 l 20 46 20 56; L5 l 80 46 80 56; L5 l 40 48 66 74; L5 l 60 48 34 74; L6 l 50 6 14 26; L6 l 50 6 86 26
transmission_tower_import: @transmission_tower 38 50 90; HL8 l 98 70 66 70; HL8 l 80 56 64 70 80 84
transmission_tower_export: @transmission_tower 38 50 90; HL8 l 62 70 92 70; HL8 l 80 56 96 70 80 84
transmission_tower_off: @off_transmission_tower
trash_can: B d M18 26 H82 L77 88 Q76 94 70 94 H30 Q24 94 23 88 Z; K R 10 12 80 9 2; K R 36 5 28 8 2; D5 l 38 42 40 80; D5 l 62 42 60 80
tray: L9 l 8 56 8 84 92 84 92 56
tray_full: L9 l 8 56 8 84 92 84 92 56; K R 24 60 52 9; K R 24 42 52 9; K R 24 24 52 9
tray_arrow_up: @tray; L9 l 50 66 50 16; L9 l 30 34 50 14 70 34
tray_arrow_down: @tray; L9 l 50 12 50 62; L9 l 30 46 50 66 70 46
tray_alert: @tray; K R 45 12 10 32; K c 50 58 6
tray_plus: @tray; L9 l 50 14 50 62; L9 l 26 38 74 38
tray_minus: @tray; L9 l 26 42 74 42
tray_remove: @tray; L9 l 32 18 68 54; L9 l 68 18 32 54
treasure_chest: B d M6 46 V34 Q6 14 28 14 H72 Q94 14 94 34 V46 Z; B R 6 52 88 38 3; D R 42 44 16 20 3; D5 l 26 16 26 88; D5 l 74 16 74 88; K c 50 54 4
tree: {TREE}
tree_outline: L7 d M46 60 C24 60 11 48 11 34 C11 18 24 8 40 11 C52 2 71 8 71 22 C86 24 90 34 87 46 C82 58 70 60 58 60 V92 H46 Z
trending_up: L9 l 6 78 36 48 54 66 92 24; L9 l 66 22 94 22 94 50
trending_down: L9 l 6 22 36 52 54 34 92 76; L9 l 66 78 94 78 94 50
trending_neutral: L9 l 6 50 88 50; L9 l 68 28 92 50 68 72
triangle: B p 50 8 96 90 4 90
triangle_small_up: K p 50 34 70 64 30 64
triangle_small_down: K p 50 66 70 36 30 36
triangle_wave: L8 l 4 60 24 20 50 80 76 20 96 60
triforce: B p 50 8 73 49 27 49; B p 26 51 49 92 3 92; B p 74 51 97 92 51 92
trophy: B d M26 6 H74 V40 C74 56 64 62 56 64 V80 H70 V94 H30 V80 H44 V64 C36 62 26 56 26 40 Z; L7 d M26 16 H8 V26 C8 42 18 48 28 48; L7 d M74 16 H92 V26 C92 42 82 48 72 48
trophy_variant: B d M24 6 H76 V14 H94 V30 C94 44 84 50 74 50 C70 60 62 64 55 66 V84 H70 V94 H30 V84 H45 V66 C38 64 30 60 26 50 C16 50 6 44 6 30 V14 H24 Z; D d M14 21 H24 V42 C18 40 14 36 14 30 Z; D d M86 21 H76 V42 C82 40 86 36 86 30 Z
trophy_broken: @trophy
trophy_award: B c 50 34 28; D p 50 16 56 30 71 30 59 40 63 55 50 46 37 55 41 40 29 30 44 30; HK p 34 58 50 66 66 58 66 96 50 86 34 96
truck: {TRK}
truck_delivery: {TRK}; D7 l 14 44 44 44; D7 l 34 32 46 44 34 56
truck_fast: @truck 56 50 88; L6 l 0 30 10 30; L6 l 0 46 8 46; L6 l 0 62 8 62
truck_check: {TRK}; D8 l 18 42 28 52 46 32
truck_alert: {TRK}; D R 28 26 8 20; D c 32 54 5
truck_plus: {TRK}; D7 l 32 28 32 58; D7 l 17 43 47 43
truck_minus: {TRK}; D7 l 17 43 47 43
truck_remove: {TRK}; D7 l 21 32 43 54; D7 l 43 32 21 54
truck_snowflake: {TRK}; @?flake6 32 42 40
truck_trailer: B R 2 14 80 54 3; HB c 24 76 11; HB c 48 76 11; L7 l 82 66 98 66; K R 88 60 8 26
truck_flatbed: K R 2 60 62 10; B d M66 28 H82 L97 50 V72 H66 Z; HB c 24 76 12; HB c 78 76 12; D p 72 36 80 36 88 50 72 50
truck_cargo_container: {TRK}; D5 l 14 24 14 58; D5 l 26 24 26 58; D5 l 38 24 38 58; D5 l 50 24 50 58
tshirt_crew: B d M34 8 Q50 24 66 8 L96 24 L86 46 L74 42 V92 H26 V42 L14 46 L4 24 Z
tshirt_v: B d M34 8 L50 34 L66 8 L96 24 L86 46 L74 42 V92 H26 V42 L14 46 L4 24 Z
tsunami: B d M4 74 C10 30 40 6 78 22 C92 28 92 44 78 48 C80 36 62 34 56 48 C52 62 62 74 78 74 Z; L7 q 4 92 20 84 36 92 52 100 68 92 82 84 96 92
tumble_dryer: {WASH}; D5 c 50 60 22; D5 q 40 74 34 64 40 58 46 52 40 44; D5 q 56 76 50 66 56 60 62 54 56 46
tune: L7 l 4 22 50 22; L7 l 70 22 96 22; L7 l 4 50 22 50; L7 l 42 50 96 50; L7 l 4 78 50 78; L7 l 70 78 96 78; L8 l 60 10 60 34; L8 l 32 38 32 62; L8 l 60 66 60 90
tune_vertical: @tune 50 50 100 90
tune_variant: L7 l 4 26 96 26; L7 l 4 74 96 74; HB c 34 26 11; HB c 66 74 11
tune_vertical_variant: @tune_variant 50 50 100 90
tunnel: B d M6 94 V50 A44 44 0 0 1 94 50 V94 Z; D d M24 94 V52 A26 26 0 0 1 76 52 V94 Z; K R 47 62 6 12; K R 46 80 8 14
turbine: B c 34 34 25; D c 34 34 6; B p 34 9 96 4 96 24 58 26; B R 24 58 20 36; K R 12 88 44 8; {';'.join(f'D5 l {34+8*math.cos(math.radians(a)):.0f} {34+8*math.sin(math.radians(a)):.0f} {34+21*math.cos(math.radians(a+30)):.0f} {34+21*math.sin(math.radians(a+30)):.0f}' for a in range(0,360,60))}
turnstile: B R 10 24 30 70 4; L8 l 40 36 88 36; L8 l 40 40 80 78; L8 l 24 24 24 6; D c 25 38 6
two_factor_authentication: B R 6 8 38 60 5; D5 l 12 54 38 54; L7 l 56 40 94 40; K c 60 40 7; K c 75 40 7; K c 90 40 7; L7 d M26 76 V90 H76 V60
typewriter: B R 26 5 48 30 2; K R 8 32 84 12 4; B d M14 46 H86 L94 90 H6 Z; {';'.join(f'D c {28+14.6*i:.0f} {58+12*j} 4' for i in range(4) for j in range(2))}; D5 l 32 82 68 82; D5 l 36 16 64 16
ufo: B d M30 36 A20 22 0 0 1 70 36 Z; B e 50 46 46 14; D c 24 47 4; D c 50 50 4; D c 76 47 4; L6 l 34 64 24 92; L6 l 66 64 76 92; L6 l 50 66 50 90
ultra_high_definition: B R 4 14 92 72 7; D t 50 50 36 UHD
umbrella: {UMB}
umbrella_outline: {UMB}
umbrella_closed: B p 50 4 68 62 50 72 32 62; L7 d M50 72 V86 A8 8 0 0 0 66 86; L6 l 50 0 50 6
umbrella_closed_variant: B p 46 14 72 60 30 60; L7 l 50 60 50 96; L7 q 50 14 42 4 34 10; K c 0 0 0.1
undo: L9 d M12 44 H60 A24 24 0 0 1 60 90 H44; L9 l 32 22 10 44 32 66
undo_variant: B d M4 44 L34 14 V32 C70 32 90 54 94 86 C82 66 62 58 34 58 V74 Z
unfold_more_horizontal: L9 l 26 34 50 10 74 34; L9 l 26 66 50 90 74 66
unfold_less_horizontal: L9 l 26 10 50 34 74 10; L9 l 26 90 50 66 74 90
unfold_more_vertical: L9 l 34 26 10 50 34 74; L9 l 66 26 90 50 66 74
unfold_less_vertical: L9 l 10 26 34 50 10 74; L9 l 90 26 66 50 90 74
ungroup: L6 R 8 8 50 50; L6 R 42 42 50 50; HB R 3 3 12 12; HB R 52 3 12 12; HB R 3 52 12 12; HB R 86 36 12 12; HB R 86 86 12 12; HB R 36 86 12 12
unicode: K t 50 50 60 U+
unicycle: L7 c 50 68 25; K c 50 68 6; L7 l 50 68 50 14; K R 34 6 32 9 4; L7 l 50 68 64 78; {rays(50,68,8,22,4,0,360,6)}
update: L8 a 50 50 40 -30 250; K p 94 6 94 40 60 40; L7 l 50 28 50 52 66 62
upload: K p 50 12 86 50 64 50 64 72 36 72 36 50 14 50; K R 14 80 72 11
upload_multiple: K p 60 6 90 36 72 36 72 58 48 58 48 36 30 36; K R 32 66 58 9; L7 l 12 32 12 92 74 92
upload_network: K p 50 2 78 30 62 30 62 58 38 58 38 30 22 30; L7 l 50 62 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
upload_lock: @upload; @@sg_lock 76 72 46
upload_off: @off_upload
usb: L7 l 50 14 50 84; K p 50 0 62 18 38 18; B c 50 88 9; L6 l 50 72 28 56 28 42; B c 28 36 8; L6 l 50 60 72 46 72 34; B R 64 20 16 14
usb_port: B R 6 26 88 48 6; D R 20 40 60 20; K R 26 48 48 6
usb_flash_drive: B R 26 34 48 60 6; B R 32 6 36 28 2; D R 40 14 7 10; D R 54 14 7 10; D c 50 78 5
vacuum: B d M30 52 H56 V94 H12 V70 Q12 52 30 52 Z; D c 34 74 10; L7 d M46 52 V20 Q46 8 58 8 Q70 8 70 20 V80; B p 62 80 82 80 96 94 62 94
valve: B d M6 34 H20 V40 H38 A16 16 0 0 1 62 40 H80 V34 H94 V78 H80 V72 H62 A16 16 0 0 1 38 72 H20 V78 H6 Z; L8 l 50 40 50 16; L8 l 32 14 68 14; D c 50 56 8
valve_closed: @valve; L8 l 36 14 64 14
valve_open: B d M6 34 H20 V40 H38 A16 16 0 0 1 62 40 H80 V34 H94 V78 H80 V72 H62 A16 16 0 0 1 38 72 H20 V78 H6 Z; L8 l 50 42 50 4; D R 28 51 44 10
van_utility: B d M4 26 H62 L80 46 L94 50 Q97 52 97 58 V72 H4 Z; D p 62 34 72 48 54 48 54 34; HB c 24 74 11; HB c 76 74 11
van_passenger: B d M4 26 H62 L80 46 L94 50 Q97 52 97 58 V72 H4 Z; D p 62 34 72 48 54 48 54 34; D R 12 34 14 14; D R 33 34 14 14; HB c 24 74 11; HB c 76 74 11
vanish: K c 50 50 11; L7 a 50 50 24 0 90; L7 a 50 50 24 180 270; L7 a 50 50 40 0 70; L7 a 50 50 40 90 160; L7 a 50 50 40 180 250; L7 a 50 50 40 270 340
vanish_quarter: K d M10 90 V64 A26 26 0 0 1 36 90 Z; L8 a 10 90 46 0 90; L8 a 10 90 68 0 20; L8 a 10 90 68 35 55; L8 a 10 90 68 70 90
vanity_light: K R 6 12 88 12 3; {';'.join(f'K R {17+30*i} 24 8 12;B c {21+29*i} 50 13;L5 l {21+29*i} 72 {21+29*i} 84' for i in range(3))}
variable: L8 q 24 8 8 30 8 70 24 92; L8 q 76 8 92 30 92 70 76 92; L8 l 34 32 66 68; L8 l 66 32 34 68
variable_box: B R 6 6 88 88 8; D7 q 30 22 18 38 18 62 30 78; D7 q 70 22 82 38 82 62 70 78; D7 l 38 38 62 62; D7 l 62 38 38 62
vector_arrange_above: L6 R 42 42 52 52; K R 6 6 60 60 2
vector_arrange_below: B R 42 42 52 52 2; HL6 R 9 9 54 54
vector_combine: K p 8 8 66 8 66 34 92 34 92 92 34 92 34 66 8 66
vector_union: L6 p 8 8 66 8 66 34 92 34 92 92 34 92 34 66 8 66
vector_intersection: L6 l 34 8 8 8 8 66 24 66; L6 l 66 24 66 8 50 8; L6 l 66 92 92 92 92 34 76 34; L6 l 34 76 34 92 50 92; K R 34 34 32 32
vector_difference: L6 R 8 8 58 58; L6 R 34 34 58 58; W R 37 37 26 26; K p 8 8 66 8 66 34 34 34 34 66 8 66; K p 66 66 66 34 92 34 92 92 34 92 34 66
vector_difference_ab: K p 8 8 66 8 66 34 34 34 34 66 8 66; L6 R 37 37 54 54
vector_difference_ba: L6 R 9 9 54 54; K p 66 66 66 34 92 34 92 92 34 92 34 66
vector_bezier: L6 d M16 74 C18 36 34 20 50 20 C66 20 82 36 84 74; L6 l 14 20 86 20; {VP(16,80)}; {VP(84,80)}; {VP(50,20)}; K c 10 20 6; K c 90 20 6
vector_circle: L6 c 50 50 34; H{VP(50,14)}; H{VP(50,86)}; H{VP(14,50)}; H{VP(86,50)}
vector_circle_variant: L6 c 50 50 34; H{VP(50,14)}; H{VP(50,86)}; H{VP(14,50)}; H{VP(86,50)}; K c 50 50 5
vector_ellipse: L6 e 50 50 38 24; H{VP(50,24)}; H{VP(50,76)}; H{VP(12,50)}; H{VP(88,50)}
vector_curve: L6 d M16 78 C16 40 40 16 80 18; {VP(14,84)}; {VP(86,16)}
vector_line: L6 l 18 82 82 18; {VP(14,86)}; {VP(86,14)}
vector_link: L6 l 22 78 78 22; L6 c 16 84 10; L6 c 84 16 10
vector_point: L6 l 50 4 50 34; L6 l 50 66 50 96; L6 l 4 50 34 50; L6 l 66 50 96 50; B R 38 38 24 24 2
vector_polygon: L6 p 30 14 74 24 86 66 40 86 14 50; {';'.join('H'+VP(x,y) for x,y in((30,14),(74,24),(86,66),(40,86),(14,50)))}
vector_polygon_variant: K p 30 14 74 24 86 66 40 86 14 50; {';'.join('H'+VP(x,y) for x,y in((30,14),(74,24),(86,66),(40,86),(14,50)))}
vector_polyline: L6 l 12 80 38 38 62 62 88 18; {';'.join('H'+VP(x,y) for x,y in((12,80),(38,38),(62,62),(88,18)))}
vector_radius: L6 d M14 84 C14 44 44 14 84 14; L6 l 86 86 34 34; {VP(86,86)}; {VP(14,86)}; {VP(86,14)}; K p 28 28 44 34 34 44
vector_rectangle: L6 R 16 26 68 48; {';'.join('H'+VP(x,y) for x,y in((14,24),(86,24),(14,76),(86,76)))}
vector_square: L6 R 16 16 68 68; {';'.join('H'+VP(x,y) for x,y in((14,14),(86,14),(14,86),(86,86)))}
vector_square_close: @vector_square; L7 l 38 38 62 62; L7 l 62 38 38 62
vector_square_open: L6 l 86 40 86 14 14 14 14 86 60 86; {';'.join('H'+VP(x,y) for x,y in((14,14),(86,14),(14,86),(60,86),(86,40)))}
vector_selection: {';'.join('H'+VP(x,y) for x,y in((14,14),(86,14),(14,86),(86,86)))}; L6 l 34 14 44 14; L6 l 56 14 66 14; L6 l 34 86 44 86; L6 l 56 86 66 86; L6 l 14 34 14 44; L6 l 14 56 14 66; L6 l 86 34 86 44; L6 l 86 56 86 66
vector_triangle: L6 p 50 16 84 84 16 84; {';'.join('H'+VP(x,y) for x,y in((50,14),(14,84),(86,84)))}
vhs: B R 4 22 92 56 5; D R 20 34 60 26; K c 34 47 9; K c 66 47 9; D5 l 24 70 76 70
vibrate: B R 30 14 40 72 5; D5 l 32 70 68 70; L7 l 18 26 18 74; L7 l 82 26 82 74; L7 l 6 36 6 64; L7 l 94 36 94 64
video_input_: B R 14 22 72 56 6
video_input_antenna: L8 c 50 50 32; K c 50 50 9; L7 l 10 90 26 74
video_input_component: L6 c 30 34 17; K c 30 34 6; L6 c 70 34 17; K c 70 34 6; L6 c 50 72 17; K c 50 72 6
video_input_hdmi: B p 6 30 94 30 94 56 80 72 20 72 6 56; D R 20 42 60 10
video_input_svideo: B c 50 50 45; D c 34 40 6; D c 66 40 6; D c 30 60 6; D c 70 60 6; D R 40 72 20 12
video_input_scart: B p 6 26 94 26 88 74 6 74; {';'.join(f'D R {16+13*i} {38 if i%2 else 54} 7 9' for i in range(6))}
video_stabilization: B R 5 26 62 48 6; B p 71 44 93 30 93 70 71 56; L6 l 6 12 24 12; L6 l 76 12 94 12; L6 l 6 88 24 88; L6 l 76 88 94 88
video_switch: {VID}; D6 l 18 42 54 42; D6 l 26 34 16 42 26 50; D6 l 54 58 18 58; D6 l 46 50 56 58 46 66
video_2d: K t 50 50 66 2D
video_3d: K t 50 50 66 3D
video_3d_off: @off_video_3d
video_3d_variant: {VID}; D t 37 50 30 3D
video_4k_box: B R 6 14 88 72 8; D t 50 50 46 4K
virtual_reality: B d M6 26 H94 V76 H64 L56 60 H44 L36 76 H6 Z; D R 18 38 22 16; D R 60 38 22 16
voicemail: L8 c 24 48 18; L8 c 76 48 18; L8 l 24 66 76 66
volume_high: {VOL}; L8 a 50 50 18 -60 60; L8 a 50 50 38 -60 60
volume_medium: {VOL}; L8 a 54 50 22 -60 60
volume_low: B p 20 34 40 34 66 10 66 90 40 66 20 66
volume_mute: {VOL}; L8 l 62 36 90 64; L8 l 90 36 62 64
volume_plus: {VOL}; L8 l 76 32 76 68; L8 l 58 50 94 50
volume_minus: {VOL}; L8 l 58 50 94 50
volume_off: {VOL}; L8 a 50 50 18 -60 60; L8 a 50 50 38 -60 60; W10 l 12 4 98 92; L8 l 6 6 92 94
volume_variant_off: @volume_mute
volume_source: @volume_mute_ ; B p 38 32 52 32 72 14 72 86 52 68 38 68; L7 d M24 14 C6 30 6 70 24 86; L7 l 82 34 82 66; L7 l 94 24 94 76
volume_mute_: K c 0 0 0.1
volume_vibrate: {VOL}; L7 q 60 28 70 40 60 50 70 60 60 72; L7 q 78 28 88 40 78 50 88 60 78 72
volume_equal: {VOL}; L8 l 62 40 92 40; L8 l 62 60 92 60
vote: B p 6 62 20 46 80 46 94 62 94 94 6 94; HB p 30 6 74 14 66 58 22 50; D8 l 36 32 45 43 60 22; K R 16 62 68 7
vpn: B R 4 18 92 40 6; D t 50 38 37 VPN; L7 l 50 58 50 80; L7 l 4 88 34 88; L7 l 66 88 96 88; B c 50 88 9
walk: @human_walk_
human_walk_: B c 56 12 10; L10 l 52 28 46 56 60 72 66 94; L10 l 46 58 32 92; L8 l 50 32 32 46 28 60; L8 l 54 32 66 48 80 52
run: B c 64 12 10; L10 l 56 28 44 54 62 68 56 94; L10 l 44 56 34 74 10 76; L8 l 54 28 34 32 24 48; L8 l 58 32 70 50 88 46
wall: L6 R 5 14 90 72; L6 l 5 32 95 32; L6 l 5 50 95 50; L6 l 5 68 95 68; L6 l 35 14 35 32; L6 l 66 14 66 32; L6 l 20 32 20 50; L6 l 50 32 50 50; L6 l 80 32 80 50; L6 l 35 50 35 68; L6 l 66 50 66 68; L6 l 20 68 20 86; L6 l 50 68 50 86; L6 l 80 68 80 86
wall_fire: @wall; W d M56 40 C58 54 78 62 78 80 A25 22 0 0 1 28 80 C28 68 38 62 40 54 C46 58 48 62 50 64 C54 56 56 50 56 40 Z; @fire 53 68 50
wall_sconce: B p 34 8 86 8 72 50 46 50; L7 l 60 50 60 72 20 72; K R 10 54 10 38 2
wall_sconce_flat: B p 30 24 90 24 80 62 40 62; L7 l 60 62 60 78 20 78; K R 10 62 10 32 2
wall_sconce_flat_variant: B d M6 30 H94 L80 66 H20 Z; L6 l 50 6 50 20; L6 l 24 8 28 20; L6 l 76 8 72 20; L6 l 50 78 50 94; L6 l 28 78 24 92; L6 l 72 78 76 92
wall_sconce_round: B d M32 46 A28 28 0 0 1 88 46 Z; L7 l 60 46 60 72 20 72; K R 10 54 10 38 2
wall_sconce_round_variant: B d M14 60 A36 36 0 0 1 86 60 Z; K R 40 62 20 12; L6 l 50 6 50 14; L6 l 26 84 20 94; L6 l 50 84 50 96; L6 l 74 84 80 94
wallet: {WAL}; D R 58 46 38 26 4; K c 70 59 6
wallet_plus: {WAL}; D R 58 40 38 20 4; K c 70 50 4.600; @@sg_plus 78 84 40
wallet_giftcard: B R 4 28 92 60 5; D5 l 6 62 94 62; D5 l 34 30 34 86; L6 q 34 28 14 22 18 8 28 6 34 28; L6 q 34 28 54 22 50 8 40 6 34 28; D6 l 34 32 22 48; D6 l 34 32 46 48
wallet_membership: B R 4 6 92 62 5; D R 4 44 92 9; HK p 34 58 66 58 66 96 50 86 34 96
wallet_travel: B R 4 26 92 60 5; L8 d M34 26 V10 H66 V26; D5 l 24 28 24 84; D5 l 76 28 76 84
wallpaper: L7 l 6 38 6 6 38 6; L7 l 62 6 94 6 94 38; L7 l 94 62 94 94 62 94; L7 l 38 94 6 94 6 62; K p 18 78 40 44 54 64 64 52 84 78; K c 68 30 7
wan: L7 c 50 32 26; L5 l 50 6 50 58; L5 l 26 32 74 32; L6 l 50 58 50 74; L6 l 16 86 16 74 84 74 84 86; K R 6 84 20 11; K R 40 84 20 11; K R 74 84 20 11
wardrobe: B R 12 4 76 84 4; D5 l 50 6 50 88; D7 l 41 40 41 54; D7 l 59 40 59 54; K R 18 88 10 8; K R 72 88 10 8
warehouse: B p 50 6 96 30 96 94 84 94 84 44 16 44 16 94 4 94 4 30; B R 24 74 20 18; B R 48 74 20 18; B R 24 52 20 18
washing_machine: {WASH}; D c 50 60 23; K d M32 60 Q40 52 50 60 Q60 68 68 60 A18 18 0 0 1 32 60 Z
watch: B R 32 3 36 18 3; B R 32 79 36 18 3; HB c 50 50 32; D c 50 50 20; K d M47 36 H53 V50 L62 58 L58 62 L47 53 Z
watch_variant: B R 32 3 36 94 5; HB R 22 22 56 56 9; D R 32 32 36 36; K d M47 38 H53 V50 L60 56 L56 60 L47 52 Z
watch_vibrate: @watch 50 50 84; L6 l 6 34 6 66; L6 l 94 34 94 66
watch_import: @watch 36 50 94; HL8 l 98 50 62 50; HL8 l 76 36 60 50 76 64
watch_export: @watch 36 50 94; HL8 l 58 50 92 50; HL8 l 80 36 96 50 80 64
watch_import_variant: @watch_variant 36 50 94; HL8 l 98 50 62 50; HL8 l 76 36 60 50 76 64
watch_export_variant: @watch_variant 36 50 94; HL8 l 58 50 92 50; HL8 l 80 36 96 50 80 64
water: {WAT}
water_percent: {WAT}; D7 l 62 48 38 76; D c 38 52 5; D c 62 74 5
water_percent_alert: @water_percent 42 50 96; K R 85 20 10 42 2; K c 90 76 6
water_circle: B c 50 50 45; D d M50 18 C62 36 72 46 72 58 A22 21 0 0 1 28 58 C28 46 38 36 50 18 Z
water_opacity: {WAT.replace('B d','L7 d')}; {';'.join(f'K R {x} {y} 11 11' for x,y in((50,24),(61,35),(50,46),(72,46),(61,57),(50,68),(72,68),(61,79)))}
water_boiler: B R 22 4 56 80 8; D c 50 34 12; D5 l 50 34 58 26; D6 l 36 62 64 62; L7 l 36 84 36 96; L7 l 64 84 64 96
water_pump: B d M14 30 H48 V20 H34 V12 H76 V20 H62 V30 Q90 32 90 58 H74 Q74 48 62 48 H14 Z; B d M82 68 C88 78 92 82 92 88 A10 9 0 0 1 72 88 C72 82 76 78 82 68 Z; K R 4 24 11 30
water_pump_off: @off_water_pump
water_well: B p 50 4 92 30 8 30; L7 l 20 30 20 62; L7 l 80 30 80 62; L5 l 50 30 50 44; B R 42 44 16 12; B R 10 62 80 32 3; D5 l 12 78 88 78; D5 l 36 64 36 76; D5 l 64 64 64 76; D5 l 50 80 50 92
water_thermometer: @water 38 50 92; @@thermometer 80 50 86
waterfall: B d M4 14 H30 V80 H4 Z; L6 l 40 14 40 76; L6 l 52 14 52 80; L6 l 64 14 64 76; L6 l 32 14 74 14; B d M74 14 H96 V80 H74 Z; L6 q 4 92 18 84 32 92 46 100 60 92 74 84 90 92
watering_can: B d M22 40 H70 V92 H22 Z; L7 d M70 48 H82 Q94 50 94 62 V70 Q94 84 70 84; L8 l 24 66 6 34; B p 0 34 16 26 12 18 -4 26; L7 a 46 40 22 0 180
watermark: B R 5 12 90 76 6; D R 48 50 36 26
wave: B d M4 74 C10 30 40 6 78 22 C92 28 92 44 78 48 C80 36 62 34 56 48 C52 62 62 74 78 74 H96 V84 H4 Z
waveform: L8 l 4 50 14 50 22 28 32 78 42 10 54 90 64 26 74 68 82 50 96 50
waves: L8 q 4 28 20 18 36 28 52 38 68 28 82 18 96 28; L8 q 4 52 20 42 36 52 52 62 68 52 82 42 96 52; L8 q 4 76 20 66 36 76 52 86 68 76 82 66 96 76
waves_arrow_up: L7 q 4 70 20 62 36 70 52 78 68 70 82 62 96 70; L7 q 4 90 20 82 36 90 52 98 68 90 82 82 96 90; L8 l 50 56 50 10; L8 l 34 24 50 8 66 24
waves_arrow_left: L7 q 4 70 20 62 36 70 52 78 68 70 82 62 96 70; L7 q 4 90 20 82 36 90 52 98 68 90 82 82 96 90; L8 l 90 32 14 32; L8 l 30 16 12 32 30 48
waves_arrow_right: L7 q 4 70 20 62 36 70 52 78 68 70 82 62 96 70; L7 q 4 90 20 82 36 90 52 98 68 90 82 82 96 90; L8 l 10 32 86 32; L8 l 70 16 88 32 70 48
web: {WEB}
web_: {WEB}
web_box: B R 5 5 90 90 8; D5 c 50 50 32; D5 l 50 20 50 80; D5 e 50 50 14 31; D5 l 21 38 79 38; D5 l 21 62 79 62
webcam: B c 50 40 34; D c 50 40 14; K c 50 40 6; B p 32 78 68 78 84 94 16 94
weight: B p 26 34 74 34 92 94 8 94; L8 a 50 22 13 -40 220
weight_kilogram: B p 26 32 74 32 92 94 8 94; L8 a 50 20 13 -40 220; D t 50 66 32 kg
weight_pound: B p 26 32 74 32 92 94 8 94; L8 a 50 20 13 -40 220; D t 50 66 32 lb
weight_gram: B p 26 32 74 32 92 94 8 94; L8 a 50 20 13 -40 220; D t 50 64 36 g
wheel_barrow: B d M4 28 H76 L62 66 H26 Z; L7 l 70 40 96 28; L7 l 58 66 72 92; B c 30 80 13; D c 30 80 5
wheelchair: B c 38 12 10; L8 l 38 26 38 56 64 56 74 82 86 80; L7 a 40 68 24 110 340; L7 l 38 38 58 38
wheelchair_accessibility: B c 54 12 10; L8 l 28 30 44 26 58 36 48 56 74 58 70 90; L7 a 40 70 22 60 330; L6 l 28 30 20 44
whistle: B d M4 32 H96 V50 H62 A28 28 0 1 1 10 52 L4 50 Z; D c 34 62 9; L6 l 60 22 66 8; L6 l 46 22 46 6; L6 l 74 24 86 12
white_balance_sunny: K c 50 50 20; {rays(50,50,30,46,8)}
white_balance_auto: @sun_; HK t 50 50 0.1 A; B c 50 50 0.1; D t 50 50 30 A
sun_: K c 50 50 26; {rays(50,50,34,48,7)}
white_balance_incandescent: B d M34 6 H66 V30 A24 24 0 1 1 34 30 Z; L6 l 4 52 16 52; L6 l 84 52 96 52; L6 l 18 84 26 76; L6 l 82 84 74 76; L6 l 50 86 50 98
white_balance_iridescent: B R 16 36 68 28 3; L7 l 50 6 50 24; L7 l 50 76 50 94; L7 l 16 14 24 26; L7 l 84 14 76 26; L7 l 16 86 24 74; L7 l 84 86 76 74
widgets: B R 8 8 34 34 2; B R 8 58 34 34 2; B R 58 58 34 34 2; B p 75 2 98 25 75 48 52 25
wind_power: B c 50 38 8; B p 47 32 40 4 56 6 54 32; B p 56 38 84 50 74 62 52 45; B p 44 42 16 54 22 66 48 47; B p 47 50 53 50 57 96 43 96
wind_turbine: B c 50 38 7; B p 47 32 44 2 56 2 54 32; B p 56 38 88 56 80 66 52 45; B p 44 38 12 56 20 66 48 45; B p 46 50 54 50 60 96 40 96
window_close: L10 l 18 18 82 82; L10 l 82 18 18 82
window_maximize: L8 R 12 12 76 76
window_minimize: L10 l 12 82 88 82
window_restore: L7 l 30 28 30 8 92 8 92 70 72 70; L7 R 8 30 62 62
window_closed: B R 10 5 80 88 3; D R 19 14 28 32; D R 53 14 28 32; D R 19 52 28 32; D R 53 52 28 32; K R 4 90 92 6
window_closed_variant: L7 R 14 6 72 82; L6 l 50 6 50 88; L6 l 14 47 86 47; K R 4 88 92 8
window_open: B R 10 5 80 88 3; D R 19 14 62 14; D R 19 62 62 24; D6 l 40 44 60 44; K R 4 90 92 6
window_open_variant: L7 l 14 88 14 6 86 6 86 88; B p 14 12 40 22 40 78 14 88; B p 86 12 60 22 60 78 86 88; K R 4 88 92 8
window_shutter: L7 l 10 94 10 14 90 14 90 94; K R 4 5 92 12 2; {';'.join(f'K R 18 {24+13*i} 64 9' for i in range(5))}
window_shutter_open: L7 l 10 94 10 14 90 14 90 94; K R 4 5 92 12 2; K R 18 24 64 9; K R 18 37 64 9
window_shutter_alert: @window_shutter_open; K R 46 54 9 22; K c 50 86 5.600
window_shutter_cog: @window_shutter; @@sg_cog 74 74 48
window_shutter_settings: @window_shutter 50 40 84; K c 26 94 5; K c 50 94 5; K c 74 94 5
windsock: L7 l 12 4 12 96; B p 18 10 94 28 94 44 18 54; D p 40 16 56 20 56 50 40 52; D p 72 24 84 27 84 46 72 48
wiper: B d M4 40 Q50 0 96 40 L80 60 Q50 36 20 60 Z; L7 l 50 92 28 38; K c 50 92 6
wiper_wash: B d M4 60 Q50 20 96 60 L80 80 Q50 56 20 80 Z; L5 q 40 28 40 10 26 8; L5 q 60 28 60 10 74 8; L5 l 50 26 50 8; K c 14 18 4; K c 86 18 4
wiper_wash_alert: @wiper_wash 44 50 90; K R 88 24 9 36 2; K c 92 72 5.600
wizard_hat: B d M50 2 L74 62 C94 66 98 76 94 82 C80 94 20 94 6 82 C2 76 6 66 26 62 Z; D p 50 26 53 36 63 39 53 42 50 52 47 42 37 39 47 36; D6 q 28 66 50 74 72 66
wrap: L8 l 6 20 94 20; L8 l 6 50 74 50; L8 d M70 50 Q94 50 94 64 Q94 80 70 80 H54; L8 l 66 66 52 80 66 94; L8 l 6 80 36 80
wrap_disabled: L8 l 6 20 94 20; L8 l 6 50 94 50; L8 l 6 80 94 80; L8 l 82 38 94 50 82 62
wrench: {WR}
wrench_clock: @wrench; @@clock 74 74 48
xml: L9 l 26 26 4 50 26 74; L9 l 74 26 96 50 74 74; L9 l 60 14 40 86
yeast: B c 34 60 24; B c 66 32 18; B c 74 72 12; D c 30 54 5; D c 42 66 4; D c 66 30 5
yurt: B d M12 40 H88 V92 H12 Z; B p 42 8 58 8 96 38 4 38; D R 42 56 16 36; D5 l 14 50 86 50; D5 l 26 52 26 90; D5 l 74 52 74 90
zip_box: B R 6 6 88 88 7; {';'.join(f'D R {50 if i%2 else 41} {10+9*i} 9 9' for i in range(6))}; D R 41 66 18 18
zip_disk: B R 6 14 88 72 5; D R 26 14 48 30; D c 74 66 8; D5 l 16 72 48 72
snowflake: E ❄
''')
