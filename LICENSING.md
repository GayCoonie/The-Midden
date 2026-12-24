# Licensing

Effective since version 1.310, for the rights held by Adam / Coonie (GitHub: GayCoonie). [Older versions](#versions-1100-and-1200) had the OFL alone on some files.

## The short version

| What | Licence |
| --- | --- |
| All 20 font files of both families, whole, and the web slices of them in `site` | `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, with [a note on some shapes](#shapes-that-came-from-ofl-fonts) |
| In the two Duployan files among them, the part by David Corbett | Apache-2.0. [Keep his notice with those files](#duployan), whichever licence you choose |
| The page, the program and its recipes, the manuals, books, specimen sheets and other original material | `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0` |
| Drawings, fonts and data by other people | Their own terms, in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |

## Choose an alternative

To the extent Coonie holds the rights, Coonie's original work here is offered under any of these routes, as you like:

1. SIL Open Font License 1.1 (OFL).
2. Creative Commons Attribution 4.0 International (CC BY 4.0).
3. The project's usual software choice: Expat (MIT) OR Apache License 2.0.

These are alternatives. You pick one and follow that one. The third route is itself a choice, so there are four licences to pick from. The SPDX expression is `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`.

Copyright (c) 2026 Adam / Coonie, to the extent copyright subsists and Coonie holds those rights. No Reserved Font Names are declared for Wodewose or Ringmend.

The full texts are in [LICENSES](LICENSES): [OFL-1.1](LICENSES/OFL-1.1.txt), [CC-BY-4.0](LICENSES/CC-BY-4.0.txt), [MIT](LICENSES/MIT.txt) and [Apache-2.0](LICENSES/Apache-2.0.txt).

## Shapes that came from OFL fonts

> Some glyph shapes were derived from rendered images of OFL fonts, not from their font code. We offer the non-OFL licenses on the understanding that US law does not protect letter shapes. Elsewhere, the original designers may hold rights that we can't license, so OFL is the safe choice there.

This note matters only for characters whose shapes came from OFL fonts. It does not touch the original ones, or the ones from GlyphWiki and Aegyptus.

In practice a program drew each such sign as a picture made of pixels, found the middle of every stroke in that picture, and wrote down a pen path. The brush of these fonts then painted over the path. Signs that are solid shapes, such as many symbols, were read off a picture as an area instead. GNU Unifont keeps its signs as small pictures of 16 by 16 pixels, so there the program read those pictures directly.

The note is about these characters, the same number of them in each file of both families unless it says otherwise:

| Shapes from | `Wodewose` | `Ringmend` | `Old` | `Signs` | `HanC` |
| --- | ---: | ---: | ---: | ---: | ---: |
| Noto | 18,528 | 18,743 | 7,304 | 672 | 470 |
| Kaiyuan Small Seal |  |  |  |  | 10,968 |
| New Gardiner |  |  | 3,430 |  |  |
| GNU Unifont, its stored pixels | 248 | 248 | 74 |  | 572 |
| Fairfax HD | 548 | 548 |  |  |  |
| Seals pieced together from parts of Kaiyuan Small Seal |  |  |  |  | 360 |
| Fonts by SIL | 119 | 119 |  |  |  |
| Bravura | 43 | 43 |  |  |  |
| Drawn here, with a part from one of these fonts | 221 | 539 | 30 |  |  |
| **Together** | **19,707** | **20,240** | **10,838** | **672** | **12,370** |

The two color fonts and the variable font of each family hold some of the same characters as `Regular`, and the note goes for those too. The Duployan files need no such note, because their letters don't come from an OFL font.

## Duployan

`WodewoseDuployan-Regular.ttf` and `RingmendDuployan-Regular.ttf` were made with [David Corbett's font program](https://github.com/dscorbett/duployan-font). The letter forms and the joining rules are his, and the ink is ours. The program is under the Apache License 2.0, which lets others offer a work built on it under terms of their own, as long as his notices and the licence text stay with it (section 4). His part itself stays under the Apache License 2.0.

So you can choose among the four licences for these two files too. Whichever you choose, pass on this notice and [the text of the Apache License](LICENSES/Apache-2.0.txt) with them:

> Copyright 2018-2019, 2022-2026 David Corbett
> Copyright 2019-2022 Google LLC
> https://github.com/dscorbett/duployan-font
> Licensed under the Apache License, Version 2.0. Changed for these fonts: the strokes are inked with other brushes.

The notice is also inside both fonts. In SPDX terms, each of the two files is `(OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0) AND Apache-2.0`. If you choose Apache 2.0, there is only that one licence to think about.

Text and pictures that you make with the fonts need no notice.

## How the rules and widths were made

A font holds more than shapes. It also has rules, which join Arabic letters and stack Indic consonants, places where accents go, and a width for every letter. Version 1.100 had taken those over from OFL fonts for most scripts. Since version 1.200 they are our own, except in the two Duployan files, whose rules [David Corbett's program](#duployan) writes:

- **Rules.** A program gave texts to each source font, looked at which letters came out, and wrote rules that give the same result. It did not open the rule tables of any source font.
- **Places of accents and vowel signs.** They were measured the same way, from where the marks stood in finished texts, with one place for each kind of mark on each letter.
- **Widths.** They come from the ink of Wodewose and Ringmend, with one margin for each script. Where strokes have to join, or a part hangs over its neighbor, the program looked at a finished text to see how far. The kerning of the source fonts is gone.

The rules, the programs that found them and what they were tested on are in [workshop/rules](workshop/rules).

SIL, who wrote the OFL, sees this more strictly. [Question 1.25 of its FAQ](https://openfontlicense.org/ofl-faq/) says that a font made by an AI system from the source files of an OFL font should count as a derivative work and stay under the OFL. That is SIL's reading, and the licence text itself says nothing about AI. If you want to be on the safe side, choose the OFL. Every file allows it.

## Which drawings carry the whole choice

[docs/licence-by-range.csv](docs/licence-by-range.csv) says it for every character of both families. Its last column marks the characters that the note above is about.

| Licence of the drawing | Wodewose | Ringmend |
| --- | ---: | ---: |
| `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0` | 172,493 | 172,493 |
| `(OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0) AND Apache-2.0`, which are the letters of Duployan | 143 | 143 |

The features and the kerning of the hand-drawn letters, in `workshop/out/W.fea` and `R.fea`, are original.

The pen paths on the `archive` branch are workshop material and stay under the licence of the source that they were made from. Some of them, for about 900 signs that were painted whole, still hold the outline points of the source font.

## Versions 1.100 and 1.200

The files of version 1.100 stay as they were. Their name tables, and the manuals that came with them, name the OFL alone. That stays true for the `Regular`, `Old`, `Signs`, `Color`, `ColorFlat` and `Variable` files of that version, because they hold rules and widths of OFL fonts. In version 1.200 it stays true for `WodewoseDuployan-Regular.ttf` and `RingmendDuployan-Regular.ttf`, which hold the joining rules and widths of Noto Sans Duployan. Take a newer version if you want the whole choice. Nothing is withdrawn.

In version 1.300 all files have the whole choice. The file `OFL.txt` beside the fonts of that version still says that the two Duployan files are under the OFL alone. That was a leftover from version 1.200 and is wrong.

## Making things with the fonts

You do not need to credit anyone when you use the fonts for text, logos, pictures, videos, games, print or objects, and what you make does not have to be under the OFL. The OFL FAQ explains this in sections 1.1 and 1.1.1. Credit to Coonie is welcome and never required for that.

Passing on the fonts themselves, a changed version of them, or a collection of the drawings is another matter. Then follow the licence that applies: keep the notices with the OFL, MIT or Apache 2.0, and give credit with CC BY 4.0. Under the OFL, a font may not be sold by itself. When you change a font, don't use the names that others have reserved, such as "Kanchenjunga", "Bravura", "NewGardiner", "Scheherazade", "Andika" or "SIL".

## Scope and limits

These grants apply only to rights that Coonie holds and is entitled to license. The note on shapes above says what that means for shapes that came from other fonts. The grants do not relicense fonts, drawings, data or programs by anyone else, and they do not withdraw any permission given before. The covered work comes without warranties, as the chosen licence says. No trademark or publicity right is granted.

Most of this work was produced by an AI at Coonie's direction. [AI-AUTHORSHIP.md](AI-AUTHORSHIP.md) says what that means for these grants.

This is a practical explanation of the offered licences, not legal advice. The licence texts govern.

## References

- OFL text: https://openfontlicense.org/open-font-license-official-text/
- OFL FAQ: https://openfontlicense.org/ofl-faq/
- CC BY 4.0 legal code: https://creativecommons.org/licenses/by/4.0/legalcode.en
- Expat/MIT: https://opensource.org/license/mit
- Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
