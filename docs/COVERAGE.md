# Coverage

Both families cover all 172,636 graphic characters of Unicode 18.0. Graphic means the general categories L, M, N, P, S and Zs: letters, marks, numbers, punctuation, symbols and spaces.

The table counts them block by block, 345 blocks in all. The volume is the file that holds the characters, and it is the same for both families. The last column says where the pen path came from. Where it names several sources, the numbers are characters.

For single characters, see `coverage-by-character.csv`, which has a row for each one with its name, category, block and source, and with what its finished drawing was compared.

| Where the pen path came from | Characters |
| --- | ---: |
| GlyphWiki | 112,571 |
| Noto | 26,973 |
| Original Hangul design | 11,620 |
| Kaiyuan Small Seal | 10,968 |
| New Gardiner | 3,430 |
| Built from hand-drawn letters | 2,214 |
| Drawn by rule | 1,394 |
| Unifont pixels | 894 |
| Drawn by hand for this font | 682 |
| Aegyptus | 549 |
| Fairfax HD | 548 |
| Assembled from seal parts | 360 |
| David Corbett's Duployan program | 143 |
| SIL fonts | 119 |
| Composed or drawn for this font | 105 |
| Bravura | 43 |
| Blank by definition | 23 |

23 characters are blank because Unicode defines them that way: 16 spaces, the blank braille pattern, the two blank hieroglyph signs U+13441 and U+13442, and the four Korean fillers U+115F, U+1160, U+3164 and U+FFA0, which hold the place of a letter that is not there. The ogham space is not among them, because in stone it is a stretch of stem line, and so it is here.

Thirteen signs are drawn although Unicode files them under format characters and so leaves them out of the count: the Arabic signs that run under or around a number (U+0600 to U+0605, U+06DD, U+0890, U+0891 and U+08E2), the Syriac abbreviation mark U+070F and the Kaithi number signs U+110BD and U+110CD.

## By block

| Block | Starts at | Characters | Volume | Pen paths from |
| --- | --- | ---: | --- | --- |
| Basic Latin | U+0020 | 95 | (main) | drawn by hand for this font 94, blank by definition 1 |
| Latin-1 Supplement | U+00A0 | 95 | (main) | built from hand-drawn letters 63, drawn by hand for this font 30, blank by definition 1, Noto 1 |
| Latin Extended-A | U+0100 | 128 | (main) | built from hand-drawn letters 120, drawn by hand for this font 6, Noto 2 |
| Latin Extended-B | U+0180 | 208 | (main) | built from hand-drawn letters 127, Noto 74, drawn by hand for this font 7 |
| IPA Extensions | U+0250 | 96 | (main) | Noto 70, built from hand-drawn letters 23, drawn by hand for this font 3 |
| Spacing Modifier Letters | U+02B0 | 80 | (main) | Noto 52, built from hand-drawn letters 24, drawn by hand for this font 4 |
| Combining Diacritical Marks | U+0300 | 112 | (main) | drawn by hand for this font 66, Noto 45, drawn by rule 1 |
| Greek and Coptic | U+0370 | 135 | (main) | drawn by hand for this font 62, Noto 47, built from hand-drawn letters 26 |
| Cyrillic | U+0400 | 256 | (main) | Noto 104, drawn by hand for this font 100, built from hand-drawn letters 52 |
| Cyrillic Supplement | U+0500 | 48 | (main) | Noto 43, drawn by hand for this font 5 |
| Armenian | U+0531 | 94 | (main) | Noto 91, Fairfax HD 3 |
| Hebrew | U+0591 | 90 | (main) | Noto 88, drawn by hand for this font 2 |
| Arabic | U+0606 | 248 | (main) | Noto |
| Syriac | U+0700 | 76 | (main) | Noto |
| Arabic Supplement | U+0750 | 48 | (main) | Noto |
| Thaana | U+0780 | 50 | (main) | Noto |
| NKo | U+07C0 | 62 | (main) | Noto |
| Samaritan | U+0800 | 61 | Old | Noto |
| Mandaic | U+0840 | 29 | Old | Noto |
| Syriac Supplement | U+0860 | 11 | (main) | Unifont pixels |
| Arabic Extended-B | U+0870 | 41 | (main) | Noto 39, SIL fonts 2 |
| Arabic Extended-A | U+08A0 | 95 | (main) | Noto |
| Devanagari | U+0900 | 128 | (main) | Noto |
| Bengali | U+0980 | 96 | (main) | Noto |
| Gurmukhi | U+0A01 | 80 | (main) | Noto |
| Gujarati | U+0A81 | 91 | (main) | Noto |
| Oriya | U+0B01 | 93 | (main) | Noto 91, composed or drawn for this font 2 |
| Tamil | U+0B82 | 72 | (main) | Noto |
| Telugu | U+0C00 | 101 | (main) | Noto 100, Unifont pixels 1 |
| Kannada | U+0C80 | 92 | (main) | Noto 91, Unifont pixels 1 |
| Malayalam | U+0D00 | 118 | (main) | Noto |
| Sinhala | U+0D81 | 91 | (main) | Noto |
| Thai | U+0E01 | 87 | (main) | Noto |
| Lao | U+0E81 | 83 | (main) | Noto |
| Tibetan | U+0F00 | 211 | (main) | Noto |
| Myanmar | U+1000 | 160 | (main) | Noto |
| Georgian | U+10A0 | 88 | (main) | Noto |
| Hangul Jamo | U+1100 | 256 | Han A | original Hangul design 254, blank by definition 2 |
| Ethiopic | U+1200 | 358 | (main) | Noto |
| Ethiopic Supplement | U+1380 | 26 | (main) | Noto |
| Cherokee | U+13A0 | 92 | (main) | Noto |
| Unified Canadian Aboriginal Syllabics | U+1400 | 640 | (main) | Noto |
| Ogham | U+1680 | 29 | Old | Noto |
| Runic | U+16A0 | 89 | Old | Noto |
| Tagalog | U+1700 | 23 | (main) | Noto |
| Hanunoo | U+1720 | 23 | (main) | Noto |
| Buhid | U+1740 | 20 | (main) | Noto |
| Tagbanwa | U+1760 | 18 | (main) | Noto |
| Khmer | U+1780 | 114 | (main) | Noto 112, drawn by rule 2 |
| Mongolian | U+1800 | 157 | (main) | Noto 153, drawn by rule 4 |
| Unified Canadian Aboriginal Syllabics Extended | U+18B0 | 70 | (main) | Noto |
| Limbu | U+1900 | 68 | (main) | Noto |
| Tai Le | U+1950 | 35 | (main) | Noto |
| New Tai Lue | U+1980 | 83 | (main) | Noto |
| Khmer Symbols | U+19E0 | 32 | (main) | Noto |
| Buginese | U+1A00 | 30 | (main) | Noto |
| Tai Tham | U+1A20 | 127 | (main) | Noto |
| Combining Diacritical Marks Extended | U+1AB0 | 65 | (main) | Fairfax HD 36, Noto 23, drawn by hand for this font 6 |
| Balinese | U+1B00 | 127 | (main) | Noto 124, Unifont pixels 3 |
| Sundanese | U+1B80 | 64 | (main) | Noto |
| Batak | U+1BC0 | 56 | (main) | Noto |
| Lepcha | U+1C00 | 74 | (main) | Noto |
| Ol Chiki | U+1C50 | 48 | (main) | Noto |
| Cyrillic Extended-C | U+1C80 | 11 | (main) | Noto 9, Fairfax HD 2 |
| Georgian Extended | U+1C90 | 46 | (main) | Noto |
| Sundanese Supplement | U+1CC0 | 8 | (main) | Noto |
| Vedic Extensions | U+1CD0 | 43 | (main) | Noto |
| Phonetic Extensions | U+1D00 | 128 | (main) | built from hand-drawn letters 99, Noto 29 |
| Phonetic Extensions Supplement | U+1D80 | 64 | (main) | built from hand-drawn letters 37, Noto 27 |
| Combining Diacritical Marks Supplement | U+1DC0 | 64 | (main) | Noto 47, drawn by hand for this font 17 |
| Latin Extended Additional | U+1E00 | 256 | (main) | built from hand-drawn letters 247, Noto 8, drawn by hand for this font 1 |
| Greek Extended | U+1F00 | 233 | (main) | built from hand-drawn letters 230, drawn by hand for this font 3 |
| General Punctuation | U+2000 | 84 | (main) | Noto 44, drawn by hand for this font 18, blank by definition 13, built from hand-drawn letters 9 |
| Superscripts and Subscripts | U+2070 | 46 | (main) | built from hand-drawn letters 45, Fairfax HD 1 |
| Currency Symbols | U+20A0 | 37 | (main) | Noto 32, Fairfax HD 3, built from hand-drawn letters 1, drawn by hand for this font 1 |
| Combining Diacritical Marks for Symbols | U+20D0 | 33 | (main) | Noto |
| Letterlike Symbols | U+2100 | 80 | (main) | Noto 64, built from hand-drawn letters 11, drawn by hand for this font 5 |
| Number Forms | U+2150 | 60 | (main) | built from hand-drawn letters 50, Noto 10 |
| Arrows | U+2190 | 112 | (main) | Noto |
| Mathematical Operators | U+2200 | 256 | (main) | Noto 245, drawn by hand for this font 6, built from hand-drawn letters 5 |
| Miscellaneous Technical | U+2300 | 256 | (main) | Noto |
| Control Pictures | U+2400 | 42 | (main) | Noto 39, drawn by hand for this font 3 |
| Optical Character Recognition | U+2440 | 11 | (main) | Noto |
| Enclosed Alphanumerics | U+2460 | 160 | (main) | built from hand-drawn letters |
| Box Drawing | U+2500 | 128 | (main) | drawn by rule |
| Block Elements | U+2580 | 32 | (main) | drawn by rule |
| Geometric Shapes | U+25A0 | 96 | (main) | Noto |
| Miscellaneous Symbols | U+2600 | 256 | (main) | Noto 255, composed or drawn for this font 1 |
| Dingbats | U+2700 | 192 | (main) | Noto 162, built from hand-drawn letters 30 |
| Miscellaneous Mathematical Symbols-A | U+27C0 | 48 | (main) | Noto |
| Supplemental Arrows-A | U+27F0 | 16 | (main) | Noto |
| Braille Patterns | U+2800 | 256 | (main) | drawn by rule 255, blank by definition 1 |
| Supplemental Arrows-B | U+2900 | 128 | (main) | Noto |
| Miscellaneous Mathematical Symbols-B | U+2980 | 128 | (main) | Noto |
| Supplemental Mathematical Operators | U+2A00 | 256 | (main) | Noto 253, built from hand-drawn letters 3 |
| Miscellaneous Symbols and Arrows | U+2B00 | 254 | (main) | Noto 253, drawn by hand for this font 1 |
| Glagolitic | U+2C00 | 96 | Old | Noto 94, composed or drawn for this font 2 |
| Latin Extended-C | U+2C60 | 32 | (main) | Noto 22, built from hand-drawn letters 10 |
| Coptic | U+2C80 | 123 | (main) | Noto |
| Georgian Supplement | U+2D00 | 40 | (main) | Noto |
| Tifinagh | U+2D30 | 59 | (main) | Noto |
| Ethiopic Extended | U+2D80 | 79 | (main) | Noto |
| Cyrillic Extended-A | U+2DE0 | 32 | (main) | Noto |
| Supplemental Punctuation | U+2E00 | 98 | (main) | Noto 94, drawn by hand for this font 4 |
| CJK Radicals Supplement | U+2E80 | 115 | Han A | GlyphWiki |
| Kangxi Radicals | U+2F00 | 214 | Han A | GlyphWiki |
| Ideographic Description Characters | U+2FF0 | 16 | Han A | GlyphWiki |
| CJK Symbols and Punctuation | U+3000 | 64 | Han A 63, (main) 1 | GlyphWiki 63, blank by definition 1 |
| Hiragana | U+3041 | 93 | Han A | GlyphWiki |
| Katakana | U+30A0 | 96 | Han A | GlyphWiki |
| Bopomofo | U+3105 | 43 | Han A | GlyphWiki |
| Hangul Compatibility Jamo | U+3131 | 94 | Han A | original Hangul design 93, blank by definition 1 |
| Kanbun | U+3190 | 16 | Han A | GlyphWiki |
| Bopomofo Extended | U+31A0 | 32 | Han A | GlyphWiki |
| CJK Strokes | U+31C0 | 39 | Han A | GlyphWiki |
| Katakana Phonetic Extensions | U+31F0 | 16 | Han A | GlyphWiki |
| Enclosed CJK Letters and Months | U+3200 | 255 | Han A | GlyphWiki |
| CJK Compatibility | U+3300 | 256 | Han A | GlyphWiki |
| CJK Unified Ideographs Extension A | U+3400 | 6,592 | Han A | GlyphWiki |
| Yijing Hexagram Symbols | U+4DC0 | 64 | Han A | GlyphWiki |
| CJK Unified Ideographs | U+4E00 | 20,992 | Han A | GlyphWiki |
| Yi Syllables | U+A000 | 1,165 | (main) | Noto |
| Yi Radicals | U+A490 | 55 | (main) | Noto |
| Lisu | U+A4D0 | 48 | (main) | Noto |
| Vai | U+A500 | 300 | (main) | Noto |
| Cyrillic Extended-B | U+A640 | 96 | (main) | Noto 94, built from hand-drawn letters 2 |
| Bamum | U+A6A0 | 88 | (main) | Noto |
| Modifier Tone Letters | U+A700 | 32 | (main) | Noto |
| Latin Extended-D | U+A720 | 206 | (main) | Noto 146, built from hand-drawn letters 44, drawn by hand for this font 8, Fairfax HD 8 |
| Syloti Nagri | U+A800 | 45 | (main) | Noto |
| Common Indic Number Forms | U+A830 | 10 | (main) | Noto |
| Phags-pa | U+A840 | 56 | Old | Noto |
| Saurashtra | U+A880 | 82 | (main) | Noto |
| Devanagari Extended | U+A8E0 | 32 | (main) | Noto |
| Kayah Li | U+A900 | 48 | (main) | Noto |
| Rejang | U+A930 | 37 | (main) | Noto |
| Hangul Jamo Extended-A | U+A960 | 29 | Han A | original Hangul design |
| Javanese | U+A980 | 91 | (main) | Noto |
| Myanmar Extended-B | U+A9E0 | 31 | (main) | Noto |
| Cham | U+AA00 | 83 | (main) | Noto |
| Myanmar Extended-A | U+AA60 | 32 | (main) | Noto |
| Tai Viet | U+AA80 | 72 | (main) | Noto |
| Meetei Mayek Extensions | U+AAE0 | 23 | (main) | Noto |
| Ethiopic Extended-A | U+AB01 | 32 | (main) | Noto |
| Latin Extended-E | U+AB30 | 62 | (main) | Noto 50, built from hand-drawn letters 9, Fairfax HD 2, drawn by hand for this font 1 |
| Cherokee Supplement | U+AB70 | 80 | (main) | Noto |
| Meetei Mayek | U+ABC0 | 56 | (main) | Noto |
| Hangul Syllables | U+AC00 | 11,172 | Han A | original Hangul design |
| Hangul Jamo Extended-B | U+D7B0 | 72 | Han A | original Hangul design |
| CJK Compatibility Ideographs | U+F900 | 472 | Han A | GlyphWiki |
| Alphabetic Presentation Forms | U+FB00 | 58 | (main) | Noto 51, built from hand-drawn letters 7 |
| Arabic Presentation Forms-A | U+FB50 | 656 | (main) | Noto 631, composed or drawn for this font 25 |
| Variation Selectors | U+FE00 | 16 | (main) | drawn by rule |
| Vertical Forms | U+FE10 | 10 | Han A | GlyphWiki |
| Combining Half Marks | U+FE20 | 16 | (main) | Noto |
| CJK Compatibility Forms | U+FE30 | 32 | Han A | GlyphWiki |
| Small Form Variants | U+FE50 | 26 | Han A | GlyphWiki |
| Arabic Presentation Forms-B | U+FE70 | 140 | (main) | Noto |
| Halfwidth and Fullwidth Forms | U+FF01 | 225 | Han A 125, (main) 100 | GlyphWiki 124, drawn by hand for this font 98, blank by definition 1, built from hand-drawn letters 1 |
| Specials | U+FFFC | 2 | (main) | Noto 1, drawn by hand for this font 1 |
| Linear B Syllabary | U+10000 | 88 | Old | Noto |
| Linear B Ideograms | U+10080 | 123 | Old | Noto |
| Aegean Numbers | U+10100 | 57 | Old | Noto |
| Ancient Greek Numbers | U+10140 | 79 | (main) | Noto |
| Ancient Symbols | U+10190 | 14 | (main) | Noto |
| Phaistos Disc | U+101D0 | 46 | (main) | Noto |
| Lycian | U+10280 | 29 | Old | Noto |
| Carian | U+102A0 | 49 | Old | Noto |
| Coptic Epact Numbers | U+102E0 | 28 | (main) | Noto |
| Old Italic | U+10300 | 39 | Old | Noto |
| Gothic | U+10330 | 27 | Old | Noto |
| Old Permic | U+10350 | 43 | Old | Noto |
| Ugaritic | U+10380 | 31 | Old | Noto |
| Old Persian | U+103A0 | 50 | Old | Noto |
| Deseret | U+10400 | 80 | Old | Noto |
| Shavian | U+10450 | 48 | Old | Noto |
| Osmanya | U+10480 | 40 | (main) | Noto |
| Osage | U+104B0 | 72 | (main) | Noto |
| Elbasan | U+10500 | 40 | Old | Noto |
| Caucasian Albanian | U+10530 | 53 | Old | Noto |
| Vithkuqi | U+10570 | 70 | Old | Noto |
| Todhri | U+105C0 | 52 | Old | Noto |
| Linear A | U+10600 | 341 | Old | Noto |
| Latin Extended-F | U+10780 | 62 | (main) | built from hand-drawn letters 55, Noto 7 |
| Cypriot Syllabary | U+10800 | 55 | Old | Noto |
| Imperial Aramaic | U+10840 | 31 | Old | Noto |
| Palmyrene | U+10860 | 32 | Old | Noto |
| Nabataean | U+10880 | 40 | Old | Noto |
| Hatran | U+108E0 | 26 | Old | Noto |
| Phoenician | U+10900 | 29 | Old | Noto |
| Lydian | U+10920 | 27 | Old | Noto |
| Sidetic | U+10940 | 26 | Old | GlyphWiki 25, Unifont pixels 1 |
| Meroitic Hieroglyphs | U+10980 | 32 | Old | Noto |
| Meroitic Cursive | U+109A0 | 90 | Old | Noto |
| Kharoshthi | U+10A00 | 68 | Old | Noto |
| Old South Arabian | U+10A60 | 32 | Old | Noto |
| Old North Arabian | U+10A80 | 32 | Old | Noto |
| Manichaean | U+10AC0 | 51 | Old | Noto |
| Avestan | U+10B00 | 61 | Old | Noto |
| Inscriptional Parthian | U+10B40 | 30 | Old | Noto |
| Inscriptional Pahlavi | U+10B60 | 27 | Old | Noto |
| Psalter Pahlavi | U+10B80 | 29 | Old | Noto |
| Old Turkic | U+10C00 | 73 | Old | Noto |
| Old Hungarian | U+10C80 | 108 | Old | Noto |
| Hanifi Rohingya | U+10D00 | 50 | (main) | Noto |
| Garay | U+10D40 | 69 | (main) | Unifont pixels |
| Rumi Numeral Symbols | U+10E60 | 31 | (main) | Noto |
| Yezidi | U+10E80 | 47 | Old | Noto |
| Arabic Extended-C | U+10EC2 | 60 | (main) | GlyphWiki 32, composed or drawn for this font 16, SIL fonts 9, Noto 3 |
| Old Sogdian | U+10F00 | 40 | Old | Noto |
| Sogdian | U+10F30 | 42 | Old | Noto |
| Old Uyghur | U+10F70 | 26 | Old | Noto |
| Chorasmian | U+10FB0 | 28 | Old | Noto |
| Elymaic | U+10FE0 | 23 | Old | Noto |
| Brahmi | U+11000 | 115 | Old | Noto |
| Kaithi | U+11080 | 66 | Old | Noto |
| Sora Sompeng | U+110D0 | 35 | (main) | Noto |
| Chakma | U+11100 | 71 | (main) | Noto |
| Mahajani | U+11150 | 39 | Old | Noto |
| Sharada | U+11180 | 96 | (main) | Noto |
| Sinhala Archaic Numbers | U+111E1 | 20 | (main) | Noto |
| Khojki | U+11200 | 65 | (main) | Noto |
| Multani | U+11280 | 38 | (main) | Noto |
| Khudawadi | U+112B0 | 69 | Old | Noto |
| Grantha | U+11300 | 86 | Old 82, (main) 4 | Noto |
| Tulu-Tigalari | U+11380 | 80 | Old | Unifont pixels 72, GlyphWiki 8 |
| Newa | U+11400 | 97 | (main) | Noto |
| Tirhuta | U+11480 | 82 | Old | Noto |
| Siddham | U+11580 | 92 | (main) | Noto |
| Modi | U+11600 | 79 | (main) | Noto |
| Mongolian Supplement | U+11660 | 13 | (main) | Noto |
| Takri | U+11680 | 68 | (main) | Noto |
| Myanmar Extended-C | U+116D0 | 20 | (main) | Unifont pixels |
| Ahom | U+11700 | 65 | Old | Noto |
| Dogra | U+11800 | 60 | Old | Noto |
| Warang Citi | U+118A0 | 84 | (main) | Noto |
| Dives Akuru | U+11900 | 72 | (main) | Noto 49, Unifont pixels 23 |
| Nandinagari | U+119A0 | 65 | Old | Noto |
| Zanabazar Square | U+11A00 | 72 | (main) | Noto |
| Soyombo | U+11A50 | 83 | Old | Noto |
| Unified Canadian Aboriginal Syllabics Extended-A | U+11AB0 | 16 | (main) | Noto |
| Pau Cin Hau | U+11AC0 | 57 | (main) | Noto |
| Devanagari Extended-A | U+11B00 | 11 | (main) | Noto 10, Unifont pixels 1 |
| Sharada Supplement | U+11B60 | 8 | (main) | Unifont pixels |
| Sunuwar | U+11BC0 | 44 | (main) | Noto |
| Bhaiksuki | U+11C00 | 97 | Old | Noto |
| Marchen | U+11C70 | 68 | Old | Noto |
| Masaram Gondi | U+11D00 | 75 | (main) | Noto 74, drawn by hand for this font 1 |
| Gunjala Gondi | U+11D60 | 63 | (main) | Noto 62, drawn by hand for this font 1 |
| Tolong Siki | U+11DB0 | 54 | (main) | Unifont pixels |
| Bengali Supplement | U+11DF0 | 2 | (main) | Unifont pixels |
| Makasar | U+11EE0 | 25 | Old | Noto |
| Kawi | U+11F00 | 87 | Old | Noto 86, Unifont pixels 1 |
| Lisu Supplement | U+11FB0 | 1 | (main) | Noto |
| Tamil Supplement | U+11FC0 | 51 | (main) | Noto |
| Cuneiform | U+12000 | 922 | Old | Noto |
| Cuneiform Numbers and Punctuation | U+12400 | 128 | Old | Noto 116, composed or drawn for this font 12 |
| Early Dynastic Cuneiform | U+12480 | 196 | Old | Noto |
| Archaic Cuneiform Numerals | U+12550 | 311 | Old | drawn by rule |
| Cypro-Minoan | U+12F90 | 99 | Old | Noto |
| Egyptian Hieroglyphs | U+13000 | 1,072 | Old | Noto |
| Egyptian Hieroglyph Format Controls | U+13440 | 22 | Old | GlyphWiki 16, Noto 4, blank by definition 2 |
| Egyptian Hieroglyphs Extended-A | U+13460 | 3,995 | Old | New Gardiner 3,430, Aegyptus 549, composed or drawn for this font 16 |
| Anatolian Hieroglyphs | U+14400 | 583 | Old | Noto |
| Gurung Khema | U+16100 | 58 | (main) | Noto |
| Bamum Supplement | U+16800 | 569 | (main) | Noto |
| Mro | U+16A40 | 43 | (main) | Noto |
| Tangsa | U+16A70 | 89 | (main) | Noto |
| Bassa Vah | U+16AD0 | 36 | (main) | Noto |
| Pahawh Hmong | U+16B00 | 127 | (main) | Noto |
| Kirat Rai | U+16D40 | 58 | (main) | SIL fonts |
| Medefaidrin | U+16E40 | 91 | (main) | Noto |
| Beria Erfe | U+16EA0 | 50 | (main) | SIL fonts |
| Miao | U+16F00 | 149 | (main) | Noto |
| Ideographic Symbols and Punctuation | U+16FE0 | 12 | Han A | GlyphWiki |
| Tangut | U+17000 | 6,144 | Han C | GlyphWiki |
| Tangut Components | U+18800 | 768 | Han C | GlyphWiki |
| Khitan Small Script | U+18B00 | 476 | Han C | Noto 470, GlyphWiki 6 |
| Tangut Supplement | U+18D00 | 33 | Han C | GlyphWiki |
| Tangut Components Supplement | U+18D80 | 115 | Han C | GlyphWiki |
| Jurchen | U+18E00 | 914 | Han C | Unifont pixels 572, GlyphWiki 342 |
| Jurchen Radicals | U+191A0 | 51 | Han C | GlyphWiki |
| Kana Extended-B | U+1AFF0 | 13 | Han A | GlyphWiki |
| Kana Supplement | U+1B000 | 256 | Han A | GlyphWiki |
| Kana Extended-A | U+1B100 | 41 | Han A | GlyphWiki |
| Small Kana Extension | U+1B132 | 10 | Han A | GlyphWiki |
| Nushu | U+1B170 | 396 | Old | Noto |
| Duployan | U+1BC00 | 143 | Duployan | David Corbett's Duployan program |
| Symbols for Legacy Computing Supplement | U+1CC00 | 695 | (main) | Fairfax HD 366, drawn by rule 329 |
| Miscellaneous Symbols Supplement | U+1CEC0 | 53 | (main) | drawn by hand for this font |
| Znamenny Musical Notation | U+1CF00 | 185 | (main) | Noto |
| Byzantine Musical Symbols | U+1D000 | 246 | (main) | Noto |
| Musical Symbols | U+1D100 | 248 | (main) | Noto 225, composed or drawn for this font 12, built from hand-drawn letters 8, Bravura 3 |
| Ancient Greek Musical Notation | U+1D200 | 70 | Old | Noto |
| Musical Symbols Supplement | U+1D250 | 50 | (main) | Bravura 40, composed or drawn for this font 10 |
| Kaktovik Numerals | U+1D2C0 | 20 | (main) | Noto |
| Mayan Numerals | U+1D2E0 | 20 | Old | Noto |
| Tai Xuan Jing Symbols | U+1D300 | 87 | Han A | GlyphWiki |
| Counting Rod Numerals | U+1D360 | 25 | Han A | GlyphWiki |
| Mathematical Alphanumeric Symbols | U+1D400 | 997 | (main) | Noto 556, built from hand-drawn letters 439, drawn by hand for this font 2 |
| Sutton SignWriting | U+1D800 | 672 | Signs | Noto |
| Miscellaneous Symbols and Arrows Extended | U+1DB00 | 29 | (main) | drawn by hand for this font |
| Latin Extended-G | U+1DF00 | 188 | (main) | Fairfax HD 100, built from hand-drawn letters 60, Noto 27, drawn by hand for this font 1 |
| Glagolitic Supplement | U+1E000 | 38 | Old | Noto |
| Cyrillic Extended-D | U+1E030 | 63 | (main) | built from hand-drawn letters 62, Fairfax HD 1 |
| Nyiakeng Puachue Hmong | U+1E100 | 71 | (main) | Noto |
| Toto | U+1E290 | 31 | (main) | Noto |
| Wancho | U+1E2C0 | 59 | (main) | Noto |
| Nag Mundari | U+1E4D0 | 42 | (main) | Noto |
| Ol Onal | U+1E5D0 | 44 | (main) | Noto |
| Tai Yo | U+1E6C0 | 55 | (main) | Unifont pixels |
| Ethiopic Extended-B | U+1E7E0 | 28 | (main) | Noto |
| Mende Kikakui | U+1E800 | 213 | (main) | Noto |
| Adlam | U+1E900 | 88 | (main) | Noto |
| Indic Siyaq Numbers | U+1EC71 | 68 | Old | Noto |
| Ottoman Siyaq Numbers | U+1ED01 | 61 | Old | Noto |
| Arabic Mathematical Alphabetic Symbols | U+1EE00 | 143 | (main) | Noto |
| Mahjong Tiles | U+1F000 | 44 | (main) | Noto |
| Domino Tiles | U+1F030 | 100 | (main) | Noto |
| Playing Cards | U+1F0A0 | 82 | (main) | Noto |
| Enclosed Alphanumeric Supplement | U+1F100 | 201 | (main) | built from hand-drawn letters 155, Noto 45, drawn by hand for this font 1 |
| Enclosed Ideographic Supplement | U+1F200 | 64 | Han A | GlyphWiki |
| Miscellaneous Symbols and Pictographs | U+1F300 | 768 | (main) | Noto |
| Emoticons | U+1F600 | 80 | (main) | Noto |
| Ornamental Dingbats | U+1F650 | 48 | (main) | Noto |
| Transport and Map Symbols | U+1F680 | 120 | (main) | Noto 118, GlyphWiki 1, composed or drawn for this font 1 |
| Alchemical Symbols | U+1F700 | 128 | (main) | Noto 124, drawn by hand for this font 4 |
| Geometric Shapes Extended | U+1F780 | 120 | (main) | Noto 103, drawn by hand for this font 17 |
| Supplemental Arrows-C | U+1F800 | 171 | (main) | Noto 150, drawn by hand for this font 21 |
| Supplemental Symbols and Pictographs | U+1F900 | 256 | (main) | Noto |
| Chess Symbols | U+1FA00 | 102 | (main) | Noto 98, Fairfax HD 4 |
| Symbols and Pictographs Extended-A | U+1FA70 | 128 | (main) | Noto 107, GlyphWiki 13, composed or drawn for this font 8 |
| Symbols for Legacy Computing | U+1FB00 | 250 | (main) | Noto 152, drawn by rule 76, Fairfax HD 22 |
| CJK Unified Ideographs Extension B | U+20000 | 42,720 | Han B | GlyphWiki |
| CJK Unified Ideographs Extension C | U+2A700 | 4,160 | Han B | GlyphWiki |
| CJK Unified Ideographs Extension D | U+2B740 | 223 | Han B | GlyphWiki |
| CJK Unified Ideographs Extension E | U+2B820 | 5,774 | Han B | GlyphWiki |
| CJK Unified Ideographs Extension F | U+2CEB0 | 7,473 | Han B | GlyphWiki |
| CJK Unified Ideographs Extension I | U+2EBF0 | 622 | Han C | GlyphWiki |
| CJK Compatibility Ideographs Supplement | U+2F800 | 542 | Han C | GlyphWiki |
| CJK Unified Ideographs Extension G | U+30000 | 4,939 | Han C | GlyphWiki |
| CJK Unified Ideographs Extension H | U+31350 | 4,192 | Han C | GlyphWiki |
| CJK Unified Ideographs Extension J | U+323B0 | 4,298 | Han C | GlyphWiki |
| Seal | U+3D000 | 11,328 | Han C | Kaiyuan Small Seal 10,968, assembled from seal parts 360 |
| Variation Selectors Supplement | U+E0100 | 240 | (main) | drawn by rule |
