# The Midden, with Wodewose, Wuduwasa and Ringmend

**Licensing:** Everything original here is **OFL-1.1 OR CC-BY-4.0 OR (Expat/MIT OR Apache-2.0)**, at your choice. All 42 font files carry the whole choice too. [LICENSING.md](LICENSING.md) says what falls where, and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) names everyone.

Three typefaces, each with all 172,636 graphic characters of Unicode 18 and 15,186 that are not in Unicode, and a page for playing with them.

- **Wodewose** is a blackletter whose brush runs dry and spits. Since version 1.500, that goes for every script in it, from Arabic to Yi.
- **Wuduwasa** is the same creature some 300 years earlier. It is an insular hand, the kind that English monks wrote around the year 1000. The name is the Old English word for a wodewose, a wild man of the woods.
- **Ringmend** is made of raccoon tails.
- **[The Midden](https://gaycoonie.github.io/The-Midden/)** is the playground, and it has every character of all three.

![A specimen sheet of Wodewose](specimens/Specimen%20sheets%20as%20pictures/Wodewose-sheet-1.png)

![A specimen sheet of Wuduwasa](specimens/Specimen%20sheets%20as%20pictures/Wuduwasa-sheet-1.png)

![A specimen sheet of Ringmend](specimens/Specimen%20sheets%20as%20pictures/Ringmend-sheet-1.png)

## Play

Open **[gaycoonie.github.io/The-Midden](https://gaycoonie.github.io/The-Midden/)**, on a phone or a computer.

Without a connection, download [`The-Midden-pocket.html`](https://github.com/GayCoonie/The-Midden/releases/latest/download/The-Midden-pocket.html) and open it in a browser. It is one file of about 45 MB and carries around 7,700 characters. To have every character offline, unpack [`The-Midden-offline.zip`](https://github.com/GayCoonie/The-Midden/releases/latest/download/The-Midden-offline.zip) and open `index.html`. The `fonts` folder has to stay beside it.

## Install

Download [Wodewose.zip](https://github.com/GayCoonie/The-Midden/releases/latest/download/Wodewose.zip), [Wuduwasa.zip](https://github.com/GayCoonie/The-Midden/releases/latest/download/Wuduwasa.zip) or [Ringmend.zip](https://github.com/GayCoonie/The-Midden/releases/latest/download/Ringmend.zip) from the [latest release](https://github.com/GayCoonie/The-Midden/releases/latest). Each has the fourteen font files of its family and the manual.

Start with `Wodewose-Regular.ttf`, `Wuduwasa-Regular.ttf` or `Ringmend-Regular.ttf`. They hold Latin, Greek, Cyrillic, the living scripts, symbols, emoji and the private-use characters. The other files add the rest, because one font file can hold no more than 65,535 glyphs.

| File | What it adds |
| --- | --- |
| `Regular` | The one to start with |
| `Old` | Scripts nobody writes every day any more, hieroglyphs among them |
| `HanA` | Hangul, kana and the common Han characters |
| `HanB` | Rare Han, extensions B to F |
| `HanC` | The newest Han, seal script, Tangut, Khitan and Jurchen |
| `Signs` | SignWriting |
| `Duployan` | Duployan shorthand |
| `Scholar` | Signs that editors of medieval and Greek texts use, 946 in private use |
| `Music` | 2,936 signs for programs that set music, with a `.json` file that such programs ask for |
| `Code` and `CodeMono` | Letters of equal width for code, with the 10,379 icons of Nerd Fonts. In `CodeMono` an icon is as wide as a letter |
| `Variable` | Letters with a slider. Wodewose and Wuduwasa bleed, and Ringmend mends |
| `Color` | Six palettes, drawn with gradients |
| `ColorFlat` | The same without gradients, for Macs, iPhones and iPads, which leave the color out of the other one |

The manuals have the exact table of which file holds what: [Wodewose](docs/Wodewose%20manual.pdf), [Wuduwasa](docs/Wuduwasa%20manual.pdf) and [Ringmend](docs/Ringmend%20manual.pdf).

## Characters that are not in Unicode

Unicode leaves some numbers free for private use. Font makers put things there that Unicode does not have, and agree on the places, so that a text can change fonts. These fonts keep to the places of others:

- more than 50 invented scripts, among them Tengwar, Klingon, Sitelen Pona, Aurebesh and Visible Speech
- letters for medieval texts, phonetics and old orthographies
- symbols for games, laundry, maps, safety and keyboards

They are in `Regular`. Some numbers are taken by several sets, so `Scholar`, `Music`, `Code` and `CodeMono` hold the others. [COVERAGE.md](docs/COVERAGE.md#outside-unicode) lists the sets, and [private-use-characters.csv](docs/private-use-characters.csv) has every character with its name and source.

## What is where

| Folder | What is in it |
| --- | --- |
| [`fonts`](fonts) | 42 font files, fourteen for each typeface, and their licence |
| [`site`](site) | The Midden, exactly as GitHub Pages serves it, with the web fonts and their stylesheets |
| [`specimens`](specimens) | Eight big sheets for each, and a book with every glyph |
| [`docs`](docs) | A manual for each, how they were made, features, coverage, checks, provenance and how to build them |
| [`workshop`](workshop) | The program, the recipes, the settings and the logs, for changing things |
| [`archive` branch](https://github.com/GayCoonie/The-Midden/tree/archive) | The big packed files: every pen path, the source fonts and data, and the drafts and proofs along the way |

The whole branch `main` is about 1.6 GB. `git clone --depth 1 --single-branch https://github.com/GayCoonie/The-Midden` leaves the archive out. If you only want the fonts, take them from the [release](https://github.com/GayCoonie/The-Midden/releases/latest).

## Good to know

- This is version 1.510 of Wodewose and Ringmend and version 1.010 of Wuduwasa. It repairs what was wrong in [version 1.500](https://github.com/GayCoonie/The-Midden/releases/tag/v1.500), which stays where it is:
  - Letters with a stroke that was missing or in the wrong place, in Yi, Vai, Bamum, Osage, Pahawh Hmong, cuneiform, Bopomofo and others, and C, S and Z of Standard Galactic.
  - Letters that joined wrongly, above all in Miao, Batak and Phags-pa.
  - Room between letters. Hindi words such as किंतु and चिंता fell apart in all versions until now, Persian noughts were too narrow, and a common Chakma sign ran into the next letter.
  - Icons, emoji and music signs are written with strokes of the pen now. Until then many were filled areas that looked traced. Words on them, such as ATM, are in each font's own letters.
- Until version 1.320 only the Latin letters of Wodewose were blackletter, and every other script was plain. If you liked it better that way, [version 1.320](https://github.com/GayCoonie/The-Midden/releases/tag/v1.320) stays where it is, too.
- 894 characters follow the 16-pixel drawings of GNU Unifont, because no other free drawing of them turned up. 360 seals are pieced together from other seals.
- [KNOWN-BUGS.md](docs/KNOWN-BUGS.md) lists what is still wrong.
- No person who writes these scripts has proofread them yet, and nobody who uses the invented ones has. [CHECKS.md](docs/CHECKS.md) says what was tested and what was not.
- To build the fonts again, see [BUILD.md](docs/BUILD.md).

## Licensing and credits

Original drawings, letters, code, page, books and pictures: `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, Copyright (c) 2026 Adam / Coonie, to the extent rights are held. No font name is reserved. When you use the fonts to make something, you owe nobody a credit.

The drawings underneath come from GlyphWiki, the Noto fonts, Kaiyuan Small Seal, New Gardiner, Aegyptus by George Douros, GNU Unifont, Fairfax HD by Kreative Korp, SIL and Bravura by Steinberg. The private-use characters follow the chart of Catrinity by Alexander Lange, Fairfax HD and Junicode by Peter S. Baker, and brand logos in the code files follow Font Awesome Free and Font Logos. The three Duployan files were made with [David Corbett's font program](https://github.com/dscorbett/duployan-font). His part stays under the Apache License 2.0, and [his notice](LICENSING.md#duployan) has to travel with those files. So does [one line of credit](LICENSING.md#the-code-files) with the code files. [PROVENANCE.md](docs/PROVENANCE.md) says who drew what.

> Some glyph shapes were derived from rendered images of OFL fonts, not from their font code. We offer the non-OFL licenses on the understanding that US law does not protect letter shapes. Elsewhere, the original designers may hold rights that we can't license, so OFL is the safe choice there.

That note is about the characters marked in [licence-by-range.csv](docs/licence-by-range.csv) and [private-use-characters.csv](docs/private-use-characters.csv). [LICENSING.md](LICENSING.md#shapes-that-came-from-ofl-fonts) says more.

## AI authorship and rights

Claude, an AI by Anthropic, made these fonts, the page and the books at Coonie's direction. Copyright eligibility depends on human contribution and jurisdiction, and the licenses grant only rights actually held. Third-party material keeps its own terms. See [AI-AUTHORSHIP.md](AI-AUTHORSHIP.md).
