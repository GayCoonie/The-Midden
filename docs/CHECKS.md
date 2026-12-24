# What was checked, and what was not

No person who writes these scripts has proofread the fonts. Programs checked what programs can check, and I compared the drawings with other people's by eye, as far as there are any. Version 1.320 changes how signs sit on letters in six files, `Regular`, `HanA` and `HanC` of each family. [What was done about that](#signs-that-sit-on-a-letter) was checked on 24 December 2026, and for the first time blind readers looked at samples of the fonts. The other 14 files are the ones of version 1.310. That version changed only the two Duployan files, which were checked on the same day. Version 1.300 had mended shaping rules and new places for many marks, checked on 23 and 24 December. The drawings are the same as in version 1.200, but for the Sinhala letters and the letters of Duployan, which I traced once more, and for the [few signs](#signs-that-sit-on-a-letter) that version 1.320 draws anew. All others follow the same pen paths as in version 1.100, so the checks of the drawings are the ones from 22 December 2026. Where a number belongs to only one version, the text says so.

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

The script also looks for one drawing standing in for several characters. It finds 1,048 groups. They are characters that look the same by design, such as the Hangzhou numeral one and the first Kangxi radical, or an Arabic letter coded once for Arabic and once for Persian.

## From the pen path to the finished font

- `python3 code/inkverify.py` inks all pen paths again in both styles and compares the result with the outlines that the fonts are made from. That caught 38 chant signs in Ringmend with old ink. Now all 460,574 outlines are the same, byte for byte.
- `python3 code/fontcheck.py` lays every encoded character of the finished fonts over its pen path and looks for strokes without ink. I looked at the worst cases and found no lost stroke. In Wodewose, falling strokes can run along the edge of the nib and fade out early. In 1,388 characters, nearly all of them Han, more than 60 units of a tip are missing that way, and in 19 more than 120. The em has 1,000 units. In Ringmend it is 133 and 27, most of them solid signs, whose edge is now read off a picture. The version 1.200 run also showed that block pieces and tall brackets no longer fitted together, because each had got a cell of its own width. They have shared cells again since.
- `python3 code/flatcheck.py W` and `R` draw every color glyph piece by piece and hold the sum against the plain glyph, in both color fonts of a family. When I first ran it, playing cards, dice and some faces turned out to be filled in, because a hole had gone missing or belonged to the wrong piece. The repair changed 84 color characters in Wodewose and 138 in Ringmend. The plain fonts never had that fault. In version 1.300, all 7,652 color glyphs of Wodewose add up. In Ringmend 7,715 of 7,719 do, and the other four are off by six pixels at most when the em is 160 pixels high.

## Signs that sit on a letter

Until version 1.310 no check looked at signs that several scripts share, such as an arrow over a letter. Most of them stood beside the letter instead of on it. A test of a sister font found four faults of this kind, and all four were in these fonts, too. So I went through the other shared signs as well. This is what version 1.320 mends in both families:

- **Voicing marks of kana.** U+3099 and U+309A sit on any kana now, as Ainu needs them in か゚ and セ゚, and also in vertical text.
- **Tone marks.** The four Chinese ones, U+302A to U+302D, stand at the corners of their character, and the two Korean ones, U+302E and U+302F, to the left of their syllable.
- **Korean fillers.** U+115F, U+1160, U+3164 and U+FFA0 stand for a letter that is not there. They were drawn as dotted boxes and are blank now.
- **Old Korean.** Syllables that Unicode only has as single letters, such as ᄒᆞᆫ, used to have the vowel written across the first letter. Now every letter has a form for each place in the syllable.
- **Notes.** A stem, flag, dot or accent (U+1D165 and its relatives) finds its place on a note head, and a note in parts looks like the ready one. Nine ready notes had stems as thin as a hair and are put together from those parts now.
- **Arrows, rings, keycaps and halves of ties.** U+20D0 to U+20F0 and U+FE20 to U+FE2F sit above, below or around their letter, in every script.
- **Strokes that came out double.** The sources draw the Jurchen radicals U+191CD to U+191CF and the Bopomofo letters ㄡ and ㆿ with two edges where a hand makes one stroke, and the fonts showed two hairlines. They are one stroke now. The small square U+FFED is solid.
- **Vertical text.** The long vowel mark, dashes and brackets turn, and small kana move to the upper right of their cell.

How that was checked:

- `python3 code/signcheck.py` sets samples of all this with the finished fonts and measures where the ink lies. All 32 points are right.
- I set 1,354,460 texts with the six changed files before and after, among them the real words and random strings of every script in them. 7,568 came out differently, and every one of those has a mended sign in it.
- I set each combining sign after a few letters of its own script, or after x and o if it belongs to none. 92 signs in Wodewose and 103 in Ringmend stand beside such a letter. Most of them are Arabic, Vedic, Znamenny or music signs, which nobody writes on x and o. The rest belong to scripts such as Odia, Bassa Vah and Burmese, where the tests under [Shaping](#shaping) compare their places with the source font.
- **Blind readers.** Three instances of Claude Sonnet, which were not told what they would see, read pictures of real passages: an Ainu yukar, the preface of the Hunminjeongeum, a fable in Bopomofo, Japanese in vertical lines, and English with formulas, steps in circles and a line of music. They were asked what the passage says, where they stumbled, and whether a hand could have written it that way. They read every passage in both fonts and called all of it legible. Only the `v` of Wodewose looked wrong to them. The first round found four faults, which are mended: the dot of an old Korean vowel ran into the letter below, tone dots stood halfway between two syllables, the halves of a tie left a gap, and the notes of Ringmend were faint. After that, one reader still took the dotted vowel for ㅗ in two or three words of the Hunminjeongeum, although the two look different side by side. What they said about Latin letters is in [KNOWN-BUGS.md](KNOWN-BUGS.md#shapes-that-need-another-look).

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
| Adlam | 100 | – | 100 | 100 | 99.67 |
| Ahom | – | 99.97 | 100 | 99.93 | 99.97 |
| Arabic | 100 | – | 99.83 | 99.77 | 99.17 |
| Balinese | – | 99.92 | 99.77 | 99.57 | 99.13 |
| Bassa Vah | – | – | 100 | 100 | 99.53 |
| Batak | – | 99.21 | 99.03 | 99.93 | 100 |
| Bengali | 100 | 99.6 | 99.27 | 98.93 | 99.9 |
| Bhaiksuki | – | 99.9 | 99.77 | 99.97 | 99.63 |
| Chakma | 100 | 99.82 | 99.9 | 99.33 | 99.43 |
| Cham | – | 100 | 100 | 99.97 | 99.89 |
| Coptic | 100 | – | 100 | 100 | 99.34 |
| Devanagari | 100 | 99.83 | 99.87 | 99.53 | 99.29 |
| Dives Akuru | – | 99.6 | 98.27 | 99.67 | 99.86 |
| Dogra | – | 99.97 | 99.97 | 99.93 | 100 |
| Grantha | – | 99.9 | 99.67 | 97.77 | 89.2 |
| Gujarati | 100 | 99.47 | 99.63 | 99.4 | 98.62 |
| Gurmukhi | 100 | 99.93 | 99.87 | 99.97 | 99.97 |
| Hanifi Rohingya | 100 | – | 100 | 100 | 99.93 |
| Javanese | – | 99.28 | 97 | 97.43 | 99.38 |
| Kaithi | – | 99.48 | 99.67 | 99.77 | 100 |
| Kannada | 100 | 99.67 | 99.33 | 98.43 | 99.13 |
| Kawi | – | 99.86 | 98.87 | 99.17 | 99.87 |
| Kharoshthi | – | 99.96 | 99.93 | 99.87 | 99.87 |
| Khmer | 100 | 99.83 | 99.4 | 98.97 | 98.73 |
| Khojki | – | 99.93 | 99.93 | 99.93 | 99.56 |
| Khudawadi | – | 100 | 100 | 100 | 99.86 |
| Lao | 100 | – | 99.8 | 99.8 | 99.47 |
| Lepcha | – | 99.85 | 99.87 | 100 | 99.81 |
| Limbu | – | 100 | 100 | 100 | 99.17 |
| Malayalam | 100 | 99.69 | 99.63 | 99.47 | 99.87 |
| Marchen | – | 100 | 100 | 100 | 99.77 |
| Masaram Gondi | – | 99.86 | 99.53 | 100 | 100 |
| Miao | – | 100 | 100 | 98.63 | 95.6 |
| Modi | – | 99.86 | 99.93 | 99.87 | 100 |
| Mongolian | 100 | – | 94.87 | 93.57 | 100 |
| Myanmar | 100 | 99.46 | 99.57 | 97.6 | 99.68 |
| Nag Mundari | – | – | 100 | 100 | 99.93 |
| Nandinagari | – | 100 | 99.97 | 99.27 | 98.87 |
| Newa | – | 98.25 | 95.27 | 95.5 | 99.79 |
| Old Sogdian | – | – | 99.83 | 99.7 | 100 |
| Old Uyghur | – | – | 99.77 | 99.73 | 100 |
| Oriya | 100 | 99.33 | 98.83 | 96.6 | 98.55 |
| Phags Pa | – | – | 99.93 | 99.93 | 100 |
| Psalter Pahlavi | – | – | 100 | 100 | 97.93 |
| Samaritan | – | – | 100 | 100 | 99.43 |
| Sharada | – | 99.9 | 99.9 | 99.93 | 99.34 |
| Siddham | – | 98.9 | 98.27 | 97.8 | 98.47 |
| Sinhala | 100 | 100 | 99.93 | 100 | 100 |
| Sogdian | – | – | 99.43 | 99.53 | 100 |
| Soyombo | – | 99.79 | 99.67 | 98.87 | 96.09 |
| Sundanese | – | 100 | 100 | 99.97 | 99.77 |
| Syriac | 99.09 | – | 99.23 | 99.37 | 99.83 |
| Tagalog | – | 100 | 100 | 100 | 97.63 |
| Tai Tham | – | 99.8 | 99.9 | 99.73 | 99.93 |
| Takri | – | 99.9 | 99.77 | 99.97 | 100 |
| Tamil | 100 | 100 | 100 | 100 | 93.7 |
| Telugu | 100 | 99.6 | 99.4 | 97.03 | 94.7 |
| Thai | 100 | – | 99.97 | 100 | 99.83 |
| Tibetan | 99.81 | 99.43 | 95.53 | 95.5 | 99.27 |
| Tifinagh | 100 | – | 100 | 100 | 99.77 |
| Tirhuta | – | 99.41 | 99.23 | 98.9 | 99.9 |
| Toto | – | – | 100 | 100 | 99.83 |
| Yezidi | – | – | 100 | 100 | 98.23 |
| Zanabazar Square | – | 99.63 | 98.87 | 99.77 | 96.39 |

The figures are percentages. 40 more scripts give the same result in 99.95% of all texts or more, shapes and places alike: Armenian, Avestan, Bamum, Brahmi, Buginese, Buhid, Canadian Aboriginal, Cherokee, Chorasmian, Elymaic, Ethiopic, Georgian, Glagolitic, Gunjala Gondi, Gurung Khema, Hanunoo, Hebrew, Inscriptional Pahlavi, Inscriptional Parthian, Kayah Li, Kirat Rai, Mahajani, Makasar, Mandaic, Manichaean, Meetei Mayek, Mende Kikakui, Meroitic Cursive, Nko, Nyiakeng Puachue Hmong, Ol Onal, Old Permic, Pahawh Hmong, Rejang, Saurashtra, Syloti Nagri, Tagbanwa, Tai Viet, Thaana, Wancho.

Each figure is the lower one of the two families. The last column looks at the words, syllables and made-up words whose shapes match, and says in how many of them every mark also stands where the source font puts it.

The rules had seen the real words before, and in the scripts that stack letters also most short syllables. The other columns are texts that the rules had not seen.

What still goes wrong:

- **Tibetan and Syriac.** 2 of 1,035 everyday words have a wrong form in Tibetan, and 1 of 110 in Syriac. In all other scripts every word of the test is right.
- **Mongolian, Newa and Tibetan.** 4 or 5 of 100 made-up words go wrong. Mongolian letters change with their neighbours more than any others here, and the stacks of the other two can be put together in more ways than the lessons had.
- **Javanese, Siddham, Dives Akuru, Odia, Kawi and Zanabazar Square.** 1 to 3 of 100 made-up words go wrong.
- **Several marks on one letter.** Each kind of mark has one place on each letter here, and `rules/nudge.py`, new in version 1.300, moves it over for certain neighbours. Tifinagh went from 91.6% to 99.8% that way, Limbu from 92.5% to 99.2%, Samaritan from 95.7% to 99.4%. In Grantha, Tamil, Telugu, Miao, Soyombo and Zanabazar Square, 4 to 11 of 100 piles still sit closer or wider than in the source font.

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

After that test the rules had more lessons, with all the words this time. `rules/prune.py` takes out rules that do more harm than good. One of them had swallowed the short i in कुर्दिश (Kurdish), another the last two letters of ക്രാഫ്റ്റ് (craft). `rules/fixup.py` adds small rules for what is still wrong. In version 1.200, 72 of all 2,183,880 words in 19 scripts had a wrong form. Now it is 4: two in Tibetan, one in Khmer and one in Bengali.

These are the words that the rules learned from, so expect more mistakes in others. The table above is the better guide to words that are in no dictionary, and to names.

### Every short syllable

Dictionaries leave out much that people can write. So `rules/grid.py` lays out every short syllable of 25 scripts: each letter with each sign, each pair of letters with each sign, and the longer groups that the dictionaries know. I checked these for the first time in version 1.300, and the first run found up to 1 wrong one in 80.

| Script | Words and syllables | Wrong before | Wrong now |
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
- **Do our two fonts set text like his?** `python3 duployan/check.py W FONT 4000 TESTS` compares them with the font that his program draws with its own pen. Of his tests, 1,617 have no figures or letters of other scripts, so our fonts can take them. To those I added 4,000 random words, 4,000 lines of two to four words, and 4,000 random words with accents and with the signs for thick letters, overlaps and steps. Both fonts give the same forms in all 13,617 texts, and every letter stands in its place. The one exception is a breve in Wodewose, which sits 0.08 em higher because the ink below it is thicker.

The room around a word is measured on our ink. In the middle of the range it is 0.085 em on both sides of a word in Wodewose, and 0.082 and 0.083 em in Ringmend. His own font has 0.085.

These rules do a lot of work. Chromium 159 needs 40 milliseconds to set 20 words, 0.14 seconds for 100, and 1.3 seconds for 1,000. The rules of version 1.300 took 0.05 seconds for 1,000. I also set lines of up to 1,000 words and compared them with the same words one by one, because his manual warns that long lines can fall apart. With HarfBuzz 15.0 they did not.

For Devanagari, source font means a copy with one repair. The merged Noto font keeps two sets of these letters and changes from one to the other so late that ट्र comes apart, as in राष्ट्र. In the copy, every letter starts as the glyph that it is when it stands alone, and ट्र holds together.

No outside font exists to compare the rules that I wrote by hand with. Those are the accents on letters outside Latin, Greek and Cyrillic, the stacks of Tulu-Tigalari, the hieroglyph groups, and the eyes and ears. I looked at samples of each.

## What is left of the source fonts

`python3 rules/audit_main.py W 1` looks for numbers that a source font and the finished font share.

- **Rules.** None of the source fonts' tables is in the files. The rules in `Regular` and `Old` are all of the kinds that this project's own programs write. Those in `Duployan` are written by David Corbett's program.
- **Widths.** In `Regular`, 413 of 20,242 glyphs in Wodewose and 409 in Ringmend happen to be exactly as wide as in the source, and in `Old` 176 and 167 of 10,106. Being one to six units wider or narrower is just as common, so these are chance hits. In `Signs` nearly all glyphs match, 37,022 and 37,044 of 37,344, because a sign stands in a square cell of 1,000 units in both fonts.
- **Points.** 188 solid signs in `Regular` were painted whole. Their corners lie about three units from the source's in Wodewose and five in Ringmend, because both follow the same shape. One or two in a hundred fall on the same point, as before.

## File health

All 20 font files pass the OpenType Sanitizer (`opentype-sanitizer` 9.2.0), which Chrome and Firefox run on a font before they use it.

`python3 code/rastercheck.py` has FreeType draw every glyph in all 20 files, 728,095 of them, with the variable fonts at both ends of their slider. For version 1.320 it drew the six changed files again.

- FreeType 2.14.3 drew all of them at 16, 100, 300 and 600 pixels.
- FreeType 2.13.2, which comes with Ubuntu 24.04, refuses a glyph when a single row of pixels crosses too many edges. That happens to U+FDFD, the long Arabic phrase, from about 184 pixels up, and to 17 letters in squares in Ringmend Variable from 250.

## Rebuilding

For version 1.320 I started from the older pen paths of the stores that changed, in a separate layer over my working folder, and ran only the programs in this repository. That made every changed pen path and all ink again. The six fonts came out the same, byte for byte, except that the first run had listed the single Korean letters in another order. I kept the files of the second run, and they set 208,404 texts exactly like those of the first. Volumes 2, 4 and 6 were built again with the new program, too, and are the same as before.

For version 1.310 I built the two Duployan files again in an empty folder, with my own working folder out of reach, from nothing but this repository and FontForge. They came out the same, byte for byte. The other 18 files are the ones of version 1.300.

For version 1.300 I built all 20 files a second time with the program and rules that are in this repository, and they came out the same, byte for byte. So did the web slices. Then I started once more in an empty folder, with my own working folder out of reach: only `workshop` from this repository and the packs with the pen paths from the branch `archive`. Every character was inked anew, and all 102 stores of ink were the same as before. That run found two faults. BUILD.md did not say that the letters drawn by hand have to be made again after unpacking the archive, and `webfonts.py` stopped when the folder for temporary files was on another disk. With both mended, all 20 fonts and all 58 web files were the same again.

For version 1.100 I unpacked the archives from the Workshop folder in a place where my own working folder was out of reach, and built the fonts again in two ways.

- **From the pen paths and inked outlines.** All 18 font files came out the same, byte for byte.
- **From nothing but the source fonts and data.** All 23 steps that make the pen paths ran through, and every character came out. 154,062 pen paths are exactly the same, 11,629 lie less than half a unit off, and 1,095 differ more. Of those, 24 moved by more than 15 units, and the em has 1,000. Nearly all of the differences come from one number. The tracer compares every stroke with the usual stroke width of its source font, and for the merged Noto font my log of the first run has that width to one decimal only. The letters drawn by hand follow their recipes, but 2,128 rare ones borrow a path from Noto, and 88 of those moved by up to 14 units.

## The playground

`python3 code/pagetest.py` uses the page like a visitor. It types, throws letters, paints with the mouse and with a finger, switches typefaces and palettes, moves the sliders, undoes, searches by name, number and character, saves pictures, copies the CSS and reopens a shared link. For version 1.320, which has new font slices for the changed files, both `index.html` and `pocket.html`, opened straight from the disk, passed all 21 steps in Chromium 159, at 1440 by 900 and at 390 by 844 pixels, and the console stayed empty. `fontsused.py` asked Chromium which fonts it had really used for every sample text, and none came from outside.

The page loads each font in slices, and a sign can only sit on a letter from the same slice. A test page with the mended signs showed that this went wrong for arrows and rings on Latin letters and for tone dots beside Korean syllables, although the installed fonts had them right. The slices with those signs now carry the letters, too.

Version 1.100 passed the same steps in Firefox 155 and WebKit 26.6, too, and `savetest.py` saved a picture of the bench in all three browsers. I did not have those two at hand for the versions since then, and the program of the page has not changed.

WebKit is the engine inside Safari, but I only had its Linux build, which sets text without Apple's help. It showed the first palette and no other. It also ignores how high a font wants an accent to sit, so the eyes ended up at the foot of each letter. The accents of Noto Sans go wrong there in the same way, so the fault is not in these fonts.

**Color on Apple devices.** Safari and iPhones do not draw fonts with gradients ([FontLab's overview of May 2026](https://blog.fontlab.com/2026/05/03/color-fonts-in-2026/)). They leave the color out. So the page draws a small test glyph when it opens, looks whether it shows up, and loads the flat color fonts if it does not. I had no Apple device to try that on. A Chromium from 2021 stood in for one, because it knows flat color fonts but no gradients. It picked the flat fonts and drew them in color. `kindtest.py` repeats the test in the three current browsers, and in an old Chromium if you tell it where one is.

## LibreOffice

I installed all 20 files on Linux and set a page in LibreOffice 24.2, last with version 1.300, and with the new Duployan files of version 1.310. I have not repeated that for version 1.320. Each file showed up under its own name. Scribal letters with flourishes, eyes and ears came on through the font name (`Wodewose:ss01&ss05`, `Wodewose:ss08`, `Ringmend:ss03&ss04`). Hindi, Sinhala with joiners, Arabic with its vowel marks, Khmer, Lao, Thai, Korean, rare Han, Gothic, a hieroglyph group, SignWriting and Duployan came out right, and the color fonts printed in their first palette.

## Not checked

- Word, Google Docs, Affinity, InDesign and other apps
- Windows, macOS, iOS and Android, and with them Safari itself
- Printing on paper
