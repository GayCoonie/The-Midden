# Licensing

Effective 22 December 2026, widened on 23 December 2026 to the Han A and Han C files, for the rights held by Adam / Coonie (GitHub: GayCoonie).

## The short version

| What | Licence |
| --- | --- |
| The `HanA`, `HanB` and `HanC` files of both families, six files, whole, and the web slices of them in `site` | `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, with [a note on some shapes](#shapes-that-came-from-ofl-fonts) |
| The other 12 font files, and the web slices of them in `site` | `OFL-1.1` as files |
| The original drawings inside those files | `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, once taken out of the file |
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

In practice a program drew each such sign as a picture made of pixels, found the middle of every stroke in that picture, and wrote down a pen path. The brush of these fonts then painted over the path. GNU Unifont keeps its signs as small pictures of 16 by 16 pixels, so there the program read those pictures directly.

In the files that carry the whole choice, the note is about these characters, the same ones in both families:

| File | Characters | Shapes from |
| --- | ---: | --- |
| `HanA` | 1 | Noto: the dotted circle U+25CC |
| `HanB` | 0 | |
| `HanC` | 11,328 | Kaiyuan Small Seal: the seal characters, 360 of which were pieced together from parts of others |
| `HanC` | 470 | Noto: Khitan small script |
| `HanC` | 572 | GNU Unifont: part of the Jurchen characters |

## Why 12 of the 18 font files are still OFL only

These files hold more than shapes. Each has numbers or rules in it that were taken out of OFL fonts, so the OFL covers them as files:

- `Regular`, `Old` and `Signs` carry the shaping rules of Noto and SIL fonts. Those are the tables that join Arabic letters, stack Indic consonants and put marks in their places.
- `Color` and `ColorFlat` give 2,536 symbols and emoji the exact advance widths of the Noto fonts, and 666 of those signs were painted from the stored outlines, not from a picture.
- `Variable` has letter widths that were calculated from the widths in Noto, for about 1,500 letters in Wodewose and 1,700 in Ringmend.

## Which drawings carry the whole choice

[docs/licence-by-range.csv](docs/licence-by-range.csv) says it for every character of both families. Its last column marks the characters that the note above is about.

| | Wodewose | Ringmend |
| --- | ---: | ---: |
| Drawings under the whole choice | 141,277 | 140,744 |
| Of these, shapes that came from OFL fonts | 12,371 | 12,371 |
| Drawings under the OFL only | 31,359 | 31,892 |

Under the whole choice are the letters drawn by hand and whatever was built only from them, all Hangul, everything that is drawn by a rule, the characters whose pen paths come from GlyphWiki or Aegyptus, two sources that ask for nothing in return, and everything in the Han files. In the other files, a drawing that contains even one part from an OFL font counts as OFL. So does everything where the records leave a doubt.

Glyphs without a code point follow the same rule. An alternate of a Wodewose letter that was drawn here carries the whole choice, and a joined form of Devanagari traced from Noto is under the OFL. The shaping rules of the scripts that came from Noto and SIL fonts were taken over from those fonts. They sit in the `Regular`, `Old` and `Signs` files, and they are under the OFL too. The features and the kerning of the hand-drawn letters, in `workshop/out/W.fea` and `R.fea`, are original.

The pen paths on the `archive` branch are workshop material and stay under the licence of the source that they were made from. Some of them, for about 900 signs that were painted whole, still hold the outline points of the source font.

## What the older notices say

The name tables inside the font files, the printed manuals and `fonts/OFL.txt` name the OFL alone. They were made before this choice was added, and the files are kept as they were delivered. What they say stays true. This document gives further permissions on top, for the material described above, and takes nothing away.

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
