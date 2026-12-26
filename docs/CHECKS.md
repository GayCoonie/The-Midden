# What was checked, and what was not

No person who writes these scripts has proofread the fonts, and nobody who uses the invented ones has. Programs checked what programs can check, blind readers read samples, and I compared the drawings with other people's by eye, as far as there are any.

This is about version 1.510 of Wodewose and Ringmend and version 1.010 of Wuduwasa. [What is new in them](#new-in-this-version) was checked on 26 December 2026, and [what came two days before](#new-in-version-1500) with version 1.500. Many drawings and rules are older than that, so the sections further down tell of older checks. Where a number belongs to only one version, the text says so.

## New in this version

Version 1.510 repairs mistakes of version 1.500. No character was added and none was lost: `familycheck.py` finds the same 187,731 characters in every family, 15,186 of them outside Unicode.

### Letters

A program drew each character of the source fonts and ours as pictures and looked for strokes that had no ink in ours. About 6,450 pen paths are repaired. Most had lost a short bar or a dot, in Yi, Vai, Bamum, Osage, Pahawh Hmong and cuneiform. The rings of 11 Bopomofo letters were closed, the Armenian exclamation mark and the Slavonic six-pointed star were the wrong shape, and three letters of Standard Galactic were not right. For those I looked at pictures of all three hands.

**Blind readers.** Nine instances of Claude Sonnet got 72 scripts that few people know. They saw a line in print and the same line in one of our hands, and in some lines one letter of the print had been changed. They were not told which. They found 291 of 354 changed words, and doubted 6 words that were the same. One of the six was a real fault, turned letters in Phags-pa, and it is repaired. Where they missed the same letter in all three hands, [KNOWN-BUGS.md](KNOWN-BUGS.md#shapes-that-need-another-look) names it.

### Icons, emoji and music signs

A program looked for pen paths that were filled areas with an outline, and wrote them again as strokes of the pen. 3,340 symbols were then compared with print by program, and I looked at the worst ones and at sheets of all three hands. Clefs, rests, accidentals and other common music signs come from pen paths written after the habits of hand-copied music, 386 signs of `Music` that used to follow Bravura among them. Words on signs, such as ATM and BACK, are set in the letters of each font.

### Joining and stacking

`pua/places/placecheck.py` typed 387,156 syllables, words and signs of every script with rules in the source font and in ours, and compared the letter forms and their places.

| | Wodewose | Wuduwasa | Ringmend |
| --- | ---: | ---: | ---: |
| Other form, version 1.500 | 2,816 | 2,891 | 2,948 |
| Other form, now | 851 | 926 | 983 |
| A sign more than a little off its place, version 1.500 | 4,227 | 4,300 | 3,758 |
| A sign more than a little off its place, now | 3,477 | 3,415 | 3,252 |

Most of what is left in the first two lines are Mongolian (456), Lao (246) and Gunjala Gondi (129), where the source font has a second drawing of the same letter.

The repair had faults of its own. A last comparison with `rules/final.py`, on the day of the release, showed that ट्र in मेट्रो fell apart and that vowel signs in Khmer, Kaithi, Lao and some others stood in the wrong place. Those rules were made again, and then all checks of this section:

- `rules/final.py` gives the figures in the [table further down](#shaping). Against version 1.500, Batak, Miao, Phags-pa and Siddham come out better. One Telugu syllable of the test is worse, గ్ౘై, and signs in random strings of Miao, which were all in place, are now in place in 99.3%.
- `rules/dictwords.py` set 57,950 words of CLDR and other real texts with each of the three families. 8 of them have another form than in the source font, and KNOWN-BUGS lists them: six in Syriac and two in Tibetan.
- `rules/gridall.py` and `dictwords.py` laid out 1,059,028 short syllables in 32 scripts. 1,332 of them have another form in each family, about 1 in 800. 738 of those are in Soyombo and 1 to 85 in each of 20 other scripts.
- The 387,156 syllables above were typed again.

### Letters that stood apart

`pua/places/gaps.py`, new in this version, measures how far each letter stands from the next one, in the source font and in ours. The checks until now compared forms and marks, but not the room between letters. It found four faults, which version 1.500 and older ones have:

- **Hindi and other languages in Devanagari.** The short i (ि) has 75 more forms for words with an anusvara, a candrabindu or a reph. About half of them were as wide as their ink, because no text that the rules learned from had them. So in किंतु, चिंता and स्टर्लिंग the sign stood apart from its letter. Now all forms reach over the letter as they should, and so do some forms of the long i, half letters with a dot, and a few signs of Bengali and Newa. Together with the two points below, that is 81 glyphs in `Regular` of every family.
- **Coptic.** The line over a letter (U+FE26) stood beside it, as in ⲡⲭ︦ⲥ︦. It sits on the letter now.
- **Persian and Urdu.** The nought ۰ is a dot, and was as narrow as one, so that ۱۰۰ looked crowded. It has the width of the Arabic one now.
- **Chakma.** The sign 𑄳𑄆 has no width of its own, and ran into the next letter, as in 𑄝𑄳𑄆𑄎. It has a place of its own now.

The same program measured 57,287 real words in 35 scripts. It still names a few dozen pairs of letters, mostly in Khmer, Ethiopic and Lao. I looked at pictures of them: our letters are wider or narrower there than the ones in print, and none of them fall apart or run together. In made-up syllables of rare scripts some letters do come too close ([KNOWN-BUGS.md](KNOWN-BUGS.md)).

After the last of these changes, 652,637 words and syllables in 158 scripts were typed with the file before and after it, in every family. Only the Chakma words with that sign were set differently.

### Files

- All 42 font files pass the OpenType Sanitizer again.
- `rastercheck.py`: no glyph with an outline came out empty in any file. 343 of 5,046,636 pictures failed, for the reason given [below](#files-of-version-1500).
- `flatcheck.py`: all 7,652 color glyphs of Wodewose and all 7,594 of Wuduwasa add up, and 7,715 of 7,719 in Ringmend, as before.
- `signcheck.py`: 51 of 51 are right in all three families.
- The Duployan files and `Signs` are the ones of version 1.500 with a new number, and the Han files changed only in symbols that they share with `Regular` and in the 11 Bopomofo letters. They were tested as files, and their shaping was not tested again.

## New in version 1.500

### The two hands

Until version 1.320, only the Latin letters of Wodewose were blackletter, and the other scripts were plain lines inked with the same nib. Now a program gives every script the habits of the hand first, and another one does the same for Wuduwasa. So all pen paths of these two fonts changed a little, and no comparison with other fonts can say any more whether a letter is right. A reader can.

**Blind readers.** I set real passages in 37 scripts, in the language that uses them, as pictures. Instances of Claude Sonnet that were not told what they would see copied out what they read, and said whether it looked like legible handwriting. Two scripts that few people know went to Claude Opus.

- In the first round, 47 of 51 passages in Wodewose and 44 of 51 in Wuduwasa were read without a wrong letter.
- What they had misread or stumbled over was drawn again: among others the Khmer letters រ and វ, the marks of N'Ko, joins in Mongolian, dots and beads that sit on a stroke, and full stops that were too small.
- In the second round, new readers saw 36 passages in the 18 languages with changes. 28 came back without a wrong letter, and all were called legible. In the widely used scripts it was 28 of 30. The two others were ត read as ដ in Khmer (Wuduwasa) and ę read as e in Polish (Wodewose).
- Rare scripts: Ol Chiki had no mistake, Mongolian 1.4% wrong letters (ᠥ for ᠦ), N'Ko 1.9% in Wodewose and 5.8% in Wuduwasa.

A computer that reads is no replacement for a person who grew up with a script. Scripts that no reader has seen are Yi, Bamum, Newa, Miao, Balinese, Vai, Lisu, the ancient ones and the invented ones.

**Joined scripts.** `cracks.py` looks for small gaps in words that should be joined. In passages of about 20 words it found one to four such words in Arabic, Persian, Hindi, Marathi, Sanskrit and Bengali, and in Mongolian 4 of 12 words in Wodewose and 6 of 12 in Wuduwasa. The words stay readable. Urdu, Syriac, Thaana, N'Ko, Gurmukhi, Tibetan and Adlam had none.

### Characters that are not in Unicode

- `docs/private-use-characters.csv` was compared with the character tables of the fonts. All 29,509 entries match: 15,186 in `Regular`, 946 in `Scholar`, 2,936 in `Music` and 10,441 in `Code` and `CodeMono`, the same in every family.
- 24 of 970 signs planned for `Scholar` have no picture that I could look at, so they are left out.
- `pua/chartcheck` laid the characters that follow the chart of Catrinity beside the chart, and I looked at those that differed most. I also looked at every sheet of private-use characters and icons in Wodewose, and at most sheets of the other two, which follow the same paths. Icons that were drawn from a name alone can look different from what you know from Nerd Fonts.
- `Music` has the measurements that programs for notation ask for, in its `.json` file. No such program has tried it.
- The code files were set in LibreOffice. A sister font with the same layout was tried in Chromium and in a terminal.

### Files of version 1.500

- All 42 font files pass the OpenType Sanitizer (`opentype-sanitizer` 9.2.0), which Chrome and Firefox run on a font before they use it.
- `python3 code/rastercheck.py` has FreeType 2.13.2 draw every glyph of all 42 files at 16, 100, 300 and 600 pixels, with the variable fonts at both ends of their slider. No glyph with an outline came out empty. 345 of 4,994,655 pictures failed, all at 300 or 600 pixels, because this version of FreeType refuses a glyph when a row of pixels crosses too many edges. That concerns the long Arabic phrase U+FDFD, the dashes U+2E3A and U+2E3B, letters in squares, and some hieroglyphs and cuneiform signs. FreeType 2.14.3 drew all 170 of the failing ones that it could be asked for by number.
- `python3 code/flatcheck.py` draws every color glyph piece by piece and holds the sum against the plain glyph. All 7,652 of Wodewose and 7,594 of Wuduwasa add up, and 7,715 of 7,719 in Ringmend. The other four are off by six pixels at most when the em is 160 pixels high.
- `python3 code/signcheck.py` has 51 questions about signs that sit on a letter, Korean fillers, old Korean and vertical text. All are right in all three.
- `python3 rules/final.py` compared texts with the source fonts again, for `Regular` and `Old` of all three families and for `Signs` of Wodewose and Wuduwasa. The results are the ones in the [table further down](#shaping), for Wuduwasa as well. `Signs` of Ringmend is the file of version 1.320 under a new number.
- The Duployan files passed [Corbett's tests](#duployan) again, in all three families.
- `python3 rules/audit_main.py` was not run again. It looks for widths and points that a source font and ours share, and nothing about how widths and points come about has changed since version 1.320.

## Every drawing, a second time

This section tells of version 1.100. The pen paths of that time are still under every letter that is not drawn by hand, but Wodewose and Wuduwasa write them with [habits of their own](#the-two-hands) now.

The first complete build, version 1.000, had a drawing for every character, but some of the drawings were wrong. So I went through all of them again before calling the fonts finished. About 35,400 characters in each font have a new pen path since then. In two thirds of them no stroke moved by more than a twenty-fifth of the em.

This table says what each finished drawing was held against. The file `coverage-by-character.csv` says it for every single character, in its last column.

| Held against | How | Characters |
| --- | --- | ---: |
| Unifont | by eye, one by one | 4,470 |
| Unifont, GlyphWiki's regional forms of the same character, or Yi Bai's list of character parts | by program, and the 486 worst by eye | 102,994 |
| Unifont | by program, and the worst by eye | 38,585 |
| Noto Serif Tangut | by program, and the worst by eye | 6,913 |
| The picture in Unicode's chart | by program, and the worst by eye | 3,989 |
| Only the outline it was traced from | by program | 12,893 |
| Nothing, because I had no other drawing | | 1,412 |
| Nothing, because a rule draws it or it is blank | | 1,380 |

Where two drawings disagreed and I could not tell which one was right, I opened Unicode's code chart. Unifont is only 16 pixels high, so a small dot that is missing can escape such a comparison.

What came out:

- **Latin, Greek and Cyrillic.** 142 characters changed in Wodewose and 150 in Ringmend. Strokes through heavy letters had vanished inside them, so that ȼ read as e. Greek symbols such as ϱ repeated the plain letter. Accents that belong to two letters sat on one.
- **Han and Tangut.** GlyphWiki builds characters from parts with version numbers. My program ignored the numbers and skipped four rare kinds of stroke. 23,696 characters changed, most of them by a hair. Among the 486 that a program still doubted I found none wrong. For U+20B15, U+20CAD and U+312C9 it is Unifont that shows another character.
- **Small Seal.** 3,696 seals carried pieces of the ruled lines on the scanned page or gaps where a line had crossed them. Those are gone. Thirteen damaged seals were mended by hand, and twelve more are now pieced together, because the scan had drowned them in ink.
- **Hieroglyphs.** Ten signs were redrawn. The open font had the wrong sign, or one drawing for two signs.
- **Symbols.** 907 solid shapes had been traced as if they were made of lines and are now painted whole. 133 of the newest symbols were drawn again, with the chart open.
- **Dots on a stroke.** In 48 characters the tracer had kept such a dot only as a slight swelling, and the brush ironed it out. U+0879 looked like a plain alef, and fourteen Carrier syllables had lost the dot that tells their vowel from the others. Ogham vowels are told apart only by the number of their notches, and those could not be counted.
- **Tifinagh.** Two pairs of letters looked the same, because the merged Noto font has a Tuareg variant. The script now follows Noto Sans Tifinagh.
- **Znamenny chant.** 38 signs had dots on the stroke that belong beside it, or a dotted circle that belongs only in code charts.

**The weakest spots.** 9,435 seals, 1,071 older hieroglyphs, 1,234 cuneiform signs, 583 Anatolian hieroglyphs and 569 old Bamum signs could only be compared with the outlines they came from. If one of those outlines is wrong, so is my sign.

## Coverage

`python3 code/audit.py` opens the seven files of each family that hold the characters of Unicode, Duployan included, and asks for each of the 172,636 graphic characters of Unicode 18.0.

| | Wodewose | Wuduwasa | Ringmend |
| --- | ---: | ---: | ---: |
| Characters with a glyph | 172,636 | 172,636 | 172,636 |
| Missing | 0 | 0 | 0 |
| Falling back to the empty box | 0 | 0 | 0 |
| Blank although Unicode does not define them as blank | 0 | 0 | 0 |

The script also looks for one drawing standing in for several characters. It finds 1,048 groups. They are characters that look the same by design, such as the Hangzhou numeral one and the first Kangxi radical, or an Arabic letter coded once for Arabic and once for Persian.

## From the pen path to the finished font

The numbers here are from versions 1.200 to 1.320. For version 1.500, `fontcheck.py` ran again over all three. Strokes that lack more than 60 units somewhere: 1,852 characters in Wodewose, 1,812 of them Han, Tangut and other East Asian signs, 158 in Ringmend and 24 in Wuduwasa. More than 120 units: 43, 45 and 20. I looked at 50 of the worst. In 16 East Asian signs of Wodewose the tip of a falling stroke fades out, and in Wodewose and Wuduwasa the shafts of ↗ and ↙ were as thin as a hair, which version 1.510 has mended. The rest have all their strokes. There the program had stumbled over a letter whose parts have moved, or over the stripes in a solid shape.

- `python3 code/inkverify.py` inks all pen paths again in both styles and compares the result with the outlines that the fonts are made from. That caught 38 chant signs in Ringmend with old ink. Now all 460,574 outlines are the same, byte for byte.
- `python3 code/fontcheck.py` lays every encoded character of the finished fonts over its pen path and looks for strokes without ink. I looked at the worst cases and found no lost stroke. In Wodewose, falling strokes can run along the edge of the nib and fade out early. In 1,388 characters, nearly all of them Han, more than 60 units of a tip are missing that way, and in 19 more than 120. The em has 1,000 units. In Ringmend it is 133 and 27, most of them solid signs, whose edge is now read off a picture. The version 1.200 run also showed that block pieces and tall brackets no longer fitted together, because each had got a cell of its own width. They have shared cells again since.
- `python3 code/flatcheck.py W` and `R` draw every color glyph piece by piece and hold the sum against the plain glyph, in both color fonts of a family. When I first ran it, playing cards, dice and some faces turned out to be filled in, because a hole had gone missing or belonged to the wrong piece. The repair changed 84 color characters in Wodewose and 138 in Ringmend. The plain fonts never had that fault. In version 1.300, all 7,652 color glyphs of Wodewose add up. In Ringmend 7,715 of 7,719 do, and the other four are off by six pixels at most when the em is 160 pixels high.

## Signs that sit on a letter

Until version 1.310 no check looked at signs that several scripts share, such as an arrow over a letter. Most of them stood beside the letter instead of on it. A test of a sister font found four faults of this kind, and all four were in these fonts, too. So I went through the other shared signs as well. This is what version 1.320 mended in both families of that time, and Wuduwasa has it too:

- **Voicing marks of kana.** U+3099 and U+309A sit on any kana now, as Ainu needs them in か゚ and セ゚, and also in vertical text.
- **Tone marks.** The four Chinese ones, U+302A to U+302D, stand at the corners of their character, and the two Korean ones, U+302E and U+302F, to the left of their syllable.
- **Korean fillers.** U+115F, U+1160, U+3164 and U+FFA0 stand for a letter that is not there. They were drawn as dotted boxes and are blank now.
- **Old Korean.** Syllables that Unicode only has as single letters, such as ᄒᆞᆫ, used to have the vowel written across the first letter. Now every letter has a form for each place in the syllable.
- **Notes.** A stem, flag, dot or accent (U+1D165 and its relatives) finds its place on a note head, and a note in parts looks like the ready one. Nine ready notes had stems as thin as a hair and are put together from those parts now.
- **Arrows, rings, keycaps and halves of ties.** U+20D0 to U+20F0 and U+FE20 to U+FE2F sit above, below or around their letter, in every script.
- **Strokes that came out double.** The sources draw the Jurchen radicals U+191CD to U+191CF and the Bopomofo letters ㄡ and ㆿ with two edges where a hand makes one stroke, and the fonts showed two hairlines. They are one stroke now. The small square U+FFED is solid.
- **Vertical text.** The long vowel mark, dashes and brackets turn, and small kana move to the upper right of their cell.

How that was checked:

- `python3 code/signcheck.py` sets samples of all this with the finished fonts and measures where the ink lies. All 32 points were right then, and the 51 of today are.
- I set 1,354,460 texts with the six changed files before and after, among them the real words and random strings of every script in them. 7,568 came out differently, and every one of those has a mended sign in it.
- I set each combining sign after a few letters of its own script, or after x and o if it belongs to none. 92 signs in Wodewose and 103 in Ringmend stand beside such a letter. Most of them are Arabic, Vedic, Znamenny or music signs, which nobody writes on x and o. The rest belong to scripts such as Odia, Bassa Vah and Burmese, where the tests under [Shaping](#shaping) compare their places with the source font.
- **Blind readers.** Three instances of Claude Sonnet, which were not told what they would see, read pictures of real passages: an Ainu yukar, the preface of the Hunminjeongeum, a fable in Bopomofo, Japanese in vertical lines, and English with formulas, steps in circles and a line of music. They were asked what the passage says, where they stumbled, and whether a hand could have written it that way. They read every passage in both fonts and called all of it legible. Only the `v` of Wodewose looked wrong to them, and it has been drawn anew since. The first round found four faults, which are mended: the dot of an old Korean vowel ran into the letter below, tone dots stood halfway between two syllables, the halves of a tie left a gap, and the notes of Ringmend were faint. After that, one reader still took the dotted vowel for ㅗ in two or three words of the Hunminjeongeum, although the two look different side by side.

A computer that reads is no replacement for a person who grew up with a script, but it notices what a comparison of outlines can't.

## Shaping

The shaping rules are this project's own since version 1.200, except for [Duployan](#duployan). A program worked them out by looking at finished texts, and the [README in `workshop/rules`](../workshop/rules/README.md) tells how. The question is therefore how often they give the same result as the font that the shapes came from.

`python3 rules/final.py W 1` and its sisters for the other files and for `R` set texts with the finished font and with the source font. They compare which shapes come out, and where each accent or vowel sign lands on its letter. Up to six units of difference are allowed, and the em has 1,000.

- **Real words** are the names of languages, countries, months, days, currencies and units in CLDR, up to 3,000 for each script.
- **Syllables** are made up the way the script builds them, up to 3,000 for each script that stacks or reorders letters. Half of them also bring in the rarer signs, such as the dot under a letter, medial letters and tones, in the order in which people type them. Syllables that the source font marks as broken are left out.
- **Made-up words** are a few such syllables in a row.
- **Wild strings** are characters of the script in any order, 3,000 for each script. Nobody writes them, but they show where rules break.

| Script | Real words | Syllables | Made-up words | Wild strings | Marks in place |
| --- | --- | --- | --- | --- | --- |
| Adlam | 100 | – | 100 | 100 | 99.7 |
| Ahom | – | 99.97 | 100 | 99.93 | 99.97 |
| Arabic | 100 | – | 99.83 | 99.77 | 99.1 |
| Balinese | – | 99.92 | 99.77 | 99.57 | 98.93 |
| Bassa Vah | – | – | 100 | 100 | 99.53 |
| Batak | – | 100 | 99.83 | 99.83 | 100 |
| Bengali | 100 | 99.6 | 99.27 | 98.93 | 99.9 |
| Bhaiksuki | – | 99.9 | 99.77 | 99.97 | 99.63 |
| Chakma | 100 | 99.89 | 99.9 | 99.33 | 99.43 |
| Cham | – | 100 | 100 | 99.97 | 99.89 |
| Coptic | 100 | – | 100 | 100 | 99.34 |
| Devanagari | 100 | 99.83 | 99.87 | 99.53 | 99.33 |
| Dives Akuru | – | 99.6 | 98.27 | 99.67 | 99.86 |
| Dogra | – | 99.97 | 99.97 | 99.93 | 100 |
| Grantha | – | 99.9 | 99.67 | 97.77 | 89.1 |
| Gujarati | 100 | 99.47 | 99.63 | 99.4 | 98.62 |
| Gurmukhi | 100 | 99.93 | 99.87 | 99.97 | 99.97 |
| Hanifi Rohingya | 100 | – | 100 | 100 | 99.93 |
| Javanese | – | 99.28 | 97 | 97.43 | 99.28 |
| Kaithi | – | 99.48 | 99.67 | 99.77 | 100 |
| Kannada | 100 | 99.67 | 99.4 | 98.43 | 99.13 |
| Kawi | – | 99.86 | 98.87 | 99.17 | 99.87 |
| Kharoshthi | – | 99.96 | 99.93 | 99.87 | 99.87 |
| Khmer | 100 | 99.83 | 99.4 | 98.97 | 98.76 |
| Khojki | – | 99.93 | 99.93 | 99.93 | 99.56 |
| Khudawadi | – | 100 | 100 | 100 | 99.86 |
| Lao | 100 | – | 99.8 | 99.8 | 99.47 |
| Lepcha | – | 99.89 | 99.87 | 100 | 99.81 |
| Limbu | – | 100 | 100 | 100 | 99.33 |
| Malayalam | 100 | 99.69 | 99.67 | 99.47 | 99.87 |
| Marchen | – | 100 | 100 | 100 | 99.77 |
| Masaram Gondi | – | 99.86 | 99.53 | 100 | 100 |
| Modi | – | 99.86 | 99.93 | 99.87 | 100 |
| Mongolian | 100 | – | 94.87 | 93.57 | 100 |
| Myanmar | 100 | 99.46 | 99.57 | 97.63 | 95.85 |
| Nag Mundari | – | – | 100 | 100 | 99.93 |
| Nandinagari | – | 100 | 99.97 | 99.27 | 99.37 |
| Newa | – | 98.25 | 95.27 | 95.5 | 99.83 |
| Old Sogdian | – | – | 99.83 | 99.7 | 100 |
| Old Uyghur | – | – | 99.77 | 99.73 | 100 |
| Oriya | 100 | 99.33 | 98.83 | 96.6 | 98.55 |
| Psalter Pahlavi | – | – | 100 | 100 | 97.93 |
| Samaritan | – | – | 100 | 100 | 99.43 |
| Sharada | – | 99.9 | 99.9 | 99.93 | 99.69 |
| Siddham | – | 99.62 | 99.23 | 98.43 | 98.42 |
| Sinhala | 100 | 100 | 99.93 | 100 | 100 |
| Sogdian | – | – | 99.43 | 99.53 | 100 |
| Soyombo | – | 99.79 | 99.67 | 98.87 | 96.05 |
| Sundanese | – | 100 | 100 | 99.97 | 99.77 |
| Syriac | 99.09 | – | 99.23 | 99.37 | 99.83 |
| Tagalog | – | 100 | 100 | 100 | 97.63 |
| Tai Tham | – | 99.83 | 99.9 | 99.73 | 99.93 |
| Takri | – | 99.9 | 99.8 | 100 | 100 |
| Tamil | 100 | 100 | 100 | 100 | 93.67 |
| Telugu | 100 | 99.56 | 99.4 | 97.03 | 94.5 |
| Thai | 100 | – | 99.97 | 100 | 99.83 |
| Tibetan | 99.81 | 99.43 | 95.53 | 95.5 | 98.81 |
| Tifinagh | 100 | – | 100 | 100 | 99.77 |
| Tirhuta | – | 99.41 | 99.23 | 99.2 | 99.93 |
| Toto | – | – | 100 | 100 | 99.83 |
| Yezidi | – | – | 100 | 100 | 98.23 |
| Zanabazar Square | – | 99.63 | 98.87 | 99.77 | 96.39 |

The figures are percentages. 42 more scripts give the same result in 99.95% of all texts or more, shapes and places alike: Armenian, Avestan, Bamum, Brahmi, Buginese, Buhid, Canadian Aboriginal, Cherokee, Chorasmian, Elymaic, Ethiopic, Georgian, Glagolitic, Gunjala Gondi, Gurung Khema, Hanunoo, Hebrew, Inscriptional Pahlavi, Inscriptional Parthian, Kayah Li, Kirat Rai, Mahajani, Makasar, Mandaic, Manichaean, Meetei Mayek, Mende Kikakui, Meroitic Cursive, Miao, Nko, Nyiakeng Puachue Hmong, Ol Onal, Old Permic, Pahawh Hmong, Phags Pa, Rejang, Saurashtra, Syloti Nagri, Tagbanwa, Tai Viet, Thaana, Wancho.

Each figure is the lowest one of the three families in the present version. The figures of version 1.300 stood here until now. Only four places in the last column went down by a fifth of a point or more since: Myanmar from 99.68 to 95.85, Tibetan from 99.27 to 98.81, Balinese from 99.13 to 98.93 and Telugu from 94.7 to 94.5. Version 1.500 already had them, because a wide nib makes other widths. The last column looks at the words, syllables and made-up words whose shapes match, and says in how many of them every mark also stands where the source font puts it.

The rules had seen the real words before, and in the scripts that stack letters also most short syllables. The other columns are texts that the rules had not seen.

What still goes wrong:

- **Tibetan and Syriac.** 2 of 1,035 everyday words have a wrong form in Tibetan, and 1 of 110 in Syriac. In all other scripts every word of the test is right.
- **Mongolian, Newa and Tibetan.** 4 or 5 of 100 made-up words go wrong. Mongolian letters change with their neighbours more than any others here, and the stacks of the other two can be put together in more ways than the lessons had.
- **Javanese, Siddham, Dives Akuru, Odia, Kawi and Zanabazar Square.** 1 to 3 of 100 made-up words go wrong.
- **Several marks on one letter.** Each kind of mark has one place on each letter here, and `rules/nudge.py`, new in version 1.300, moves it over for certain neighbours. Tifinagh went from 91.6% to 99.8% that way, Limbu from 92.5% to 99.2%, Samaritan from 95.7% to 99.4%. In Grantha, Tamil, Telugu, Myanmar, Soyombo and Zanabazar Square, 4 to 11 of 100 piles still sit closer or wider than in the source font.

The source fonts also move some pairs of letters closer together. The fonts here leave that out, and the test does not count it. Nor does it count the dotted circle that shows up when a sign has no letter, because it is drawn in another size here.

SignWriting has a test of its own: 20,000 signs with their fills and turns, picked at random, and 10,000 faces with one to four features. All the signs and 99.99% of the faces have the same shapes. The places agree to 60 units sideways and 8 in height in 98.8% of the signs in Wodewose, 95.3% in Ringmend, and in 99.6% of the faces.

### Words that the rules had never seen

This test is from version 1.200.

The CLDR words turned out to be too easy a test, because the rules had been taught with them. So I took whole spelling dictionaries for 18 scripts, hunspell, aspell and the word lists of the ICU project. The rules that I had until then got 4.3% of the Burmese words wrong, 1.6% of the Khmer ones, and about 1% in Sinhala, Odia, Bengali, Kannada, Lao and Gujarati. Often the trouble was a third letter in a stack, as in ಸೂಕ್ಷ್ಮ.

Then the rules learned from seven in ten of those words, and `python3 rules/dicttest.py` tried the other three, at most 60,000 for each script. 259 of 446,820 words came out with a wrong form, about six in ten thousand.

| Script | Words | With a wrong form | Marks in place |
| --- | ---: | ---: | ---: |
| Tibetan (Tibetan, Dzongkha) | 108 | 1 (0.93%) | 100.0% |
| Odia | 307 | 2 (0.65%) | 100.0% |
| Gurmukhi (Punjabi) | 635 | 2 (0.31%) | 100.0% |
| Burmese | 12,403 | 31 (0.25%) | 99.9% |
| Khmer | 24,156 | 46 (0.19%) | 99.8% |
| Sinhala | 9,046 | 10 (0.11%) | 100.0% |
| Devanagari (Hindi, Marathi, Nepali) | 53,544 | 58 (0.11%) | 100.0% |
| Malayalam | 43,851 | 34 (0.08%) | 100.0% |
| Telugu | 37,236 | 27 (0.07%) | 98.5% |
| Kannada | 18,305 | 10 (0.05%) | 100.0% |
| Lao | 9,262 | 4 (0.04%) | 99.4% |
| Gujarati | 57,026 | 19 (0.03%) | 100.0% |
| Bengali | 37,013 | 9 (0.02%) | 100.0% |
| Arabic (Arabic, Persian) | 60,000 | 6 (0.01%) | 100.0% |
| Hebrew | 60,000 | 0 | 100.0% |
| Thai | 15,527 | 0 | 100.0% |
| Tamil | 4,276 | 0 | 100.0% |
| Ethiopic | 4,125 | 0 | 100.0% |

After that test the rules had more lessons, with all the words this time. `rules/prune.py` takes out rules that do more harm than good. One of them had swallowed the short i in कुर्दिश (Kurdish), another the last two letters of ക്രാഫ്റ്റ് (craft). `rules/fixup.py` adds small rules for what is still wrong. In version 1.200, 72 of all 2,183,880 words in 19 scripts had a wrong form. In version 1.320 it was 4: two in Tibetan, one in Khmer and one in Bengali. This list was not gone through again for version 1.510.

These are the words that the rules learned from, so expect more mistakes in others. The table above is the better guide to words that are in no dictionary, and to names.

### Every short syllable

Dictionaries leave out much that people can write. So `rules/grid.py` lays out every short syllable of 25 scripts: each letter with each sign, each pair of letters with each sign, and the longer groups that the dictionaries know. I checked these for the first time in version 1.300, and the first run found up to 1 wrong one in 80.

| Script | Words and syllables | Wrong before | Wrong in version 1.320 |
| --- | ---: | ---: | ---: |
| Devanagari | 241,004 | 912 | 6 |
| Bengali | 159,007 | 553 | 3 |
| Javanese | 42,446 | 534 | 1 |
| Myanmar | 125,104 | 383 | 1 |
| Telugu | 159,490 | 363 | 0 |
| Kawi | 28,388 | 332 | 3 |
| Odia | 25,843 | 329 | 3 |
| Newa | 50,300 | 316 | 1 |
| Siddham | 38,110 | 268 | 4 |
| Tirhuta | 34,550 | 213 | 2 |
| Gujarati | 218,376 | 195 | 2 |
| Malayalam | 192,721 | 194 | 0 |
| Zanabazar Square | 60,074 | 162 | 0 |
| Khmer | 150,201 | 159 | 2 |
| Grantha | 87,980 | 146 | 0 |
| Kaithi | 27,882 | 132 | 0 |
| Kannada | 89,338 | 95 | 4 |
| Nandinagari | 26,004 | 55 | 0 |
| Bhaiksuki | 27,162 | 41 | 0 |
| Dives Akuru | 9,396 | 38 | 0 |
| Masaram Gondi | 36,671 | 37 | 0 |
| Balinese | 45,098 | 36 | 0 |
| Gurmukhi | 24,995 | 14 | 0 |
| Modi | 28,150 | 10 | 0 |
| Tamil | 22,559 | 0 | 0 |

What is left are odd spellings, mostly with a dot under a letter, a second vowel sign or a nasal sign on top of a tall stack.

### Invisible joiners

Some spellings put an invisible sign between two letters, the zero width joiner (U+200D) or non-joiner (U+200C). It ties them together or keeps them apart, as in ශ්‍රී or ख्‌ख. No test had looked at these before version 1.300, and a shaper has rules of its own for them that the learned rules did not reckon with. `rules/joins.py` puts one of the two into dictionary words, short syllables and random words. I took 622,366 such texts in 85 scripts, none of them among the lessons. With the rules of version 1.200, 6.0% of them come out wrong, now 1.3%.

Where people do write the sign, right behind the one that joins two consonants, the figures are 13.2% before and 0.4% now, for 104,026 words and syllables in 24 scripts. Most of the wrong ones left are in Newa (137 of 5,093), Bhaiksuki (89 of 4,532) and Zanabazar Square (86 of 5,655). Sinhala had no rules for this at all in version 1.200. Now 3 of 2,192 such words are wrong.

Most of the other mistakes have the sign between a letter and its vowel sign, where nobody puts it.

The same work also helped random words without any such sign. Of 911,763 new ones in 85 scripts, the rules of version 1.200 got 5,925 wrong and the new ones 4,566. Five scripts lost a little: Newa went from 4.9% to 5.2%, and Siddham, Malayalam, Nandinagari and Lepcha lost 0.12% or less.

### Duployan

In Duployan shorthand every letter changes with its neighbours. Our own rules of version 1.300 got 97.6% of random words right. Since version 1.310, [David Corbett's font program](https://github.com/dscorbett/duployan-font) writes the rules, around our ink, and it was tested in two steps.

- **Does his program run properly here?** I had to change it a little for the Python that I have. His repository has 3,174 tests, which say for a text which letter forms should come out and where. The font that the changed program makes passes every one of them, to the unit.
- **Do our fonts set text like his?** `python3 duployan/check.py W FONT 4000 TESTS` compares them with the font that his program draws with its own pen. Of his tests, 1,617 have no figures or letters of other scripts, so our fonts can take them. For version 1.310, I added to those 4,000 random words, 4,000 lines of two to four words, and 4,000 random words with accents and with the signs for thick letters, overlaps and steps. Both fonts give the same forms in all 13,617 texts, and every letter stands in its place. The one exception is a breve in Wodewose, which sits 0.08 em higher because the ink below it is thicker. For version 1.500 I ran all of that again. Wodewose and Wuduwasa set the 1,617 tests exactly like his font, and in the random texts a few marks in Wodewose and Wuduwasa sit at another height, for the same reason. Ringmend sets all 13,617 texts like his.

The room around a word is measured on our ink. In the middle of the range it is 0.084 or 0.085 em on both sides of a word in Wodewose and Wuduwasa, and 0.082 and 0.083 em in Ringmend. His own font has 0.085.

These rules do a lot of work. Chromium 159 needs 40 milliseconds to set 20 words, 0.14 seconds for 100, and 1.3 seconds for 1,000. The rules of version 1.300 took 0.05 seconds for 1,000. I also set lines of up to 1,000 words and compared them with the same words one by one, because his manual warns that long lines can fall apart. With HarfBuzz 15.0 they did not.

For Devanagari, source font means a copy with one repair. The merged Noto font keeps two sets of these letters and changes from one to the other so late that ट्र comes apart, as in राष्ट्र. In the copy, every letter starts as the glyph that it is when it stands alone, and ट्र holds together.

No outside font exists to compare the rules that I wrote by hand with. Those are the accents on letters outside Latin, Greek and Cyrillic, the stacks of Tulu-Tigalari, the hieroglyph groups, and the eyes and ears. I looked at samples of each.

## What is left of the source fonts

`python3 rules/audit_main.py W 1` looks for numbers that a source font and the finished font share.

- **Rules.** None of the source fonts' tables is in the files. The rules in `Regular` and `Old` are all of the kinds that this project's own programs write. Those in `Duployan` are written by David Corbett's program.
- **Widths.** In `Regular`, 413 of 20,242 glyphs in Wodewose and 409 in Ringmend happen to be exactly as wide as in the source, and in `Old` 176 and 167 of 10,106. Being one to six units wider or narrower is just as common, so these are chance hits. In `Signs` nearly all glyphs match, 37,022 and 37,044 of 37,344, because a sign stands in a square cell of 1,000 units in both fonts.
- **Points.** 188 solid signs in `Regular` were painted whole. Their corners lie about three units from the source's in Wodewose and five in Ringmend, because both follow the same shape. One or two in a hundred fall on the same point, as before.

## Rebuilding

Versions 1.500 and 1.510 were not built a second time from an empty folder. The programs that made it are in `workshop`, and [BUILD.md](BUILD.md) says in which order they ran.

For version 1.320 I started from the older pen paths of the stores that changed, in a separate layer over my working folder, and ran only the programs in this repository. That made every changed pen path and all ink again. The six fonts came out the same, byte for byte, except that the first run had listed the single Korean letters in another order. I kept the files of the second run, and they set 208,404 texts exactly like those of the first. Volumes 2, 4 and 6 were built again with the new program, too, and are the same as before.

For version 1.310 I built the two Duployan files again in an empty folder, with my own working folder out of reach, from nothing but this repository and FontForge. They came out the same, byte for byte. The other 18 files are the ones of version 1.300.

For version 1.300 I built all 20 files a second time with the program and rules that are in this repository, and they came out the same, byte for byte. So did the web slices. Then I started once more in an empty folder, with my own working folder out of reach: only `workshop` from this repository and the packs with the pen paths from the branch `archive`. Every character was inked anew, and all 102 stores of ink were the same as before. That run found two faults. BUILD.md did not say that the letters drawn by hand have to be made again after unpacking the archive, and `webfonts.py` stopped when the folder for temporary files was on another disk. With both mended, all 20 fonts and all 58 web files were the same again.

For version 1.100 I unpacked the archives from the Workshop folder in a place where my own working folder was out of reach, and built the fonts again in two ways.

- **From the pen paths and inked outlines.** All 18 font files came out the same, byte for byte.
- **From nothing but the source fonts and data.** All 23 steps that make the pen paths ran through, and every character came out. 154,062 pen paths are exactly the same, 11,629 lie less than half a unit off, and 1,095 differ more. Of those, 24 moved by more than 15 units, and the em has 1,000. Nearly all of the differences come from one number. The tracer compares every stroke with the usual stroke width of its source font, and for the merged Noto font my log of the first run has that width to one decimal only. The letters drawn by hand follow their recipes, but 2,128 rare ones borrow a path from Noto, and 88 of those moved by up to 14 units.

## The playground

`python3 code/pagetest.py` uses the page like a visitor. It types, throws letters, paints with the mouse and with a finger, switches typefaces and palettes, moves the sliders, undoes, searches by name, number and character, saves pictures, copies the CSS and reopens a shared link. For version 1.510 it did that with both the page and the pocket file, in Chromium at the size of a computer and of a phone. Every step worked and the browser had nothing to complain about.

The page loads each font in slices, and a sign can only sit on a letter from the same slice. A test page with the mended signs showed that this went wrong for arrows and rings on Latin letters and for tone dots beside Korean syllables, although the installed fonts had them right. The slices with those signs now carry the letters, too.

**Joined letters.** Until the afternoon of 26 December 2026 the page set 48 scripts wrong now and then, Mongolian, Tamil, N'Ko, Syriac, Telugu, Kannada, Meitei, Tibetan and Burmese most of all. Version 1.500 had the same fault. The font files were right all the time. HarfBuzz follows about 35,000 rule steps when it cuts a slice out of a font. Then it stops and leaves out the rules it hasn't seen, and it doesn't say so. The slices that held all scripts together needed more steps than that. Now each script has a slice of its own, with only its own rules. For the four scripts that still need more, Sinhala, Tibetan, Newa and Odia, `closure.py` works out which glyphs belong in the slice.

`slicecheck.py` looks for this. It reads the stylesheet as Chromium does, sets made-up syllables with the slices and with the font files, and compares the size, width and place of each glyph.

| In each family | Before (Wodewose) | Now (all three) |
| --- | ---: | ---: |
| 274,804 syllables of 174 scripts that differ | 11,296 | 0 |
| 372,449 more with a stray joiner, accent or dotted circle that differ | 11,374 | 1,858 |

Of the 1,858, 1,595 are an accent on Braille, on SignWriting or on a Greek numeral, where the page has no accent to put. 239 are a Cyrillic sign on a dotted circle, which is a hair wider in one font file than in the other. The other 24 are strings that no language writes, such as a Thai letter, a joiner and then a tone. In the pocket file 15,815 syllables were compared, and none differs.

I also set 165 words and lines in Chromium twice, once with the page's stylesheet and once with the font files, and compared the pictures dot by dot. All 165 are the same in the three families. With the old slices, 21 of the lines in Wodewose were not.

Version 1.100 passed the same steps in Firefox 155 and WebKit 26.6, too, and `savetest.py` saved a picture of the bench in all three browsers. I did not have those two at hand for the versions since then.

WebKit is the engine inside Safari, but I only had its Linux build, which sets text without Apple's help. It showed the first palette and no other. It also ignores how high a font wants an accent to sit, so the eyes ended up at the foot of each letter. The accents of Noto Sans go wrong there in the same way, so the fault is not in these fonts.

**Color on Apple devices.** Safari and iPhones do not draw fonts with gradients ([FontLab's overview of May 2026](https://blog.fontlab.com/2026/05/03/color-fonts-in-2026/)). They leave the color out. So the page draws a small test glyph when it opens, looks whether it shows up, and loads the flat color fonts if it does not. I had no Apple device to try that on. A Chromium from 2021 stood in for one, because it knows flat color fonts but no gradients. It picked the flat fonts and drew them in color. `kindtest.py` repeats the test in the three current browsers, and in an old Chromium if you tell it where one is.

## LibreOffice

I installed all 42 files of version 1.500 on Linux and set a page with each family in LibreOffice 24.2. Every file showed up under its own name. Optional forms came on through the font name (`Wodewose:ss01&ss05`, `Wuduwasa:ss01&ss05`, `Ringmend:ss01&ss03`). Hindi, Sinhala with joiners, Arabic with its vowel marks, Khmer, Thai, Lao, Mongolian, Korean, old Korean, Han, Gothic, a hieroglyph group, SignWriting and Duployan came out right. So did Tengwar, Klingon, Sitelen Pona, laundry signs, the icons of the code files and a few notes. The color fonts printed in their first palette.

When LibreOffice opens a web page, it forgets the font of a passage that has nothing but private-use characters. In its own documents it does not.

## Not checked

- Word, Google Docs, Affinity, InDesign and other apps
- Windows, macOS, iOS and Android, and with them Safari itself
- Printing on paper
- Programs that set music
- Editors and terminals with the code files of these three families
