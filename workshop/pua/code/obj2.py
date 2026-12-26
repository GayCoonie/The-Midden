"""obj2.py - things, A to F"""
from obj1 import *
FOLD='B d M5 24 Q5 15 14 15 H37 L47 26 H86 Q95 26 95 35 V79 Q95 87 86 87 H14 Q5 87 5 79 Z'
FILE='B d M20 5 H60 L84 29 V90 Q84 95 79 95 H21 Q16 95 16 90 V10 Q16 5 20 5 Z; D5 l 59 7 59 30 82 30'
HOUSE='B p 50 6 95 46 84 46 84 92 16 92 16 46 5 46'
SHIELD='B d M50 4 L88 18 V48 C88 72 70 88 50 96 C30 88 12 72 12 48 V18 Z'
CARD='B R 5 16 90 68 7'
BUB='B d M12 8 H88 Q94 8 94 14 V68 Q94 74 88 74 H30 L6 95 V14 Q6 8 12 8 Z'
BUB2='B d M12 8 H88 Q94 8 94 14 V68 Q94 74 88 74 H56 L36 94 V74 H12 Q6 74 6 68 V14 Q6 8 12 8 Z'
APP='B R 5 12 90 76 6; D5 l 5 30 95 30'
CLIP='B d M18 12 H82 Q87 12 87 17 V90 Q87 95 82 95 H18 Q13 95 13 90 V17 Q13 12 18 12 Z; HB R 33 4 34 18 4'
MON='B R 5 10 90 62 6; K R 42 72 16 12; K R 26 84 48 8 2'
PHONE='B R 24 4 52 92 8; D5 l 24 18 76 18; D5 l 24 78 76 78; D c 50 87 4'
TAG='B p 6 8 50 6 95 52 52 95 6 50; D c 25 26 7'
BOOK='B d M20 5 H78 Q83 5 83 10 V90 Q83 95 78 95 H26 Q15 95 15 84 V12 Q15 5 20 5 Z; D5 d M17 84 Q18 77 27 77 H82'
CARDL='D6 l 44 40 82 40; D6 l 44 58 72 58'
MAG='B c 40 40 32; K p 60 68 68 60 95 86 86 95'
CAR='B d M20 24 Q22 18 29 18 H71 Q78 18 80 24 L90 50 V82 Q90 86 86 86 H80 Q76 86 76 82 V76 H24 V82 Q24 86 20 86 H14 Q10 86 10 82 V50 Z; D d M27 28 H73 L79 46 H21 Z; D c 26 61 6.4; D c 74 61 6.4'
CARS='d M4 62 V50 Q4 46 9 45 L24 42 L36 26 Q39 22 45 22 H64 Q70 22 73 26 L84 42 Q96 44 96 54 V66 Q96 68 93 68 H8 Q4 68 4 62 Z'
WHL='HB c 25 68 11.5; HB c 75 68 11.5; D c 25 68 4.5; D c 75 68 4.5'
add(f'''
folder: {FOLD}
folder_open: B d M5 24 Q5 15 14 15 H37 L47 26 H80 Q88 26 88 35 V42 H26 L9 87 Q5 85 5 79 Z; HB d M28 42 H99 L84 87 H11 Z
file: {FILE}
home: {HOUSE}; D R 40 58 20 34
home_variant: {HOUSE}; D R 40 58 20 34; K R 72 12 12 26
home_blank: {HOUSE}
account: B c 50 30 21; B d M12 90 V80 C12 66 30 60 50 60 C70 60 88 66 88 80 V90 Z
cog: B d M43 4 H57 L60 17 L69 21 L81 14 L90 25 L82 36 L85 44 L97 48 V60 L84 63 L80 72 L87 83 L76 92 L65 84 L57 87 L55 98 H43 L40 86 L31 81 L19 88 L10 77 L18 66 L15 57 L3 54 V42 L16 39 L20 30 L13 19 L24 10 L35 18 L41 16 Z; D c 50 51 15
cogs,cogs_: @cog 34 38 66; @cog 74 74 46
shield: {SHIELD}
shield_half: {SHIELD}
shield_half_full: L7 d M50 4 L88 18 V48 C88 72 70 88 50 96 C30 88 12 72 12 48 V18 Z; K d M50 4 L88 18 V48 C88 72 70 88 50 96 Z
bell: B d M50 8 C54 8 56 11 56 15 C72 19 78 32 78 48 V68 L90 80 V82 H10 V80 L22 68 V48 C22 32 28 19 44 15 C44 11 46 8 50 8 Z;K d M39 88 H61 A11 11 0 0 1 39 88 Z
bell_ring: @bell; L6 q 14 8 6 18 4 34; L6 q 86 8 94 18 96 34
bell_badge: @bell; HK c 76 24 14
bell_sleep: @bell; W R 38 36 24 28; L6 l 40 40 60 40 40 62 60 62
bell_alert: @bell; D R 45 30 10 26; D c 50 66 5.5
email: B R 5 16 90 68 8; D6 l 11 27 50 53 89 27
email_open: B d M6 40 L50 8 L94 40 V88 Q94 92 88 92 H12 Q6 92 6 88 Z; D6 l 12 46 50 70 88 46
email_variant: B R 5 16 90 68; D6 l 8 20 50 56 92 20; D5 l 8 82 38 48; D5 l 92 82 62 48
email_newsletter: @email_open; HK R 26 14 48 36; W5 l 34 26 66 26; W5 l 34 38 66 38
email_fast: B R 24 18 72 60 6; D6 l 30 28 60 48 90 28; L6 l 4 34 16 34; L6 l 0 50 14 50; L6 l 6 66 18 66
email_seal: @email; HK c 50 60 14
email_mark_as_unread: B d M4 32 L42 8 L80 32 V34 H22 V70 H4 Z; B R 28 40 68 48 4; D5 l 32 46 62 64 92 46
lock: L9 d M30 44 V28 A20 20 0 0 1 70 28 V44; B R 16 42 68 52 7; D c 50 68 8.5
lock_open: L9 d M30 44 V24 A20 20 0 0 1 68 16; B R 16 42 68 52 7; D c 50 68 8.5
lock_open_variant: L9 d M58 44 V26 A16 16 0 0 1 90 26 V34; B R 6 42 62 52 7; D c 37 68 8.5
lock_smart: L9 d M30 42 V26 A20 20 0 0 1 70 26 V42; B R 16 40 68 54 7; D c 36 56 4.5; D c 50 56 4.5; D c 64 56 4.5; D c 36 68 4.5; D c 50 68 4.5; D c 64 68 4.5; D c 36 80 4.5; D c 50 80 4.5; D c 64 80 4.5
lock_reset: L8 a 54 52 38 -140 160; K p 2 46 32 46 17 66; K R 40 50 30 24 3; L6 d M46 50 V44 A9 9 0 0 1 64 44 V50
lock_pattern: L7 l 18 18 82 18 18 82 82 82; B c 18 18 10; B c 50 18 8; B c 82 18 10; B c 18 50 8; B c 50 50 10; B c 82 50 8; B c 18 82 10; B c 50 82 8; B c 82 82 10
access_point: K c 50 50 9; L8 a 50 50 24 -45 45; L8 a 50 50 24 135 225; L8 a 50 50 42 -45 45; L8 a 50 50 42 135 225
access_point_network: K c 50 36 8; L7 a 50 36 20 -45 45; L7 a 50 36 20 135 225; L7 a 50 36 35 -45 45; L7 a 50 36 35 135 225; L7 l 50 44 50 74; L7 l 6 84 36 84; L7 l 64 84 94 84; B R 38 74 24 20 3
account_box: B R 6 6 88 88 7; D c 50 38 15; D d M22 82 C22 66 38 60 50 60 C62 60 78 66 78 82 Z
account_card: B R 4 14 92 72 6; D c 30 42 11; D d M12 74 C12 60 24 56 30 56 C36 56 48 60 48 74 Z; D6 l 58 38 86 38; D6 l 58 54 86 54; D6 l 58 70 76 70
card_account_details: @account_card
card_account_details_star: @account_card; HK p 76 48 81 62 96 62 84 72 88 87 76 78 64 87 68 72 56 62 71 62
card_account_mail: B R 4 14 92 72 6; D c 28 42 11; D d M10 74 C10 60 22 56 28 56 C34 56 46 60 46 74 Z; D R 54 34 34 24; D5 l 56 72 88 72
card_account_phone: B R 4 14 92 72 6; D c 28 42 11; D d M10 74 C10 60 22 56 28 56 C34 56 46 60 46 74 Z; D7 d M62 32 C60 48 72 66 86 66
account_circle: B c 50 50 45; D c 50 37 15; D d M20 74 C24 62 40 58 50 58 C60 58 76 62 80 74 A40 40 0 0 1 20 74 Z
account_group,account_supervisor: B c 24 34 12; B c 76 34 12; B d M0 82 V72 C0 58 12 54 24 54 C36 54 48 58 48 72 V82 Z; B d M52 82 V72 C52 58 64 54 76 54 C88 54 100 58 100 72 V82 Z; HB c 50 34 16; HB d M20 88 V78 C20 62 36 58 50 58 C64 58 80 62 80 78 V88 Z
account_multiple: B c 70 32 16; B d M52 84 H98 V74 C98 60 84 55 70 55 C64 55 58 57 53 59 Z; HB c 36 32 18; HB d M2 86 V76 C2 62 18 57 36 57 C54 57 70 62 70 76 V86 Z
account_tie: B c 50 26 19; B d M12 92 V80 C12 66 28 58 50 58 C72 58 88 66 88 80 V92 Z; D p 44 58 56 58 53 68 58 82 50 92 42 82 47 68
account_tie_woman: B d M50 4 C68 4 76 18 74 48 H26 C24 18 32 4 50 4 Z; D c 50 30 13; HB d M12 92 V80 C12 66 28 60 50 60 C72 60 88 66 88 80 V92 Z; D p 44 60 56 60 53 70 57 82 50 92 43 82 47 70
account_tie_hat: B d M30 24 Q50 -10 70 24 H86 V31 H14 V24 Z; B d M32 34 H68 A18 18 0 0 1 32 34 Z; B d M12 94 V82 C12 68 28 60 50 60 C72 60 88 68 88 82 V94 Z; D p 45 60 55 60 53 70 57 84 50 94 43 84 47 70
account_child: B c 50 22 17; B d M50 46 C30 46 16 54 16 70 V92 H32 A19 19 0 0 1 68 92 H84 V70 C84 54 70 46 50 46 Z; K c 50 68 10; K d M36 94 C36 84 44 82 50 82 C56 82 64 84 64 94 Z
account_child_circle: B c 50 50 45; D c 50 28 11; D d M26 62 C26 48 38 44 50 44 C62 44 74 48 74 62 V74 H62 A13 13 0 0 0 38 74 H26 Z; D c 50 68 7
account_supervisor_circle: B c 50 50 45; D c 40 38 12; D d M16 72 C18 58 30 56 40 56 C50 56 60 58 62 72 Z; D c 68 46 8; D d M66 60 C76 59 83 62 85 70 H70 Z
account_convert: L7 a 50 50 44 100 200; L7 a 50 50 44 280 380; K c 50 38 12; K d M26 74 C26 60 40 56 50 56 C60 56 74 60 74 74 Z; K p 46 -4 46 18 62 7; K p 54 104 54 82 38 93
account_reactivate: L7 a 50 50 44 -60 220; K p 6 74 28 76 12 94; K c 50 38 12; K d M26 74 C26 60 40 56 50 56 C60 56 74 60 74 74 Z
account_switch: B c 30 26 13; B d M8 66 C8 50 20 46 30 46 C40 46 52 50 52 66 Z; B c 72 26 13; B d M58 66 C58 50 62 46 72 46 C82 46 94 50 94 66 Z; L6 l 22 86 78 86; L6 l 32 76 20 86 32 96; L6 l 68 76 80 86 68 96
account_voice: B c 36 32 18; B d M2 88 V78 C2 64 18 58 36 58 C54 58 70 64 70 78 V88 Z; L7 q 66 20 72 32 66 44; L7 q 80 10 90 32 80 54
account_tie_voice: B c 36 30 18; B d M2 90 V78 C2 64 18 56 36 56 C54 56 70 64 70 78 V90 Z; D p 31 56 41 56 39 66 43 80 36 90 29 80 33 66; L7 q 66 18 72 30 66 42; L7 q 80 8 90 30 80 52
account_hard_hat: B d M28 26 A22 22 0 0 1 72 26 H78 V34 H22 V26 Z; B d M32 38 H68 A18 18 0 0 1 32 38 Z; B d M12 94 V84 C12 70 30 64 50 64 C70 64 88 70 88 84 V94 Z; D5 l 44 8 44 20; D5 l 56 8 56 20
account_cowboy_hat: B d M4 24 Q14 34 28 30 L34 10 Q50 2 66 10 L72 30 Q86 34 96 24 Q92 42 50 42 Q8 42 4 24 Z; B d M32 44 H68 A18 18 0 0 1 32 44 Z; B d M12 96 V86 C12 74 30 68 50 68 C70 68 88 74 88 86 V96 Z
account_school: B p 50 2 86 16 50 30 14 16; L5 l 80 18 80 36; B d M33 28 L50 34 L67 28 V36 A17 17 0 0 1 33 36 Z; B d M12 92 V82 C12 68 30 62 50 62 C70 62 88 68 88 82 V92 Z
account_injury: B c 34 26 16; D5 l 24 20 46 26; B d M4 88 V72 C4 58 18 52 34 52 C46 52 56 56 60 62 L38 80 H60 V88 Z; L8 l 66 60 66 92; L7 l 56 60 78 60
account_filter: B c 36 30 17; B d M4 82 V74 C4 60 20 55 36 55 C44 55 52 57 58 60 L50 68 V82 Z; HB p 54 62 98 62 82 80 82 98 70 90 70 80
account_details: B c 30 34 15; B d M4 80 V72 C4 58 18 54 30 54 C42 54 56 58 56 72 V80 Z; L7 l 62 28 96 28; L7 l 62 50 96 50; L7 l 66 72 96 72
account_music: B c 40 28 18; B d M4 88 V76 C4 62 22 56 40 56 C46 56 52 57 56 58 V88 Z; @@music_note 78 68 60
account_cash: B c 36 26 16; B d M4 72 C4 58 20 52 36 52 C50 52 62 56 66 66 V72 Z; HB R 28 66 68 30 3; D c 62 81 8
account_arrow_left: @account 40 50 92; HL8 l 98 62 66 62; HL8 l 78 48 64 62 78 76
account_arrow_right: @account 40 50 92; HL8 l 62 62 94 62; HL8 l 82 48 96 62 82 76
account_key: @account 38 46 88; HL6 c 68 78 8; HL6 l 76 78 98 78; HL6 l 92 78 92 88
adjust: L8 c 50 50 42; K c 50 50 16
air_conditioner: B R 4 18 92 34 6; D5 l 14 40 86 40; L6 q 26 60 20 74 28 88; L6 l 50 62 50 88; L6 q 74 60 80 74 72 88
air_filter: L6 l 6 24 30 24; L6 l 6 50 30 50; L6 l 6 76 30 76; B R 38 6 24 88 3; D5 l 40 26 60 26; D5 l 40 50 60 50; D5 l 40 74 60 74; L6 l 70 24 94 24; L6 l 70 50 94 50; L6 l 70 76 94 76
air_horn: B p 4 34 24 34 92 10 92 72 24 50 4 50; B R 20 56 28 40 4
air_humidifier: B d M22 40 H78 L84 90 H16 Z; D c 50 66 10; L6 q 36 30 28 20 36 8; L6 q 52 30 44 20 52 8; L6 q 68 30 60 20 68 8
air_purifier: B R 24 24 52 70 6; D6 l 34 42 66 42; D6 l 34 56 66 56; D6 l 34 70 66 70; K c 26 10 5; K c 50 8 5; K c 74 10 5
airbag: B c 72 36 26; B c 28 28 14; B d M14 50 H34 L46 76 H66 V88 H38 L26 66 V88 H8 V58 Z
airballoon: B d M50 4 A34 34 0 0 1 84 38 C84 52 68 62 62 70 H38 C32 62 16 52 16 38 A34 34 0 0 1 50 4 Z; D5 q 40 68 30 38 50 8; D5 q 60 68 70 38 50 8; B R 39 80 22 16 3; L4 l 40 70 41 80; L4 l 60 70 59 80
airplane: B d M96 50 Q94 42 83 42 L64 42 L42 7 L29 7 L41 42 L23 42 L13 29 L4 29 L10 50 L4 71 L13 71 L23 58 L41 58 L29 93 L42 93 L64 58 L83 58 Q94 58 96 50 Z
airplane_landing: L8 l 4 92 96 92; B d M6 22 L14 24 L22 36 L42 42 L32 8 L42 10 L62 47 L84 53 Q94 57 92 66 Q90 70 82 68 L12 48 Z
airplane_takeoff: L8 l 4 92 96 92; B d M4 48 L12 46 L22 54 L42 48 L20 16 L30 14 L62 42 L84 36 Q94 34 96 42 Q96 48 88 50 L20 70 Z
airport: B d M20 94 V52 H40 V94 Z; B d M12 34 H48 L42 52 H18 Z; B R 14 24 32 10; K c 30 14 6; @@airplane_takeoff 74 30 50; L6 l 52 92 96 92
album: B c 50 50 45; D c 50 50 18; K c 50 50 7
alarm: L8 c 50 56 36; L8 l 50 34 50 58 66 68; L8 l 6 24 28 6; L8 l 94 24 72 6
alarm_check: L8 c 50 56 36; L8 l 34 56 46 68 68 44; L8 l 6 24 28 6; L8 l 94 24 72 6
alarm_plus: L8 c 50 56 36; L8 l 50 40 50 72; L8 l 34 56 66 56; L8 l 6 24 28 6; L8 l 94 24 72 6
alarm_snooze: L8 c 50 56 36; L8 l 38 42 62 42 38 70 62 70; L8 l 6 24 28 6; L8 l 94 24 72 6
alarm_multiple: L6 c 56 48 32; L6 l 56 30 56 50 70 58; L6 q 14 40 8 70 32 88 58 94; L6 l 20 16 34 4; L6 l 92 16 78 4
alarm_note: @alarm; @@note_text 76 76 44
alarm_bell: B d M22 88 V52 A28 28 0 0 1 78 52 V88 Z; K R 12 86 76 9 2; L7 l 50 4 50 14; L7 l 10 22 20 30; L7 l 90 22 80 30; D7 l 50 40 50 60
alarm_light: B d M24 74 V50 A26 26 0 0 1 76 50 V74 Z; K R 14 80 72 14 3; L7 l 50 4 50 14; L7 l 8 24 18 32; L7 l 92 24 82 32; D6 d M36 62 V50 A14 14 0 0 1 48 38
alarm_panel: B R 8 14 84 72 7; D R 18 24 34 26; D c 66 30 5; D c 80 30 5; D c 66 46 5; D c 80 46 5; D7 l 20 68 80 68
alert: B d M50 8 L96 90 H4 Z; D p 44 36 56 36 54 64 46 64; D c 50 77 6
alert_circle: B c 50 50 45; D p 43 22 57 22 54 58 46 58; D c 50 74 7
alert_octagon: B p 32 6 68 6 94 32 94 68 68 94 32 94 6 68 6 32; D p 43 22 57 22 54 58 46 58; D c 50 74 7
alert_box: B R 6 6 88 88 8; D p 43 22 57 22 54 58 46 58; D c 50 74 7
alert_rhombus: B p 50 3 97 50 50 97 3 50; D p 43 26 57 26 54 58 46 58; D c 50 72 6.4
all_inclusive_box: B R 6 6 88 88 8; D8 d M50 50 C40 36 22 34 22 50 C22 66 40 64 50 50 C60 36 78 34 78 50 C78 66 60 64 50 50 Z
allergy: B d M26 94 V62 L10 48 Q16 36 26 44 L34 50 V20 Q40 10 46 20 V44 V10 Q52 0 58 10 V44 V16 Q64 8 70 16 V48 V28 Q76 20 82 28 V66 Q82 82 74 94 Z; D c 46 62 4.6; D c 62 58 4.6; D c 56 76 4.6; D c 40 78 4.6; D c 70 74 4.6
alphabetical: K t 20 50 40 a; K t 50 46 44 b; K t 80 50 40 c
alphabetical_variant: K t 20 50 40 A; K t 50 50 40 B; K t 80 50 40 C
altimeter: L7 c 50 50 42; {rays(50,50,30,38,10,90,450,4.6)}; L7 l 50 50 50 22; L7 l 50 50 66 60
ambulance_: B c 50 50 5
ammunition: B d M8 30 Q16 6 24 30 V80 H8 Z; B d M42 30 Q50 6 58 30 V80 H42 Z; B d M76 30 Q84 6 92 30 V80 H76 Z; K R 6 84 20 8; K R 40 84 20 8; K R 74 84 20 8; D5 l 8 40 24 40; D5 l 42 40 58 40; D5 l 76 40 92 40
amplifier: B R 10 6 80 88 5; D c 50 60 22; K c 50 60 11; D c 28 22 5; D c 50 22 5; D c 72 22 5
angle_acute: L8 l 78 14 12 86 92 86; L6 a 12 86 40 0 46
angle_obtuse: L8 l 8 20 46 82 94 82; L6 a 46 82 24 0 122
angle_right: L8 l 14 8 14 86 94 86; L6 l 14 56 44 56 44 86
animation: B c 64 36 30; L6 q 26 40 24 70 60 74; L6 q 10 52 12 90 46 90
antenna: L8 l 50 40 50 94; B c 50 30 11; L7 a 50 30 24 -50 50; L7 a 50 30 24 130 230; L7 a 50 30 40 -45 45; L7 a 50 30 40 135 225
anvil: B d M4 26 H28 V18 H96 V30 C78 32 66 42 64 56 L72 70 H80 V84 H26 V70 H34 L42 58 C24 54 8 44 4 26 Z
api: B c 50 50 14; B c 18 22 11; B c 82 22 11; B c 18 78 11; B c 82 78 11; L6 l 27 30 40 41; L6 l 73 30 60 41; L6 l 27 70 40 59; L6 l 73 70 60 59
application: {APP}
application_cog,application_settings: {APP}; @@cog 72 70 54
application_edit: {APP}; @@sg_edit 72 68 54
application_export: {APP}; HL8 l 50 62 90 62; HL8 l 74 46 92 62 74 78
application_import: {APP}; HL8 l 92 62 52 62; HL8 l 66 46 48 62 66 78
application_braces: {APP}; D6 d M40 40 Q32 40 32 48 V54 L27 59 L32 64 V70 Q32 78 40 78; D6 d M60 40 Q68 40 68 48 V54 L73 59 L68 64 V70 Q68 78 60 78
application_array: {APP}; D6 l 40 40 30 40 30 78 40 78; D6 l 60 40 70 40 70 78 60 78
application_brackets: {APP}; D6 l 38 44 22 59 38 74; D6 l 62 44 78 59 62 74
application_parentheses: {APP}; D6 q 38 40 26 59 38 78; D6 q 62 40 74 59 62 78
application_variable: {APP}; D6 l 40 48 60 70; D6 l 60 48 40 70; D5 q 26 42 18 59 26 76; D5 q 74 42 82 59 74 76
application_array_: {APP}
apps: {';'.join(f'K R {8+32*i} {8+32*j} 20 20 3' for i in range(3) for j in range(3))}
apps_box: B R 5 5 90 90 8; {';'.join(f'D R {20+22*i} {20+22*j} 14 14 2' for i in range(3) for j in range(3))}
arch: B d M50 4 C40 30 24 66 6 94 C20 86 32 80 40 78 C38 62 62 62 60 78 C68 80 80 86 94 94 C76 66 60 30 50 4 Z
archive: B R 5 10 90 22 3; B d M11 34 H89 V84 Q89 90 83 90 H17 Q11 90 11 84 Z; D7 l 38 50 62 50
arrange_bring_forward: K R 6 6 54 54 3; L7 l 72 40 94 40 94 94 40 94 40 72
arrange_bring_to_front: K R 26 26 48 48 3; L7 l 18 48 6 48 6 6 48 6 48 18; L7 l 82 52 94 52 94 94 52 94 52 82
arrange_send_backward: L7 R 6 6 54 54 3; K d M66 40 H94 V94 H40 V66 H66 Z
arrange_send_to_back: K R 6 6 42 42 3; K R 52 52 42 42 3; HL7 R 30 30 40 40 3
arrow_split_vertical_: @arrow_down
artboard: L7 R 14 14 72 72
aspect_ratio: L7 R 5 14 90 72 5; L7 l 20 48 20 30 40 30; L7 l 80 52 80 70 60 70
assistant: B R 10 6 80 74 7; K p 36 78 64 78 50 96; D p 50 20 57 36 74 43 57 50 50 66 43 50 26 43 43 36
asterisk: L11 l 50 8 50 92; L11 l 14 29 86 71; L11 l 14 71 86 29
asterisk_circle_outline: L7 c 50 50 43; L9 l 50 26 50 74; L9 l 29 38 71 62; L9 l 29 62 71 38
atm: L7 p 6 8 94 8 94 40 78 40 78 30 22 30 22 40 6 40; B R 26 42 48 50 3; D c 50 66 10
atom_variant: L6 e 50 50 44 17 30; L6 e 50 50 44 17 -30; L6 e 50 50 17 44; K c 50 50 8
attachment: L8 d M84 40 H28 A18 18 0 0 0 28 76 H82 A12 12 0 0 0 82 52 H32
audio_video: B R 4 22 92 48 5; D c 72 46 12; D6 l 14 36 48 36; D6 l 14 52 48 52; K R 12 74 14 8; K R 74 74 14 8
audio_input_rca: B c 50 62 28; D c 50 62 17; K c 50 62 7; L9 l 50 4 50 32
audio_input_stereo_minijack: B p 42 4 58 4 58 34 42 34; B R 34 38 32 40 5; L9 l 50 78 50 96; D5 l 42 16 58 16; D5 l 42 25 58 25
audio_input_xlr: B c 50 50 44; D c 34 40 8; D c 66 40 8; D c 50 68 8
augmented_reality: L7 l 6 26 6 6 26 6; L7 l 74 6 94 6 94 26; L7 l 94 74 94 94 74 94; L7 l 26 94 6 94 6 74; B p 50 22 74 36 74 64 50 78 26 64 26 36; D5 l 27 36 50 50 73 36; D5 l 50 50 50 77
aurora: L6 q 6 20 40 40 94 10
auto_download: L8 l 32 10 32 54; L8 l 16 40 32 56 48 40; L8 l 10 78 54 78; HK t 76 40 40 A; L7 l 62 88 90 88
auto_fix,wand: K p 8 80 58 30 70 42 20 92; K p 64 24 72 16 84 28 76 36; K p 26 6 30 16 40 20 30 24 26 34 22 24 12 20 22 16; K p 84 54 88 64 98 68 88 72 84 82 80 72 70 68 80 64; K p 88 0 90 6 96 8 90 10 88 16 86 10 80 8 86 6
auto_mode: L8 a 50 50 40 -160 110; K p 40 0 40 24 60 12; K t 50 52 44 A
auto_upload: L8 l 32 56 32 12; L8 l 16 26 32 10 48 26; L8 l 10 78 54 78; HK t 76 40 40 A; L7 l 62 88 90 88
autorenew: L9 a 50 50 36 20 170; L9 a 50 50 36 200 350; K p 96 24 96 54 68 44; K p 4 76 4 46 32 56
autorenew_off: @off_autorenew
av_timer: L7 a 50 50 42 -210 120; L7 l 50 8 50 28; L7 l 50 50 28 28; K c 50 50 9; K c 82 50 5; K c 18 50 5
axe_battle: L9 l 50 4 50 96; B d M46 16 C32 14 16 6 8 6 C16 24 16 42 8 60 C18 58 34 52 46 50 Z; B d M54 16 C68 14 84 6 92 6 C84 24 84 42 92 60 C82 58 66 52 54 50 Z
axis: L7 l 36 6 36 62; L7 l 24 18 36 4 48 18; L7 l 36 62 92 62; L7 l 80 50 94 62 80 74; L7 l 36 62 8 92; L7 l 6 74 6 94 26 94
axis_arrow: L7 l 36 6 36 62; K p 36 0 50 22 22 22; L7 l 36 62 92 62; K p 100 62 78 48 78 76; L7 l 36 62 12 88; K p 4 96 10 72 28 90
axis_x_arrow: L4 l 36 6 36 62; L8 l 36 62 86 62; K p 100 62 78 48 78 76; L4 l 36 62 8 92; K t 72 28 32 X
axis_y_arrow: L8 l 36 16 36 62; K p 36 0 50 22 22 22; L4 l 36 62 94 62; L4 l 36 62 8 92; K t 72 28 32 Y
axis_z_arrow: L4 l 36 6 36 62; L4 l 36 62 94 62; L8 l 36 62 14 86; K p 4 96 10 72 28 90; K t 70 30 32 Z
axis_x_y_arrow_lock: @axis_arrow; @@sg_lock 74 30 42
axis_x_rotate_clockwise: L6 l 4 50 96 50; HL7 a 50 50 32 -60 200; K p 8 66 34 64 16 86; K t 82 20 28 X
axis_x_rotate_counterclockwise: L6 l 4 50 96 50; HL7 a 50 50 32 -20 240; K p 92 66 66 64 84 86; K t 18 20 28 X
axis_y_rotate_clockwise: L6 l 50 4 50 96; HL7 a 50 50 32 -60 200; K p 8 66 34 64 16 86; K t 82 20 28 Y
axis_y_rotate_counterclockwise: L6 l 50 4 50 96; HL7 a 50 50 32 -20 240; K p 92 66 66 64 84 86; K t 18 20 28 Y
axis_z_rotate_clockwise: L6 l 12 88 88 12; HL7 a 50 50 32 -60 200; K p 8 66 34 64 16 86; K t 82 84 28 Z
axis_z_rotate_counterclockwise: L6 l 12 12 88 88; HL7 a 50 50 32 -20 240; K p 92 66 66 64 84 86; K t 18 84 28 Z
baby_: B c 50 22 17; B d M34 44 H66 L88 30 L94 40 L68 58 V68 L80 92 H66 L52 74 H48 L34 92 H20 L32 68 V58 L6 40 L12 30 Z
baby_buggy: B d M8 48 A40 40 0 0 1 48 8 V48 Z; B d M8 54 H78 Q78 76 54 76 H32 Q8 76 8 54 Z; L7 l 74 60 82 28 96 28; B c 26 88 8; B c 62 88 8
baby_carriage: B d M50 8 A40 40 0 0 1 90 48 H50 Z; B d M14 54 H90 Q88 76 64 76 H42 Q18 76 14 54 Z; L7 l 16 56 10 30 0 30; B c 36 88 8; B c 72 88 8
backburger: L9 l 24 18 94 18; L9 l 24 50 94 50; L9 l 24 82 94 82; HK p 0 50 28 26 28 74
forwardburger: L9 l 6 18 76 18; L9 l 6 50 76 50; L9 l 6 82 76 82; HK p 100 50 72 26 72 74
backspace: B p 28 14 95 14 95 86 28 86 4 50; D8 l 46 34 78 66; D8 l 78 34 46 66
backspace_reverse: B p 72 14 5 14 5 86 72 86 96 50; D8 l 22 34 54 66; D8 l 54 34 22 66
backup_restore: L8 a 54 50 40 -140 170; K p 0 44 28 44 14 64; K c 54 50 10
badge_account: B R 14 14 72 80 6; B R 38 4 24 16 4; D c 50 44 12; D d M28 80 C28 64 40 60 50 60 C60 60 72 64 72 80 Z
badge_account_horizontal: B R 4 24 92 66 6; B R 38 10 24 20 4; D c 30 50 10; D d M14 78 C14 64 24 62 30 62 C36 62 46 64 46 78 Z; D6 l 58 52 84 52; D6 l 58 68 78 68
bag_checked: B R 12 26 76 66 7; L8 d M34 26 V8 H66 V26; D8 l 32 58 46 72 70 46
bag_carry_on: B R 24 30 52 60 6; L7 d M38 30 V6 H62 V30; D5 l 40 42 40 78; D5 l 60 42 60 78; K c 34 95 5; K c 66 95 5
bag_carry_on_check: @bag_carry_on 42 50 92; @@sg_check 80 76 42
bag_carry_on_off: @off_bag_carry_on
bag_personal: B d M18 46 A32 32 0 0 1 82 46 V88 Q82 94 76 94 H24 Q18 94 18 88 Z; L7 d M38 16 V6 H62 V16; D5 R 32 58 36 22 3; D5 l 34 40 66 40
bag_suitcase: B R 14 24 72 64 7; L8 d M36 24 V6 H64 V24; D6 l 34 38 34 76; D6 l 66 38 66 76; K c 28 94 5; K c 72 94 5
balcony: L7 R 22 6 56 48; L6 l 50 6 50 54; L7 l 4 56 96 56; L6 l 12 56 12 92; L6 l 31 56 31 92; L6 l 50 56 50 92; L6 l 69 56 69 92; L6 l 88 56 88 92; L7 l 4 93 96 93
ballot: B R 8 6 84 88 5; D R 20 20 16 16; D R 20 42 16 16; D R 20 64 16 16; D6 l 46 28 80 28; D6 l 46 50 80 50; D6 l 46 72 80 72
ballot_recount: @ballot 42 50 92; @@sg_sync 76 72 46
bandage: B d M16 60 L60 16 A17 17 0 0 1 84 40 L40 84 A17 17 0 0 1 16 60 Z; D5 l 40 36 64 60; D5 l 36 40 60 64; D c 50 42 3.6; D c 42 50 3.6; D c 58 50 3.6; D c 50 58 3.6
bank: B p 50 6 94 30 94 38 6 38 6 30; K R 14 44 12 32; K R 44 44 12 32; K R 74 44 12 32; K R 6 82 88 12
bank_transfer: @bank 50 34 66; L7 l 14 84 86 84; L7 l 26 74 14 84 26 94; L7 l 74 74 86 84 74 94
bank_transfer_in: @bank 40 34 66; L8 l 90 84 40 84; L8 l 54 70 38 84 54 98
bank_transfer_out: @bank 40 34 66; L8 l 36 84 88 84; L8 l 74 70 90 84 74 98
barcode: K R 5 14 8 72; K R 18 14 4 72; K R 27 14 10 72; K R 43 14 5 72; K R 54 14 4 72; K R 64 14 9 72; K R 79 14 4 72; K R 88 14 7 72
barcode_scan: L7 l 5 24 5 6 24 6; L7 l 76 6 95 6 95 24; L7 l 95 76 95 94 76 94; L7 l 24 94 5 94 5 76; K R 20 24 6 52; K R 31 24 9 52; K R 46 24 5 52; K R 57 24 8 52; K R 71 24 8 52
barley_: K c 50 50 5
barn: B p 50 6 88 26 94 50 88 50 88 94 12 94 12 50 6 50 12 26; D5 R 30 56 40 38; D5 l 30 56 70 94; D5 l 70 56 30 94; D R 42 28 16 14
barrel: B d M20 8 H80 Q90 28 90 50 Q90 72 80 92 H20 Q10 72 10 50 Q10 28 20 8 Z; D6 l 14 30 86 30; D6 l 14 70 86 70
baseball_bat: B p 78 4 96 22 44 70 30 56; L9 l 32 68 12 88; K c 12 88 7; B c 26 24 12
baseball_diamond: B p 50 90 6 46 50 8 94 46; D p 50 74 28 50 50 32 72 50
bash: B p 50 3 91 26 91 74 50 97 9 74 9 26; D t 40 48 36 $; D6 l 56 66 74 66
basket: B d M8 42 H92 L84 92 H16 Z; L8 l 30 42 44 8; L8 l 70 42 56 8; D6 l 34 54 36 80; D6 l 50 54 50 80; D6 l 66 54 64 80
basket_fill: B d M8 50 H92 L84 94 H16 Z; L8 l 50 4 50 32; L8 l 34 20 50 36 66 20
basket_unfill: B d M8 50 H92 L84 94 H16 Z; L8 l 50 38 50 8; L8 l 34 22 50 6 66 22
basketball_hoop: B R 10 8 80 48 5; D6 R 34 24 32 20; K R 28 56 44 7; L5 l 32 64 40 94; L5 l 68 64 60 94; L5 l 34 78 66 78; L5 l 50 64 50 94
bathtub_: K c 50 50 5
battlenet_: K c 50 50 5
beaker: B d M22 8 H84 V14 L78 20 V84 Q78 92 70 92 H30 Q22 92 22 84 V24 L14 12 Z; D6 l 26 50 74 50; D c 42 66 6; D c 58 76 5
bed: L8 l 5 18 5 88; L8 l 95 62 95 88; B d M14 60 V38 H78 Q94 38 94 54 V72 H6 V60 Z; B c 27 48 9
bed_double: B d M12 48 V24 Q12 16 20 16 H80 Q88 16 88 24 V48 Z; D R 22 34 24 14; D R 54 34 24 14; B d M4 54 H96 V80 H4 Z; L7 l 10 80 10 92; L7 l 90 80 90 92
bed_king: B d M8 48 V20 Q8 12 16 12 H84 Q92 12 92 20 V48 Z; D R 18 32 28 16; D R 54 32 28 16; B d M2 54 H98 V80 H2 Z; L7 l 8 80 8 92; L7 l 92 80 92 92; D6 l 4 66 96 66
bed_queen: B d M12 48 V24 Q12 16 20 16 H80 Q88 16 88 24 V48 Z; D R 24 32 52 16; B d M4 54 H96 V80 H4 Z; L7 l 10 80 10 92; L7 l 90 80 90 92
bed_single: B d M24 48 V24 Q24 16 32 16 H68 Q76 16 76 24 V48 Z; D R 36 34 28 14; B d M16 54 H84 V80 H16 Z; L7 l 22 80 22 92; L7 l 78 80 78 92
bed_empty: L8 l 6 16 6 88; L8 l 94 46 94 88; K R 6 60 88 14
bed_clock: @bed 50 40 92; @@clock 74 74 46
beehive_outline,beehive_off_outline_: L6 d M32 8 H68 A9 9 0 0 1 68 26 H32 A9 9 0 0 1 32 8 Z; L6 d M20 28 H80 A9 9 0 0 1 80 48 H20 A9 9 0 0 1 20 28 Z; L6 d M14 50 H86 A10 10 0 0 1 86 70 H14 A10 10 0 0 1 14 50 Z; L6 d M20 72 H80 A9 9 0 0 1 80 92 H20 A9 9 0 0 1 20 72 Z; K c 50 72 8
beekeeper: B d M18 34 H82 L76 24 H66 L62 8 H38 L34 24 H24 Z; L6 R 28 38 44 26 6; L4 l 36 40 36 62; L4 l 50 40 50 62; L4 l 64 40 64 62; B d M12 94 C12 76 30 70 50 70 C70 70 88 76 88 94 Z
beer: B d M20 6 H80 L72 94 H28 Z; D d M27 22 H73 L72 34 H28 Z
bell_cancel_: @bell
bench: K R 6 28 88 10; K R 6 46 88 10; K R 2 62 96 9; L7 l 16 70 14 92; L7 l 84 70 86 92
betamax: B R 5 14 90 72 6; D c 32 46 12; D R 56 34 28 24; D7 l 16 74 84 74
binoculars: B d M16 34 L24 10 H40 V84 Q40 92 32 92 H12 Q4 92 4 84 V62 Z; B d M84 34 L76 10 H60 V84 Q60 92 68 92 H88 Q96 92 96 84 V62 Z; K R 40 34 20 22
bio: K t 50 50 50 BIO
biathlon: B c 62 16 10; L10 l 56 32 34 48 60 62 44 86; L8 l 8 92 90 92; L8 l 46 36 86 40
blender: B d M30 6 H78 L70 60 H38 Z; B d M34 66 H74 L80 94 H28 Z; L7 d M30 14 H14 V44 H34; D c 54 80 6; D5 l 60 20 58 48
blinds: K R 6 6 88 10 3; B R 12 20 76 10; B R 12 34 76 10; B R 12 48 76 10; B R 12 62 76 10; L5 l 80 72 80 90; K c 80 92 5
blinds_open: K R 6 6 88 10 3; B R 12 20 76 10; B R 12 34 76 10; L5 l 80 44 80 86; K c 80 90 5
blinds_vertical: K R 6 6 88 10 3; B R 10 20 14 72; B R 31 20 14 72; B R 55 20 14 72; B R 76 20 14 72
blinds_vertical_closed: K R 6 6 88 10 3; B R 10 20 18 72; B R 31 20 18 72; B R 52 20 18 72; B R 73 20 18 72
blinds_horizontal: @blinds
blinds_horizontal_closed: K R 6 6 88 10 3; B R 12 18 76 16; B R 12 36 76 16; B R 12 54 76 16; B R 12 72 76 16
block_helper: L10 c 50 50 41; L10 l 21 21 79 79
blood_bag: B d M24 14 H76 Q82 14 82 20 V62 Q82 74 70 74 H30 Q18 74 18 62 V20 Q18 14 24 14 Z; L7 l 40 74 40 96; L7 l 60 74 60 90; L7 l 36 4 64 4 64 14; D d M50 24 C58 38 64 44 64 52 A14 14 0 0 1 36 52 C36 44 42 38 50 24 Z
bluetooth: L8 l 24 28 74 72 50 94 50 6 74 28 24 72
bluetooth_audio: L8 l 10 28 56 72 34 94 34 6 56 28 10 72; L7 a 60 50 16 -45 45; L7 a 60 50 32 -45 45
bluetooth_connect: L8 l 24 28 74 72 50 94 50 6 74 28 24 72; K c 14 50 7; K c 86 50 7
bluetooth_transfer: L8 l 6 28 50 72 28 94 28 6 50 28 6 72; L6 l 74 90 74 34; L6 l 62 46 74 32 86 46; L6 l 92 20 92 76
blur: {';'.join(f'K c {20+20*i} {20+20*j} {[4,6.2,6.2,4][i]*[.8,1.1,1.1,.8][j]:.1f}' for i in range(4) for j in range(4))}
blur_linear: L7 l 6 8 6 92; {';'.join(f'K c {24+22*i} {14+18*j} {7-2*i}' for i in range(4) for j in range(5))}
blur_radial: {';'.join(f'K c {50+20*math.cos(math.radians(45*i)):.0f} {50+20*math.sin(math.radians(45*i)):.0f} 6.4;K c {50+39*math.cos(math.radians(45*i+22)):.0f} {50+39*math.sin(math.radians(45*i+22)):.0f} 4.6' for i in range(8))}
bolt_hex: B p 50 5 90 28 90 72 50 95 10 72 10 28; D c 50 50 18
book: {BOOK}
book_variant: B R 14 5 72 90 6; D p 28 6 50 6 50 44 39 34 28 44
book_open: B d M6 14 Q30 8 48 18 V90 Q30 80 6 86 Z; B d M94 14 Q70 8 52 18 V90 Q70 80 94 86 Z; D5 l 16 32 38 34; D5 l 16 48 38 50; D5 l 62 34 84 32; D5 l 62 50 84 48
book_open_variant: B d M6 14 Q30 8 48 18 V90 Q30 80 6 86 Z; B d M94 14 Q70 8 52 18 V90 Q70 80 94 86 Z
book_open_blank_variant: B d M6 14 Q30 8 48 18 V90 Q30 80 6 86 Z; B d M94 14 Q70 8 52 18 V90 Q70 80 94 86 Z
book_open_page_variant: B d M4 22 Q26 14 48 24 V92 Q26 82 4 88 Z; B d M52 24 L82 4 V68 L52 92 Z; L6 l 82 22 96 22 96 88 60 92
book_alphabet: {BOOK}; D t 50 42 42 A
book_cross: {BOOK}; D9 l 50 18 50 64; D9 l 36 34 64 34
book_music: {BOOK}; @?music_note 50 40 46
book_information_variant: {BOOK}; D c 50 20 6; D10 l 50 36 50 62
book_account: {BOOK}; D c 50 28 10; D d M30 62 C30 48 42 44 50 44 C58 44 70 48 70 62 Z
book_education: {BOOK}; D p 50 18 76 32 50 46 24 32; D6 l 36 42 36 56 64 56 64 42
book_heart: {BOOK}; @@sg_heart 74 74 44
book_marker: {BOOK}; D p 34 6 60 6 60 48 47 38 34 48
book_multiple: B R 24 4 70 74 6; D p 40 5 62 5 62 38 51 30 40 38; L7 l 8 24 8 94 80 94
book_lock: {BOOK}; @@sg_lock 74 74 46
book_remove_multiple: @book_multiple; @@sg_remove 76 72 42
book_arrow_down: {BOOK}; @@arrow_down_bold 76 72 46
bookmark: B d M22 5 H78 Q82 5 82 10 V95 L50 80 L18 95 V10 Q18 5 22 5 Z
bookmark_box: B R 6 6 88 88 7; D p 34 20 66 20 66 78 50 66 34 78
bookmark_music: @bookmark; @?music_note 50 40 50
bookmark_multiple: B d M34 5 H86 Q90 5 90 10 V78 L62 66 L34 78 Z; L7 l 10 24 10 94 38 82 66 94
bookmark_check: @bookmark; D9 l 34 38 46 52 68 28
bookmark_plus: @bookmark; D9 l 50 22 50 60; D9 l 31 41 69 41
bookmark_minus: @bookmark; D9 l 31 41 69 41
bookmark_remove: @bookmark; D9 l 36 27 64 55; D9 l 64 27 36 55
bookshelf: L7 l 4 90 96 90; B R 8 18 16 70; B R 28 8 18 80; B p 56 24 72 18 94 84 78 90; D5 l 10 34 22 34; D5 l 30 26 44 26
boom_gate: B R 8 30 24 62 4; B p 26 28 96 8 98 18 30 40; D6 l 44 24 50 34; D6 l 62 19 68 29; K R 4 88 32 8
boombox: B R 5 30 90 56 6; D c 28 58 14; D c 72 58 14; K c 28 58 5; K c 72 58 5; L7 l 16 30 16 12 84 12 84 30; D5 l 44 44 56 44
border_color: B p 60 6 80 26 34 72 14 72 14 52; K R 6 82 88 12
bottle_soda: B d M42 4 H58 V18 Q74 32 74 48 V88 Q74 94 68 94 H32 Q26 94 26 88 V48 Q26 32 42 18 Z; D R 28 48 44 24
bottle_soda_classic: B d M40 4 H60 V22 Q60 34 68 42 V54 Q62 60 68 68 V88 Q68 96 60 96 H40 Q32 96 32 88 V68 Q38 60 32 54 V42 Q40 34 40 22 Z; D5 l 40 14 60 14
bottle_tonic: B R 40 4 20 14 2; B d M42 20 H58 V28 Q78 34 78 52 V88 Q78 94 72 94 H28 Q22 94 22 88 V52 Q22 34 42 28 Z
bottle_tonic_plus: @bottle_tonic; D9 l 50 46 50 82; D9 l 32 64 68 64
bottle_tonic_skull: @bottle_tonic; D c 50 58 13; D R 42 68 16 12; K c 45 58 3.4; K c 55 58 3.4
box_cutter: B p 60 10 88 38 40 88 8 92 12 60; D5 l 28 58 44 74; D5 l 46 28 72 54; D c 62 38 5
box_shadow: L7 R 10 10 64 64; K R 80 20 8 66; K R 20 80 68 8
box: K t 50 50 54 box
bow_tie: B p 6 24 42 42 42 58 6 76; B p 94 24 58 42 58 58 94 76; B R 41 38 18 24 3
bow_arrow,bow: L7 q 20 6 76 22 94 80; L4 l 20 6 94 80; L6 l 8 92 66 34; K p 78 22 74 44 56 26; L6 l 8 78 22 78 22 92
boxing_glove: B d M30 80 V66 C10 52 14 12 44 12 H62 C86 12 90 42 82 54 L74 66 V80 Z; B R 26 84 52 10 3; D5 d M22 44 Q36 34 40 48 Q42 58 32 60
braille: K c 34 18 11; B c 68 18 9; K c 34 50 11; K c 68 50 11; B c 34 82 9; K c 68 82 11
bridge: L7 l 4 74 96 74; L8 l 24 16 24 94; L8 l 76 16 76 94; L6 q 4 44 14 36 24 18; L6 q 24 18 50 66 76 18; L6 q 76 18 86 36 96 44; L4 l 38 48 38 72; L4 l 50 56 50 72; L4 l 62 48 62 72
briefcase: B R 5 26 90 62 7; L8 d M34 26 V12 H66 V26; D5 l 5 54 42 54; D5 l 58 54 95 54; D R 44 49 12 11
briefcase_variant: B R 5 26 90 62 7; L8 d M34 26 V12 H66 V26
briefcase_account: B R 5 26 90 62 7; L8 d M34 26 V12 H66 V26; D c 50 48 9; D d M30 80 C30 66 42 62 50 62 C58 62 70 66 70 80 Z
briefcase_check: @briefcase_variant; D9 l 32 56 46 70 70 44
briefcase_download: @briefcase_variant; D8 l 50 36 50 74; D8 l 36 62 50 76 64 62
briefcase_upload: @briefcase_variant; D8 l 50 78 50 42; D8 l 36 54 50 40 64 54
brightness_1: K c 50 50 34
brightness_2: B d M34 8 A42 42 0 0 1 34 92 A56 56 0 0 0 34 8 Z
brightness_3: B d M40 8 A42 42 0 0 1 40 92 A50 50 0 0 0 40 8 Z
brightness_4: B p 50 4 63 18 82 18 82 37 96 50 82 63 82 82 63 82 50 96 37 82 18 82 18 63 4 50 18 37 18 18 37 18; D d M44 28 A24 24 0 1 1 44 72 A30 30 0 0 0 44 28 Z
brightness_5: B p 50 4 63 18 82 18 82 37 96 50 82 63 82 82 63 82 50 96 37 82 18 82 18 63 4 50 18 37 18 18 37 18; D c 50 50 22
brightness_6: B p 50 4 63 18 82 18 82 37 96 50 82 63 82 82 63 82 50 96 37 82 18 82 18 63 4 50 18 37 18 18 37 18; D d M50 26 A24 24 0 0 1 50 74 Z
brightness_7: B p 50 4 63 18 82 18 82 37 96 50 82 63 82 82 63 82 50 96 37 82 18 82 18 63 4 50 18 37 18 18 37 18; D5 c 50 50 24; D c 50 50 13
brightness_auto: B p 50 4 63 18 82 18 82 37 96 50 82 63 82 82 63 82 50 96 37 82 18 82 18 63 4 50 18 37 18 18 37 18; D t 50 50 34 A
brightness_percent: B p 50 4 63 18 82 18 82 37 96 50 82 63 82 82 63 82 50 96 37 82 18 82 18 63 4 50 18 37 18 18 37 18; D t 50 50 32 %
broadcast: @access_point
broadcast_off: @off_access_point
brush: B p 84 4 96 16 54 58 42 46; B d M36 50 L50 64 C50 84 34 94 6 92 C18 86 16 76 18 68 C20 56 28 50 36 50 Z
brush_variant: B R 38 4 24 34 4; B d M24 42 H76 L80 94 H20 Z; D5 l 36 60 36 94; D5 l 50 60 50 94; D5 l 64 60 64 94
bucket_outline: L6 d M14 28 H86 L78 92 H22 Z; L6 q 14 28 50 -8 86 28
buffer: B p 50 4 94 24 50 44 6 24; B p 50 60 6 40 16 36 50 51 84 36 94 40; B p 50 78 6 58 16 54 50 69 84 54 94 58; B p 50 96 6 76 16 72 50 87 84 72 94 76
buffet: B d M8 40 A42 42 0 0 1 92 40 Z; B R 8 52 84 38 4; D5 l 36 54 36 88; D5 l 64 54 64 88; K c 50 -2 5
bugle: B p 96 18 96 74 70 56 20 56 20 36 70 36; L7 l 4 46 20 46; L7 d M34 56 V74 H62 V56; L6 l 36 24 36 36; L6 l 50 24 50 36
bug_check: @bug; @@sg_check 76 76 42
bulkhead_light: B c 50 50 42; D5 c 50 50 26; D5 l 50 24 50 76; D5 l 24 50 76 50
bulldozer: B d M34 16 H62 L72 50 H84 V64 H16 V50 H34 Z; B d M22 68 H78 A12 12 0 0 1 78 92 H22 A12 12 0 0 1 22 68 Z; L9 l 96 44 92 92; L7 l 84 60 94 66; D R 42 24 16 20; D c 26 80 5; D c 50 80 5; D c 74 80 5
bullet: B d M42 6 C70 10 82 26 82 50 H18 C18 26 28 10 42 6 Z; B R 18 56 64 26; B R 14 86 72 9
bulletin_board: B R 5 8 90 84 5; D R 16 20 26 20; D R 54 20 28 30; D R 16 50 26 28; D R 54 62 28 18
bullhorn: B d M8 38 H40 L84 10 V82 L40 56 H8 Z; B d M18 60 H34 L42 92 H26 Z; L7 q 90 36 97 46 90 58
bullhorn_variant: B d M6 36 L82 8 V80 L6 58 Z; B d M22 64 L46 72 Q42 92 30 88 Q20 84 22 64 Z
bullseye: L7 c 50 50 42; L7 c 50 50 25; K c 50 50 9
bullseye_arrow: L7 c 44 56 36; L7 c 44 56 19; HL7 l 44 56 78 22; K p 70 12 88 -2 88 12 102 12 88 30 70 30
bunk_bed: L8 l 8 6 8 94; L8 l 92 6 92 94; K R 8 34 84 9; K R 8 78 84 9; B R 16 22 24 12 3; B R 16 66 24 12 3
bus: B d M16 14 Q16 6 24 6 H76 Q84 6 84 14 V78 Q84 84 78 84 H76 V92 H64 V84 H36 V92 H24 V84 H22 Q16 84 16 78 Z; D R 24 20 52 28; D c 32 66 6; D c 68 66 6
bus_side: B d M4 24 Q4 18 10 18 H82 Q90 18 92 26 L96 50 V72 H4 Z; D R 14 28 16 18; D R 36 28 16 18; D R 58 28 16 18; HB c 24 74 11; HB c 74 74 11
bus_double_decker: B d M12 6 H88 V82 H12 Z; D R 20 14 60 18; D R 20 42 60 18; HB c 30 84 10; HB c 72 84 10
bus_articulated_front: B d M4 26 Q4 18 12 18 H70 V72 H4 Z; D R 14 28 14 18; D R 34 28 14 18; L6 l 76 22 82 30 76 38 82 46 76 54 82 62 76 70; HB c 24 74 10; B R 88 18 10 54
bus_articulated_end: @bus_articulated_front 50 50 100 f
bus_school: @bus_side; K R 36 8 26 7
bus_electric: @bus 40 50 90; @@sg_flash 82 66 56
bus_multiple: B d M34 8 H88 Q94 8 94 14 V68 H88 V76 H78 V68 H44 V76 H34 V68 H28 V14 Q28 8 34 8 Z; D R 38 18 46 22; L7 l 10 28 10 92 74 92
bus_stop: B d M30 14 H86 Q92 14 92 20 V74 H86 V84 H76 V74 H52 V84 H42 V74 H36 V20; D R 46 24 38 20; L7 l 14 8 14 96; B R 4 6 20 24 3
bus_stop_covered: @bus_stop 54 58 84; K R 0 4 96 9
bus_stop_uncovered: @bus_stop
bus_clock: @bus 42 46 90; @@clock 76 74 48
cabin_a_frame: B p 50 4 96 92 4 92; D p 50 30 72 92 28 92; K R 43 66 14 26
cable_data: B R 4 36 30 28 4; B R 66 36 30 28 4; L7 l 34 50 66 50; D5 l 14 44 14 56; D5 l 24 44 24 56; D5 l 76 44 76 56; D5 l 86 44 86 56
cached: L9 a 50 50 34 0 180; L9 a 50 50 34 180 360; HK p 70 48 98 48 84 70; HK p 2 52 30 52 16 30
cake: B d M8 60 Q8 50 18 50 H82 Q92 50 92 60 V92 H8 Z; D5 q 8 66 22 74 36 66 50 74 64 66 78 74 92 66; K R 46 28 8 22; K c 50 16 6
calculator: B R 12 4 76 92 6; D R 24 14 52 18; {';'.join(f'D c {31+19*i} {48+16*j} 5.4' for i in range(3) for j in range(3))}
calculator_variant: B R 6 6 88 88 7; D6 l 28 20 28 40; D6 l 18 30 38 30; D6 l 60 30 82 30; D6 l 20 62 36 78; D6 l 36 62 20 78; D6 l 60 64 82 64; D6 l 60 76 82 76
call_made: L9 l 10 90 88 12; L9 l 34 12 88 12 88 66
call_received: L9 l 90 10 12 88; L9 l 66 88 12 88 12 34
call_merge: L9 l 50 10 50 54 14 90; L9 l 60 64 86 90; K p 50 0 72 28 28 28
call_missed: L9 l 6 36 44 74 94 24; L9 l 6 60 6 34 32 34
call_split: L9 l 50 94 50 56 14 20; L9 l 10 44 10 14 40 14; L9 l 60 46 90 16; L9 l 60 14 90 14 90 44
camcorder: B R 5 22 64 56 7; B p 72 42 95 26 95 74 72 58
video: @camcorder
video_vintage: B c 26 26 17; B c 56 28 13; B R 8 44 60 44 5; B p 72 58 95 46 95 86 72 74; D c 26 26 5; D c 56 28 4.5
camera: B d M8 26 Q8 20 14 20 H30 L38 10 H62 L70 20 H86 Q92 20 92 26 V82 Q92 88 86 88 H14 Q8 88 8 82 Z; D c 50 54 21; K c 50 54 12
camera_document: B R 20 60 60 34 3; B R 38 6 34 18 4; L7 l 72 14 88 14 88 80; D5 l 32 72 68 72; D5 l 32 83 56 83; K c 50 32 6
camera_enhance: @camera; HK p 82 62 87 74 99 79 87 84 82 96 77 84 65 79 77 74
camera_burst: B R 28 14 68 72 5; D p 38 74 56 44 70 62 78 54 90 74; L7 l 6 20 6 80; L7 l 17 16 17 84
camera_front: B R 24 4 52 92 7; D c 50 34 9; D d M32 66 C32 52 44 48 50 48 C56 48 68 52 68 66 Z
camera_rear: B R 24 4 52 92 7; D c 50 24 8; D5 l 34 80 66 80
camera_front_variant: @camera_front
camera_rear_variant: @camera_rear
camera_gopro: B R 6 16 88 70 7; D c 68 46 16; K c 68 46 8; D5 R 16 26 26 20; D7 l 16 70 40 70
camera_iris: B c 50 50 45; D5 l 50 6 72 46; D5 l 90 34 58 72; D5 l 86 74 34 66; D5 l 48 94 28 54; D5 l 10 66 42 28; D5 l 14 26 66 34
camera_metering_center: L7 l 6 26 6 8 28 8; L7 l 72 8 94 8 94 26; L7 l 94 74 94 92 72 92; L7 l 28 92 6 92 6 74; K c 50 50 13
camera_metering_matrix: L7 R 6 10 88 80 4; K c 50 50 9; L5 l 8 50 34 50; L5 l 66 50 92 50; L5 l 50 12 50 34; L5 l 50 66 50 88
camera_metering_partial: L7 R 6 10 88 80 4; L6 a 50 50 20 -60 60; L6 a 50 50 20 120 240; K c 50 50 7
camera_metering_spot: L7 R 6 10 88 80 4; K c 50 50 11
camera_party_mode: B c 50 50 44; D5 c 50 50 26; D c 50 50 12
camera_timer: L8 a 50 54 38 -150 70; L8 l 50 14 50 34; L8 l 18 24 50 54; K c 50 54 9
camera_wireless: @camera 44 58 86; HL6 a 72 32 14 0 90; HL6 a 72 32 27 0 90
camera_control: B R 36 20 60 60 7; D6 c 66 50 16; L7 l 6 50 30 50; L7 l 16 36 4 50 16 64
camera_marker: @camera; @@sg_marker 78 70 50
camera_switch: B d M8 26 Q8 20 14 20 H30 L38 10 H62 L70 20 H86 Q92 20 92 26 V82 Q92 88 86 88 H14 Q8 88 8 82 Z; D7 a 50 54 19 20 165; D7 a 50 54 19 200 345; D p 72 30 74 50 58 42; D p 28 78 26 58 42 66
camera_flip: @camera_switch
camera_retake: @camera_switch
camera_image: B d M8 26 Q8 20 14 20 H30 L38 10 H62 L70 20 H86 Q92 20 92 26 V82 Q92 88 86 88 H14 Q8 88 8 82 Z; D p 20 76 40 46 52 62 60 52 80 76; D c 70 36 5
camera_wireless_: @camera
candelabra: K R 40 86 20 8; L7 l 50 88 50 40; L7 d M14 40 V52 Q14 66 50 66 Q86 66 86 52 V40; K R 9 22 10 18; K R 45 22 10 18; K R 81 22 10 18
candelabra_fire: @candelabra 50 56 88; K e 18 14 5 9; K e 50 14 5 9; K e 82 14 5 9
cannabis: B d M50 4 C58 22 58 40 54 52 C62 36 76 24 90 20 C86 36 72 52 60 60 C70 58 84 60 94 68 C82 76 66 76 54 70 L70 88 L52 76 V96 H48 V76 L30 88 L46 70 C34 76 18 76 6 68 C16 60 30 58 40 60 C28 52 14 36 10 20 C24 24 38 36 46 52 C42 40 42 22 50 4 Z
caps_lock: B p 50 6 88 48 68 48 68 70 32 70 32 48 12 48; B R 32 80 36 13
car: {CAR}

car_side: B {CARS}; D p 40 30 52 30 52 43 30 43; D p 58 30 67 30 77 43 58 43; {WHL}
car_hatchback: B d M4 66 V46 L16 26 H56 L74 44 L92 48 Q96 50 96 58 V68 H6 Z; D p 14 44 22 33 34 33 34 44; D p 41 33 53 33 64 44 41 44; {WHL}
car_estate: B d M4 68 V28 Q4 24 9 24 H60 L74 42 L92 46 Q96 48 96 56 V68 Z; D R 11 32 18 11; D R 34 32 14 11; D p 53 32 57 32 66 43 53 43; {WHL}
car_convertible: B d M4 66 V50 Q22 42 40 48 H60 L52 28 L58 26 L72 47 Q96 48 96 58 V68 H6 Z; {WHL}; K c 34 36 6
car_pickup: B d M4 68 V46 H42 V26 H62 Q66 26 69 30 L78 46 H90 Q96 46 96 54 V68 Z; D p 49 34 60 34 68 46 49 46; {WHL}
car_lifted_pickup: B d M4 58 V36 H42 V16 H62 Q66 16 69 20 L78 36 H90 Q96 36 96 44 V58 Z; D p 49 24 60 24 68 36 49 36; HB c 26 72 17; HB c 74 72 17; D c 26 72 7; D c 74 72 7
car_sports: B d M4 66 V54 L26 48 L42 34 H60 L76 50 L92 54 Q96 56 96 62 V68 H6 Z; D p 36 48 46 40 57 40 64 48; {WHL}
car_limousine: B d M2 66 V50 L12 46 L22 30 H78 L86 44 L94 48 Q98 50 98 56 V66 Z; D R 26 36 14 10; D R 46 36 12 10; D R 64 36 10 10; HB c 20 67 10; HB c 80 67 10
car_electric: {CAR.split(';')[0]};{CAR.split(';')[1]}; K c 50 61 0.1; D p 52 48 38 66 48 66 46 80 62 60 52 60
car_wash: @car_side 50 60 92; L6 l 26 6 22 16; L6 l 44 6 40 16; L6 l 62 6 58 16; L6 l 80 6 76 16
car_connected: @car 50 62 72; L6 a 50 40 34 45 135; L6 a 50 40 20 50 130
car_wireless: @car_connected
car_battery: B R 5 28 90 60 5; K R 14 14 18 14; K R 68 14 18 14; D7 l 20 56 38 56; D7 l 62 56 80 56; D7 l 71 47 71 65
car_key: B c 26 34 18; D c 26 34 7; K p 38 42 66 70 56 80 28 52; K R 60 60 14 8; @@car 76 26 40
car_door: B d M12 90 V48 L46 10 H88 V90 Z; D p 24 48 50 20 78 20 78 48; D7 l 62 62 78 62
car_back: B d M20 24 Q22 18 29 18 H71 Q78 18 80 24 L90 50 V82 Q90 86 86 86 H80 Q76 86 76 82 V76 H24 V82 Q24 86 20 86 H14 Q10 86 10 82 V50 Z; D d M27 28 H73 L79 46 H21 Z; D R 16 56 18 9; D R 66 56 18 9; D5 l 40 62 60 62
car_brake_: L6 c 50 50 26; L6 a 50 50 42 135 225; L6 a 50 50 42 -45 45
car_brake_abs: @car_brake_; K t 50 50 17 ABS
car_brake_alert: @car_brake_; K R 46.500 34 7 20; K c 50 63 4.600
car_brake_hold: @car_brake_; K t 50 50 14 HOLD
car_brake_parking: @car_brake_; K t 50 50 30 P
car_brake_retarder: @car_brake_; K R 38 36 6 28; K R 56 36 6 28
car_brake_fluid_level: @car_brake_; L5 q 34 52 42 46 50 52 58 58 66 52
car_brake_low_pressure: @car_brake_; L6 l 50 36 50 62; L6 l 40 52 50 64 60 52
car_brake_temperature: @car_brake_; @thermometer 50 50 38
car_brake_worn_linings: L6 c 50 50 26; L6 a 50 50 42 140 160; L6 a 50 50 42 172 188; L6 a 50 50 42 200 220; L6 a 50 50 42 -40 -20; L6 a 50 50 42 -8 8; L6 a 50 50 42 20 40
car_esp: @car_side 50 32 72; L6 q 10 92 30 84 24 74 44 66; L6 q 52 92 72 84 66 74 86 66
car_traction_control: @car_esp
car_light_: B d M46 18 V82 C14 80 6 66 6 50 C6 34 14 20 46 18 Z
car_light_dimmed: @car_light_; L7 l 58 22 94 32; L7 l 58 42 94 52; L7 l 58 62 94 72; L7 l 58 82 94 92
car_light_high: @car_light_; L7 l 58 22 94 22; L7 l 58 41 94 41; L7 l 58 60 94 60; L7 l 58 79 94 79
car_light_fog: @car_light_; L7 l 58 22 90 32; L7 l 58 46 90 56; L7 l 58 70 90 80; L6 q 74 14 82 30 74 46 82 62 74 78 82 94
car_light_alert: @car_light_; K R 66 20 11 38; K c 71.500 74 7
car_parking_lights: @car_light_ 26 50 60; @car_light_ 74 50 60 f; L6 l 50 24 50 34; L6 l 50 66 50 76
car_defrost_front,car_windshield: B d M4 34 Q50 4 96 34 L84 76 Q50 62 16 76 Z; D6 q 36 32 30 42 38 50 32 60; D6 q 52 28 46 38 54 46 48 56; D6 q 68 32 62 42 70 50 64 60
car_defrost_rear: B R 6 16 88 62 6; D6 q 30 26 24 38 32 50 26 66; D6 q 50 26 44 38 52 50 46 66; D6 q 70 26 64 38 72 50 66 66
car_cruise_control: L7 a 50 56 40 -30 210; L7 l 50 56 66 34; K c 50 56 8; L6 l 50 16 50 26; L6 l 10 56 20 56; L6 l 80 56 90 56
car_speed_limiter: @car_cruise_control; K t 50 86 18 LIM
car_clutch: L6 c 50 50 24; K c 50 50 9; L7 a 50 50 40 110 250; L7 a 50 50 40 -70 70
car_coolant_level: L6 l 14 20 14 76 86 76 86 20; L6 q 20 50 32 42 44 50 56 58 68 50 80 42; L8 l 50 6 50 40; L6 l 58 12 68 12; L6 l 58 24 68 24
car_shift_pattern: L7 l 16 16 16 84; L7 l 50 16 50 84; L7 l 84 16 84 50; L7 l 16 50 84 50; B c 16 16 8; B c 16 84 8; B c 50 16 8; B c 50 84 8; B c 84 16 8
car_turbocharger: L6 d M4 20 H50 A32 32 0 1 1 20 52 V44; K c 50 52 14; L6 l 50 26 50 38; L6 l 50 66 50 78; L6 l 24 52 36 52; L6 l 64 52 76 52
car_tire_alert: L8 d M20 12 C6 40 6 60 22 82 H78 C94 60 94 40 80 12; K R 45 20 10 36; K c 50 70 6; L6 l 24 94 76 94
car_seat: B d M26 8 H42 L50 58 H78 Q86 58 86 68 V78 H34 Z; K R 30 84 54 9
car_seat_heater: @car_seat 40 50 92; L6 q 66 10 60 20 68 30 62 42; L6 q 84 10 78 20 86 30 80 42
car_seat_cooler: @car_seat 40 50 92; @flake6 78 28 44
car_child_seat: B c 40 22 12; B d M26 38 H44 L52 60 H76 V72 H40 Z; L7 d M14 12 C10 50 16 84 44 88 H84
car_2_plus: @car 38 60 76; K t 80 20 34 2+
car_3_plus: @car 38 60 76; K t 80 20 34 3+
car_door_lock: @car_door; @@sg_lock 28 74 44
car_emergency: B R 34 6 32 22 6; L6 l 10 14 24 18; L6 l 90 14 76 18; @car 50 68 64
car_select: L6 l 5 24 5 6 24 6; L6 l 76 6 95 6 95 24; L6 l 95 76 95 94 76 94; L6 l 24 94 5 94 5 76; @car 50 50 62
carabiner: L10 d M34 8 H60 A24 24 0 0 1 84 32 V40 L62 82 A20 20 0 0 1 24 78 V20 Q24 8 34 8; W9 l 12 44 40 34
card: {CARD}
card_text: {CARD}; D6 l 18 36 82 36; D6 l 18 52 82 52; D6 l 18 68 56 68
card_bulleted: {CARD}; D c 24 36 5; D c 24 52 5; D c 24 68 5; D6 l 38 36 82 36; D6 l 38 52 82 52; D6 l 38 68 66 68
card_bulleted_settings: {CARD}; D c 24 36 5; D c 24 52 5; D6 l 38 36 82 36; D6 l 38 52 82 52; K c 26 96 5; K c 50 96 5; K c 74 96 5
cards: B R 30 8 54 78 6; L6 l 20 18 6 24 24 88
cards_variant: B p 34 4 88 16 72 90 18 78; D p 53 30 66 49 52 66 40 47; L6 l 14 24 6 88 40 96
cards_playing: B R 34 6 54 74 6; D d M61 24 C72 34 78 42 72 50 C68 54 62 52 61 48 C60 52 54 54 50 50 C44 42 50 34 61 24 Z; D5 l 61 48 61 60; L6 l 24 16 8 22 28 92 52 86
carrot_: K c 50 50 5
cart: L8 l 2 10 16 10 32 62 82 62; B d M20 18 H94 L82 54 H30 Z; B c 38 82 9; B c 76 82 9
cart_variant: @cart
cart_off_: @cart
cart_heart: @cart 44 54 92; @@sg_heart 78 28 40
cash: B R 4 22 92 56 5; D c 50 50 13; D c 18 50 4; D c 82 50 4
cash_multiple: B R 18 14 80 50 4; D c 58 39 12; L7 l 6 30 6 80 82 80
cash_100: B R 4 22 92 56 5; D t 50 50 28 100
cash_register: B d M18 40 H82 L92 74 H8 Z; B R 5 78 90 14 2; B R 40 8 40 22 3; L6 l 60 30 60 40; {';'.join(f'D c {32+18*i} {50+12*j} 4' for i in range(3) for j in range(2))}
cash_refund: B R 18 34 78 46 4; D c 57 57 10; L7 d M6 62 V22 Q6 14 14 14 H52; K p 48 2 48 26 66 14
cash_fast: B R 26 24 70 52 4; D c 61 50 11; L6 l 4 34 18 34; L6 l 0 50 16 50; L6 l 6 66 18 66
cast: L7 d M6 30 V14 H94 V84 H64; K d M6 76 A14 14 0 0 1 20 90 H6 Z; L7 a 6 90 30 0 90; L7 a 6 90 48 0 90
cast_connected: L7 d M6 30 V14 H94 V84 H64; K R 30 28 50 42; W d M6 38 A52 52 0 0 1 58 90 H6 Z; K d M6 76 A14 14 0 0 1 20 90 H6 Z; L7 a 6 90 30 0 90; L7 a 6 90 46 0 90
cast_off: @off_cast
cast_audio: B R 24 6 68 88 5; D c 58 28 8; D c 58 64 17; W d M6 40 A52 52 0 0 1 56 94 H6 Z; K d M6 80 A14 14 0 0 1 20 94 H6 Z; L6 a 6 94 30 0 90; L6 a 6 94 44 0 90
cast_audio_variant: @cast_audio
cast_education: L7 d M6 30 V14 H94 V84 H64; K p 58 30 82 42 58 54 34 42; L6 d M44 48 V60 H72 V48; L7 a 6 90 30 0 90; L7 a 6 90 48 0 90
cast_variant: @cast
castle_: K c 50 50 5
cctv: B p 10 12 92 34 84 62 4 40; L8 l 40 52 34 74 10 74; L8 l 8 60 8 90; D c 74 46 5
ceiling_light: L7 l 50 4 50 26; B d M14 66 A36 36 0 0 1 86 66 Z; K c 50 76 9; L6 l 20 80 12 92; L6 l 80 80 88 92
ceiling_light_multiple: L6 l 28 4 28 24; L6 l 72 4 72 44; B d M8 52 A20 20 0 0 1 48 52 Z; B d M52 72 A20 20 0 0 1 92 72 Z; K c 28 60 6; K c 72 80 6
ceiling_fan: L7 l 50 4 50 40; B R 40 38 20 18 4; B d M40 44 L6 36 V54 L40 52 Z; B d M60 44 L94 36 V54 L60 52 Z
ceiling_fan_light: @ceiling_fan; B d M34 62 H66 A16 16 0 0 1 34 62 Z; L6 l 50 86 50 96; L6 l 26 80 18 90; L6 l 74 80 82 90
cellphone: {PHONE}
cellphone_basic: B R 26 14 48 82 7; K R 60 2 9 14 2; D R 34 24 32 22; {';'.join(f'D c {38+12*i} {58+13*j} 4' for i in range(3) for j in range(3))}
cellphone_dock: B R 30 6 40 72 5; D5 l 30 18 70 18; D5 l 30 64 70 64; K R 14 82 72 12 3
cellphone_link: L7 l 6 78 6 18 86 18; B R 62 34 32 58 4; D5 l 62 78 94 78; K R 0 82 56 10
cellphone_wireless: @cellphone 34 50 88; L7 a 58 50 16 -50 50; L7 a 58 50 32 -50 50
cellphone_sound: @cellphone_wireless
cellphone_nfc: @cellphone 34 50 88; L7 a 50 50 26 -45 45; L7 a 50 50 42 -45 45
cellphone_text: {PHONE}; D5 l 34 34 66 34; D5 l 34 48 66 48; D5 l 34 62 54 62
cellphone_screenshot: {PHONE}; D5 l 36 44 36 34 46 34; D5 l 64 52 64 62 54 62
cellphone_message: @cellphone 40 50 92; @@message_text 74 28 48
cellphone_arrow_down_variant: {PHONE}; D7 l 50 28 50 62; D7 l 36 50 50 64 64 50
cellphone_information: {PHONE}; D c 50 32 4.6; D7 l 50 44 50 66
cellphone_off: @off_cellphone
centos_: K c 50 50 5
certificate: B R 5 10 90 62 5; D6 l 18 28 60 28; D6 l 18 44 48 44; HB c 74 58 14; HK p 64 68 84 68 84 96 74 88 64 96
chair_rolling: B d M30 6 H66 V42 H30 Z; B R 22 50 56 13 4; L7 l 50 62 50 78; L7 l 22 88 50 76 78 88; K c 22 92 5; K c 50 92 5; K c 78 92 5
chair_school: B R 8 10 22 40 3; L7 l 18 50 22 64 62 64; L7 l 26 64 18 94; L7 l 58 64 68 94; K R 56 38 38 9 2; L7 l 80 46 62 64
chandelier: L6 l 50 4 50 34; L7 d M12 46 Q14 74 50 74 Q86 74 86 46; L6 l 50 34 50 74; K p 4 44 20 44 16 28 8 28; K p 80 44 96 44 92 28 84 28; K p 42 44 58 44 54 28 46 28; K c 50 84 7
charity: B R 24 48 52 46 4; D6 l 40 62 60 62; @sg_heart 50 24 44
chat: B d M50 10 C76 10 96 26 96 47 C96 68 76 84 50 84 C42 84 34 82 28 80 L8 92 L14 72 C7 65 4 56 4 47 C4 26 24 10 50 10 Z
chat_processing: @chat; D c 28 48 6.4; D c 50 48 6.4; D c 72 48 6.4
chat_sleep: @chat; D7 l 38 32 62 32 38 62 62 62
chat_alert: @chat; D R 45 22 10 28; D c 50 66 6
chat_question: @chat; D t 50 47 42 ?
check: L12 l 8 54 36 82 94 20
check_bold: L20 l 12 54 38 78 88 24
check_all: L9 l 2 54 24 76 66 28; L9 l 44 64 56 76 98 28
check_outline: L6 p 10 52 26 38 40 54 74 14 90 28 40 86
check_underline: L11 l 14 40 38 64 88 14; L8 l 10 90 90 90
check_network: B c 50 36 30; D8 l 36 36 46 48 66 26; L7 l 50 66 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
check_decagram: B p {' '.join(f'{50+r*math.sin(i*math.pi/10):.1f} {50-r*math.cos(i*math.pi/10):.1f}' for i in range(20) for r in [47 if i%2==0 else 38])}; D9 l 32 52 45 65 69 38
checkbook: B R 4 22 92 56 4; D6 l 14 38 50 38; D6 l 14 56 36 56; D6 l 50 64 86 64; D5 l 66 36 86 36
checkbox_blank: B R 9 9 82 82 9
checkbox_marked: B R 9 9 82 82 9; D11 l 26 52 43 69 75 34
checkbox_marked_outline: L7 d M84 46 V86 H14 V14 H62; L10 l 32 46 48 62 94 14
checkbox_intermediate: B R 9 9 82 82 9; D R 28 28 44 44
checkbox_intermediate_variant: B R 9 9 82 82 9; D10 l 28 50 72 50
checkbox_multiple_blank: B R 28 6 66 66 7; L7 l 8 26 8 92 74 92
checkbox_multiple_marked: B R 28 6 66 66 7; D9 l 42 40 55 53 80 26; L7 l 8 26 8 92 74 92
checkbox_blank_circle: B c 50 50 43
checkbox_marked_circle: B c 50 50 45; D11 l 27 52 43 68 74 35
checkbox_marked_circle_plus_outline_: L7 c 44 50 38
checkbox_multiple_blank_circle: B c 60 40 33; L7 a 40 60 33 100 350
checkbox_multiple_marked_circle: B c 60 40 33; D9 l 44 41 56 53 77 30; L7 a 40 60 33 100 350
checkbox_blank_badge: B R 9 15 76 76 9; HK c 82 18 15
checkbox_blank_off: @off_checkbox_blank
checkerboard: L6 R 7 7 86 86; K R 7 7 21.500 21.500; K R 50 7 21.500 21.500; K R 28.500 28.500 21.500 21.500; K R 71.500 28.500 21.500 21.500; K R 7 50 21.500 21.500; K R 50 50 21.500 21.500; K R 28.500 71.500 21.500 21.500; K R 71.500 71.500 21.500 21.500
chef_hat: B d M22 92 V60 C4 54 4 28 28 28 C32 6 68 6 72 28 C96 28 96 54 78 60 V92 Z; D5 l 24 78 76 78
chemical_weapon: B c 50 50 18; L9 d M50 32 C30 28 30 6 50 6 C70 6 70 28 50 32; L9 d M34 60 C28 80 6 70 14 54 C22 40 38 44 34 60; L9 d M66 60 C72 80 94 70 86 54 C78 40 62 44 66 60; D c 50 50 6
chili_hot,chili_hot_: @chili_mild 30 50 60; @chili_mild 56 50 60; @chili_mild 80 50 60
chili_medium: @chili_mild 34 50 72; @chili_mild 68 50 72
chili_off: @off_chili_mild
chip,integrated_circuit_chip: B R 20 20 60 60 5; D R 36 36 28 28 2; {';'.join(f'L6 l {30+20*i} 6 {30+20*i} 20;L6 l {30+20*i} 80 {30+20*i} 94;L6 l 6 {30+20*i} 20 {30+20*i};L6 l 80 {30+20*i} 94 {30+20*i}' for i in range(3))}
church: L7 l 50 2 50 24; L6 l 41 10 59 10; B p 50 22 72 42 72 94 28 94 28 42; B p 4 66 24 54 24 94 4 94; B p 96 66 76 54 76 94 96 94; D d M42 94 V74 A8 8 0 0 1 58 74 V94 Z
cigar: B p 26 56 78 32 84 44 32 68; K p 6 66 22 58 28 70 12 78; L6 q 86 28 94 18 84 8
circle: B c 50 50 44
circle_medium: K c 50 50 26
circle_small: K c 50 50 14
circle_half: L7 c 50 50 42; K d M50 8 A42 42 0 0 0 50 92 Z
circle_half_full: L7 c 50 50 42; K d M50 8 A42 42 0 0 1 50 92 Z
circle_double: L6 c 50 50 43; L6 c 50 50 27
circle_expand: K c 50 50 16; {rays(50,50,30,44,8)}
circle_opacity: L7 c 50 50 42; {';'.join(f'K R {x} {y} 11 11' for x,y in((50,14),(61,25),(72,36),(50,36),(61,47),(72,58),(50,58),(61,69),(50,80)))}
circle_multiple: B c 62 40 32; L7 a 40 60 33 90 360
circle_box: B R 6 6 88 88 8; D c 50 50 27
circle_edit_outline: L7 a 46 54 38 70 380; @@sg_edit 68 30 54
circular_saw: B c 42 56 32; D c 42 56 8; {rays(42,56,34,42,12,0,360,5)}; HB d M44 14 H86 V44 H70 V30 H44 Z
city: B d M36 4 H66 V34 H94 V94 H6 V44 H36 Z; D R 44 14 6 8; D R 54 14 6 8; D R 44 30 6 8; D R 54 30 6 8; D R 16 54 7 8; D R 16 72 7 8; D R 44 50 6 8; D R 54 50 6 8; D R 76 46 7 8; D R 76 62 7 8; D R 76 78 7 8; D R 44 72 16 22
city_variant: B R 38 6 28 88; B R 6 40 28 54; B R 70 26 24 68; D R 46 16 12 7; D R 46 32 12 7; D R 46 48 12 7; D R 14 52 12 7; D R 14 68 12 7; D R 77 38 10 7; D R 77 54 10 7; D R 77 70 10 7
clipboard: {CLIP}
clipboard_text: {CLIP}; D6 l 28 42 72 42; D6 l 28 58 72 58; D6 l 28 74 56 74
clipboard_list: {CLIP}; D c 30 42 4.600; D c 30 58 4.600; D c 30 74 4.600; D6 l 42 42 74 42; D6 l 42 58 74 58; D6 l 42 74 74 74
clipboard_check: {CLIP}; D10 l 30 58 44 72 72 42
clipboard_check_multiple: {CLIP}; D7 l 26 40 32 46 42 34; D7 l 26 68 32 74 42 62; D6 l 52 42 74 42; D6 l 52 70 74 70
clipboard_alert: {CLIP}; D R 45 34 10 30; D c 50 78 6.400
clipboard_account: {CLIP}; D c 50 46 11; D d M28 82 C28 66 42 62 50 62 C58 62 72 66 72 82 Z
clipboard_arrow_down: {CLIP}; D9 l 50 34 50 74; D9 l 34 62 50 78 66 62
clipboard_arrow_up: {CLIP}; D9 l 50 82 50 42; D9 l 34 54 50 38 66 54
clipboard_arrow_left: {CLIP}; D9 l 74 60 32 60; D9 l 46 44 30 60 46 76
clipboard_arrow_right: {CLIP}; D9 l 26 60 68 60; D9 l 54 44 70 60 54 76
clipboard_flow: {CLIP}; D6 l 32 44 32 74 68 74; D6 l 56 62 68 74 56 86; D6 l 32 44 60 44
clipboard_pulse: {CLIP}; D6 l 20 60 36 60 44 42 56 78 62 60 80 60
clipboard_play: {CLIP}; D p 38 36 72 58 38 80
clipboard_plus: {CLIP}; D9 l 50 38 50 78; D9 l 30 58 70 58
clipboard_minus: {CLIP}; D9 l 30 58 70 58
clipboard_remove: {CLIP}; D9 l 34 42 66 74; D9 l 66 42 34 74
clipboard_text_multiple: B R 26 14 66 66 5; HB R 44 6 30 14 3; D6 l 38 38 80 38; D6 l 38 56 68 56; L7 l 8 30 8 94 76 94
clipboard_multiple: B R 26 14 66 66 5; HB R 44 6 30 14 3; L7 l 8 30 8 94 76 94
clipboard_edit: {CLIP}; @@sg_edit 72 68 56
clipboard_file: {CLIP}; D p 34 34 56 34 68 46 68 82 34 82
clippy: L6 d M36 40 V74 A14 14 0 0 0 64 74 V26 A20 20 0 0 0 24 26 V76 A26 26 0 0 0 76 76 V44; HK c 34 34 6; HK c 58 34 6
close: L11 l 14 14 86 86; L11 l 86 14 14 86
close_thick: L18 l 18 18 82 82; L18 l 82 18 18 82
close_outline: L6 p 20 8 50 38 80 8 92 20 62 50 92 80 80 92 50 62 20 92 8 80 38 50 8 20
close_network: B c 50 36 30; D8 l 38 24 62 48; D8 l 62 24 38 48; L7 l 50 66 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
close_octagon: B p 32 6 68 6 94 32 94 68 68 94 32 94 6 68 6 32; D10 l 32 32 68 68; D10 l 68 32 32 68
closed_caption: B R 5 14 90 72 8; D8 a 34 50 13 50 310; D8 a 67 50 13 50 310
cloud_download: @cloud; D9 l 50 38 50 68; D9 l 36 56 50 71 64 56
cloud_upload: @cloud; D9 l 50 72 50 42; D9 l 36 54 50 39 64 54
cloud_check,cloud_check_variant: @cloud; D9 l 34 56 46 68 68 44
cloud_print: B d M22 58 A18 18 0 0 1 22 30 A28 28 0 0 1 74 26 A20 20 0 0 1 78 62 Z; HB R 26 48 48 14; HB R 32 70 36 24
cloud_braces: @cloud; D6 d M42 42 Q36 42 36 48 V53 L32 57 L36 61 V66 Q36 72 42 72; D6 d M58 42 Q64 42 64 48 V53 L68 57 L64 61 V66 Q64 72 58 72
cloud_tags: @cloud; D7 l 40 46 28 58 40 70; D7 l 60 46 72 58 60 70
cloud_circle: B c 50 50 45; D d M32 66 A12 12 0 0 1 30 43 A18 18 0 0 1 66 40 A13 13 0 0 1 66 66 Z
cloud_alert: @cloud; D R 45 32 10 24; D c 50 68 6
cloud_question: @cloud; D t 50 54 36 ?
cloud_sync,cloud_refresh,cloud_refresh_variant: @cloud; D7 a 50 56 14 20 170; D7 a 50 56 14 200 350
cloud_percent: @cloud; D t 50 56 32 %
cloud_lock: @cloud; @@sg_lock 72 72 48
cloud_lock_open: @cloud; @@sg_lock_open 72 72 48
cloud_search: @cloud; @@sg_search 70 72 52
cloud_cancel: @cloud; @@sg_cancel 74 74 44
club_: K c 50 50 5
coach_lamp: L7 l 14 8 14 92; L6 d M14 20 H50 V30; B p 34 32 66 32 74 70 26 70; K R 40 74 20 8; D5 l 44 34 40 68; D5 l 56 34 60 68
coach_lamp_variant: @coach_lamp
coat_rack: L8 l 50 8 50 88; L7 l 24 92 50 78 76 92; L7 q 50 30 26 30 22 16; L7 q 50 30 74 30 78 16; L7 q 50 50 34 50 32 38; L7 q 50 50 66 50 68 38; K c 50 7 6
code_braces: L8 d M38 10 H32 Q22 10 22 22 V38 Q22 50 10 50 Q22 50 22 62 V78 Q22 90 32 90 H38; L8 d M62 10 H68 Q78 10 78 22 V38 Q78 50 90 50 Q78 50 78 62 V78 Q78 90 68 90 H62
code_brackets: L9 l 36 12 16 12 16 88 36 88; L9 l 64 12 84 12 84 88 64 88
code_array: L7 l 24 10 10 10 10 90 24 90; L7 l 76 10 90 10 90 90 76 90; B R 28 28 44 44 4
code_parentheses: L9 q 38 8 16 28 16 72 38 92; L9 q 62 8 84 28 84 72 62 92
code_parentheses_box: B R 5 5 90 90 8; D8 q 42 24 28 38 28 62 42 76; D8 q 58 24 72 38 72 62 58 76
code_braces_box: B R 5 5 90 90 8; D7 d M42 24 Q32 24 32 34 V43 L25 50 L32 57 V66 Q32 76 42 76; D7 d M58 24 Q68 24 68 34 V43 L75 50 L68 57 V66 Q68 76 58 76
code_json: @code_braces; K c 38 52 4.600; K c 50 52 4.600; K c 62 52 4.600
code_string: K t 50 50 34 "a"; L7 l 18 10 6 10 6 90 18 90; L7 l 82 10 94 10 94 90 82 90
code_tags: L9 l 32 20 6 50 32 80; L9 l 68 20 94 50 68 80
code_tags_check: L8 l 26 14 6 34 26 54; L8 l 52 14 72 34 52 54; L10 l 44 74 58 88 94 50
code_equal: L7 l 20 14 6 50 20 86; L7 l 80 14 94 50 80 86; L8 l 34 40 66 40; L8 l 34 60 66 60
code_not_equal,code_not_equal_variant: @code_equal; L7 l 60 26 40 74
code_greater_than: L7 l 20 14 6 50 20 86; L7 l 80 14 94 50 80 86; L8 l 38 30 64 50 38 70
code_less_than: L7 l 20 14 6 50 20 86; L7 l 80 14 94 50 80 86; L8 l 62 30 36 50 62 70
code_greater_than_or_equal: L7 l 20 14 6 50 20 86; L7 l 80 14 94 50 80 86; L8 l 38 26 62 42 38 58; L8 l 38 74 64 74
code_less_than_or_equal: L7 l 20 14 6 50 20 86; L7 l 80 14 94 50 80 86; L8 l 62 26 38 42 62 58; L8 l 36 74 62 74
coffee: B d M8 14 H76 V58 Q76 74 60 74 H24 Q8 74 8 58 Z; L8 d M76 22 H84 A12 12 0 0 1 84 48 H76; K R 4 82 78 10 2
coffee_to_go: B R 20 6 60 14 4; B d M24 24 H76 L70 94 H30 Z; D R 29 42 42 26
coffee_maker: B d M12 6 H88 V24 H40 V80 H88 V94 H12 Z; B d M52 38 H86 L80 74 H56 Z; K R 62 28 14 8
coffee_maker_check: @coffee_maker; @@sg_check 78 78 40
coffin: B p 38 4 62 4 80 34 66 96 34 96 20 34; D8 l 50 20 50 66; D8 l 36 36 64 36
cog_clockwise: @cog 50 50 60; L7 a 50 50 44 -20 200; K p 0 56 16 34 26 60
cog_counterclockwise: @cog 50 50 60; L7 a 50 50 44 -20 200; K p 100 56 84 34 74 60
cog_box: B R 5 5 90 90 8; @?cog 50 50 66
cog_transfer: @cog 50 40 72; L7 l 14 90 86 90; L7 l 26 82 14 90 26 98; L7 l 74 82 86 90 74 98
cog_pause: @cog; @@sg_pause 78 76 42
cog_play: @cog; @@sg_play 78 76 42
cog_stop: @cog; @@sg_stop 78 76 38
collage: B R 5 5 50 42 3; B R 62 5 33 42 3; B R 5 54 33 41 3; B R 45 54 50 41 3
collapse_all: L6 l 24 6 94 6 94 76; B R 6 22 72 72 5; D8 l 24 58 60 58
expand_all: L6 l 24 6 94 6 94 76; B R 6 22 72 72 5; D8 l 24 58 60 58; D8 l 42 40 42 76
color_helper: K R 6 78 88 16 2; B p 60 6 84 30 44 66 16 70 22 44
comma: B d M38 40 H62 V62 L48 88 H34 L44 62 H38 Z
comma_box: B R 5 5 90 90 8; D p 40 42 62 42 62 58 50 78 38 78 46 58 40 58
comma_circle: B c 50 50 45; D p 40 42 62 42 62 58 50 78 38 78 46 58 40 58
comment: {BUB2}
comment_text: {BUB2}; D6 l 20 28 80 28; D6 l 20 42 80 42; D6 l 20 56 56 56
comment_processing: {BUB2}; D c 28 41 6; D c 50 41 6; D c 72 41 6
comment_account: {BUB2}; D c 50 30 9; D d M28 62 C28 48 42 44 50 44 C58 44 72 48 72 62 Z
comment_alert: {BUB2}; D R 45 18 10 26; D c 50 58 5.500
comment_check: {BUB2}; D9 l 32 42 45 55 70 28
comment_question: {BUB2}; D t 50 41 42 ?
comment_quote: {BUB2}; D p 24 24 44 24 44 42 36 58 26 58 32 42 24 42; D p 56 24 76 24 76 42 68 58 58 58 64 42 56 42
comment_eye: {BUB2}; D6 d M20 41 Q50 12 80 41 Q50 70 20 41 Z; D c 50 41 7
comment_multiple: B d M32 6 H90 Q95 6 95 11 V56 Q95 61 90 61 H66 L50 77 V61 H32 Q27 61 27 56 V11 Q27 6 32 6 Z; L7 d M8 26 V76 H28 V92 L44 82
comment_edit: {BUB2}; @@sg_edit 66 48 56
comment_search: {BUB2}; D7 c 46 36 14; D8 l 57 47 70 60
comment_remove,comment_remove_outline_: {BUB2}; D8 l 36 28 64 56; D8 l 64 28 36 56
comment_plus: {BUB2}; D8 l 50 22 50 60; D8 l 31 41 69 41
comment_minus: {BUB2}; D8 l 31 41 69 41
comment_arrow_left: {BUB2}; D8 l 74 41 30 41; D8 l 44 26 28 41 44 56
comment_arrow_right: {BUB2}; D8 l 26 41 70 41; D8 l 56 26 72 41 56 56
comment_bookmark: {BUB2}; D p 36 9 64 9 64 56 50 44 36 56
comment_flash: {BUB2}; D p 56 14 34 46 48 46 44 68 66 36 52 36
compare: L7 R 8 14 84 72 3; K R 8 14 42 72; L7 l 50 4 50 96
compare_horizontal: L8 l 6 32 80 32; L8 l 64 16 82 32 64 48; L8 l 94 68 20 68; L8 l 36 52 18 68 36 84
compare_vertical: L8 l 32 94 32 20; L8 l 16 36 32 18 48 36; L8 l 68 6 68 80; L8 l 52 64 68 82 84 64
compare_remove: @compare; @@sg_remove 78 74 42
compass: B c 50 50 45; D p 72 28 58 58 28 72 42 42; K c 50 50 5
compass_rose: B p 50 2 60 40 98 50 60 60 50 98 40 60 2 50 40 40; L5 l 26 26 38 38; L5 l 74 26 62 38; L5 l 74 74 62 62; L5 l 26 74 38 62; D c 50 50 6
compost: B d M10 92 L18 48 H82 L90 92 Z; K c 34 34 6; K c 62 30 7; B d M48 40 C46 24 54 12 70 8 C70 24 62 36 48 40 Z; D6 l 26 66 74 66
cone: B d M50 4 L90 80 C90 98 10 98 10 80 Z; D5 q 10 80 30 72 50 71 70 72 90 80
connection: L10 l 92 8 74 26; B p 56 22 78 44 66 56 44 34; B p 22 56 44 78 32 90 10 68; L10 l 8 92 20 80; L7 l 34 46 44 56; L7 l 46 34 56 44; L7 l 40 52 32 60; L7 l 52 40 60 32
console: B R 5 10 90 80 7; D8 l 20 34 38 50 20 66; D8 l 46 68 72 68
console_line: L10 l 10 22 38 50 10 78; L10 l 46 80 92 80
console_network: B R 14 6 72 58 6; D7 l 28 24 40 34 28 44; D7 l 46 48 64 48; L7 l 50 64 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
consolidate: K c 50 50 13; L7 l 10 10 32 32; L7 l 32 16 32 32 16 32; L7 l 90 90 68 68; L7 l 68 84 68 68 84 68; L7 l 90 10 68 32; L7 l 68 16 68 32 84 32; L7 l 10 90 32 68; L7 l 16 68 32 68 32 84
contacts: B R 8 14 84 72 7; K R 18 2 64 7; K R 18 91 64 7; D c 50 40 12; D d M26 74 C26 60 40 56 50 56 C60 56 74 60 74 74 Z
contacts_outline: L6 R 8 14 84 72 7; K R 18 2 64 7; K R 18 91 64 7; K c 50 40 12; K d M26 76 C26 60 40 56 50 56 C60 56 74 60 74 76 Z
contactless_payment: L8 a 0 50 40 -40 40; L8 a 0 50 60 -40 40; L8 a 0 50 80 -40 40; K c 22 50 8
contain: L7 R 6 6 88 88; K R 22 40 56 20
contain_end: L7 R 6 6 88 88; K R 60 22 20 56
contain_start: L7 R 6 6 88 88; K R 20 22 20 56
content_copy: L7 l 12 74 12 6 66 6; B R 28 22 62 74 6
content_cut: @scissors_
scissors_: L9 l 30 70 80 8; L9 l 70 70 20 8; L8 c 24 80 13; L8 c 76 80 13
content_duplicate: B R 28 28 62 62 5; D8 l 59 42 59 76; D8 l 42 59 76 59; L7 l 10 70 10 10 70 10
content_paste: @clipboard; D6 l 28 42 72 42; D6 l 28 58 72 58; D6 l 28 74 56 74
content_save: B d M12 6 H76 L94 24 V88 Q94 94 88 94 H12 Q6 94 6 88 V12 Q6 6 12 6 Z; D R 18 16 46 20; D c 50 67 14
content_save_all: B d M28 5 H80 L95 20 V72 Q95 77 90 77 H28 Q23 77 23 72 V10 Q23 5 28 5 Z; D R 34 14 36 16; D c 58 54 11; L7 l 8 24 8 92 78 92
content_save_settings: @content_save 50 42 84; K c 26 94 5; K c 50 94 5; K c 74 94 5
content_save_edit: @content_save; @@sg_edit 72 66 56
content_save_move: @content_save; @@arrow_right_bold 76 74 44
contrast: B R 6 6 88 88 7; D p 88 12 88 88 12 88; D7 l 20 32 44 32; D7 l 32 20 32 44; K R 54 66 24 7
contrast_box: @contrast
contrast_circle: B c 50 50 45; D d M82 18 A45 45 0 0 1 18 82 Z; D7 l 24 38 46 38; D7 l 35 27 35 49; K R 54 60 22 7
controller_classic: B d M28 24 H72 C88 24 96 40 96 58 C96 80 80 84 70 70 H30 C20 84 4 80 4 58 C4 40 12 24 28 24 Z; D7 l 30 38 30 58; D7 l 20 48 40 48; D c 66 54 5; D c 76 42 5
cookie_: K c 50 50 5
countertop: K R 2 40 96 10; B R 10 54 80 40; D5 l 50 54 50 94; L7 d M40 40 V18 Q40 8 52 8 Q62 8 62 20; D5 l 40 66 40 76; D5 l 60 66 60 76
cow_off: @off_cow
cpu_64_bit: B R 18 18 64 64 6; D t 50 50 32 64; {';'.join(f'L6 l {32+18*i} 5 {32+18*i} 18;L6 l {32+18*i} 82 {32+18*i} 95;L6 l 5 {32+18*i} 18 {32+18*i};L6 l 82 {32+18*i} 95 {32+18*i}' for i in range(3))}
cpu_32_bit: B R 18 18 64 64 6; D t 50 50 32 32; {';'.join(f'L6 l {32+18*i} 5 {32+18*i} 18;L6 l {32+18*i} 82 {32+18*i} 95;L6 l 5 {32+18*i} 18 {32+18*i};L6 l 82 {32+18*i} 95 {32+18*i}' for i in range(3))}
cradle: L7 l 10 8 10 80; L7 l 90 8 90 80; B d M18 34 H82 Q80 72 50 72 Q20 72 18 34 Z; L7 q 4 92 50 80 96 92
crane: L8 l 28 94 28 8; L7 l 8 26 92 26; L6 l 28 8 84 26; L6 l 76 26 76 52; B R 66 52 20 16; K R 14 88 30 7; K R 10 26 12 16
creation,sparkle,shimmer_: K p 44 14 54 42 82 52 54 62 44 90 34 62 6 52 34 42; K p 80 4 85 16 97 21 85 26 80 38 75 26 63 21 75 16; K p 82 70 86 79 95 83 86 87 82 96 78 87 69 83 78 79
credit_card: B R 5 16 90 68 7; K R 5 28 90 14; D R 5 30 90 13; D6 l 16 66 40 66
credit_card_outline: L7 R 5 16 90 68 7; K R 5 30 90 15; L6 l 16 66 40 66
credit_card_chip: B R 5 16 90 68 7; D R 16 34 20 16 3; D6 l 16 66 56 66
credit_card_fast: B R 26 20 70 58 6; D R 26 34 70 11; L6 l 4 32 18 32; L6 l 0 50 16 50; L6 l 6 68 18 68
credit_card_multiple: B R 20 8 76 56 6; D R 20 20 76 11; L7 l 6 30 6 82 80 82
credit_card_scan: L7 l 5 24 5 6 24 6; L7 l 76 6 95 6 95 24; L7 l 95 76 95 94 76 94; L7 l 24 94 5 94 5 76; K R 18 28 64 44 4; W R 18 38 64 9
credit_card_wireless: B R 5 34 72 56 6; D R 5 46 72 11; HL7 a 60 30 16 0 90; HL7 a 60 30 30 0 90
credit_card_marker: @credit_card; @@sg_marker 78 64 54
credit_card_settings: @credit_card 50 40 92; K c 26 92 5; K c 50 92 5; K c 74 92 5
credit_card_refund: @credit_card; @@sg_return 74 76 44
credit_card_check: @credit_card; @@sg_check 76 74 44
cricket: B p 60 6 72 18 36 72 12 90 6 82 26 58; L8 l 66 12 74 2; K c 78 74 11
crop: L8 l 26 4 26 74 96 74; L8 l 4 26 74 26 74 96
crop_free: L8 l 8 34 8 8 34 8; L8 l 66 8 92 8 92 34; L8 l 92 66 92 92 66 92; L8 l 34 92 8 92 8 66
crop_landscape: L8 R 6 20 88 60 4
crop_portrait: L8 R 20 6 60 88 4
crop_square: L8 R 10 10 80 80 4
crop_rotate: L7 l 30 18 30 70 82 70; L7 l 18 30 70 30 70 82; L6 a 50 50 47 10 80; L6 a 50 50 47 190 260
cross_bolnisi: B d M42 50 Q42 28 26 14 Q50 22 74 14 Q58 28 58 42 Q72 42 86 26 Q78 50 86 74 Q72 58 58 58 Q58 72 74 86 Q50 78 26 86 Q42 72 42 58 Q28 58 14 74 Q22 50 14 26 Q28 42 42 42 Z
cross_outline: L6 p 40 6 60 6 60 28 82 28 82 48 60 48 60 94 40 94 40 48 18 48 18 28 40 28
crosshairs: L7 c 50 50 31; L7 l 50 4 50 34; L7 l 50 66 50 96; L7 l 4 50 34 50; L7 l 66 50 96 50
crosshairs_gps: L7 c 50 50 31; K c 50 50 13; L7 l 50 4 50 19; L7 l 50 81 50 96; L7 l 4 50 19 50; L7 l 81 50 96 50
crosshairs_question: L7 c 50 50 31; K t 50 50 34 ?; L7 l 50 4 50 19; L7 l 50 81 50 96; L7 l 4 50 19 50; L7 l 81 50 96 50
crowd: {';'.join(f'K c {x} {y} 7;K d M{x-11} {y+24} C{x-11} {y+12} {x-4} {y+10} {x} {y+10} C{x+4} {y+10} {x+11} {y+12} {x+11} {y+24} Z' for x,y in((26,12),(50,12),(74,12),(14,38),(38,38),(62,38),(86,38),(26,66),(50,66),(74,66)))}
crown_circle: B c 50 50 45; D p 22 36 36 50 50 28 64 50 78 36 72 70 28 70
cryengine: B c 50 50 44; D c 50 50 12
cube: B p 50 4 91 27 91 73 50 96 9 73 9 27; D5 l 11 28 50 50 89 28; D5 l 50 50 50 94
cube_send: B p 64 12 96 30 96 68 64 86 32 68 32 30; D5 l 34 31 64 48 94 31; D5 l 64 48 64 84; L6 l 4 36 24 36; L6 l 4 50 24 50; L6 l 4 64 24 64
cube_scan: L7 l 5 24 5 6 24 6; L7 l 76 6 95 6 95 24; L7 l 95 76 95 94 76 94; L7 l 24 94 5 94 5 76; B p 50 20 77 35 77 65 50 80 23 65 23 35; D5 l 25 36 50 50 75 36; D5 l 50 50 50 78
cube_unfolded: L7 p 32 8 56 8 56 32 94 32 94 56 68 56 68 92 44 92 44 68 6 68 6 44 32 44; L5 l 32 44 44 44 44 68; L5 l 32 32 56 32 56 44; L5 l 68 32 68 56; L5 l 44 56 68 56
cube_off: @off_cube
cup: B d M16 6 H84 L74 94 H26 Z
cup_water: B d M16 6 H84 L74 94 H26 Z; D p 23 14 77 14 74 36 26 36
cupboard: B R 10 6 80 82 3; D5 l 50 6 50 88; D c 41 48 4.600; D c 59 48 4.600; L7 l 20 88 20 96; L7 l 80 88 80 96
current_ac: L9 q 6 50 18 24 32 24 50 50 68 76 82 76 94 50
current_dc: L9 l 6 36 94 36; L9 l 6 64 26 64; L9 l 40 64 60 64; L9 l 74 64 94 64
cursor_default: B p 22 4 84 60 56 62 72 92 58 98 44 68 22 86
cursor_default_click: B p 36 28 92 78 66 80 78 100 66 104 54 84 36 98; L7 l 30 4 30 16; L7 l 4 30 16 30; L7 l 12 12 20 20; L7 l 50 10 42 18
cursor_default_gesture: @cursor_default 64 62 76; L7 q 6 30 4 8 28 6 44 20 34 34
cursor_move: @arrow_all
cursor_pointer,hand_pointing_right_: B d M34 94 L10 62 Q14 50 26 58 L34 64 V14 Q41 4 48 14 V44 L80 52 Q90 56 88 68 L80 94 Z
cursor_text: L8 d M32 8 Q50 8 50 20 Q50 8 68 8; L8 l 50 16 50 84; L8 d M32 92 Q50 92 50 80 Q50 92 68 92
curtains: K R 4 6 92 8; B d M8 18 H40 Q38 56 14 66 V92 H8 Z; B d M92 18 H60 Q62 56 86 66 V92 H92 Z
curtains_closed: K R 4 6 92 8; B R 8 18 40 76; B R 52 18 40 76; D5 l 21 22 21 92; D5 l 35 22 35 92; D5 l 65 22 65 92; D5 l 79 22 79 92
cylinder: B d M14 20 C14 0 86 0 86 20 V80 C86 100 14 100 14 80 Z; D5 d M14 20 C14 38 86 38 86 20
dance_pole: L7 l 62 2 62 98; B c 40 18 9; L9 l 60 28 38 34 32 56 54 66 46 92; L8 l 32 56 12 70
data_matrix: L9 l 10 6 10 90 94 90; {';'.join(f'K R {x} {y} 11 11' for x,y in((24,10),(46,10),(68,10),(35,21),(79,21),(24,32),(57,32),(46,43),(79,43),(24,54),(57,54),(68,65),(35,65),(83,65)))}
data_matrix_scan: L7 l 4 22 4 4 22 4; L7 l 78 4 96 4 96 22; L7 l 96 78 96 96 78 96; L7 l 22 96 4 96 4 78; @data_matrix 50 50 58
database: B d M12 20 C12 0 88 0 88 20 V80 C88 100 12 100 12 80 Z; D5 d M12 22 C12 40 88 40 88 22; D5 d M12 42 C12 60 88 60 88 42; D5 d M12 62 C12 80 88 80 88 62
database_: @database
deathly_hallows: L6 p 50 8 94 90 6 90; L6 c 50 63 26; L6 l 50 8 50 90
death_star: B c 50 50 45; D5 l 6 54 94 54; D c 34 34 11
death_star_variant: @death_star
debug_step_into: L8 l 50 4 50 52; L8 l 32 38 50 56 68 38; K c 50 82 11
debug_step_out: L8 l 50 58 50 10; L8 l 32 24 50 6 68 24; K c 50 82 11
debug_step_over: L8 a 50 60 36 20 170; K p 98 24 92 58 66 36; K c 50 78 11
decagram: B p {' '.join(f'{50+r*math.sin(i*math.pi/10):.1f} {50-r*math.cos(i*math.pi/10):.1f}' for i in range(20) for r in [47 if i%2==0 else 38])}
decimal: K c 14 74 6; K t 36 60 40 0; K t 72 60 40 0
decimal_comma: K p 10 70 20 70 16 90 8 90; K t 40 60 40 0; K t 74 60 40 0
decimal_increase: K c 8 34 5; K t 26 26 32 0; K t 54 26 32 0; L7 l 30 76 88 76; L7 l 74 62 90 76 74 90
decimal_decrease: K c 34 34 5; K t 58 26 32 0; L7 l 88 76 30 76; L7 l 44 62 28 76 44 90
decimal_comma_increase: K p 4 32 12 32 8 48 2 48; K t 28 26 32 0; K t 56 26 32 0; L7 l 30 76 88 76; L7 l 74 62 90 76 74 90
decimal_comma_decrease: K p 32 32 40 32 36 48 30 48; K t 60 26 32 0; L7 l 88 76 30 76; L7 l 44 62 28 76 44 90
delete,trash: B d M18 26 H82 L77 88 Q76 94 70 94 H30 Q24 94 23 88 Z; K R 10 12 80 9 2; K R 36 5 28 8 2
delete_variant: B d M14 26 H86 L77 88 Q76 94 70 94 H30 Q24 94 23 88 Z; K R 10 12 80 9 2; D6 l 36 42 38 78; D6 l 50 42 50 78; D6 l 64 42 62 78
delete_empty: L7 d M18 26 H82 L77 91 H23 Z; K R 10 12 80 8 2; K R 36 5 28 8 2; L6 l 38 48 62 72; L6 l 62 48 38 72
delete_forever: @delete; D7 l 36 44 64 74; D7 l 64 44 36 74
delete_circle: B c 50 50 45; D p 32 36 68 36 65 76 35 76; D R 28 25 44 7
delete_restore: @delete; D8 l 50 80 50 48; D8 l 36 60 50 46 64 60
delete_clock: @delete; @@clock 74 72 48
delete_sweep: B d M8 28 H58 L54 84 H12 Z; K R 2 14 62 8 2; K R 22 6 22 8 2; L7 l 70 34 96 34; L7 l 70 54 90 54; L7 l 68 74 82 74
delete_alert: @delete; D R 45 38 10 26; D c 50 78 6
desk: K R 2 22 96 12; L8 l 10 34 10 90; B R 58 34 32 30; D5 l 66 50 82 50; L8 l 90 34 90 90
desk_lamp: K R 20 86 50 9 2; L7 l 44 86 26 50 58 22; B d M50 12 L70 4 L92 40 L60 48 Z
deskphone: B d M6 24 H36 V84 H6 Z; B R 38 14 56 70 4; D R 48 24 36 18; {';'.join(f'D c {52+14*i} {54+12*j} 4' for i in range(3) for j in range(2))}; D5 l 14 30 14 78
desktop_classic: B R 6 6 62 48 4; D R 15 15 44 28; B R 4 62 66 28 4; B R 76 6 20 84 3; D5 l 80 18 92 18; D5 l 80 30 92 30; D c 86 76 4.600; D5 l 48 76 60 76
desktop_mac: B R 5 8 90 64 5; D5 l 5 58 95 58; K R 40 72 20 14; K R 28 86 44 7 2
desktop_mac_dashboard: @desktop_mac; D R 14 16 30 14; D R 14 36 30 14; D R 52 16 34 34
desktop_tower: B R 24 4 52 92 5; D5 l 34 18 66 18; D5 l 34 32 66 32; D c 50 78 6
desktop_tower_monitor: B R 4 14 60 48 4; K R 26 62 16 16; K R 14 78 40 8 2; B R 72 10 24 78 3; D5 l 77 24 91 24; D5 l 77 36 91 36
details: B p 50 90 6 14 94 14; D p 50 60 34 32 66 32
developer_board: B R 6 14 76 72 5; D R 18 28 24 20; D R 50 28 20 12; D R 50 48 20 24; D R 18 56 24 16; L6 l 82 28 94 28; L6 l 82 50 94 50; L6 l 82 72 94 72
devices: L7 d M6 76 V18 H86; B R 60 34 34 54 4; K R 0 78 54 10; D5 l 60 74 94 74
diabetes: B d M40 8 C58 36 70 50 70 66 A30 30 0 0 1 10 66 C10 50 22 36 40 8 Z; L6 l 76 14 76 42; L6 l 62 28 90 28; D6 l 26 66 54 66
dialpad: {';'.join(f'K c {22+28*i} {12+24*j} 8.500' for i in range(3) for j in range(3))}; K c 50 88 8.500
diameter: L7 c 50 50 42; L7 l 18 82 82 18; L7 l 60 18 82 18 82 40; L7 l 18 60 18 82 40 82
diameter_variant: L7 c 50 50 40; L7 l 6 94 94 6
diamond: B p 26 10 74 10 96 38 50 92 4 38; D5 l 6 38 94 38; D5 l 36 38 50 88 64 38; D5 l 36 38 50 12 64 38
diamond_stone: @diamond
digital_: K c 50 50 5
dip_switch: B R 5 22 90 56 5; D R 16 34 12 32; D R 36 34 12 32; D R 56 34 12 32; D R 76 34 12 32; K R 18 36 8 12; K R 38 52 8 12; K R 58 36 8 12; K R 78 52 8 12
directions: B p 50 3 97 50 50 97 3 50; D8 l 32 68 32 48 64 48; D8 l 52 32 68 48 52 64
directions_fork: K R 14 44 12 50; L9 d M20 60 V50 Q20 36 36 34 H48; L9 l 76 94 76 20; L8 l 60 34 76 14 92 34; L8 l 44 22 58 34 44 46
disc: B c 50 50 45; D c 50 50 11
disc_alert: B c 42 50 38; D c 42 50 11; K R 86 20 10 42 2; K c 91 78 6.400
disc_player: B R 5 28 90 60 6; B d M22 28 A28 20 0 0 1 78 28 Z; D c 50 48 0.1; D7 l 18 56 60 56; D c 78 56 6
dishwasher: B R 10 4 80 92 5; D5 l 12 24 88 24; D c 26 14 4.600; D7 l 60 14 78 14; D5 c 50 58 20; D5 l 36 58 64 58
dishwasher_alert: @dishwasher 42 50 94; K R 88 26 9 36 2; K c 92 76 5.500
dishwasher_off: @off_dishwasher
distribute_horizontal_center: L7 l 6 12 6 88; L7 l 94 12 94 88; B R 38 24 24 52 3; L6 l 50 6 50 24; L6 l 50 76 50 94
distribute_horizontal_left: L7 l 10 6 10 94; L7 l 58 6 58 94; B R 16 26 22 48 3; B R 64 26 22 48 3
distribute_horizontal_right: @distribute_horizontal_left 50 50 100 180
distribute_vertical_center: @distribute_horizontal_center 50 50 100 90
distribute_vertical_top: @distribute_horizontal_left 50 50 100 90
distribute_vertical_bottom: @distribute_horizontal_left 50 50 100 270
diversify: K c 18 50 11; L7 l 28 50 66 16; L7 l 28 50 66 50; L7 l 28 50 66 84; B R 68 4 26 24 3; B c 81 50 13; B p 81 70 96 96 66 96
diving: B c 64 18 10; L10 l 10 24 40 34 60 60; L8 l 40 34 62 34 84 46; L7 q 4 84 20 76 36 84 52 92 68 84 84 76 98 84
diving_flippers: B d M30 4 H46 V34 Q56 60 48 94 H12 Q14 60 28 34 Z; B d M56 4 H72 V34 Q90 60 90 94 H60 Q66 60 56 34 Z
diving_helmet: B d M18 80 V48 A32 32 0 0 1 82 48 V80 Z; B R 10 80 80 14 3; D c 50 50 17; D5 c 50 50 17
diving_scuba: B c 76 40 10; L10 l 64 50 30 50 8 66; B R 28 26 32 13 6; L6 q 6 88 22 80 38 88 54 96 70 88 86 80 98 88; K c 90 22 4; K c 84 10 3.4
diving_scuba_flag: L7 l 14 4 14 96; B R 18 10 76 48; D10 l 22 14 90 54
diving_scuba_mask: B d M12 22 H88 V52 Q88 66 74 66 H64 Q58 66 56 60 Q50 48 44 60 Q42 66 36 66 H26 Q12 66 12 52 Z; L7 d M94 8 V70 Q94 90 70 88 H58; K R 46 82 14 12
diving_scuba_tank: B d M30 30 Q30 18 50 18 Q70 18 70 30 V88 Q70 94 64 94 H36 Q30 94 30 88 Z; K R 42 4 16 14; L6 l 58 10 72 10; D5 l 30 48 70 48
diving_scuba_tank_multiple: B d M10 30 Q10 18 28 18 Q46 18 46 30 V94 H10 Z; B d M54 30 Q54 18 72 18 Q90 18 90 30 V94 H54 Z; K R 22 4 12 14; K R 66 4 12 14; L6 l 34 10 66 10
division: K c 50 20 9; K c 50 80 9; L10 l 10 50 90 50
division_box: B R 5 5 90 90 8; D c 50 28 6.4; D c 50 72 6.4; D8 l 24 50 76 50
dns: B R 6 10 88 34 4; B R 6 56 88 34 4; D c 22 27 6; D c 22 73 6; D5 l 60 27 82 27; D5 l 60 73 82 73
dock_bottom: L7 R 6 10 88 80 5; K R 6 62 88 28
dock_left: L7 R 6 10 88 80 5; K R 6 10 30 80
dock_right: L7 R 6 10 88 80 5; K R 64 10 30 80
dock_top: L7 R 6 10 88 80 5; K R 6 10 88 28
dock_window: L7 R 6 10 88 80 5; K R 44 44 40 32
doctor: B c 50 22 17; B d M10 94 V78 C10 60 30 48 50 48 C70 48 90 60 90 78 V94 Z; D6 l 30 56 30 70; D5 c 30 77 6; D6 l 68 54 68 66; D5 d M58 82 V76 A10 10 0 0 1 78 76 V82
dog_service: @dog_side; HB R 34 30 24 20 3
dolly: L8 l 8 8 22 8 44 74; B c 50 82 11; L8 l 60 76 94 66; B p 34 34 60 26 68 52 42 60; B p 64 24 84 18 90 38 70 44
domain: B R 5 5 48 90; B R 53 30 42 65; {';'.join(f'D R {14+20*i} {14+20*j} 9 9' for i in range(2) for j in range(4))}; D R 62 42 9 9; D R 78 42 9 9; D R 62 62 9 9; D R 78 62 9 9
domino_mask: B d M4 30 C20 20 38 28 50 34 C62 28 80 20 96 30 C96 62 82 76 66 72 C56 70 54 58 50 58 C46 58 44 70 34 72 C18 76 4 62 4 30 Z; D e 28 46 10 7; D e 72 46 10 7
donkey: @horse
door: B R 22 5 56 90 3; D c 66 52 6; L7 l 6 95 94 95
door_open: B p 26 14 62 4 62 98 26 88; L7 l 62 14 80 14 80 90 96 90; L7 l 4 90 26 90; D c 54 52 5
door_closed: L7 l 24 94 24 6 76 6 76 94; B R 31 13 38 81; D c 60 54 5; L7 l 6 94 94 94
door_sliding: B R 5 6 42 86 3; B R 53 6 42 86 3; D7 l 38 40 38 60; D7 l 62 40 62 60
door_sliding_open: L7 l 6 94 6 8 94 8 94 94; B R 6 8 26 86; B R 68 8 26 86; L6 l 40 50 60 50
door_sliding_lock: @door_sliding; @@sg_lock 74 72 46
doorbell: B R 28 5 44 90 9; D c 50 62 12; D5 l 40 22 60 22; D5 l 40 34 60 34
doorbell_video: B R 28 5 44 90 9; D c 50 28 12; K c 50 28 4.600; D c 50 70 10
dots_horizontal: K c 16 50 10; K c 50 50 10; K c 84 50 10
dots_vertical: K c 50 16 10; K c 50 50 10; K c 50 84 10
dots_hexagon: K c 50 14 10; K c 81 32 10; K c 81 68 10; K c 50 86 10; K c 19 68 10; K c 19 32 10; K c 50 50 10
dots_triangle: K c 50 24 12; K c 24 72 12; K c 76 72 12
dots_grid: {';'.join(f'K c {34+32*i} {18+32*j} 9' for i in range(2) for j in range(3))}
dots_circle: {';'.join(f'K c {50+38*math.sin(math.pi*i/4):.1f} {50-38*math.cos(math.pi*i/4):.1f} 8.500' for i in range(8))}
download: K p 36 6 64 6 64 38 86 38 50 74 14 38 36 38; K R 14 84 72 11
download_box: B R 5 5 90 90 8; D p 41 18 59 18 59 42 74 42 50 66 26 42 41 42; D R 28 74 44 8
download_circle: B c 50 50 45; D p 41 18 59 18 59 40 72 40 50 62 28 40 41 40; D R 32 70 36 8
download_lock: @download; @@sg_lock 76 72 46
download_multiple: K p 48 4 72 4 72 28 90 28 60 58 30 28 48 28; K R 32 66 58 9; L7 l 12 32 12 92 74 92
download_network: K p 38 2 62 2 62 28 78 28 50 58 22 28 38 28; L7 l 50 62 50 78; L7 l 4 88 34 88; L7 l 66 88 96 88; B R 38 78 24 18 3
download_off: @off_download
drag: K c 34 18 8; K c 34 50 8; K c 34 82 8; K c 66 18 8; K c 66 50 8; K c 66 82 8
drag_vertical: @drag
drag_vertical_variant: L9 l 36 10 36 90; L9 l 64 10 64 90
drag_horizontal: @drag 50 50 100 90
drag_horizontal_variant: L9 l 10 36 90 36; L9 l 10 64 90 64
drag_variant: {';'.join(f'K p {50+a} {50+b-9} {50+a+9} {50+b} {50+a} {50+b+9} {50+a-9} {50+b}' for a,b in((0,0),(26,0),(-26,0),(0,26),(0,-26),(13,13),(-13,13),(13,-13),(-13,-13)))}
drama_masks,theater: @E_masks
E_masks: E 🎭
draw,draw_pen_: L7 q 6 72 20 52 34 62 28 82 44 88 58 80; B p 74 6 92 24 58 60 38 64 42 42
draw_pen: B p 66 6 92 32 50 76 14 88 24 50; D5 l 18 84 46 54; D c 50 50 6
drawing: B R 5 5 48 48; B c 66 66 28; HB p 70 6 96 50 44 50
drawing_box: B R 5 5 90 90 8; D R 20 20 30 30; D c 62 62 16
dresser: B R 8 12 84 74 4; D5 l 8 36 92 36; D5 l 8 60 92 60; D5 l 42 24 58 24; D5 l 42 48 58 48; D5 l 42 73 58 73; L7 l 18 86 18 95; L7 l 82 86 82 95
drone: B R 36 38 28 24 5; L7 l 38 42 20 28; L7 l 62 42 80 28; L7 l 38 58 20 74; L7 l 62 58 80 74; L6 l 4 22 36 22; L6 l 64 22 96 22; L6 l 4 78 36 78; L6 l 64 78 96 78
quadcopter: @drone
dump_truck: B d M4 30 L10 58 H56 V22 H44 Z; B d M60 32 H78 L94 50 V66 H60 Z; D p 68 40 76 40 84 50 68 50; K R 4 62 92 8; HB c 24 76 12; HB c 76 76 12
ear_hearing_loop: @ear_hearing 40 50 90; L6 q 82 14 96 50 82 86
earbuds: B c 28 28 17; B R 30 28 14 62 7; B c 72 28 17; B R 56 28 14 62 7; D c 26 28 6; D c 74 28 6
earth: B c 50 50 45; D d M44 10 C38 22 50 28 42 36 C34 44 22 36 14 44 C12 58 28 54 32 64 C36 74 30 82 38 90 C26 84 10 70 10 48 C12 26 28 12 44 10 Z; D d M66 14 C60 26 70 34 64 44 C58 52 70 58 74 70 C84 62 88 50 86 40 C80 28 74 18 66 14 Z
earth_box: B R 5 5 90 90 8; D c 50 50 32; K d M46 22 C40 32 50 38 42 46 C36 52 26 46 22 52 C22 64 38 62 40 78 C28 74 20 64 20 50 C22 34 32 24 46 22 Z; K d M60 22 C54 34 64 42 60 50 C56 58 68 60 70 70 C80 60 80 38 60 22 Z
earth_minus: @earth; @@sg_minus 78 78 40
eject: B p 50 10 92 62 8 62; B R 8 74 84 16
ejection: @eject
electric_switch: L7 l 4 50 24 50; L7 l 76 50 96 50; L7 l 30 48 70 26; B c 28 50 7; B c 72 50 7
electric_switch_closed: L7 l 4 50 24 50; L7 l 76 50 96 50; L7 l 30 50 70 50; B c 28 50 7; B c 72 50 7
elevation_decline: K p 6 14 94 58 94 88 6 88
elevation_rise: K p 94 14 6 58 6 88 94 88
elevator: B R 10 5 80 90 6; D p 34 24 50 40 18 40; D p 66 40 50 24 82 24; D5 l 50 48 50 94
elevator_down: B R 10 5 80 90 6; D7 l 50 24 50 70; D7 l 32 54 50 72 68 54
elevator_up: B R 10 5 80 90 6; D7 l 50 76 50 30; D7 l 32 46 50 28 68 46
elevator_passenger: B R 6 5 88 90 6; D c 34 34 7; D R 27 44 14 24; D R 29 68 10 16; D p 56 42 66 28 76 42; D p 56 56 66 70 76 56
email_receive: @email; HL8 l 78 96 78 66; HL8 l 66 76 78 64 90 76
email_send: @email; @@arrow_right_bold 76 76 44
email_sync: @email; @@sg_sync 74 74 46
email_lock: @email; @@sg_lock 76 74 46
email_edit: @email; @@sg_edit 74 68 52
email_multiple: B R 20 12 76 56 5; D6 l 25 21 58 42 91 21; L7 l 6 30 6 84 82 84
email_box: B R 5 5 90 90 8; D R 18 28 64 44; K p 18 28 82 28 50 52; W5 l 18 28 50 51 82 28
email_check: @email; @@sg_check 76 74 44
engine: B d M24 30 H40 V20 H30 V10 H70 V20 H60 V30 H72 L82 42 V52 H88 V40 H98 V84 H88 V72 H82 V86 H38 L26 72 H16 V82 H6 V42 H16 V56 H24 Z
equal_box: B R 5 5 90 90 8; D9 l 26 38 74 38; D9 l 26 62 74 62
equalizer: K R 8 46 20 46; K R 40 8 20 84; K R 72 30 20 62
eraser: B p 58 8 94 44 48 90 28 90 6 68; D5 l 32 42 66 76; L7 l 28 92 92 92
eraser_variant: B p 58 8 94 44 48 90 28 90 6 68; D p 30 48 60 78 48 90 28 90 6 68
escalator: B d M6 94 V78 H20 L62 20 H94 V36 H76 L34 94 Z
escalator_box: B R 5 5 90 90 8; D p 16 78 16 66 30 66 60 28 84 28 84 40 70 40 40 78
escalator_up: @escalator 56 60 80; L7 l 22 48 22 10; L7 l 8 24 22 8 36 24
escalator_down: @escalator 56 60 80; L7 l 22 6 22 44; L7 l 8 32 22 46 36 32
et: B e 50 32 34 24; D e 36 34 9 6 30; D e 64 34 9 6 -30; B d M36 58 H64 L74 94 H26 Z
ethernet: L7 l 18 26 6 50 18 74; L7 l 82 26 94 50 82 74; K c 30 50 6; K c 50 50 6; K c 70 50 6
ethernet_cable: B R 26 5 48 42 4; D5 l 38 6 38 20; D5 l 50 6 50 20; D5 l 62 6 62 20; B R 36 50 28 16; L9 l 50 66 50 96
ev_station: B d M10 94 V12 Q10 5 17 5 H49 Q56 5 56 12 V94 Z; L7 d M56 54 H64 Q70 54 70 60 V78 A9 9 0 0 0 88 78 V36 L72 20; D p 36 18 20 52 32 52 28 80 46 42 34 42
ev_plug_type1: B c 50 50 44; D c 36 38 8; D c 64 38 8; D c 50 66 8; D c 30 60 4.6; D c 70 60 4.6
ev_plug_type2: B d M12 24 H88 A42 42 0 1 1 12 24 Z; D c 38 38 6; D c 62 38 6; D c 28 56 7; D c 50 56 7; D c 72 56 7; D c 40 74 7; D c 60 74 7
ev_plug_ccs1: B d M22 4 H78 Q92 26 78 50 H22 Q8 26 22 4 Z; D c 38 18 6; D c 62 18 6; D c 50 36 6; B R 14 58 72 36 14; D c 34 76 9; D c 66 76 9
ev_plug_ccs2: B d M20 6 H80 Q94 28 76 50 H24 Q6 28 20 6 Z; D c 36 16 5; D c 64 16 5; D c 28 32 6; D c 50 32 6; D c 72 32 6; B R 14 58 72 36 14; D c 34 76 9; D c 66 76 9
ev_plug_chademo: B c 50 50 44; D c 27 50 11; D c 73 50 11; D c 50 26 7; D c 50 74 7
ev_plug_tesla: B d M24 14 H76 Q92 50 50 92 Q8 50 24 14 Z; D c 35 34 9; D c 65 34 9; D c 38 58 5; D c 62 58 5; D c 50 70 5
exclamation: K p 38 6 62 6 57 64 43 64; K c 50 84 10
exclamation_thick: K p 32 4 68 4 60 62 40 62; K c 50 84 13
exit_run: B c 56 14 9; L9 l 28 38 40 26 58 32 50 56 64 72 58 94; L8 l 48 56 36 74 14 74; L7 l 58 34 70 46 84 42; L7 l 84 6 96 6 96 94 84 94
exit_to_app: L8 d M10 36 V10 H90 V90 H10 V64; L9 l 4 50 62 50; L9 l 46 32 64 50 46 68
expansion_card: B R 14 18 82 56 4; L7 l 4 8 10 8 10 94; D c 66 46 16; K c 66 46 5; D R 24 30 16 28; K R 26 78 36 9
expansion_card_variant: B R 14 18 82 56 4; L7 l 4 8 10 8 10 94; D R 26 30 24 28; D R 60 30 24 28; K R 26 78 36 9
exponent: K t 32 64 56 x; K t 74 30 40 y
exponent_box: B R 5 5 90 90 8; D t 38 62 40 x; D t 68 32 28 y
export: L8 l 38 12 10 12 10 88 90 88 90 62; L9 l 40 62 88 14; L9 l 56 12 90 12 90 46
export_variant: L8 l 34 40 14 40 14 92 86 92 86 40 66 40; L8 l 50 64 50 10; L8 l 32 26 50 8 68 26
eye: B d M2 50 Q50 -8 98 50 Q50 108 2 50 Z; D c 50 50 19; K c 50 50 10
eye_outline: L7 d M4 50 Q50 -4 96 50 Q50 104 4 50 Z; K c 50 50 14
eye_off: @off_eye
eye_circle: B c 50 50 45; D d M18 50 Q50 14 82 50 Q50 86 18 50 Z; K c 50 50 10
eye_arrow_left: @eye 50 40 92; @@arrow_left_bold 76 76 46
eye_arrow_right: @eye 50 40 92; @@arrow_right_bold 76 76 46
eye_settings: @eye 50 40 92; K c 26 92 5; K c 50 92 5; K c 74 92 5
eye_lock_open: @eye 50 40 92; @@sg_lock_open 74 74 46
eyedropper: B d M70 22 A13 13 0 0 1 90 42 L74 58 L42 26 L58 10 Z; B p 44 38 62 56 30 88 10 92 14 70
eyedropper_variant: @eyedropper
''')
@gen
def offs(n):
    if n.startswith('off_') and find(n[4:]) is not None: return lambda s: off(get(n[4:],s))
''
