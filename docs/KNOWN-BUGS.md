# Known bugs and limits of version 1.320

This is what we know to be wrong, so that you don't have to find it yourself. [CHECKS.md](https://github.com/GayCoonie/The-Midden/blob/main/docs/CHECKS.md#shaping) has the measurements behind it.

If you find another one, please [open an issue](https://github.com/GayCoonie/The-Midden/issues) with the word, and say what it should look like. No person who writes these scripts has proofread the fonts yet, so your eye is worth more than our programs.

## Bugs

- **A few words come out wrong.** We went through 2.5 million dictionary words and short syllables one by one. These are the ones that still get another form than in the source font:
  - Bengali: ওয়েস্ট্‌কোট্‌ ক্ষ্মৃ য্বঁ
  - Devanagari: क्ष्र् च्छ् त्र् न्न् प़् श्च्, all with a virama at the end
  - Gujarati: મ્ર્ લ્ર્
  - Javanese: ꦉ꧀ꦐꦿ
  - Kannada: ರ್ರೂಂ ರ್ರೂಃ ರ್ರೊಂ ರ್ರೊಃ
  - Kawi: 𑼙𑽂𑼫𑼁 𑼦𑽂𑼲𑼴𑼁 𑼬𑽂𑼲𑼴𑼁
  - Khmer: ប្ល្ចៅ អ៊ំា
  - Myanmar: ဿြ
  - Newa: 𑐖𑑂𑐬𑑃
  - Odia: ର୍ପିଁ ଷ୍ରୂଁ ହୈଁ
  - Siddham: 𑖔𑗀𑖻𑖽 𑖙𑗀𑖻𑖽 𑖛𑗀𑖻𑖽 𑖟𑖿𑖒𑖹
  - Syriac: a word with the abbreviation mark U+070F and an invisible joiner at the end
  - Tibetan: ཛ྄ལོ་ཊི ཝེ་ནི་ཛུའེ་ལ།
  - Tirhuta: 𑒧𑓃𑓂 𑒩𑓂𑒧𑓂
- **Unusual combinations, above all in Newa, Mongolian and Tibetan.** When letters stand together in a random order, 5 of 100 words go wrong in Newa, 5 in Mongolian and 4 in Tibetan. In Javanese, Siddham, Dives Akuru, Odia, Kawi and Zanabazar Square it is 1 to 3 of 100, in all other scripts fewer. If you write names, old spellings or words from other languages in these scripts, look twice.
- **Invisible joiners in odd places.** The signs U+200D and U+200C work where people write them, but for Newa, Bhaiksuki and Zanabazar Square, where 2 or 3 of 100 spellings go wrong. Between a letter and its vowel sign, where nobody puts them, more go wrong, also in other scripts.
- **Several marks on one letter.** Each kind of mark has one place on each letter here, and moves over for the neighbours that we found in thousands of texts. Where other marks meet, the pile can sit closer or wider than in the source font. In random words that concerns 11 of 100 in Grantha, 6 in Tamil, 5 in Telugu, and 2 to 4 in Miao, Soyombo, Zanabazar Square, Tagalog, Psalter Pahlavi and Yezidi.
- **Duployan is slow in long texts, and picky about programs.** Its rules now come from David Corbett's font program. They are right where ours were wrong, but they do much more work. A line of 20 words takes Chromium 0.04 seconds, a page of 1,000 words 1.3 seconds. They also need HarfBuzz 8.1 or newer to set the text. Chrome, Edge, Firefox and LibreOffice have that. Nobody has tried it in Word, Safari and most Mac apps, and [Corbett expects trouble there](https://github.com/dscorbett/duployan-font/blob/main/docs/user-documentation.md#technical-caveats). If letters lie on top of each other, take the Duployan file of [version 1.300](https://github.com/GayCoonie/The-Midden/releases/tag/v1.300). It has simpler rules, which get about 1 of 40 random words wrong.
- **Signs that steer Duployan can show.** The signs for overlaps and steps (U+1BCA0 to U+1BCA3) and the thick letter selector (U+1BC9D) appear as dotted boxes where they have nothing to do.
- **No kerning outside Latin, Greek and Cyrillic.** Pairs of letters keep their plain distance there.
- **Text that needs two files at once.** A program can't place a sign from one file on a letter from another. The tone marks U+302A to U+302D and the Korean tone dots U+302E and U+302F are in Han A, so they don't find their place on a rare character from Han B or Han C. The Bopomofo tone marks ˉ ˊ ˇ ˋ ˙ are in the main file and the letters in Han A. That works as long as both are installed and the program looks for missing characters in the other file.
- **Vertical text.** Kana, the long vowel mark, dashes and brackets turn or move as they should. Wide forms of Latin signs, such as ～, are in the main file and stay as they are.
- **Old Korean.** In about 1 of 100 combinations in Wodewose and 2 in Ringmend, two letters of a syllable touch.
- **Music signs beside a note.** Stems, flags, dots and accents find their place on a note head. On a letter, where nobody writes them, they don't.

## Shapes that need another look

- 894 characters follow the 16-pixel drawings of GNU Unifont, because no other free drawing turned up. They look coarser than the rest.
- In Wodewose, a `v` on its own can be taken for a `b`, `S` for a dollar sign, and capital `I` and `U` run together when a tie joins them. Readers in a blind test stumbled over these, but read the words right.
- 1,412 characters had no second drawing to be compared with. The old seals, cuneiform, hieroglyphs and Bamum are the weakest.

## Not tried

Windows, macOS, iOS, Android, Safari itself, Word, Google Docs, design programs and printing on paper.
