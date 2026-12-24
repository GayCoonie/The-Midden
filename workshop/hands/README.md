# The hands

All three fonts are written along the same pen paths. A hand is what makes them different: letters of its own for Latin, Greek and Cyrillic, a pen, and habits.

| Hand | Font | What it has |
| --- | --- | --- |
| none | Ringmend | `workshop/code` as it is. The tail of a raccoon paints the paths |
| `blackletter` | Wodewose | `wode_latin.py`, the letters, and `params.sh`, the pen |
| `insular` | Wuduwasa | `ins_face.py`, the letters, `derive.py`, `feat.py` and `cov.py` with its own optional forms, `color.py` with its palettes, and `params.sh` |

Each folder holds only the files that differ from `workshop/code`. `W.fea` is the feature code that came out.

A new face does not need every letter drawn once more this way. It needs a Latin, Greek and Cyrillic of its own, a pen, and a program for its habits.

## The habits

They are in `workshop/pua`, because the private-use characters need them too:

| Program | What it does |
| --- | --- |
| `goth.py` | Blackletter: curves break into straight strokes, stems get slanted heads and feet |
| `insular.py` | An English hand of about the year 1000: wedges at the head of a stem, blunt feet, sharp shoulders, tails that get thinner |
| `hands.py` | Tries the full habits on a path, then milder ones, and keeps the old path if the letter would fall into other pieces or close a white space |
| `habit.py HAND WORKSPACE [STORE ...]` | Does that for whole stores of pen paths, Chinese characters included |
| `turnpen.py` | Letters whose strokes all run along the nib would be hairlines. The scribe turns the pen for them |
| `newlines/apply.py` | Letters that blind readers had taken for others, written anew. All three fonts need this |

Pictures, wedges, hieroglyphs, SignWriting and shorthand keep their paths.

## A workspace for each font

`bash make.sh blackletter /home/claude/goth`, `bash make.sh insular /home/claude/ins` and `bash make.sh ringmend /home/claude/ringw` make the three workspaces. [BUILD.md](../../docs/BUILD.md#three-hands) has the steps after that.
