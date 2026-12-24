# The Midden, with Wodewose and Ringmend

**Licensing:** Everything original here is **OFL-1.1 OR CC-BY-4.0 OR (Expat/MIT OR Apache-2.0)**, at your choice. All 20 font files carry the whole choice too. [LICENSING.md](LICENSING.md) says what falls where, and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) names everyone.

Two typefaces, each with all 172,636 graphic characters of Unicode 18, and a page for playing with them.

- **Wodewose** is a brush blackletter that runs dry and spits.
- **Ringmend** is made of raccoon tails.
- **[The Midden](https://gaycoonie.github.io/The-Midden/)** is the playground, and it has every character of both.

![A specimen sheet of Wodewose](specimens/Specimen%20sheets%20as%20pictures/Wodewose-sheet-1.png)

![A specimen sheet of Ringmend](specimens/Specimen%20sheets%20as%20pictures/Ringmend-sheet-1.png)

## Play

Open **[gaycoonie.github.io/The-Midden](https://gaycoonie.github.io/The-Midden/)**, on a phone or a computer.

Without a connection, download [`The-Midden-pocket.html`](https://github.com/GayCoonie/The-Midden/releases/latest/download/The-Midden-pocket.html) and open it in a browser. It is one file of about 30 MB and carries around 7,500 characters. To have every character offline, unpack [`The-Midden-offline.zip`](https://github.com/GayCoonie/The-Midden/releases/latest/download/The-Midden-offline.zip) and open `index.html`. The `fonts` folder has to stay beside it.

## Install

Download [Wodewose.zip](https://github.com/GayCoonie/The-Midden/releases/latest/download/Wodewose.zip) or [Ringmend.zip](https://github.com/GayCoonie/The-Midden/releases/latest/download/Ringmend.zip) from the [latest release](https://github.com/GayCoonie/The-Midden/releases/latest). Each has the ten font files of its family and the manual.

Start with `Wodewose-Regular.ttf` or `Ringmend-Regular.ttf`. They hold Latin, Greek, Cyrillic, the living scripts, symbols and emoji. The other files add the rest, because one font file can hold no more than 65,535 glyphs.

| File | What it adds |
| --- | --- |
| `Regular` | The one to start with |
| `Old` | Scripts nobody writes every day any more, hieroglyphs among them |
| `HanA` | Hangul, kana and the common Han characters |
| `HanB` | Rare Han, extensions B to F |
| `HanC` | The newest Han, seal script, Tangut, Khitan and Jurchen |
| `Signs` | SignWriting |
| `Duployan` | Duployan shorthand |
| `Variable` | Letters with a slider. Wodewose bleeds and Ringmend mends |
| `Color` | Six palettes, drawn with gradients |
| `ColorFlat` | The same without gradients, for Macs, iPhones and iPads, which leave the color out of the other one |

The manuals have the exact table of which file holds what: [Wodewose](docs/Wodewose%20manual.pdf) and [Ringmend](docs/Ringmend%20manual.pdf).

## What is where

| Folder | What is in it |
| --- | --- |
| [`fonts`](fonts) | 20 font files, ten for each typeface, and their licence |
| [`site`](site) | The Midden, exactly as GitHub Pages serves it, with the web fonts and their stylesheets |
| [`specimens`](specimens) | Seven big sheets for each, and a book with every glyph |
| [`docs`](docs) | A manual for each, how they were made, features, coverage, checks, provenance and how to build them |
| [`workshop`](workshop) | The program, the recipes, the settings and the logs, for changing things |
| [`archive` branch](https://github.com/GayCoonie/The-Midden/tree/archive) | The big packed files: every pen path, the source fonts and data, and the drafts and proofs along the way |

The whole branch `main` is about 1 GB. `git clone --depth 1 --single-branch https://github.com/GayCoonie/The-Midden` leaves the archive out. If you only want the fonts, take them from the [release](https://github.com/GayCoonie/The-Midden/releases/latest).

## Good to know

- 894 characters follow the 16-pixel drawings of GNU Unifont, because no other free drawing of them turned up. 360 seals are pieced together from other seals.
- This is version 1.320. Signs that belong on the letter before them now sit there: the voicing marks of kana, tone marks beside Han characters and Korean syllables, arrows, rings and keycaps around letters, and stems and flags on notes. Old Korean syllables are built in proper proportions, and kana, dashes and brackets turn as they should in vertical text. The four Korean fillers are blank. Six files changed: `Regular`, `HanA` and `HanC` of each family. [CHECKS.md](docs/CHECKS.md#signs-that-sit-on-a-letter) has the details.
- [KNOWN-BUGS.md](docs/KNOWN-BUGS.md) lists what is still wrong.
- No person who writes these scripts has proofread them yet. [CHECKS.md](docs/CHECKS.md) says what was tested and what was not.
- To build the fonts again, see [BUILD.md](docs/BUILD.md).

## Licensing and credits

Original drawings, letters, code, page, books and pictures: `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, Copyright (c) 2026 Adam / Coonie, to the extent rights are held. No font name is reserved. When you use the fonts to make something, you owe nobody a credit.

The drawings underneath come from GlyphWiki, the Noto fonts, Kaiyuan Small Seal, New Gardiner, Aegyptus by George Douros, GNU Unifont, Fairfax HD by Kreative Korp, SIL and Bravura by Steinberg. The two Duployan files were made with [David Corbett's font program](https://github.com/dscorbett/duployan-font). His part stays under the Apache License 2.0, and [his notice](LICENSING.md#duployan) has to travel with those files. [PROVENANCE.md](docs/PROVENANCE.md) says who drew what.

> Some glyph shapes were derived from rendered images of OFL fonts, not from their font code. We offer the non-OFL licenses on the understanding that US law does not protect letter shapes. Elsewhere, the original designers may hold rights that we can't license, so OFL is the safe choice there.

That note is about the characters marked in [licence-by-range.csv](docs/licence-by-range.csv). [LICENSING.md](LICENSING.md#shapes-that-came-from-ofl-fonts) says more.

## AI authorship and rights

Claude, an AI by Anthropic, made these fonts, the page and the books at Coonie's direction. Copyright eligibility depends on human contribution and jurisdiction, and the licenses grant only rights actually held. Third-party material keeps its own terms. See [AI-AUTHORSHIP.md](AI-AUTHORSHIP.md).
