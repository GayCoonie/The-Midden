# Provenance

The three fonts are inked by a program that paints over pen paths. A pen path is a line down the middle of each stroke, with a width at every point. This file says where the pen paths of the 172,636 characters of Unicode came from, under which licence, and what I looked at and left out.

The counts are for Wodewose and Wuduwasa. In Ringmend, 215 of the characters that this table counts as made here are traced from Noto instead: the Greek letters, those Cyrillic letters that don't look like a Latin one, and the Fraktur alphabets. Letters built from them are partly Noto's too. The file `licence-by-range.csv` has the truth for each family, character by character.

## Used

| Source | Characters | What was taken | Version | Licence |
| --- | ---: | --- | --- | --- |
| [GlyphWiki](https://glyphwiki.org) | 112,571 | Stroke data for Han, Tangut, kana, some Jurchen and a few symbols | Dump of 21 December 2026 | Free for any use, no warranty |
| [Noto fonts](https://github.com/notofonts/notofonts.github.io) | 26,929 | Centre lines of the outlines | Commit 949d404, 21 December 2026 | SIL OFL 1.1 |
| [David Corbett's Duployan font program](https://github.com/dscorbett/duployan-font) | 143 | The letter forms of Duployan shorthand, as centre lines, and the rules that join them | Commit 6f74e75, 13 November 2026 | Apache License 2.0 |
| [Noto Sans Gurung Khema](https://github.com/notofonts/gurung-khema) and [Noto Serif Ol Onal](https://github.com/notofonts/ol-onal) | in Noto's count | Built here from the project sources, because no release exists yet | Commits f41f88e and f869167 | SIL OFL 1.1 |
| [Kaiyuan Small Seal](https://github.com/frankslin/kaiyuan-small-seal-font) | 10,968 | Centre lines of its traced seals | Commit 9743369, 22 September 2026 | SIL OFL 1.1 |
| [New Gardiner](https://github.com/nederhof/newgardiner) | 3,430 | Centre lines of Egyptian Hieroglyphs Extended-A | Commit ada0a76, 24 November 2026 | SIL OFL 1.1 |
| [GNU Unifont](https://unifoundry.com/unifont/) | 894 | Its 16-pixel drawings, turned into pen paths | 18.0.02 | SIL OFL 1.1 |
| [Fairfax HD](https://github.com/kreativekorp/open-relay) | 548 | Rare Latin and Cyrillic letters, legacy computing symbols | Commit 00c1567, 12 December 2026 | SIL OFL 1.1 |
| Aegyptus by George Douros | 549 | Hieroglyphs that New Gardiner lacks | 6.17, from the Debian package fonts-ancient-scripts 2.60-5 | "Fonts are free for any use" |
| [Kanchenjunga](https://github.com/silnrsi/font-kanchenjunga), [Zaghawa Beria](https://github.com/silnrsi/font-zaghawa-beria) and [Scheherazade New](https://github.com/silnrsi/font-scheherazade) by SIL | 119 | Kirat Rai, Beria Erfe and eleven Arabic characters | Commits 5d9b992, 1cdc2b6 and 6e9c3b7 | SIL OFL 1.1 |
| [Bravura](https://github.com/steinbergmedia/bravura) by Steinberg | 43 | New musical symbols | The release font file, downloaded 22 December 2026 | SIL OFL 1.1 |
| [Unicode Character Database](https://www.unicode.org/Public/18.0.0/ucd/) | | Names, categories, blocks and the source tables for seals, Tangut and Jurchen | 18.0.0 | Unicode License v3 |

The licence texts are in the `licences` folder. The Aegyptus fonts changed their licence after the version used here. The Debian package records the terms that version was published under, and its copyright file is in the folder too.

## Outside Unicode

The private-use characters have pen paths that were drawn for the brush fonts of Coonie's workshop together. `private-use-characters.csv` says it for every one of them.

| Source | Characters | What was taken | Licence |
| --- | ---: | --- | --- |
| [Catrinity](https://catrinity-font.de) 2.26 by Alexander Lange | 9,660 places in `Regular` | The names and places in its chart, a PDF. The pages were looked at as pictures, and 6,848 shapes were drawn after them or compared with them. The others are our own letters. The font file was never opened | SIL OFL 1.1 |
| [Fairfax HD](https://github.com/kreativekorp/open-relay) by Kreative Software | 5,219 in `Regular` | Lines, read from printed pictures of its signs for 49 invented scripts and other small sets, and its list of names | SIL OFL 1.1 |
| Proposals to the [Under-ConScript Unicode Registry](https://www.kreativekorp.com/ucsur/) by jan Lepeka and Rebecca Bettencourt | 251 in `Regular` | Sitelen Pona and Titi Pula, drawn with pictures of the pages at hand, and their names | |
| [Junicode](https://github.com/psb1558/Junicode-font) by Peter S. Baker | 61 in `Scholar`, 45 of them also in `Regular` | Drawn with pictures of the table in its manual at hand. The other signs of `Scholar` are our own letters with accents, hooks and strokes | SIL OFL 1.1 |
| [Bravura](https://github.com/steinbergmedia/bravura) by Steinberg | 1,949 in `Music` | Lines, read from printed pictures of its signs. The measurements in the `.json` file come from our finished drawings. The other 987 signs are our own letters and figures, were drawn from their names, or are written the way a hand copies music | SIL OFL 1.1 |
| [Font Awesome Free](https://fontawesome.com) by Fonticons, Inc. | 445 logos, on 685 icons in `Code` and `CodeMono` | Brand logos, written again after printed pictures of its brand icons | CC BY 4.0 |
| [Font Logos](https://github.com/lukas-w/font-logos) | 130 logos, on 149 icons in `Code` and `CodeMono` | The same | The Unlicense |
| [Nerd Fonts](https://www.nerdfonts.com) 3 | 10,379 places in `Code` and `CodeMono` | The names and places of the icons. The other 9,545 icons were drawn from their names, about 550 of them logos drawn from memory. No icon font was opened | |

All logos and brand names belong to their owners. They are there to name a product or a company, and using them does not mean that the owner supports these fonts.

## The three hands

- **Ringmend** paints every pen path with a raccoon's tail.
- **Wodewose** is a blackletter. Its Latin letters are recipes drawn for it. Since version 1.500, a program also gives the paths of every other script the habits of that hand before the pen inks them: curves break into straight strokes, and stems get feet and heads.
- **Wuduwasa** has Latin letters of its own, drawn with pictures of English manuscripts at hand: the first page of Beowulf, MS Bodley 708 and Lambeth Palace MS 200. No picture is in the fonts, and nothing was traced. Another program gives the other scripts the habits of that hand.

## How the shapes were read

For Noto, Corbett's Duployan letters, Kaiyuan Small Seal, New Gardiner, Fairfax HD, Aegyptus, the SIL fonts and Bravura, a program drew every sign as a picture made of pixels and found the middle lines of the strokes there. GNU Unifont stores its signs as pictures of 16 pixels, and those were read directly. GlyphWiki gives strokes, so nothing had to be found.

About 900 signs with thin or tiny details came out wrong that way. Those were painted whole: the brush got the sign as an area to fill, and drew its own edge around it. Since version 1.200 that area is read off a picture too, with one pixel to the unit and a thousand units to the em. In version 1.100 it was the stored outline of the source font.

## How the rules and widths were made

Since version 1.200, the rules that join and stack letters, the places of accents and vowel signs, and the widths of letters are this project's own. A program gave texts to each source font, looked at which glyphs came out and where they stood, and fitted rules and places to that. It did not open the tables of the source fonts that hold these things. Letter widths come from the ink of each font. `workshop/rules` has the programs, the rules, and a README that says more. For version 1.510, syllables that still came out wrong were typed in the source font and in ours, and `workshop/pua/places` mends them with the glyphs of our own font. 81 forms of signs that no text had shown got the room that they take in a line of the source font. In version 1.100, those tables were taken over from the source fonts.

Duployan shorthand is the exception. In version 1.300 its two files had rules that were found the same way, and 1 of 40 random words came out wrong. Since version 1.310 the program that David Corbett wrote for his own Duployan fonts makes the rules for ours. It is under the Apache License 2.0, and it measures our ink, not his. `workshop/duployan` has his files, ours, and a README.

## Made here

| What | Characters |
| --- | ---: |
| Latin, Greek and Cyrillic letters, figures and punctuation, typed out as point recipes | 549 |
| Symbols drawn stroke by stroke, such as the asteroids, the signs of alchemy and the clefs | 177 |
| Accented letters, small capitals, letterlike symbols and the like, built from those | 2,214 |
| Hangul syllables and jamo, from an original set of parts | 11,620 |
| Box drawing, blocks, braille, tally marks and other shapes that follow a rule | 1,394 |
| Seals pieced together from parts of the Kaiyuan seals. 102 of them needed some modern strokes and 6 fall back on GlyphWiki | 360 |
| Odds and ends, such as the stacked Arabic honorifics and sixteen hieroglyphs | 105 |

Alternates, ornaments, eyes, ears, faces, Lombardic capitals and everything else behind the features were drawn here as well. The rules that put accents on letters outside Latin, Greek and Cyrillic, hang the marks of Garay, Tai Yo and Tulu-Tigalari, stack Tulu-Tigalari consonants and group hieroglyphs were written here too.

## Looked at, not copied

- The Unicode code charts, to tell which character is which and to catch wrong drawings. I had them open for the hieroglyphs, the seals, Jurchen, the chant signs of Znamenny notation, the newest symbols and any letter that looked doubtful. Sixteen hieroglyphs were composed or redrawn with the chart beside me. No outline was traced or taken from a chart.
- The Jurchen scans of BabelStone, only to match characters to their numbers. Their terms allow use but not sale, which does not fit the OFL.
- [Yi Bai's table of character parts](https://github.com/yi-bai/ids) (MIT licence, commit 2f5edf5) and Noto Serif Tangut. A program compared the finished characters with them to find mistakes. Nothing from them is in the fonts.

## Left out

- The Baravu Tulu font, because its repository has no licence.
- The JSesh and Unicodia hieroglyphs, because their licences do not fit the OFL.
- The Tifinagh in the merged Noto font. It has a Tuareg variant in which two pairs of letters look the same, so these fonts follow Noto Sans Tifinagh.
- The font file of Fieldhand, the brush font in progress in Coonie's Font Workshop. It gave this project the idea of a brush engine. Since version 1.500 the two projects share the pen paths of the private-use characters, since 1.510 also the lines of the common music signs and the programs that mend syllables, and they tell each other about mistakes. Each font has its own letters and its own ink.

## The licence of the result

- Everything original is under `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, at your choice: the drawings made here, the code, the page, the books and the sheets. No font name is reserved.
- That choice covers all 42 font files as whole files. Many of their shapes were read off pictures of OFL fonts, and nothing else in them comes from those fonts. LICENSING.md has a note about such shapes.
- The three Duployan files hold work by David Corbett, which stays under the Apache License 2.0. Whichever licence you choose, his notice has to stay with those files. In the same way, the credit line for Font Awesome Free has to stay with the files called `Code` and `CodeMono`.
- In version 1.200, `WodewoseDuployan-Regular.ttf` and `RingmendDuployan-Regular.ttf` are under the SIL Open Font License 1.1 alone, because there they contain the shaping rules and widths of Noto Sans Duployan.
- LICENSING.md, at the top of the repository, explains this, and `licence-by-range.csv` lists it.
