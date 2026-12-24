from derive import *
from wode_latin import W,M as WM; from ring_latin import R,M as RM
from ucd import in_block
from ins_face import InsFace,corrected
FR=Face(R,RM,'R'); FW=InsFace(W,WM,R,RM)
import corefix; corefix.apply(FR); FW_ready=dict(FW.ready); corefix.apply(FW); corrected(FW,corefix.RING)
B=['Basic Latin','Latin-1 Supplement','Latin Extended-A','Latin Extended-B','IPA Extensions','Spacing Modifier Letters','Combining Diacritical Marks','Greek and Coptic','Cyrillic','Cyrillic Supplement','Phonetic Extensions','Phonetic Extensions Supplement','Combining Diacritical Marks Supplement','Combining Diacritical Marks Extended','Latin Extended Additional','Greek Extended','General Punctuation','Superscripts and Subscripts','Currency Symbols','Letterlike Symbols','Number Forms','Enclosed Alphanumerics','Latin Extended-C','Latin Extended-D','Latin Extended-E','Latin Extended-F','Latin Extended-G','Cyrillic Extended-A','Cyrillic Extended-B','Cyrillic Extended-C','Cyrillic Extended-D','Alphabetic Presentation Forms','Halfwidth and Fullwidth Forms','Mathematical Alphanumeric Symbols','Enclosed Alphanumeric Supplement','Dingbats','Supplemental Punctuation','Mathematical Operators','Arrows']
