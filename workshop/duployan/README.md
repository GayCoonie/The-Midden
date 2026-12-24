# Duployan

`WodewoseDuployan-Regular.ttf`, `WuduwasaDuployan-Regular.ttf` and `RingmendDuployan-Regular.ttf` are made here, with David Corbett's program and our own brushes.

In this shorthand the pen runs on from letter to letter, and nearly every letter changes with its neighbours. Corbett's font program, at <https://github.com/dscorbett/duployan-font>, knows how. It draws about 7,700 forms of the letters with a round pen and writes the rules that pick a form and put it in its place. We ask it for its letters, find the middle line of each stroke, ink that line with the pen of Wodewose, the pen of Wuduwasa or the tail of Ringmend, and then let the program write its rules around our ink. So the forms and the joins are his, and the look is ours.

## Steps

`run.sh` does them all, in about four minutes on four cores. The settings of each pen come from `params.sh` in the [workspace of its hand](../hands/README.md):

| Program | What it does |
| --- | --- |
| `port.py OUT` | Copies `corbett` and changes what Python 3.12 can't read yet. Every changed file says so at its top |
| `program.py OUT.otf [INK]` | Runs Corbett's program for the characters of our files. The first time it draws with his own pen. The second time it gets our ink, so that the room around a word fits our strokes. The gaps between signs that don't join stay the ones that his thin pen gives |
| `trace.py` | Finds the pen path of every form, mends it with `mendall.py` like all other paths, and inks it. Wodewose and Wuduwasa get a broader edge on their nib for the thick letters, because thick and thin are different letters here. It also puts 37 letters together that otherwise only exist while text is set, such as TH, which is a T with a dot |
| `ink.py FAMILY` | Says how far our ink goes, and gives its outline to `program.py` |
| `finish.py FAMILY REGULAR.ttf OUT.ttf` | Puts the drawings and the rules into the finished font. The hyphen and the width of a space come from our Regular file, so build that one first |

Two programs look at the result:

| Program | What it does |
| --- | --- |
| `check.py FAMILY FONT.ttf 4000 [TESTS]` | Sets thousands of random texts, and all texts of the test files that you name, with our font and with the one that Corbett's pen drew. Forms and places have to be the same |
| `histests.py FONT.otf TESTS` | Runs the tests in his repository, which say what should come out. They need a font with all of his characters, which `program.py OUT.otf testing` makes. It passes all 3,174 |

The tests themselves are in the folder `tests` of his repository and not here.

## What it needs

- Python 3.12 or later with `fonttools`, `uharfbuzz`, `unicodedata2`, `cffsubr` and `gfsubsets`. Give its path in `PY`.
- [FontForge](https://github.com/fontforge/fontforge) as a Python module for that Python. Give the folder with `fontforge.so` in `FF`. I compiled commit aa062f4cbd1db21e27b2620f16993ebe4c540ab6, the one that Corbett's own workflow uses. The FontForge that comes with Ubuntu 24.04 is too old: it leaves outlines open and then crashes.

```
cmake -S fontforge -B build -G Ninja -DENABLE_GUI=OFF -DENABLE_NATIVE_SCRIPTING=OFF -DENABLE_DOCS=OFF -DENABLE_LIBSPIRO=OFF -DENABLE_LIBREADLINE=OFF -DENABLE_WOFF2=OFF -DPython3_EXECUTABLE=$PY
ninja -C build
FF=build/lib PY=$PY bash run.sh
```

## Whose is what

`corbett` holds files from Corbett's repository as they were at commit 6f74e75197c7dfbadb32c091fe83a39b08c3cfd1 of 13 November 2026, unchanged. They are Copyright 2018-2019, 2022-2026 David Corbett and Copyright 2019-2022 Google LLC, under the Apache License 2.0. `corbett/LICENSE` is the licence file of his repository. It also lists the files there that have other terms: the finished fonts and the file with the font names are under the OFL, and neither is used here. A few lines of `program.py` follow his `build.py`, which is Copyright 2010-2019 Khaled Hosny, 2018-2019, 2022-2026 David Corbett and 2020-2022 Google LLC, under the Apache License 2.0 as well.

Everything else in this folder is ours, under `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`. The fonts are offered under that choice too, and his part in them stays under the Apache License 2.0. [LICENSING.md](https://github.com/GayCoonie/The-Midden/blob/main/LICENSING.md#duployan) explains it.
