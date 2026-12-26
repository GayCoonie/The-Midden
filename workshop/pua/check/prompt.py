import json
H={'g':'with a broad-edged pen: angular letters with pointed corners and ragged ends','i':'with a broad quill: round letters with wedge-shaped starts and ragged ends','r':'with a thick brush: heavy strokes, and here and there a thin white line runs across a stroke, because the brush was lifted. These white lines mean nothing'}
for x in 'gir':
    K=json.load(open(f'/tmp/pua/key{x}.json')); d=f'/home/claude/blind{x}'
    for a in 'ABC':
        n=[k.split('/')[1] for k in sorted(K) if k[0]==a]
        open(f'{d}/{a}.txt','w').write(f"""You are helping to find out whether somebody's handwriting can be read. The folder {d}/{a}/ holds {len(n)} pictures, {n[0]}.png to {n[-1]}.png. Open every one of them with the Read tool. Look only at the pictures in that folder: open no other file, don't list other folders, and don't run programs on the pictures. Judge with your own eyes.

One person wrote all of it {H[x]}. Roughness is not a fault. What I want to know is whether it is legible handwriting for somebody who reads the script, and whether every letter has the parts it should have.

Every line stands there twice: above by hand, below the same text typed. The words are numbered. The person who typed it made a few typing mistakes, so in some words the typed word has another letter than the handwritten one. You don't have to know the language. Compare each handwritten word with the typed word under it, letter by letter. For each picture give:
- "script"
- "different": a list of {{"word": number, "what": ...}} for the words in which hand and print are not the same letters. Say which letter it is (first, second, ...) and what differs.
- "unsure": a list of {{"word": number, "why": ...}} for the words where a letter is too unclear to tell
- "unnatural": a list of {{"word": number, "what": ...}} for letters that nobody would write in this way by hand
- "legible": "yes", "mostly", "partly" or "no"
Thicker or rougher strokes, a slant, narrower spacing and small differences in proportion are no differences. A stroke, loop, dot or hook that is missing or too many, a mark in another place, or another letter is one. Look closely, but report only what you see. It is fine to report nothing for a picture.

Write your answers as one JSON list, one object for each picture in order, each with "picture": "01" and so on, to the file {d}/answers/{a}.json. Look at a picture again when you need to, and finish all of them. When the file is written, answer with one line: how many pictures you did, and the one or two things that struck you most about the handwriting.
""")
