"""mkdocs.py - the plain-text documentation. Tables are counted from the fonts and the source records, not typed."""
import sys,os,json,re,pickle,hashlib; sys.path.insert(0,'/home/claude/w/code'); sys.path.insert(0,'/home/claude/w/docs/src')
from collections import Counter,OrderedDict,defaultdict
from fontTools.ttLib import TTFont
from ucd import *
F='/home/claude/w/fonts/'; O='/home/claude/w/docs/'; S=json.load(open('/home/claude/w/out/sources.json')); n=lambda k:format(S[k],','); SIGNS=sum(v=='sign' for v in json.load(open('/home/claude/w/out/geo_kind.json')).values())
FILES=['-Regular','Old-Regular','HanA-Regular','HanB-Regular','HanC-Regular','Signs-Regular','Duployan-Regular','-Variable','-Color','-ColorFlat']; VN={'-Regular':'(main)','Old-Regular':'Old','HanA-Regular':'Han A','HanB-Regular':'Han B','HanC-Regular':'Han C','Signs-Regular':'Signs','Duployan-Regular':'Duployan'}
def w(name,t): open(O+name,'w',encoding='utf8').write(t.strip()+'\n'); print(name,len(t))
COPY='''Copyright 2026 The Wodewose Project Authors (Coonie)
Copyright 2026 The Ringmend Project Authors (Coonie)

The font files are offered under OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0, at
your choice. LICENSING.md explains that. If you pick the OFL, these are the
notices that go with the files.

WodewoseDuployan-Regular.ttf and RingmendDuployan-Regular.ttf were made with
David Corbett's Duployan font program. His part stays under the Apache License 2.0,
whichever licence you choose, so keep this notice with those two files, and with
the web fonts cut from them:

  Copyright 2018-2019, 2022-2026 David Corbett
  Copyright 2019-2022 Google LLC
  https://github.com/dscorbett/duployan-font
  Licensed under the Apache License, Version 2.0.
  The text is in the file Apache-2.0.txt and at
  http://www.apache.org/licenses/LICENSE-2.0
  Changed for these fonts: the strokes are inked with other brushes.

The shapes of both fonts are derived from other fonts and drawings, whose notices follow.

Copyright 2022 The Noto Project Authors (https://github.com/notofonts)
Copyright 2024 The Noto Project Authors (https://github.com/notofonts/noto-project-template)
Copyright (c) 2026 Kaiyuan Small Seal Font Contributors (https://github.com/frankslin/kaiyuan-small-seal-font)
Copyright (c) 2020, Mark-Jan Nederhof (https://mjn.host.cs.st-andrews.ac.uk), with Reserved Font Name NewGardiner.
Copyright (c) 2017-2020 Kreative Software.
Copyright (c) 2015, Steinberg Media Technologies GmbH (http://www.steinberg.net/), with Reserved Font Name "Bravura".
Copyright (c) 2021-2026 SIL Global (https://www.sil.org/) with Reserved Font Names "Kanchenjunga", "Andika", and "SIL".
Copyright (c) 2007-2024, SIL International (https://www.sil.org/).
Copyright (c) 1994-2026, SIL Global (https://www.sil.org/), with Reserved Font Names "Scheherazade" and "SIL".
Copyright (c) the GNU Unifont contributors (https://unifoundry.com/unifont/)

GlyphWiki drawings: Copyright 2009 GlyphWiki Project, free for any use (licences/GlyphWiki.txt).
Aegyptus 6.17: Copyright 2007-2015 George Douros, free for any use (licences/Aegyptus 6.17 Debian copyright.txt).

'''
w('OFL.txt',COPY+open(O+'src/oflbody.txt',encoding='utf8').read())
def seqs(p): return {(b,vs) for t in TTFont(F+p,lazy=True)['cmap'].tables if t.format==14 for vs,l in t.uvsDict.items() for b,g in l}
mathv=len({b for b,_ in seqs('Wodewose-Regular.ttf') if 0x2200<=b<0x2b00}); cjk=len(seqs('WodewoseHanA-Regular.ttf')); print('sequences: math',mathv,'cjk',cjk)
import glob
LN={'URD':'Urdu','SND':'Sindhi','KSH':'Kashmiri','KUR':'Kurdish','ROH':'Rohingya','MAR':'Marathi','NEP':'Nepali','KSW':"S'gaw Karen",'SAN':'Sanskrit'}; la=[]; se=[]
from fontTools.unicodedata import script_name
for p in glob.glob('/home/claude/w/rules/var/*.json'):
    sc=os.path.basename(p)[:-5].rsplit('_',1)[1]; J=json.load(open(p,encoding='utf8'))['data']; size=lambda m:len(m['$d']) if '$d' in m else len(m)
    if J['langs']: la.append('| %s | %s |'%(script_name(sc),', '.join(sorted(LN[k.strip()] for k in J['langs']))))
    if J['opt']: se.append('| %s | %s |'%(script_name(sc),', '.join('`%s` (%d)'%(k,size(m)) for k,m in sorted(J['opt'].items()))))
LANGS,SETS='\n'.join(sorted(la)),'\n'.join(sorted(se))
w('FEATURES.md','''# Feature reference

Every tag in both families, what it does and which files carry it. The manuals show them with samples.

"Core" means the Latin, Greek and Cyrillic glyphs. They sit in the Regular, Variable, Color and ColorFlat files.

## In both

| Tag | On by default | What it does | Where |
| --- | --- | --- | --- |
| ccmp | yes | Takes the dot off i and j when a mark goes on top. In the Old volume it also builds groups of hieroglyphs from U+13430 and U+13431, and hangs the second consonant of a Tulu-Tigalari pair below the first | Core, Old |
| locl | yes | Keeps the dot on small capital i in Turkish, Azerbaijani and Crimean Tatar | Core |
| liga | yes | ff fi fl ffi ffl ft tt ch ck tz ſt ſſ ſi | Core |
| calt | yes | Takes turns between three drawings of 81 basic glyphs | Core |
| kern | yes | 22,405 pairs in Wodewose and 23,891 in Ringmend, measured from the ink | Core |
| mark, mkmk | yes | Puts any accent on any letter of any script in these files, and accents on accents. An accent made for two letters, such as the tie in t͡s, spans both. The Old volume carries its own copies of the accents for that | Main, Old, Variable, Color |
| dist | yes | Centers the rows of a hieroglyph group | Old |
| smcp, c2sc | no | Small capitals, from small letters and from capitals | Core |
| case | no | Lifts hyphens, dashes, brackets, bullets and guillemets to capital height | Core |
| cpsp | no | A little space around capitals | Core |
| tnum, pnum | no | Figures of one width, and back | Core |
| zero | no | Slashed zero | Core |
| frac, numr, dnom | no | Fractions, and their halves on their own | Core |
| sups, subs, sinf | no | Raised and lowered figures | Core |
| ornm | no | Sixteen ornaments on the letters a to p | Core |
| aalt | no | Every alternate of a glyph, for apps with a glyph panel | Core |
| vert | in vertical text | Turns brackets, dashes and the long vowel mark, and moves small kana to the upper right of their cell | Han A |
| ljmo, vjmo, tjmo | yes, in Hangul | Builds Old Korean syllables from single letters. The first letter has eighteen forms, for each kind of vowel with and without a last letter | Han A |

The main, Old, Signs and Duployan volumes also carry rules that shape their scripts: they join Arabic letters and shorthand strokes, stack Indic consonants and put vowel signs in place. Those work by themselves. The rules for Duployan were written by David Corbett's font program, all others are this project's own, and CHECKS.md says how well they do.

## In some scripts

Some languages write a letter in their own way. An app that knows the language of the text picks that form by itself.

| Script | Languages with forms of their own |
| --- | --- |
%s

Other forms are optional. They have the same tags as in the fonts that the shapes came from. The number says how many glyphs have such a form.

| Script | Tags |
| --- | --- |
%s

## Only in Wodewose

| Tag | Name in font menus | What it does |
| --- | --- | --- |
| ss01 | Scribal letters: long s, round r, v and u by place | s becomes ſ before another letter, r becomes ꝛ after a bowed letter, u becomes v at the start of a word and v becomes u inside one |
| ss02 | Thorn, yogh and ash for th, gh and ae | Also turns y into ȝ at the start of a word before a vowel |
| ss03 | Scribal abbreviations | and, the, that, thou, with and quod as whole words. per, par and pro anywhere. con at the start of a word. rum, us, is and es at the end |
| ss04, titl | Lombardic capitals | A to Z, Þ, Ȝ and Æ |
| ss05 | Word-final pen flourishes | The last letter of a word, for a to z, þ and ð |
| ss06 | Bramble: thorns on every stroke | A to Z, a to z, þ, ð, æ and ȝ |
| ss07 | Plain modern shapes for d h k v w H N T | |
| ss08 | Watched: eyes in the wood | Eyes on every inked glyph in every volume, except marks and hieroglyphs inside a group |
| ss09 | Other old shapes for a g r s x y z and the ampersand | |
| cv01 to cv16 | One-room a, Upright d, Two-bowl g, h without a tail, Plain k, Round r, Eight-shaped s, Pointed v, Pointed w, Tailed x, Dotted y, Tailed z, Two-post H, Plain N, Plain T, Tironian and | The same shapes as ss07 and ss09, one at a time |
| salt | | All sixteen of those at once |
| swsh | | ss04 and ss05 together |
| hist | | Long s and round r only |
| dlig | | Old ligatures st and ct |
| onum, lnum | | Old-style figures, and back |

## Only in Ringmend

| Tag | Name in font menus | What it does |
| --- | --- | --- |
| ss01 | Tails: the last letter of a word grows one | a to z, þ and ð |
| ss02 | Muddy paws: every dot is a paw print | 171 glyphs, from the full stop to ä |
| ss03 | Eyes: every glyph looks at you | Every inked glyph in every volume, except marks and hieroglyphs inside a group |
| ss04 | Ears on everything | The same |
| ss05 | Undead eyes | The same |
| ss06 | Capitals sitting on their tails | A F H I K M N P Q R T X Y |
| swsh | | ss01 and ss06 together |
| dlig | | uwu, owo, xwx, coon, :3 and <3 become faces and a heart, and oo grows ears |

## Axes

| File | Axis | Range | Named stops |
| --- | --- | --- | --- |
| Wodewose-Variable.ttf | BLED | 0 to 100, default 0 | Dry 0, Damp 40, Drowned 100 |
| Ringmend-Variable.ttf | MEND | 0 to 100, default 0 | Ringed 0, Healing 50, Mended 100 |

## Palettes

The color fonts of both families have six, numbered from 0. The `Color` files draw them with gradients, in a COLR version 1 table. Safari, iPhones and most Mac apps do not draw that version, so the `ColorFlat` files hold the same glyphs in a version 0 table, which has flat layers only. In Ringmend each ring takes the top or the foot color of its band, whichever is nearer to where the ring sits. In Wodewose the ink is cut into four shades from top to foot.

| Number | Wodewose | Ringmend |
| --- | --- | --- |
| 0 | Iron gall | Trash panda |
| 1 | Rubric | Candy undeath |
| 2 | Moss | Dumpster slime |
| 3 | Gilt | Moon party |
| 4 | Moonwood | Pride |
| 5 | Bog body | Campfire |

Entries in a Wodewose palette, in order: halo, top of the ink, foot of the ink, splatter, white of the eye, pupil. In a Ringmend palette: stripe, then top and foot of three kinds of band, white of the eye, pupil. The flat Wodewose has two more at the end, the shades between top and foot. In CSS you can swap any of them with `override-colors`.

## Hieroglyph groups

`:` stands for U+13430, the vertical joiner, and `*` for U+13431, the horizontal joiner. A to D are any of the 5,067 signs.

| Group | What you get |
| --- | --- |
| A:B | A over B. A flat sign gets a third of the height, and its tall partner gets the rest |
| A:B:C | Three rows of equal height |
| A:B\\*C | A over B and C side by side |
| A\\*B:C | A and B side by side over C |
| A\\*B:C\\*D | Two over two |

Anything longer stays in one line. The other controls, U+13432 to U+1343F, take no space and show nothing.

## Variation sequences

A variation sequence is a character with an invisible selector after it, which asks for another drawing of the same character.

| Sequence | What you get | Where |
| --- | --- | --- |
| 0 and U+FE00 | The slashed zero | Main |
| A mathematical sign and U+FE00 | Its second form, such as an intersection with serifs. %d signs have one | Main |
| ℬ ℰ ℱ ℋ ℐ ℒ ℳ or ℛ and U+FE00 | The chancery shape of the letter | Main |
| A Mongolian letter and U+180B, U+180C, U+180D or U+180F | Another form of the letter. U+180E, the vowel separator, cuts off a final a or e | Main |
| A Phags-pa or Manichaean letter and U+FE00 | Its other form | Old |
| A Han character and U+FE00, U+FE01 or U+FE02 | The shape of one of its compatibility twins, for the %d pairs where both sit in the same file | Han A |
'''%(LANGS,SETS,mathv,cjk))
rows=[]; vol={}
for s in FILES[:7]:
    for c in TTFont(F+'Wodewose'+s+'.ttf',lazy=True).getBestCmap(): vol.setdefault(c,VN[s])
import csv
src={}
for r in csv.reader(open(O+'coverage-by-character.csv',encoding='utf8')):
    if r[0].startswith('U+'): src[int(r[0][2:],16)]=r[5]
B=OrderedDict()
for c in GRAPHIC: B.setdefault(block(c),[]).append(c)
for b,cs in B.items():
    v=Counter(vol[c] for c in cs); q=Counter(src[c] for c in cs); f=lambda x:', '.join('%s %s'%(k,format(m,',')) if len(x)>1 else k for k,m in x.most_common(4)); rows.append('| %s | U+%04X | %s | %s | %s |'%(b,cs[0],format(len(cs),','),f(v),f(q)))
w('COVERAGE.md','''# Coverage

Both families cover all 172,636 graphic characters of Unicode 18.0. Graphic means the general categories L, M, N, P, S and Zs: letters, marks, numbers, punctuation, symbols and spaces.

The table counts them block by block, %d blocks in all. The volume is the file that holds the characters, and it is the same for both families. The last column says where the pen path came from. Where it names several sources, the numbers are characters.

For single characters, see `coverage-by-character.csv`, which has a row for each one with its name, category, block and source, and with what its finished drawing was compared.

| Where the pen path came from | Characters |
| --- | ---: |
%s

23 characters are blank because Unicode defines them that way: 16 spaces, the blank braille pattern, the two blank hieroglyph signs U+13441 and U+13442, and the four Korean fillers U+115F, U+1160, U+3164 and U+FFA0, which hold the place of a letter that is not there. The ogham space is not among them, because in stone it is a stretch of stem line, and so it is here.

Thirteen signs are drawn although Unicode files them under format characters and so leaves them out of the count: the Arabic signs that run under or around a number (U+0600 to U+0605, U+06DD, U+0890, U+0891 and U+08E2), the Syriac abbreviation mark U+070F and the Kaithi number signs U+110BD and U+110CD.

## By block

| Block | Starts at | Characters | Volume | Pen paths from |
| --- | --- | ---: | --- | --- |
%s
'''%(len(B),'\n'.join('| %s | %s |'%(k[0].upper()+k[1:],format(v,',')) for k,v in sorted(S.items(),key=lambda x:-x[1])),'\n'.join(rows)))
w('PROVENANCE.md','''# Provenance

Both fonts are inked by a program that paints over pen paths. A pen path is a line down the middle of each stroke, with a width at every point. This file says where the %s pen paths came from, under which licence, and what I looked at and left out.

The counts are for Wodewose. In Ringmend, 215 of the characters that this table counts as made here are traced from Noto instead: the Greek letters, those Cyrillic letters that don't look like a Latin one, and the Fraktur alphabets. Letters built from them are partly Noto's too. The file `licence-by-range.csv` has the truth for each family, character by character.

## Used

| Source | Characters | What was taken | Version | Licence |
| --- | ---: | --- | --- | --- |
| [GlyphWiki](https://glyphwiki.org) | %s | Stroke data for Han, Tangut, kana, some Jurchen and a few symbols | Dump of 21 December 2026 | Free for any use, no warranty |
| [Noto fonts](https://github.com/notofonts/notofonts.github.io) | %s | Centre lines of the outlines | Commit 949d404, 21 December 2026 | SIL OFL 1.1 |
| [David Corbett's Duployan font program](https://github.com/dscorbett/duployan-font) | %s | The letter forms of Duployan shorthand, as centre lines, and the rules that join them | Commit 6f74e75, 13 November 2026 | Apache License 2.0 |
| [Noto Sans Gurung Khema](https://github.com/notofonts/gurung-khema) and [Noto Serif Ol Onal](https://github.com/notofonts/ol-onal) | in Noto's count | Built here from the project sources, because no release exists yet | Commits f41f88e and f869167 | SIL OFL 1.1 |
| [Kaiyuan Small Seal](https://github.com/frankslin/kaiyuan-small-seal-font) | %s | Centre lines of its traced seals | Commit 9743369, 22 September 2026 | SIL OFL 1.1 |
| [New Gardiner](https://github.com/nederhof/newgardiner) | %s | Centre lines of Egyptian Hieroglyphs Extended-A | Commit ada0a76, 24 November 2026 | SIL OFL 1.1 |
| [GNU Unifont](https://unifoundry.com/unifont/) | %s | Its 16-pixel drawings, turned into pen paths | 18.0.02 | SIL OFL 1.1 |
| [Fairfax HD](https://github.com/kreativekorp/open-relay) | %s | Rare Latin and Cyrillic letters, legacy computing symbols | Commit 00c1567, 12 December 2026 | SIL OFL 1.1 |
| Aegyptus by George Douros | %s | Hieroglyphs that New Gardiner lacks | 6.17, from the Debian package fonts-ancient-scripts 2.60-5 | "Fonts are free for any use" |
| [Kanchenjunga](https://github.com/silnrsi/font-kanchenjunga), [Zaghawa Beria](https://github.com/silnrsi/font-zaghawa-beria) and [Scheherazade New](https://github.com/silnrsi/font-scheherazade) by SIL | %s | Kirat Rai, Beria Erfe and eleven Arabic characters | Commits 5d9b992, 1cdc2b6 and 6e9c3b7 | SIL OFL 1.1 |
| [Bravura](https://github.com/steinbergmedia/bravura) by Steinberg | %s | New musical symbols | The release font file, downloaded 22 December 2026 | SIL OFL 1.1 |
| [Unicode Character Database](https://www.unicode.org/Public/18.0.0/ucd/) | | Names, categories, blocks and the source tables for seals, Tangut and Jurchen | 18.0.0 | Unicode License v3 |

The licence texts are in the `licences` folder. The Aegyptus fonts changed their licence after the version used here. The Debian package records the terms that version was published under, and its copyright file is in the folder too.

## How the shapes were read

For Noto, Corbett's Duployan letters, Kaiyuan Small Seal, New Gardiner, Fairfax HD, Aegyptus, the SIL fonts and Bravura, a program drew every sign as a picture made of pixels and found the middle lines of the strokes there. GNU Unifont stores its signs as pictures of 16 pixels, and those were read directly. GlyphWiki gives strokes, so nothing had to be found.

About 900 signs with thin or tiny details came out wrong that way. Those were painted whole: the brush got the sign as an area to fill, and drew its own edge around it. Since version 1.200 that area is read off a picture too, with one pixel to the unit and a thousand units to the em. In version 1.100 it was the stored outline of the source font.

## How the rules and widths were made

Since version 1.200, the rules that join and stack letters, the places of accents and vowel signs, and the widths of letters are this project's own. A program gave texts to each source font, looked at which glyphs came out and where they stood, and fitted rules and places to that. It did not open the tables of the source fonts that hold these things. Letter widths come from the ink of Wodewose and Ringmend. `workshop/rules` has the programs, the rules, and a README that says more. In version 1.100, those tables were taken over from the source fonts.

Duployan shorthand is the exception. In version 1.300 its two files had rules that were found the same way, and 1 of 40 random words came out wrong. Since version 1.310 the program that David Corbett wrote for his own Duployan fonts makes the rules for ours. It is under the Apache License 2.0, and it measures our ink, not his. `workshop/duployan` has his files, ours, and a README.

## Made here

| What | Characters |
| --- | ---: |
| Latin, Greek and Cyrillic letters, figures and punctuation, typed out as point recipes | %s |
| Symbols drawn stroke by stroke, such as the asteroids and the signs of alchemy | %d |
| Accented letters, small capitals, letterlike symbols and the like, built from those | %s |
| Hangul syllables and jamo, from an original set of parts | %s |
| Box drawing, blocks, braille, tally marks and other shapes that follow a rule | %s |
| Seals pieced together from parts of the Kaiyuan seals. 102 of them needed some modern strokes and 6 fall back on GlyphWiki | %s |
| Odds and ends, such as the stacked Arabic honorifics and sixteen hieroglyphs | %s |

Alternates, ornaments, eyes, ears, faces, Lombardic capitals and everything else behind the features were drawn here as well. The rules that put accents on letters outside Latin, Greek and Cyrillic, hang the marks of Garay, Tai Yo and Tulu-Tigalari, stack Tulu-Tigalari consonants and group hieroglyphs were written here too.

## Looked at, not copied

- The Unicode code charts, to tell which character is which and to catch wrong drawings. I had them open for the hieroglyphs, the seals, Jurchen, the chant signs of Znamenny notation, the newest symbols and any letter that looked doubtful. Sixteen hieroglyphs were composed or redrawn with the chart beside me. No outline was traced or taken from a chart.
- The Jurchen scans of BabelStone, only to match characters to their numbers. Their terms allow use but not sale, which does not fit the OFL.
- [Yi Bai's table of character parts](https://github.com/yi-bai/ids) (MIT licence, commit 2f5edf5) and Noto Serif Tangut. A program compared the finished characters with them to find mistakes. Nothing from them is in the fonts.

## Left out

- The Baravu Tulu font, because its repository has no licence.
- The JSesh and Unicodia hieroglyphs, because their licences do not fit the OFL.
- The Tifinagh in the merged Noto font. It has a Tuareg variant in which two pairs of letters look the same, so these fonts follow Noto Sans Tifinagh.
- Fieldhand, the brush font in progress in Coonie's Font Workshop. It gave this project the idea of a brush engine, but no file, outline or line of code.

## The licence of the result

- Everything original is under `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, at your choice: the drawings made here, the code, the page, the books and the sheets. No font name is reserved.
- That choice covers all 20 font files as whole files. Many of their shapes were read off pictures of OFL fonts, and nothing else in them comes from those fonts. LICENSING.md has a note about such shapes.
- The two Duployan files hold work by David Corbett, which stays under the Apache License 2.0. Whichever licence you choose, his notice has to stay with those files.
- In version 1.200, `WodewoseDuployan-Regular.ttf` and `RingmendDuployan-Regular.ttf` are under the SIL Open Font License 1.1 alone, because there they contain the shaping rules and widths of Noto Sans Duployan.
- LICENSING.md, at the top of the repository, explains this, and `licence-by-range.csv` lists it.
'''%(format(sum(S.values()),','),n('GlyphWiki'),n('Noto'),n("David Corbett's Duployan program"),n('Kaiyuan Small Seal'),n('New Gardiner'),n('Unifont pixels'),n('Fairfax HD'),n('Aegyptus'),n('SIL fonts'),n('Bravura'),format(S['drawn by hand for this font']-SIGNS,','),SIGNS,n('built from hand-drawn letters'),n('original Hangul design'),n('drawn by rule'),n('assembled from seal parts'),n('composed or drawn for this font')))
