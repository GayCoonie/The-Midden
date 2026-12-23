# Shaping rules of our own

A font that only has shapes can't write Arabic, Hindi or Tibetan. It also needs rules that say which form of a letter goes where, and places for accents and vowel signs. The rules in this folder are Wodewose's and Ringmend's own.

A program found them by asking. It gave thousands of texts to an open font, looked at which glyphs came out and where they stood, and wrote rules that give the same result. It never opened the font's own rule tables (GSUB, GPOS and GDEF). `sol` has the rules, one file for each script and source font, and `var` has the forms that belong to one language or to an optional set.

## The steps

| Program | What it does |
| --- | --- |
| `inv.py`, `probe.py` | List the scripts of each source font, and which of them change letters or move marks at all |
| `words.py` | Collects real words from the language data of CLDR, through the Python package `babel`, into `words.json`. Run it first, the other programs read that file. 49 scripts have some |
| `auto.py SOURCE SCRIPT` | Finds the rules of one script. It makes up texts, asks the source font, learns, tests itself on texts it has not seen, and learns again from its mistakes. `WARM=30000` starts from the way found before and uses that many more texts. It keeps the better of the old and the new rules |
| `learn.py` | The learner behind it. It grows a small tree of questions for each glyph ("is the glyph two places on one of these?") and keeps a question only when it saves more bits than it costs. Glyphs that behave alike share a tree. It also packs the rules into font tables. For Soyombo and Siddham it lines up every letter with a form of the same letter, so that no rule can turn one letter into another |
| `table.py` | For 20 scripts that stack letters. It lists stacks and notes how each one comes out, and the learned rules take care of everything else. 11 scripts came out better with such a list, up to 19,000 entries long, among them Bengali, Khmer, Telugu and Newa. `auto.py` calls it |
| `polish.py SOURCE:SCRIPT` | One more round for scripts that still get some real words wrong, or syllables with rarer signs in them, such as the dot under a letter. It adds a layer of rules that puts those right, and keeps the layer only when other texts don't suffer. It helped in 30 scripts, most of all in Khmer, Kaithi, Gujarati and Oriya |
| `place.py SOURCE:SCRIPT` | Finds where marks stand, with one place for each kind of mark on each letter |
| `wide.py` | Run it after `place.py`. In Grantha, Ahom, Chakma, Bhaiksuki and Khojki some signs stand beside a letter and yet take no room of their own. Here they get a cell of their own |
| `placeall.py` | Runs `place.py` for every script and keeps whichever places are better, the old or the new |
| `langs.py`, `variants.py SOURCE:SCRIPT` | Switch on a language or an optional set, and note which glyphs change |
| `sw4.py` to `sw7.py` | SignWriting, which works in a way of its own. Run `sw7.py`; it runs the others |
| `zn.py` | The marks of Znamenny notation |
| `seenw.py SOURCE` | Measures in finished texts how far strokes join and parts hang over. It also sees which letters are drawn back under the one before them. `code/own.py` needs all that for the widths. The results go into the workspace, not into this folder |
| `bb.py`, `book.py` | Ask a font, and put rules into one. Read and write the rule files |

`code/own.py` puts all of it into the finished fonts. Letter widths are made there, from the ink of the finished glyphs.

The programs expect to lie in `/home/claude/w/rules`, beside the workspace that [BUILD.md](../../docs/BUILD.md) sets up, and they read the cut-down source fonts in `out/sub`. You don't need them to build the fonts again. `sol` and `var` are enough, after one run of `words.py` and one of `seenw.py`.

## The checks

| Program | What it does |
| --- | --- |
| `syll.py SOURCE:SCRIPT` | Gives 6,000 random syllables to the rules and to the source font. `SHOW=20` lists the first 20 differences |
| `rescore.py`, `errs.py SOURCE:SCRIPT N` | The same with words and longer random texts, and the commonest mistakes |
| `final.py W 1` | Compares a finished font with all its sources, shapes and places. Volume 1 is `Regular`, 2 is `Old`, 6 is `Signs`. `report.py` turns the results into the table in CHECKS.md |
| `sheet.py W 1 OUT.png` | A picture of the old and the new font side by side |
| `audit_main.py W 1`, `audit_rebuilt.py` | Look for widths and outline points of the source fonts in the finished files |
| `widthcheck.py W 1` | Lists letters whose cell came out far narrower or wider than in the source |
| `stats.py 600` | How many tables the rules of each script take |

[CHECKS.md](../../docs/CHECKS.md#shaping) has the results for every script.

## What they don't do

- Duployan. The learner got only two thirds of random words right, so that script keeps the rules of Noto Sans Duployan in a font file of its own. `code/duployan.py` makes it.
- Kerning. The source fonts move some pairs of letters closer together, in Arabic for example. These rules leave that out.
- `aalt`, the list of every alternate for apps with a glyph panel, and a few optional sets that could not be told from texts: `dlig` in Palmyrene, Old Hungarian, Old Uyghur and Sinhala, `ss01` in Kharoshthi, `ss02` in Kaithi, `ss03` in Dives Akuru and `ss04` in Siddham.
