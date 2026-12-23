# Shaping rules of our own: first drafts

These scripts ask a source font what it does with a text and write rules of our own that give the same result. They read the shapes that come out, not the font's rule tables. They expect to lie in `/home/claude/w/rules`, beside the workspace that BUILD.md sets up.

- `bb.py`: asks a font, and builds GSUB, GPOS and GDEF from plain Python data.
- `learn.py`: compares two results and finds the missing context rules.
- `signwriting_draft.py`: matched all 20,000 random texts of valid signs.
- `ar1.py` to `ar6.py`: Arabic. 12,006 of 12,087 words gave the same shapes. A single mark or dot lands where it should; stacked marks and kerning are still missing.
- `dv1.py`, `dv2.py`: Devanagari. 96% of 6,120 words gave the same shapes. Mark placement is not started.
- `du2.py`: a first look at Duployan. No rules yet.
- `audit10.py`, `audit_rebuilt.py`: look for widths, points and names of the source fonts in our files.
- `spacing_check.py`, `ba.py`, `size.py`, `relabel.py`: spacing figures, pictures of old and new side by side, the size of the copied tables, and the licence table.
