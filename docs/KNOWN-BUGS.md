# Known bugs and limits of version 1.300

This is what we know to be wrong, so that you don't have to find it yourself. [CHECKS.md](https://github.com/GayCoonie/The-Midden/blob/main/docs/CHECKS.md#shaping) has the measurements behind it.

If you find another one, please [open an issue](https://github.com/GayCoonie/The-Midden/issues) with the word, and say what it should look like. Nobody who reads these scripts has proofread the fonts yet, so your eye is worth more than our programs.

## Bugs

- **Duployan: about 1 of 40 random words is off.** In 1.5 of 100 a letter takes a form that Noto Sans Duployan would not give it, and in 0.9 of 100 a letter or a sign stands in another place. The random words have two to nine letters in any order, which is harder than real shorthand. Two letters that overlap still take the room of both. U+1BCA1, the sign for a continuing overlap, does nothing yet.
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
- **No kerning outside Latin, Greek and Cyrillic.** Pairs of letters keep their plain distance there.

## Shapes that need another look

- 894 characters follow the 16-pixel drawings of GNU Unifont, because no other free drawing turned up. They look coarser than the rest.
- 1,412 characters had no second drawing to be compared with. The old seals, cuneiform, hieroglyphs and Bamum are the weakest.

## Not tried

Windows, macOS, iOS, Android, Safari itself, Word, Google Docs, design programs and printing on paper.
