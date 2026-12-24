# Feature reference

Every tag in the three families, what it does and which files carry it. The manuals show them with samples.

"Core" means the Latin, Greek and Cyrillic glyphs. They sit in the Regular, Scholar, Variable, Color and ColorFlat files.

## In all three

| Tag | On by default | What it does | Where |
| --- | --- | --- | --- |
| ccmp | yes | Takes the dot off i and j when a mark goes on top. In the Old volume it also builds groups of hieroglyphs from U+13430 and U+13431, and hangs the second consonant of a Tulu-Tigalari pair below the first | Core, Old |
| locl | yes | Keeps the dot on small capital i in Turkish, Azerbaijani and Crimean Tatar | Core |
| liga | yes | ff fi fl ffi ffl ft tt ch ck tz ſt ſſ ſi | Core |
| calt | yes | Takes turns between three drawings of 81 basic glyphs | Core |
| kern | yes | 22,690 pairs in Wodewose, 19,276 in Wuduwasa and 22,962 in Ringmend, measured from the ink | Core |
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
| Arabic | Kashmiri, Kurdish, Rohingya, Sindhi, Urdu |
| Devanagari | Marathi, Nepali |
| Myanmar | S'gaw Karen |
| Zanabazar Square | Sanskrit |

Other forms are optional. They have the same tags as in the fonts that the shapes came from. The number says how many glyphs have such a form.

| Script | Tags |
| --- | --- |
| Adlam | `case` (3) |
| Ahom | `salt` (4) |
| Arabic | `pnum` (16) |
| Bhaiksuki | `ss01` (2) |
| Canadian Aboriginal | `salt` (16) |
| Chakma | `ss01` (11), `ss02` (1), `ss03` (3), `ss04` (2), `ss05` (1) |
| Cham | `ss01` (1) |
| Cherokee | `ss01` (172) |
| Chorasmian | `cv01` (10), `cv02` (1) |
| Dives Akuru | `ss01` (1), `ss02` (1) |
| Dogra | `ss01` (4), `ss02` (33), `ss03` (6) |
| Elymaic | `salt` (15), `ss01` (5), `ss02` (8), `ss03` (2), `ss04` (1) |
| Georgian | `case` (46) |
| Grantha | `ss01` (19), `ss02` (5), `ss03` (19), `ss04` (2), `ss05` (2), `ss06` (1), `ss08` (1), `ss09` (1), `ss10` (4) |
| Gunjala Gondi | `ss01` (30), `ss02` (1) |
| Hanifi Rohingya | `ss01` (1), `ss02` (1) |
| Kaithi | `ss01` (26), `ss03` (5) |
| Kawi | `ss01` (1), `ss02` (1) |
| Khojki | `salt` (2) |
| Kirat Rai | `cv05` (1) |
| Lao | `ss01` (1) |
| Masaram Gondi | `ss01` (3), `ss02` (4) |
| Nandinagari | `ss01` (44), `ss02` (19), `ss03` (59), `ss04` (6) |
| Old Sogdian | `salt` (11) |
| Old Uyghur | `salt` (1) |
| Siddham | `ss01` (5), `ss02` (2), `ss03` (5), `ss05` (6), `ss06` (2) |
| Sogdian | `cv01` (9), `cv02` (1), `cv03` (1), `cv04` (1), `cv05` (1), `cv06` (1), `cv07` (1), `cv08` (1), `cv09` (1), `cv10` (1), `salt` (21) |
| Syriac | `salt` (4), `ss01` (2), `ss02` (2) |
| Thai | `ss01` (2) |
| Tirhuta | `ss01` (1), `ss02` (5), `ss03` (3) |
| Zanabazar Square | `ss01` (17) |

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

## Only in Wuduwasa

| Tag | Name in font menus | What it does |
| --- | --- | --- |
| ss01 | Old English shapes for d f g i r s t w y and the ampersand | The shapes of about the year 1000, on letters with accents too. In plain text those shapes have code points of their own, ꝺ ꝼ ᵹ ꞃ ꞅ ꞇ ƿ, which every file has as well |
| ss02 | Thorn, yogh and ash for th, gh and ae | Also turns y into ȝ at the start of a word before a vowel |
| ss03 | Scribal abbreviations | and, the, that, thou, with and quod as whole words. per, par and pro anywhere. con at the start of a word. rum, us, is and es at the end |
| ss04, titl | Dotted initials, as in the great gospel books | A to Z, Þ, Ð, Ȝ and Æ |
| ss05 | Word-final pen flourishes | The last letter of a word, for a to z, þ and ð |
| ss06 | Scribal letters: long s, round r, v and u by place | As ss01 of Wodewose |
| ss07 | Straight capitals A E M N | |
| ss08 | Watched: eyes in the wood | Eyes on every inked glyph in every volume, except marks and hieroglyphs inside a group |
| ss09 | Older shapes for a e y G H T and the ampersand | |
| cv01 to cv11 | Caroline a, Tall e, Dotted y, Pointed A, Three-bar E, Round H, Straight M, Straight N, Round T, Tironian and, Square G | The same shapes as ss07 and ss09, one at a time |
| salt, swsh, hist, dlig, onum, lnum | | As in Wodewose |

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

## In the files with other private-use characters

- **Scholar** has all the features of Core. The combining signs of the medieval editors find their place on a letter.
- **Code and CodeMono** only place accents on letters. There are no ligatures, so `!=` and `=>` stay what you typed.
- **Music** has no optional forms. Programs for notation read the places of stems and flags from the `.json` file beside the font.

## Axes

| File | Axis | Range | Named stops |
| --- | --- | --- | --- |
| Wodewose-Variable.ttf | BLED | 0 to 100, default 0 | Dry 0, Damp 40, Drowned 100 |
| Wuduwasa-Variable.ttf | BLED | 0 to 100, default 0 | Dry 0, Damp 40, Drowned 100 |
| Ringmend-Variable.ttf | MEND | 0 to 100, default 0 | Ringed 0, Healing 50, Mended 100 |

## Palettes

The color fonts of each family have six, numbered from 0. The `Color` files draw them with gradients, in a COLR version 1 table. Safari, iPhones and most Mac apps do not draw that version, so the `ColorFlat` files hold the same glyphs in a version 0 table, which has flat layers only. In Ringmend each ring takes the top or the foot color of its band, whichever is nearer to where the ring sits. In Wodewose and Wuduwasa the ink is cut into four shades from top to foot.

| Number | Wodewose | Wuduwasa | Ringmend |
| --- | --- | --- | --- |
| 0 | Iron gall | Oak gall | Trash panda |
| 1 | Rubric | Red lead | Candy undeath |
| 2 | Moss | Verdigris | Dumpster slime |
| 3 | Gilt | Orpiment | Moon party |
| 4 | Moonwood | Woad | Pride |
| 5 | Bog body | Purple codex | Campfire |

Entries in a Wodewose or Wuduwasa palette, in order: halo, top of the ink, foot of the ink, splatter, white of the eye, pupil. In a Ringmend palette: stripe, then top and foot of three kinds of band, white of the eye, pupil. The flat ones of these two have two more at the end, the shades between top and foot. In CSS you can swap any of them with `override-colors`.

## Hieroglyph groups

`:` stands for U+13430, the vertical joiner, and `*` for U+13431, the horizontal joiner. A to D are any of the 5,067 signs.

| Group | What you get |
| --- | --- |
| A:B | A over B. A flat sign gets a third of the height, and its tall partner gets the rest |
| A:B:C | Three rows of equal height |
| A:B\*C | A over B and C side by side |
| A\*B:C | A and B side by side over C |
| A\*B:C\*D | Two over two |

Anything longer stays in one line. The other controls, U+13432 to U+1343F, take no space and show nothing.

## Variation sequences

A variation sequence is a character with an invisible selector after it, which asks for another drawing of the same character.

| Sequence | What you get | Where |
| --- | --- | --- |
| 0 and U+FE00 | The slashed zero | Main |
| A mathematical sign and U+FE00 | Its second form, such as an intersection with serifs. 24 signs have one | Main |
| ℬ ℰ ℱ ℋ ℐ ℒ ℳ or ℛ and U+FE00 | The chancery shape of the letter | Main |
| A Mongolian letter and U+180B, U+180C, U+180D or U+180F | Another form of the letter. U+180E, the vowel separator, cuts off a final a or e | Main |
| A Phags-pa or Manichaean letter and U+FE00 | Its other form | Old |
| A Han character and U+FE00, U+FE01 or U+FE02 | The shape of one of its compatibility twins, for the 453 pairs where both sit in the same file | Han A |
