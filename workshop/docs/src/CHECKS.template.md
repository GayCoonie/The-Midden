# What was checked, and what was not

Nobody who reads these scripts has proofread the fonts. Programs checked what programs can check, and I compared the drawings with other people's by eye, as far as there are any. All numbers are from 22 December 2026 and belong to version 1.100, the files in this folder.

## Every drawing, a second time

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

`python3 code/audit.py` opens the twelve volume files and asks for each of the 172,636 graphic characters of Unicode 18.0.

| | Wodewose | Ringmend |
| --- | ---: | ---: |
| Characters with a glyph | 172,636 | 172,636 |
| Missing | 0 | 0 |
| Falling back to the empty box | 0 | 0 |
| Blank although Unicode does not define them as blank | 0 | 0 |

The script also looks for one drawing standing in for several characters. It finds 1,049 groups. They are characters that look the same by design, such as the Hangzhou numeral one and the first Kangxi radical, or an Arabic letter coded once for Arabic and once for Persian.

## From the pen path to the finished font

- `python3 code/inkverify.py` inks all pen paths again in both styles and compares the result with the outlines that the fonts are made from. That caught 38 chant signs in Ringmend with old ink. Now all 460,574 outlines are the same, byte for byte.
- `python3 code/fontcheck.py` lays every encoded character of the finished fonts over its pen path and looks for strokes without ink. I looked at the worst cases and found no lost stroke. In Wodewose, falling strokes can run along the edge of the nib and fade out early. In 1,400 characters, nearly all of them Han, more than 60 units of a tip are missing that way, and in 19 more than 120. The em has 1,000 units.
- `python3 code/flatcheck.py W` and `R` draw every color glyph piece by piece and hold the sum against the plain glyph, in both color fonts of a family. When I first ran it, playing cards, dice and some faces turned out to be filled in, because a hole had gone missing or belonged to the wrong piece. The repair changed 84 color characters in Wodewose and 138 in Ringmend. The plain fonts never had that fault. Now all 7,651 color glyphs of Wodewose add up. In Ringmend 7,712 of 7,716 do, and the other four are off by six pixels at most when the em is 160 pixels high.

## Shaping

`python3 code/shapecheck.py` sends text through HarfBuzz twice, once with the finished font and once with the font its shaping rules came from, and compares the glyphs and where they land.

- 57,103 words in 39 scripts, taken from the names of languages, countries, months, days, currencies and units in CLDR. 56,868 came out the same in every respect.
- Of the other 235, 155 differ only in the letter that a blank joiner is counted with, which nobody can see. The remaining 80 are Devanagari words that the source font got wrong. ट्र fell apart into two pieces there, and it no longer does.
- 210,100 random strings from 197 blocks, dead scripts included. Where they differ, a mark has no letter to stand on and sits on a dotted circle, which my fonts now show for scripts where the merged source font did not.

`python3 code/shapecheck2.py W R` makes the same comparison with the separate Noto font of each script. It turns up differences between versions of Noto: the merged font that I drew from has older Bengali and Sinhala, cut into other pieces but reading the same.

No outside font exists to compare the rules that I wrote myself with. Those are the accents on letters outside Latin, Greek and Cyrillic, the stacks of Tulu-Tigalari, the hieroglyph groups, and the eyes and ears. I looked at samples of each.

## File health

All 18 font files pass the OpenType Sanitizer (`opentype-sanitizer` 9.2.0), which Chrome and Firefox run on a font before they use it.

`python3 code/rastercheck.py` has FreeType draw every glyph in all 18 files, 721,910 of them, with the variable fonts at both ends of their slider.

- FreeType 2.14.3 drew all of them at 16, 100, 300 and 600 pixels.
- FreeType 2.13.2, which comes with Ubuntu 24.04, refuses a glyph when a single row of pixels crosses too many edges. That happens to U+FDFD, the long Arabic phrase, from about 184 pixels up, and to 17 letters in squares in Ringmend Variable from 250.

## Rebuilding

I unpacked the archives from the Workshop folder in a place where my own working folder was out of reach, and built the fonts again in two ways.

- **From the pen paths and inked outlines.** All 18 font files came out the same, byte for byte.
- **From nothing but the source fonts and data.** All 23 steps that make the pen paths ran through, and every character came out. 154,062 pen paths are exactly the same, 11,629 lie less than half a unit off, and 1,095 differ more. Of those, 24 moved by more than 15 units, and the em has 1,000. Nearly all of the differences come from one number. The tracer compares every stroke with the usual stroke width of its source font, and for the merged Noto font my log of the first run has that width to one decimal only. The letters drawn by hand follow their recipes, but 2,128 rare ones borrow a path from Noto, and 88 of those moved by up to 14 units.

## The playground

`python3 code/pagetest.py` uses the page like a visitor. It types, throws letters, paints with the mouse and with a finger, switches typefaces and palettes, moves the sliders, undoes, searches by name, number and character, saves pictures, copies the CSS and reopens a shared link. Both `index.html` and `pocket.html`, opened straight from the disk, passed all 21 steps in Chromium 159, Firefox 155 and WebKit 26.6, at 1440 by 900 and at 390 by 844 pixels, and the console stayed empty. `savetest.py` saved a picture of the bench in all three. `fontsused.py` asked Chromium which fonts it had really used for every sample text, and none came from outside.

WebKit is the engine inside Safari, but I only had its Linux build, which sets text without Apple's help. It showed the first palette and no other. It also ignores how high a font wants an accent to sit, so the eyes ended up at the foot of each letter. The accents of Noto Sans go wrong there in the same way, so the fault is not in these fonts.

**Color on Apple devices.** Safari and iPhones do not draw fonts with gradients ([FontLab's overview of May 2026](https://blog.fontlab.com/2026/05/03/color-fonts-in-2026/)). They leave the color out. So the page draws a small test glyph when it opens, looks whether it shows up, and loads the flat color fonts if it does not. I had no Apple device to try that on. A Chromium from 2021 stood in for one, because it knows flat color fonts but no gradients. It picked the flat fonts and drew them in color. `kindtest.py` repeats the test in the three current browsers, and in an old Chromium if you tell it where one is.

## LibreOffice

I installed all 18 files on Linux and set a page in LibreOffice 24.2. Each file showed up under its own name. Scribal letters with flourishes, eyes and ears came on through the font name (`Wodewose:ss01&ss05`, `Ringmend:ss03&ss04`), Gothic, Hindi, Arabic, Korean, rare Han and a hieroglyph group came out right, and the color fonts printed in their first palette.

## Not checked

- Word, Google Docs, Affinity, InDesign and other apps
- Windows, macOS, iOS and Android, and with them Safari itself
- Printing on paper
