"""obj8.py - drawings mended after all sheets were looked at"""
from ic import add,B
add('''
leaf: B d M90 8 C92 60 72 84 36 80 C14 76 12 50 30 36 C46 24 72 26 90 8 Z; D5 d M74 28 C56 44 42 56 30 74; L8 d M34 68 C24 78 16 86 10 94
leaf_circle: B c 50 50 45; D d M74 24 C74 54 62 72 44 70 C30 68 28 52 38 42 C48 34 64 36 74 24 Z; D4 l 42 62 28 78
firework: K p 40 40 60 40 60 80 40 80; K p 36 42 50 18 64 42; L6 l 50 80 50 98; L6 l 22 40 10 34; L6 l 78 40 90 34; L6 l 26 18 18 8; L6 l 74 18 82 8; W4 l 40 54 60 48; W4 l 40 68 60 62
square_root_box: B R 6 6 88 88 8; D8 l 20 54 32 50 44 74 58 28 82 28
currency_brl: K t 50 50 58 R$
menorah: L7 d M8 22 V36 Q8 70 50 70 Q92 70 92 36 V22; L7 d M24 22 V36 Q24 54 50 54 Q76 54 76 36 V22; L7 d M38 22 V32 Q38 40 50 40 Q62 40 62 32 V22; L7 l 50 20 50 90; L9 l 28 93 72 93
menorah_fire: L7 d M8 32 V42 Q8 74 50 74 Q92 74 92 42 V32; L7 d M24 32 V42 Q24 58 50 58 Q76 58 76 42 V32; L7 d M38 32 V38 Q38 45 50 45 Q62 45 62 38 V32; L7 l 50 30 50 90; L9 l 28 93 72 93; K e 8 18 4 8; K e 24 18 4 8; K e 38 18 4 8; K e 50 16 4 8; K e 62 18 4 8; K e 76 18 4 8; K e 92 18 4 8
hanukiah: L6 d M6 34 V44 Q6 74 50 74 Q94 74 94 44 V34; L6 d M19 34 V42 Q19 62 50 62 Q81 62 81 42 V34; L6 d M31 34 V40 Q31 51 50 51 Q69 51 69 40 V34; L7 l 50 24 50 90; L9 l 28 93 72 93; K e 6 21 4 8; K e 19 21 4 8; K e 31 21 4 8; K e 50 10 4 9; K e 69 21 4 8; K e 81 21 4 8; K e 94 21 4 8
progress_pencil: @progress_; K p 34 66 37 52 60 29 71 40 48 63; W4 l 54 35 65 46
tri_down_: K p 12 26 88 26 50 80
tri_up_: K p 12 76 88 76 50 22
tri_left_: K p 74 12 74 88 20 50
tri_right_: K p 26 12 26 88 80 50
''')
from names import same
for s in('cod','oct'): same(s,'triangle_down=tri_down_ triangle_up=tri_up_ triangle_left=tri_left_ triangle_right=tri_right_')
same('fa','circle_arrow_down=arrow_down_circle circle_arrow_up=arrow_up_circle circle_arrow_left=arrow_left_circle circle_arrow_right=arrow_right_circle circle_chevron_down=chevron_down_circle circle_chevron_up=chevron_up_circle circle_chevron_left=chevron_left_circle circle_chevron_right=chevron_right_circle power_off=power gamepad=gamepad_variant')
same('fa','hanukiah=hanukiah menorah=menorah_fire')
