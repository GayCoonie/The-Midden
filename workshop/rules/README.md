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
| `dicts.py DIRECTORY` | Collects words from spelling dictionaries, seven in ten to learn from and three in ten to test with, and a file with all of them for the last steps. The dictionaries have licences of their own, so they are not in this repository, and no word of them goes into the fonts or the rules. The file says which ones to get. With `MORE=DIRECTORY/train.json` in front of a command, `auto.py`, `polish.py` and `placeall.py` learn from those words too |
| `hands.py` | One rule that I wrote by hand, for the short i of Devanagari and Gujarati. The sign stands before its syllable and takes in the ra and the dot from the other end. The learner sometimes lost a dot there. `auto.py` and `polish.py` call it |
| `rehand.py SOURCE:SCRIPT` | Writes that rule once more, with the exceptions for all groups of three and four letters that a word list has, and for an invisible joiner among the letters |
| `polish.py SOURCE:SCRIPT` | One more round for scripts that still get some words wrong, or some syllables of common letters. It adds a layer of rules that puts those right, and keeps the layer only when other texts don't suffer. The dictionary words made the biggest difference here: Burmese had 4.3% wrong words before and has 0.25% now, Khmer went from 1.6% to 0.19% |
| `lastwords.py SOURCE:SCRIPT` | Takes the dictionary words that are still wrong, one by one, and adds a small rule for each spot that names the neighbours it needs. A rule stays only when it touches no other word and none of 40,000 other texts. It runs with `MORE=DIRECTORY/all.json` |
| `grid.py WORDS.json OUT.json` | Every short syllable of the scripts that join consonants, laid out in full: each letter with each sign, each pair of letters with each sign, and each longer group that the dictionaries know. The next four programs take them like words |
| `quick.py` | Works out what the rules do with a text without building a font, and remembers which rule acted where. Trying a script without one rule, or with one more, takes milliseconds that way. In 59,700 texts of 13 scripts it gave the same glyphs as a real font, but for 80 odd strings that nobody writes. The next two programs stand on it, and both ask a real font at the end |
| `prune.py SOURCE:SCRIPT` | Takes out learned rules that do more harm than good. One of them came from a handful of odd texts and swallowed the short i after a u, as in कुर्दिश (Kurdish). With `WRONG=DIRECTORY` in front it looks at the words that `everyword.py` found |
| `fixup.py SOURCE:SCRIPT` | Mends what is still wrong. For each such text it tries, in every layer of rules, a small rule that sets the right form at once, with none to three neighbours on each side. The one that puts most texts right stays, as long as it spoils no word |
| `putback.py SOURCE:SCRIPT` | Goes over all rules once more, with fresh made-up texts. A rule of an earlier version comes back when it puts more texts right than it spoils, and a rule goes when the texts come out better without it. One word weighs as much as thirty made-up texts |
| `halves.py SOURCE:SCRIPT` | Rules for a letter with a dot under it that loses its vowel in front of another letter, as in ज़्ब. It asks the source about every pair of letters |
| `trim.py SOURCE:SCRIPT` | Cuts down rules that reach too far. It takes one neighbour out of a rule that acts in a wrong text, and keeps the change when more texts come out right |
| `joins.py WORDS.json OUT.json` | Puts an invisible joiner (U+200D) or non-joiner (U+200C) into words and made-up texts. No test had looked at those before version 1.300, and up to half of them came out wrong. A shaper passes over such a sign next to the glyphs that a rule changes, and `quick.py` knows that now |
| `relearn.py SOURCE:SCRIPT` | Learns up to three more layers of general rules, for a kind of text that comes out wrong as a whole. Newa needed it for the joiners |
| `mend.sh WORDS.json SOURCE:SCRIPT` | Goes round `everyword.py`, `prune.py` and `fixup.py` three times |
| `ambig.py`, `seedtry.py` | Two aids for scripts where rules that run early get in the way of later ones. The first finds texts that the early rules have made alike although they should differ. The second tries out in which early feature a form belongs |
| `narrow.py` | A rule that I wrote by hand, for the narrow vowel signs of Tibetan. When two wide signs meet, both take a narrower form |
| `place.py SOURCE:SCRIPT` | Finds where marks stand, with one place for each kind of mark on each letter |
| `wide.py` | Run it after `place.py`. In Grantha, Ahom, Chakma, Bhaiksuki and Khojki some signs stand beside a letter and yet take no room of their own. Here they get a cell of their own |
| `placeall.py` | Runs `place.py` for every script and keeps whichever places are better, the old or the new |
| `joiner.py` | Run it after `placeall.py`. Does a mark still find its letter when an invisible joiner stands between them? It tries two ways to file the places and keeps the one that comes closer to the source font. That helped in 58 scripts |
| `nudge.py SOURCE:SCRIPT` | Run it after `joiner.py`. One place for each kind of mark on each letter is not always enough: three marks in a pile stand closer than two, and a mark behind a vowel sign can belong to the letter before the sign. This looks what stands beside a mark that is off, and gives it a push where the same neighbours always go with the same distance |
| `langs.py`, `variants.py SOURCE:SCRIPT` | Switch on a language or an optional set, and note which glyphs change |
| `sw4.py` to `sw7.py` | SignWriting, which works in a way of its own. Run `sw7.py`; it runs the others |
| `zn.py` | The marks of Znamenny notation |
| `dupl/` | Duployan shorthand, which works in a way of its own too, see [below](#duployan) |
| `seenw.py SOURCE` | Measures in finished texts how far strokes join and parts hang over. It also sees which letters are drawn back under the one before them. `code/own.py` needs all that for the widths. The results go into the workspace, not into this folder |
| `bb.py`, `book.py` | Ask a font, and put rules into one. Read and write the rule files |

`code/own.py` puts all of it into the finished fonts. Letter widths are made there, from the ink of the finished glyphs.

The programs expect to lie in `/home/claude/w/rules`, beside the workspace that [BUILD.md](../../docs/BUILD.md) sets up, and they read the cut-down source fonts in `out/sub`. You don't need them to build the fonts again. `sol` and `var` are enough, after one run of `words.py` and one of `seenw.py`.

## Duployan

In this shorthand the pen runs on from letter to letter, and a round vowel turns so that it leaves the way the next letter comes in. When vowels follow each other, that goes on through all of them. So a letter can depend on everything behind it, and the learner for the other scripts got only two thirds of random words right.

The programs in `dupl` go another way. What a letter has to know about the rest of the word is one of a small number of states, and what it has to know about the letter before is one of a small number of kinds. They find both by asking:

| Program | What it does |
| --- | --- |
| `run.sh OUT.json` | All of the steps below, one after the other |
| `texts.py` | Asks for every letter, every pair of letters and 110,000 longer texts |
| `pen.py` | Where the pen comes into every form, and where it leaves |
| `rest.py`, `nearest.py` | The states: two rests of a word are the same when a set of test letters before them looks the same |
| `askkinds.py`, `askruns.py` | More questions: every kind of letter with every state, and runs of three vowels |
| `fill.py`, `machine.py` | The full table: letter, kind of the letter before, state of the rest, and the form that follows from them. Gaps are filled from rows that agree wherever both are known |
| `spots.py`, `overlap.py` | Where the free signs, the lines across a letter, the double mark and overlapping letters go |
| `write.py OUT.json` | Puts it all into one file, `duployan.json` |
| `check.py FONT.ttf 8000` | Compares a finished font with the source on words that were kept back. The font needs the list that `code/duployan.py STYLE OUT.ttf keep` writes beside it |

`code/duployan.py` turns that file and our own drawings into the font. It needs nothing else from Noto Sans Duployan.

## The checks

| Program | What it does |
| --- | --- |
| `syll.py SOURCE:SCRIPT` | Gives 6,000 random syllables to the rules and to the source font. `SHOW=20` lists the first 20 differences |
| `rescore.py`, `errs.py SOURCE:SCRIPT N` | The same with words and longer random texts, and the commonest mistakes |
| `dicttest.py DIRECTORY/test.json` | The same with the words that `dicts.py` kept back from the lessons |
| `everyword.py WORDS.json DIRECTORY` | Every word of the dictionaries, one by one. It writes down the ones that come out wrong |
| `final.py W 1` | Compares a finished font with all its sources, shapes and places. Volume 1 is `Regular`, 2 is `Old`, 6 is `Signs`. `report.py` turns the results into the table in CHECKS.md |
| `sheet.py W 1 OUT.png` | A picture of the old and the new font side by side |
| `audit_main.py W 1`, `audit_rebuilt.py` | Look for widths and outline points of the source fonts in the finished files |
| `widthcheck.py W 1` | Lists letters whose cell came out far narrower or wider than in the source |
| `stats.py 600` | How many tables the rules of each script take |

[CHECKS.md](../../docs/CHECKS.md#shaping) has the results for every script.

## What they don't do

- Kerning. The source fonts move some pairs of letters closer together, in Arabic for example. These rules leave that out.
- `aalt`, the list of every alternate for apps with a glyph panel, and a few optional sets that could not be told from texts: `dlig` in Palmyrene, Old Hungarian, Old Uyghur and Sinhala, `ss01` in Kharoshthi, `ss02` in Kaithi, `ss03` in Dives Akuru and `ss04` in Siddham.
