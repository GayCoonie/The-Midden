# The archive of the Midden

The big packed files behind [Wodewose, Ringmend and the Midden](https://github.com/GayCoonie/The-Midden). This branch shares no history with `main`, so that nobody has to download it by accident. It takes about 700 MB.

GitHub takes no file over 100 MB, so the biggest archives are cut into parts. Put them together again like this:

```
git clone --depth 1 --branch archive https://github.com/GayCoonie/The-Midden midden-archive
cd midden-archive/workshop && sha256sum -c SHA256SUMS
cat workshop-pen-paths.tar.xz.part-* > workshop-pen-paths.tar.xz
```

## workshop: for building the fonts again

| Archive | What is in it |
| --- | --- |
| `workshop-pen-paths.tar.xz`, 2 parts | The pen paths of all 172,636 characters, and the cut-down source fonts that the shaping rules are read from |
| `workshop-pen-paths-1.300.tar.xz` | For version 1.300: the letters of Sinhala and their joined forms, traced anew. Unpack it after the first one |
| `workshop-sources.tar.xz`, 3 parts | The source fonts, GlyphWiki's stroke data and the Unicode data, each with its licence |

[BUILD.md](https://github.com/GayCoonie/The-Midden/blob/main/docs/BUILD.md) says when to unpack which.

## wip: drafts, proofs and mistakes

| Archive | What is in it |
| --- | --- |
| `WIP-01-first-light-proofs-and-engine.tar.gz` | The first proofs, and the engine as it was then |
| `WIP-02-gap-hunt-proofs-and-code.tar.gz` | The hunt for missing characters, with the code as it was then |
| `WIP-03-reviews-books-and-page-tests.tar.gz` | Reviews, drafts of the books, tests of the page, scratch scripts |
| `WIP-04-second-look-review-pictures.tar.gz` | Contact sheets from the review before version 1.100 |
| `WIP-05-pen-paths-before-each-repair.tar.xz`, 3 parts | The pen paths as they were before each repair |
| `WIP-06-other-browsers-and-iphone-colors.tar.gz` | The page in WebKit, Firefox and an old Chromium |

## What is not here

- The inked outlines. They take 25 minutes to make again from the pen paths, step 4 of BUILD.md, and they come out the same byte for byte.
- The first build, version 1.000, which had wrong drawings in it.
- In WIP-01 and WIP-02, the working notes, the compiled programs and an early `kage.py`. The current one is in `workshop/code` on `main`.

## Licensing

Original material is `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`, at your choice, Copyright (c) 2026 Adam / Coonie, to the extent rights are held. Pen paths go by the source that they were traced from, which `docs/licence-by-range.csv` lists for every character. The source fonts and data keep their own licences. See [LICENSING.md](https://github.com/GayCoonie/The-Midden/blob/main/LICENSING.md), [THIRD_PARTY_NOTICES.md](https://github.com/GayCoonie/The-Midden/blob/main/THIRD_PARTY_NOTICES.md), and the texts in `LICENSES` and `docs/licences`.
