# Shaping rules of our own: first drafts

These scripts ask a source font what it does with a text and write rules of our own that give the same result. They read the shapes that come out, not the font's rule tables. They expect to lie in `/home/claude/w/rules`, beside the workspace that BUILD.md sets up.

- `bb.py`: asks a font, and builds GSUB, GPOS and GDEF from plain Python data.
- `learn.py`: compares two results and finds the missing context rules.
- `learn2.py`: the same, but it tries small contexts first and keeps a rule only where every text agrees.
- `sw4.py` to `sw6.py`: SignWriting. All 20,000 random texts of valid signs match. Of 20,000 faces with a brow, an eye and up to three other parts, 99.1% match in shape and place. The rest are mostly one head form that we don't have a rule for. Several brows or eyes on one head can land wrong.
- `ar1.py` to `ar6.py`: Arabic. 12,006 of 12,087 words gave the same shapes. A single mark or dot lands where it should; stacked marks and kerning are still missing.
- `dv1.py` to `dv3.py`: Devanagari. With `learn2.py`, 99.6% of 6,120 words gave the same shapes, and 99.05% of random clusters that the learner never saw. Mark placement is not started.
- `du2.py` to `du9.py`: Duployan. A letter picks its form by the form before it and the kinds of the next two letters. `du9.py` tries that as a table in Python: 95.8% of letters and 87.8% of 6,000 random words that it never saw came out right. It is not compiled into a font yet (`du4.py` tried, and its table grew too big). Joins between letters are not solved.
- `audit10.py`, `audit_rebuilt.py`: look for widths, points and names of the source fonts in our files.
- `spacing_check.py`, `ba.py`, `size.py`, `relabel.py`: spacing figures, pictures of old and new side by side, the size of the copied tables, and the licence table.
