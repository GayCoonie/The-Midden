# What was checked, and what was not

Nobody who reads these scripts has proofread the fonts. Programs checked what programs can check, and I compared the drawings with other people's by eye, as far as there are any. Version 1.200 has new shaping rules, new places for accents and new letter widths, and those were checked on 23 December 2026. The drawings follow the same pen paths as in version 1.100, so the checks of the drawings are the ones from 22 December 2026. In about one letter in five of `Regular` the edge of the ink has moved by a hair, and I held every letter of both versions against each other and looked at the ones that differ most. Where a number belongs to only one version, the text says so.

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

`python3 code/audit.py` opens the fourteen volume files, Duployan included, and asks for each of the 172,636 graphic characters of Unicode 18.0.

| | Wodewose | Ringmend |
| --- | ---: | ---: |
| Characters with a glyph | 172,636 | 172,636 |
| Missing | 0 | 0 |
| Falling back to the empty box | 0 | 0 |
| Blank although Unicode does not define them as blank | 0 | 0 |

The script also looks for one drawing standing in for several characters. It finds 1,049 groups. They are characters that look the same by design, such as the Hangzhou numeral one and the first Kangxi radical, or an Arabic letter coded once for Arabic and once for Persian.

## From the pen path to the finished font

- `python3 code/inkverify.py` inks all pen paths again in both styles and compares the result with the outlines that the fonts are made from. That caught 38 chant signs in Ringmend with old ink. Now all 460,574 outlines are the same, byte for byte.
- `python3 code/fontcheck.py` lays every encoded character of the finished fonts over its pen path and looks for strokes without ink. I looked at the worst cases and found no lost stroke. In Wodewose, falling strokes can run along the edge of the nib and fade out early. In 1,400 characters, nearly all of them Han, more than 60 units of a tip are missing that way, and in 19 more than 120. The em has 1,000 units. In Ringmend it is 133 and 27, most of them solid signs, whose edge is now read off a picture. The version 1.200 run also showed that block pieces and tall brackets no longer fitted together, because each had got a cell of its own width. They have shared cells again since.
- `python3 code/flatcheck.py W` and `R` draw every color glyph piece by piece and hold the sum against the plain glyph, in both color fonts of a family. When I first ran it, playing cards, dice and some faces turned out to be filled in, because a hole had gone missing or belonged to the wrong piece. The repair changed 84 color characters in Wodewose and 138 in Ringmend. The plain fonts never had that fault. Now all 7,651 color glyphs of Wodewose add up. In Ringmend 7,712 of 7,716 do, and the other four are off by six pixels at most when the em is 160 pixels high.

## Shaping

Version 1.200 has shaping rules of its own. A program worked them out by looking at finished texts, and the [README in `workshop/rules`](../workshop/rules/README.md) tells how. The question is therefore how often they give the same result as the font that the shapes came from.

`python3 rules/final.py W 1` and its sisters for the other files and for `R` set texts with the finished font and with the source font. They compare which shapes come out, and where each accent or vowel sign lands on its letter. Up to six units of difference are allowed, and the em has 1,000.

- **Real words** are the names of languages, countries, months, days, currencies and units in CLDR, up to 3,000 for each script.
- **Syllables** are made up the way the script builds them, up to 3,000 for each script that stacks or reorders letters. Half of them also bring in the rarer signs, such as the dot under a letter, medial letters and tones, in the order in which people type them. Syllables that the source font marks as broken are left out.
- **Made-up words** are a few such syllables in a row.
- **Wild strings** are characters of the script in any order, 3,000 for each script. Nobody writes them, but they show where rules break.

| Script | Real words | Syllables | Made-up words | Wild strings | Marks in place |
| --- | --- | --- | --- | --- | --- |
| Adlam | 100 | – | 100 | 100 | 99.63 |
| Ahom | – | 99.97 | 100 | 99.93 | 99.27 |
| Arabic | 100 | – | 99.83 | 99.8 | 98.96 |
| Balinese | – | 99.84 | 99.5 | 99.47 | 98.69 |
| Bassa Vah | – | – | 100 | 100 | 99.53 |
| Batak | – | 99.13 | 98.57 | 99.97 | 100 |
| Bengali | 100 | 99.4 | 99 | 98.8 | 99.83 |
| Bhaiksuki | – | 99.76 | 99.57 | 99.9 | 99.53 |
| Brahmi | – | 100 | 99.87 | 100 | 100 |
| Chakma | 99.93 | 99.75 | 99.73 | 99.43 | 99.3 |
| Cham | – | 100 | 99.97 | 100 | 99.89 |
| Coptic | 100 | – | 100 | 100 | 99.34 |
| Devanagari | 100 | 99.53 | 99.73 | 99.53 | 99.42 |
| Dives Akuru | – | 99.34 | 97.57 | 99.37 | 99.86 |
| Dogra | – | 99.69 | 99.5 | 99.67 | 100 |
| Grantha | – | 99.76 | 99.3 | 97.23 | 87.31 |
| Gujarati | 100 | 99.17 | 99.53 | 99.33 | 98.65 |
| Gurmukhi | 100 | 99.86 | 99.9 | 99.97 | 100 |
| Hanifi Rohingya | 100 | – | 100 | 100 | 99.93 |
| Javanese | – | 98.77 | 96.5 | 96.73 | 99.17 |
| Kaithi | – | 99.55 | 99.33 | 99.8 | 100 |
| Kannada | 100 | 99.47 | 98.87 | 98 | 97.34 |
| Kawi | – | 99.39 | 97.53 | 98.5 | 99.86 |
| Kharoshthi | – | 99.93 | 99.9 | 99.87 | 99.83 |
| Khmer | 100 | 99.83 | 99.63 | 98.8 | 98.43 |
| Khojki | – | 99.93 | 99.93 | 99.97 | 99.56 |
| Khudawadi | – | 100 | 100 | 100 | 99.27 |
| Lao | 100 | – | 99.8 | 99.8 | 99.47 |
| Lepcha | – | 99.89 | 99.93 | 99.97 | 98.19 |
| Limbu | – | 100 | 100 | 100 | 92.5 |
| Malayalam | 100 | 99.79 | 99.77 | 99.73 | 99.97 |
| Marchen | – | 99.93 | 99.83 | 100 | 99.2 |
| Masaram Gondi | – | 99.82 | 99.43 | 100 | 100 |
| Meetei Mayek | 100 | 100 | 99.8 | 99.97 | 100 |
| Miao | – | 100 | 100 | 98.67 | 94.89 |
| Modi | – | 99.75 | 99.6 | 99.93 | 100 |
| Mongolian | 99.07 | – | 95.87 | 92.33 | 100 |
| Myanmar | 100 | 99.39 | 99.23 | 97.07 | 99.68 |
| Nag Mundari | – | – | 100 | 100 | 99.93 |
| Nandinagari | – | 100 | 99.97 | 99.6 | 99.63 |
| Newa | – | 97.81 | 94.3 | 96 | 99.86 |
| Old Sogdian | – | – | 99.83 | 99.7 | 100 |
| Old Uyghur | – | – | 99.63 | 99.57 | 100 |
| Oriya | 100 | 99.43 | 98.63 | 95.97 | 98.58 |
| Phags Pa | – | – | 99.93 | 99.97 | 100 |
| Psalter Pahlavi | – | – | 100 | 100 | 97.93 |
| Samaritan | – | – | 100 | 100 | 95.7 |
| Sharada | – | 99.93 | 99.77 | 99.93 | 98.76 |
| Siddham | – | 99.21 | 98.57 | 97.67 | 97.8 |
| Sinhala | 100 | 99.97 | 100 | 100 | 99.43 |
| Sogdian | – | – | 99.23 | 99.47 | 100 |
| Soyombo | – | 99.24 | 99.57 | 98.77 | 95.71 |
| Sundanese | – | 100 | 100 | 99.97 | 97.27 |
| Syriac | 99.09 | – | 99.03 | 99.17 | 99.76 |
| Tagalog | – | 100 | 100 | 100 | 97.43 |
| Tai Tham | – | 99.8 | 99.83 | 99.77 | 99.9 |
| Takri | – | 99.93 | 99.67 | 100 | 100 |
| Tamil | 100 | 100 | 100 | 100 | 93.7 |
| Telugu | 100 | 97.64 | 98.77 | 95.83 | 92.71 |
| Thai | 100 | – | 99.97 | 100 | 99.83 |
| Tibetan | 98.26 | 99.83 | 95.33 | 95.4 | 99.23 |
| Tifinagh | 100 | – | 100 | 100 | 91.63 |
| Tirhuta | – | 99.38 | 98.93 | 99.37 | 99.76 |
| Toto | – | – | 100 | 100 | 99.83 |
| Yezidi | – | – | 100 | 100 | 98.23 |
| Zanabazar Square | – | 99.56 | 98.53 | 99.47 | 96.28 |

The figures are percentages. 38 more scripts give the same result in 99.95% of all texts or more, shapes and places alike: Armenian, Avestan, Bamum, Buginese, Buhid, Canadian Aboriginal, Cherokee, Chorasmian, Elymaic, Ethiopic, Georgian, Glagolitic, Gunjala Gondi, Gurung Khema, Hanunoo, Hebrew, Inscriptional Pahlavi, Inscriptional Parthian, Kayah Li, Kirat Rai, Mahajani, Makasar, Mandaic, Manichaean, Mende Kikakui, Meroitic Cursive, Nko, Nyiakeng Puachue Hmong, Ol Onal, Old Permic, Pahawh Hmong, Rejang, Saurashtra, Syloti Nagri, Tagbanwa, Tai Viet, Thaana, Wancho.

Each figure is the lower one of the two families. The last column looks at the words, syllables and made-up words whose shapes match, and says in how many of them every mark also stands where the source font puts it.

The rules had seen the real words before. Where some of them still came out wrong, one more round of teaching went through those. The other columns are texts that the rules had not seen.

What still goes wrong:

- **Tibetan.** Some vowel signs have a slightly narrower twin, and in 18 of 1,035 words the rules pick the other twin. The letters and stacks are right in all of them.
- **Syriac, Chakma and Mongolian.** One word in 110 has a wrong form in Syriac, one in 1,500 in Chakma and one in 107 in Mongolian. Made-up Mongolian words go wrong in 4 of 100 cases, wild strings in 8.
- **Malayalam.** All 1,621 everyday words are right. 35 of 147,133 dictionary words are not. Most of those are spellings that swap the signs for ya and ra, such as ദാരിദ്യ്രം for ദാരിദ്ര്യം (poverty).
- **Newa, Telugu, Javanese, Gujarati and Odia.** One to three syllables in a hundred differ. In Newa the hook for a Ra without a vowel is often missing, in Javanese the sign for a second Ra takes the form for another letter, and in Telugu and Gujarati it is mostly syllables with a dot under the letter.
- **Several marks on one letter.** Each kind of mark has one place on each letter here. Where two or three marks meet, as in Grantha, Tifinagh, Limbu, Telugu and Tamil, the pile can sit closer or wider than in the source font. In Telugu that concerns 1.7% of the real words in Wodewose and 2.7% in Ringmend. There a letter under the line can stand up to 7% of the font size off, mostly after the signs for u. Every other script stays below 1%.
- **Sinhala.** Letters that a joiner ties together, as in the usual spelling of ශ්‍රී ලංකා (Sri Lanka), come out one after the other with a visible mark between them. The merged Noto font behind these shapes has no joined forms, so version 1.100 did the same.

The source fonts also move some pairs of letters closer together. The fonts here leave that out, and the test does not count it. Nor does it count the dotted circle that shows up when a sign has no letter, because it is drawn in another size here.

SignWriting has a test of its own: 20,000 signs with their fills and turns, picked at random, and 10,000 faces with one to four features. All the signs and 99.99% of the faces have the same shapes. The places agree to 60 units sideways and 8 in height in 98.8% of the signs in Wodewose, 95.3% in Ringmend, and in 99.6% of the faces.

### Words that the rules had never seen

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

After that test the rules had more lessons, this time with all the words. `rules/prune.py` also took out about 60 rules that did more harm than good. One of them had swallowed the short i in कुर्दिश (Kurdish), another the last two letters of ക്രാഫ്റ്റ് (craft). `rules/lastwords.py` then fixed the words that were still wrong, one by one. Of all 2,183,880 words in 19 scripts, 72 have a wrong form now: 35 in Malayalam, 18 in Tibetan, 6 in Khmer, 4 in Gujarati, 3 each in Devanagari and Sinhala, 2 in Kannada and 1 in Telugu.

These are the words that the rules learned from, so expect more mistakes in others. The table above is the better guide to words that are in no dictionary, and to names.

For Devanagari, source font means a copy with one repair. The merged Noto font keeps two sets of these letters and changes from one to the other so late that ट्र comes apart, as in राष्ट्र. In the copy, every letter starts as the glyph that it is when it stands alone, and ट्र holds together.

No outside font exists to compare the rules that I wrote by hand with. Those are the accents on letters outside Latin, Greek and Cyrillic, the stacks of Tulu-Tigalari, the hieroglyph groups, and the eyes and ears. I looked at samples of each.

## What is left of the source fonts

`python3 rules/audit_main.py W 1` looks for numbers that a source font and the finished font share.

- **Rules.** None of the source fonts' tables is in the files. The rules in `Regular` and `Old` are all of the kinds that this project's own programs write.
- **Widths.** In `Regular`, 419 of 20,316 glyphs in Wodewose and 423 in Ringmend happen to be exactly as wide as in the source, and in `Old` 176 and 166 of 10,080. Being one to six units wider or narrower is just as common, so these are chance hits. In `Signs` nearly all glyphs match, 37,022 and 37,044 of 37,344, because a sign stands in a square cell of 1,000 units in both fonts.
- **Points.** 188 solid signs in `Regular` were painted whole. Their corners lie about three units from the source's in Wodewose and five in Ringmend, because both follow the same shape. One or two in a hundred fall on the same point, as before.

## File health

All 20 font files pass the OpenType Sanitizer (`opentype-sanitizer` 9.2.0), which Chrome and Firefox run on a font before they use it.

`python3 code/rastercheck.py` has FreeType draw every glyph in all 20 files, 721,047 of them, with the variable fonts at both ends of their slider.

- FreeType 2.14.3 drew all of them at 16, 100, 300 and 600 pixels.
- FreeType 2.13.2, which comes with Ubuntu 24.04, refuses a glyph when a single row of pixels crosses too many edges. That happens to U+FDFD, the long Arabic phrase, from about 184 pixels up, and to 17 letters in squares in Ringmend Variable from 250.

## Rebuilding

For version 1.200 I ran the build of all 20 files a second time with the program and rules that are in this repository, and they came out the same, byte for byte.

For version 1.100 I unpacked the archives from the Workshop folder in a place where my own working folder was out of reach, and built the fonts again in two ways.

- **From the pen paths and inked outlines.** All 18 font files came out the same, byte for byte.
- **From nothing but the source fonts and data.** All 23 steps that make the pen paths ran through, and every character came out. 154,062 pen paths are exactly the same, 11,629 lie less than half a unit off, and 1,095 differ more. Of those, 24 moved by more than 15 units, and the em has 1,000. Nearly all of the differences come from one number. The tracer compares every stroke with the usual stroke width of its source font, and for the merged Noto font my log of the first run has that width to one decimal only. The letters drawn by hand follow their recipes, but 2,128 rare ones borrow a path from Noto, and 88 of those moved by up to 14 units.

## The playground

`python3 code/pagetest.py` uses the page like a visitor. It types, throws letters, paints with the mouse and with a finger, switches typefaces and palettes, moves the sliders, undoes, searches by name, number and character, saves pictures, copies the CSS and reopens a shared link. For version 1.200, which has new font slices and one new sentence about the licence, both `index.html` and `pocket.html`, opened straight from the disk, passed all 21 steps in Chromium 159, at 1440 by 900 and at 390 by 844 pixels, and the console stayed empty. `fontsused.py` asked Chromium which fonts it had really used for every sample text, and none came from outside.

Version 1.100 passed the same steps in Firefox 155 and WebKit 26.6, too, and `savetest.py` saved a picture of the bench in all three browsers. I did not have those two at hand for 1.200, and the program of the page has not changed since.

WebKit is the engine inside Safari, but I only had its Linux build, which sets text without Apple's help. It showed the first palette and no other. It also ignores how high a font wants an accent to sit, so the eyes ended up at the foot of each letter. The accents of Noto Sans go wrong there in the same way, so the fault is not in these fonts.

**Color on Apple devices.** Safari and iPhones do not draw fonts with gradients ([FontLab's overview of May 2026](https://blog.fontlab.com/2026/05/03/color-fonts-in-2026/)). They leave the color out. So the page draws a small test glyph when it opens, looks whether it shows up, and loads the flat color fonts if it does not. I had no Apple device to try that on. A Chromium from 2021 stood in for one, because it knows flat color fonts but no gradients. It picked the flat fonts and drew them in color. `kindtest.py` repeats the test in the three current browsers, and in an old Chromium if you tell it where one is.

## LibreOffice

I installed all 20 files on Linux and set a page in LibreOffice 24.2. Each file showed up under its own name. Scribal letters with flourishes, eyes and ears came on through the font name (`Wodewose:ss01&ss05`, `Wodewose:ss08`, `Ringmend:ss03&ss04`). Hindi, Arabic with its vowel marks, Khmer, Lao, Thai, Korean, rare Han, Gothic, a hieroglyph group, SignWriting and Duployan came out right, and the color fonts printed in their first palette.

## Not checked

- Word, Google Docs, Affinity, InDesign and other apps
- Windows, macOS, iOS and Android, and with them Safari itself
- Printing on paper
