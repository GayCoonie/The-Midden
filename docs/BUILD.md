# Building the fonts again

These are the steps in order, for a person or an agent who wants to change something. The branch `archive` has the pen paths of all 172,636 characters, so for most changes you can start at step 4.

## What you need

- Linux with gcc, Python 3.13 and about 10 GB of disk
- `pip install fonttools uharfbuzz numpy scipy pillow opencv-python cairocffi brotli babel pikepdf playwright`
- `woff2_compress`, from the package `woff2`
- Chromium for Playwright, only for the books, the specimens and the page tests. The tests can use its Firefox and WebKit as well

I used fontTools 4.69.1, uharfbuzz 0.57.0, babel 2.19.0, gcc 13.3.0 and Chromium 159. The pen paths, and version 1.100, were made with fontTools 4.67.0.

**The scripts expect to live in `/home/claude/w`.** Work there, or replace that path in `code/*.py`, `code/*.sh` and `docs/src/*.py`.

| Folder | What it holds |
| --- | --- |
| code | the program, the recipes and the settings |
| data | the Unicode 18 data files |
| src | the source fonts and drawings |
| out | pen paths (`sk_*.skb`), inked outlines (`W_*.oub`, `R_*.oub`), feature code and logs |
| rules | the shaping rules, and the programs that found them |
| duployan | everything for the two Duployan files |
| fonts | the finished font files |
| page | the playground |
| docs | the books, and `docs/src` with the scripts that print them |

## 1. Unpack

The folder `workshop` in this repository has the program, the recipes, the settings, the Unicode data and the logs, laid out the way the scripts expect them. Copy it to its place, and the finished fonts beside it:

```
mkdir -p /home/claude/w/fonts
cp -r workshop/. /home/claude/w/
cp fonts/*.ttf /home/claude/w/fonts/
```

Three archives are on the branch `archive`, the two big ones cut into parts because GitHub takes no file over 100 MB.

| Archive | Unpack it when |
| --- | --- |
| workshop-pen-paths.tar.xz | always, unless you start at step 3. It has the pen paths and `out/sub`, the cut-down source fonts that the shaping rules were tested against |
| workshop-pen-paths-1.300.tar.xz | always, after the first one. It adds the letters of Sinhala and their joined forms, which came from another font until version 1.200 |
| workshop-sources.tar.xz | you want to start from the very beginning, at step 3. It has the Unicode data and the open fonts and drawings, each with its licence |

```
git clone --depth 1 --branch archive https://github.com/GayCoonie/The-Midden midden-archive
cd midden-archive/workshop
sha256sum -c SHA256SUMS
cat workshop-pen-paths.tar.xz.part-* | tar -xJ -C /home/claude/w
tar -xJf workshop-pen-paths-1.300.tar.xz -C /home/claude/w
cat workshop-sources.tar.xz.part-* | tar -xJ -C /home/claude/w
```

For step 3, unpack `src/glyphwiki-dump.tar.gz` into `src/gw` too. PROVENANCE.md lists the address and version of each source.

Then make the folders that the scripts write into: `mkdir -p /home/claude/w/{fonts,wip,page/fonts,out/sub}`.

## 2. Compile the two programs

```
cd code
gcc -O3 -march=native -ffast-math -o brush brush.c -lm
gcc -O3 -march=native -ffast-math -o skel skel.c -lm
```

`skel` finds the middle of a stroke inside a finished outline. `brush` paints along the middle again.

## 3. Make the pen paths

First the paths as they come out of the sources:

```
python3 build_han.py            # Han, Tangut, old kana and Hangul
python3 build_scripts.py        # everything that comes from a Noto font
python3 build_seal.py           # Small Seal
python3 build_egy.py            # Egyptian Hieroglyphs Extended-A
python3 egy6.py                 # six more of them, composed here
python3 build_extra.py          # the newest scripts and symbols
python3 build_jur.py            # Jurchen, using the choices that jur_pick.py wrote down
python3 compx.py                # characters put together or drawn from scratch
python3 khitan.py
```

Then the letters drawn by hand, with everything derived from them. Their recipes are in `wode_latin.py`, `wode_extra.py`, `ring_latin.py`, `ring_extra.py` and `corefix.py`.

```
python3 lgcfont.py W && python3 lgcfont.py R
```

Then the mending. The order matters, because each script starts from what the one before it left:

```
python3 mendall.py              # small solids, tips and dots that the tracer had dropped
python3 egy10.py                # ten hieroglyphs that the open fonts have wrong or twice
python3 whole.py score && python3 pick.py && python3 whole.py apply     # solid symbols are painted whole
python3 handfix.py              # single corrections
python3 geo.py                  # symbols, terminal graphics, people and chant signs drawn or put together by hand
python3 knobfix.py              # dots and beads that sit on a stroke
python3 seal_clean.py           # takes page rules and seams out of the scanned seals
python3 seal_repair.py          # thirteen seals mended by hand
python3 seal_fix.py             # puts seals on the em and assembles the 360 that have no usable scan
```

All of step 3 takes about 45 minutes on two cores. The mending scripts keep the paths they started from in `out/premend`, `out/prewhole` and `out/preknob`, so you can run each of them again. If you make the paths from scratch, start without those three folders.

`python3 samepaths.py OTHER_FOLDER` compares two workspaces character by character.

These scripts did their work once and are kept only for the record. You do not need `regrow.py`, `gwextra.py` or `gwpins.py`. The control characters, the corrected GlyphWiki reader and the list of pinned parts that they added are now in the scripts and data above.

## 4. Ink

```
python3 lgcfont.py W && python3 lgcfont.py R     # the letters drawn by hand; needed when you start from the archive, too, because they changed after version 1.100
python3 build_han.py jamo       # single Korean letters; needed when you start from the archive, too, because old Korean changed after version 1.310
python3 oldko.py                # the letters of old Korean syllables, in every size that a syllable needs
python3 pixelfill.py            # reads the signs that are painted whole off a picture
python3 ownline.py              # one line for strokes that the sources draw as two edges, and notes put together from head, stem and flags
python3 upright.py              # signs that turn in vertical text
python3 reink.py                # inks every pen path that is new or has changed, in both styles
python3 procink.py              # box drawing, braille and other characters drawn by rule
python3 egbase.py               # a stronger line for the core hieroglyphs; run it again whenever "his" was inked again
```

`ownline.py` and `upright.py` have to run after `pixelfill.py`, in this order. `pixelfill.py` has to run once, also when you start from the pen paths of the `archive` branch, because about 900 signs there still are outlines of the source fonts. The first time, `reink.py` inks everything, which takes 25 minutes on two cores. After that it only inks the paths that changed. It does not notice a change in `params.sh` or `brush.c`, so remove `out/inked` after one, or `out/inked/STORE.md5` if it concerns a single store. `python3 inkverify.py` inks it all once more and tells you whether any outline does not belong to its path.

`params.sh` has one line of settings for each kind of script and each brush. The ones you are most likely to want:

| Setting | What it does |
| --- | --- |
| H | half the width of the brush |
| FRAC, SLIT, ROUGH, SPLAT | for the nib: broken curves, dry slits, rough edges, splatter |
| NMAX, PITCH, GAP, GAPMIN | for the tail: how many rings, how far apart, how wide |
| TOOTH, FLARE, MOAT | for the tail: fur, the swelling at the root, the gap where tails cross |
| WEDGE, PCT, TURN | keep crowded and forked characters from coming out too thin |
| TOL, CELL | how closely the outline follows the ink. Smaller numbers give bigger files |

## 5. Build the font files

```
python3 where.py                # which store holds which character
python3 ../rules/words.py       # real words from CLDR, for the tests and for the next step
python3 ../rules/seenw.py       # looks at finished texts for strokes that join and parts that hang over
python3 feat.py                 # writes out/W.fea and out/R.fea, with kerning measured from the ink
python3 assemble.py W 1         # style W or R, volume 1 to 6: main, Old, Han A, Han B, Han C, Signs
python3 vf.py W                 # the variable font
python3 color.py W              # the color font, with gradients
python3 color.py W flat         # the flat color font, for Safari, iPhones and Macs
```

The two Duployan files are made with David Corbett's font program, which needs FontForge. The [README in `workshop/duployan`](../workshop/duployan/README.md) says how to get it. After volume 1, because the hyphen and the space come from there:

```
FF=/folder/with/fontforge.so PY=python3.12 bash ../duployan/run.sh
```

If you change nothing about these two files, you can skip that and keep the ones that you have. Only `audit.py` and `fontcheck.py` want the pen paths that this step leaves.

`bash rebuild.sh` does all of this, and step 6 up to the slices, in one go. The font files take about eight minutes. It writes its progress to `out/rebuild.log`, and it only builds the Duployan files when `FF` is set. `own.py` puts the shaping rules from `rules` into the fonts and makes the letter widths, `extras.py` holds the joins that no source font had, and `quadrat.py` holds the hieroglyph groups. All three run inside `assemble.py`. The [README in `workshop/rules`](../workshop/rules/README.md) explains how the rules were found.

## 6. Build the page

```
python3 pagedata.py             # names, blocks, sources and sample texts
python3 webfonts.py Wodewose && python3 webfonts.py Ringmend
python3 build_page.py           # page/index.html
python3 pocket.py               # page/pocket.html, everything in one file
python3 build_artifact.py       # the copy for claude.ai, in up/artifact
```

Edit the page in `page/src`, not in `page/index.html`. `webfonts.py` only cuts the slices that are older than their font, which takes up to a quarter of an hour.

## 7. Print the books

```
python3 charts.py Wodewose && python3 charts.py Ringmend
cd ../docs/src
python3 manuals.py && python3 specimens.py && python3 making.py && python3 mkdocs.py
python3 chartbook.py Wodewose && python3 chartbook.py Ringmend
pdftoppm -r 137 -png "../Wodewose specimen sheets.pdf" Wodewose-sheet      # the sheets as pictures; the same for Ringmend
```

`making.py` compares old drawings with new ones on the page "The second look". For that it needs the fonts of version 1.000 in `out/fonts-before`, and without them the pale drawings come out wrong. Since version 1.200 I have kept that page from the older PDF.

## 8. Check

CHECKS.md says what each check looks at and what it found last time.

```
cd ../../code
python3 audit.py                                   # every character present and inked
python3 signcheck.py                               # signs that sit on a letter, Korean fillers, old Korean and vertical text
python3 fontcheck.py Wodewose && python3 fontcheck.py Ringmend      # finished fonts against the pen paths
python3 flatcheck.py W && python3 flatcheck.py R                    # the pieces of every color glyph against the plain glyph
python3 ../rules/final.py W 1 && python3 ../rules/final.py W 2 && python3 ../rules/final.py W 6      # texts against the source fonts; the same for R
python3 ../rules/audit_main.py W 1                                  # leftover widths and points of the source fonts; the same for 2, 6 and R
python3 corecheck.py && python3 unicheck.py && python3 eastcheck.py && python3 hancheck.py     # drawings against other people's drawings
python3 pagetest.py file:///home/claude/w/page/index.html /tmp/shot       # ENGINE=webkit or ENGINE=firefox in front tries another browser
python3 kindtest.py && python3 savetest.py                          # gradient or flat color, and saved pictures, in three browsers
```

`python3 changed.py OLD_FOLDER` lists the characters that look different from an older build. `knobs.py` and `inkcheck.py A` look for parts that got lost between a source and its pen path.

## 9. Put it online

Copy the new files into this repository: `page/index.html`, `page/pocket.html`, the two stylesheets and `page/fonts` into `site`, the fonts into `fonts`, the books into `docs` and `specimens`. When something in `site` changes on `main`, the workflow in `.github/workflows/pages.yml` puts the page online again.

Last of all, write the checksums of these files again, from the top of the repository:

```
git ls-files -z docs fonts site specimens | xargs -0 sha256sum > SHA256SUMS
```

For a release, `python3 workshop/code/release.py OUT_FOLDER`, run from the top of the repository, packs the zips that people download.
