"""bits.py - single letters and signs that blind readers took for another one, typed again by hand: Hebrew ת (its foot was lost, so it looked like ח) and ם (its corners were round, so it looked like ס),
the hook of Urdu ہ at the beginning of a word (it looked like the dot of ب), two vowel signs of Meitei. The strokes that end a sentence get the upright pen."""
from thai import fix
J=lambda *a:'; '.join(a)
LET={
'ת':J('~119,559 220,552 330,556 427,555 514,525 555,448 564,336 564,17','~232,545 230,300 224,130! 198,62 140,38 56,40'),
'ם':'98,580 168,552 556,558 562,36 166,40 166,545',
}
LET={k:fix(v) for k,v in LET.items()}
SIGN={
'ꯨ':'~-398,-222 -388,-145 -348,-96 -298,-96 -258,-150 -232,-172 -206,-150 -168,-96 -116,-96 -78,-145 -66,-222',
}
OWN={'uni06C1.init':J('~144,372 148,330 163,274 174,225 178,180 176,134 165,99 145,74 105,50 74,42','[w.85]~190,-52 118,-70 74,-118 84,-172 140,-205 210,-212')}
PEN={'danda':'JOI','uni1C7E$':'JOI','uni1C7F$':'JOI','uABEB$':'JOI','uni104A$':'JOI','uni104B$':'JOI','uniA9C8$':'JOI','uniA9C9$':'JO2','uABE8$':'CR2','uABE9$':'CR2'}
