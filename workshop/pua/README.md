# Characters that are not in Unicode

These programs draw the private-use characters and put them into the finished fonts, and they make the files `Scholar`, `Music`, `Code` and `CodeMono`.

They are here as they ran on 24 and 26 December 2026. They expect the folders `/home/claude/w`, `/home/claude/goth`, `/home/claude/ins` and `/home/claude/ringw`, and they keep what they are working on in `/tmp/pua`, `/tmp/mus`, `/tmp/sch` and `/tmp/code`. Nobody has run them from an empty folder yet.

| Where | What it is |
| --- | --- |
| `letters.py`, `pona.py` | Tengwar, Cirth, Klingon, Standard Galactic, Sitelen Pona and Titi Pula, typed as pen paths |
| `trace` | Everything else that is a letter: put together from the letters of the font (`parts.py`, `letters2.py`), or lines found in a picture. `registry.py` has the invented scripts that came from Fairfax HD |
| `pics` | 2,842 pictures: cards, dice, chess, laundry, weather, flags, safety signs and so on. `kit.py` has the shapes |
| `private.py` | Puts all of these into the finished `Regular`, with their widths, their accents, and the frames of Sitelen Pona |
| `scholar` | `sch.py` makes `Scholar` |
| `music` | `paths.py` and `mfont.py` make `Music`, with its `.json` file. `music/hand` has the common signs the way a person writes them who copies music |
| `code` | `obj1.py` to `obj8.py` have the icons, `logos.py` the logos, `mono.py` and `monoforms.py` the letters of equal width, `cells.py` whatever has to join from cell to cell. `codefont.py` makes the two files |
| `chartcheck` | Lays a finished font beside the chart of Catrinity |
| `hanadd.py`, `stops.py`, `patchlines.py`, `ownline.py`, `pens.py`, `reink.py` | Signs for everyday text in the Han files, room before a full stop, and other repairs |
| `goth.py`, `insular.py`, `hands.py`, `habit.py`, `turnpen.py`, `newlines` | [The hands](../hands/README.md) |
| `build` | The shell scripts. [BUILD.md](../../docs/BUILD.md#repairs-of-version-1510) has their order |
| `repair` | Version 1.510: finds lines that were lost between a source and its pen path, and puts them back |
| `written` | Version 1.510: painted areas become strokes of the pen, and words on signs the font's own letters |
| `places`, `rules2.py`, `otpatch.py` | Version 1.510: compares syllables with the source fonts and mends the rules of a finished font. These programs were made for Fieldhand, a sister font, so its name is still in some paths |
| `check` | Version 1.510: what the finished files were tested with, and the reading test with changed words |
| `names.json` | Name, set and kind of every private-use character in `Regular` |
| `data` | What the programs read |

The texts of the reading test come from the sample texts of Google Fonts. They are not here, and `places/blind/r4` wants them as `texts_gf.json`: a key for each text, with `script` and `text`.

## In `data`

| File | What it is | Where the programs want it |
| --- | --- | --- |
| `catrinity-characters.csv`, `characters-by-set.csv` | Numbers and names, read from the chart of Catrinity and the lists named in [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) | `/mnt/project-files/private-use-characters` |
| `letters.json` | What `letters.py` and `pona.py` draw, written out | the same, in `shared` |
| `trall.pkl` | Lines that were found in pictures of Catrinity's chart | `/tmp/pua` |
| `regtraces.pkl` | Lines that were found in printed pictures of Fairfax HD | `trace` |
| `music-traces.pkl` | Lines that were found in printed pictures of Bravura | `/tmp/mus/tr2.pkl` |
| `code-names.pkl` | The names and numbers of Nerd Fonts, version 3 | `/tmp/code/names.pkl` |

The `.pkl` files are Python pickles. Only open such a file if you trust the place that you got it from.

The pictures themselves are not here. `trace/pics.py`, `trace/regpics.py`, `music/bpics.py`, `scholar/jpics.py` and `code/tracelogo.py` say how they were printed from the PDF of the chart, from Fairfax HD, Bravura and the manual of Junicode, and from the logos. No program here opens the outlines, the measurements or the rules of those fonts.

Lines that were found in pictures carry [the note on shapes](../../LICENSING.md#shapes-that-came-from-ofl-fonts), like the characters that are made from them.
