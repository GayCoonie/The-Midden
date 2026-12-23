# Known bugs and limits of version 1.200

This is what we know to be wrong, so that you don't have to find it yourself. We are working on these. [CHECKS.md](https://github.com/GayCoonie/The-Midden/blob/main/docs/CHECKS.md#shaping) has the measurements behind them.

If you find another one, please [open an issue](https://github.com/GayCoonie/The-Midden/issues) with the word, and say what it should look like. Nobody who reads these scripts has proofread the fonts yet, so your eye is worth more than our programs.

## Licence: one script is OFL only

`WodewoseDuployan-Regular.ttf` and `RingmendDuployan-Regular.ttf` are under `OFL-1.1` alone. They still hold the joining rules and widths of Noto Sans Duployan, and those come with that licence. The other 18 font files are under `OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0`.

Duployan is a shorthand in which every letter changes with its neighbours, and rules of our own got only two thirds of random words right. Once ours are good enough, these two files can have the same choice as the rest. [LICENSING.md](../LICENSING.md) has the terms.

## Bugs

- **Sinhala: joined letters come apart.** ශ්‍රී, as in ශ්‍රී ලංකා (Sri Lanka), is set letter by letter with a visible mark in between. It concerns all letters that a joiner ties together. Version 1.100 does the same.
- **Tibetan: some vowel signs are a little too narrow or too wide.** Some of them have two widths, and in 18 of 1,035 everyday words the wrong one comes up. Letters and stacks are right. ཀོ་མོ་རོས and མོ་རོ་ཀོ show it.
- **Syriac, Mongolian and Chakma: some joined forms are wrong.** It happens in 1 of 110 everyday words in Syriac, 1 of 107 in Mongolian and 1 of 1,500 in Chakma.
- **Telugu: some signs stand off their place.** In about 2 of 100 words a letter under the line, or a sign, stands up to 7% of the font size away from where it belongs. Mostly it follows the signs for u.
- **Malayalam: two signs in an unusual order.** Spellings that swap the signs for ya and ra, such as ദാരിദ്യ്രം for ദാരിദ്ര്യം (poverty), come out with a wrong form.
- **Single words.** Gujarati સ્પ્રિંગ (spring) and three words made from it, Devanagari तङ्ग्रि, Khmer កញ្ជ្រៅ, ជញ្ជ្រំ and រង្គជីព, and Sinhala අක්බඹරු, රෑට and රූගත have a wrong form. So do eight more words, most of them in spellings that hardly occur.
- **Rare combinations in Newa, Javanese, Telugu, Gujarati and Odia.** One to three of a hundred made-up syllables differ. In Newa the hook for a Ra without a vowel is often missing. In Javanese the sign for a second Ra can take the form for another letter.
- **Piles of marks.** Where two or three marks meet on one letter, they can sit closer or wider than they should. That shows most in Grantha, Tifinagh, Limbu, Telugu and Tamil.
- **No kerning outside Latin, Greek and Cyrillic.** Pairs of letters keep their plain distance there.

## Shapes that need another look

- 894 characters follow the 16-pixel drawings of GNU Unifont, because no other free drawing turned up. They look coarser than the rest.
- 1,412 characters had no second drawing to be compared with. The old seals, cuneiform, hieroglyphs and Bamum are the weakest.

## Not tried

Windows, macOS, iOS, Android, Safari itself, Word, Google Docs, design programs and printing on paper.
