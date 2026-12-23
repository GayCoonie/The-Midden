import freetype,uharfbuzz as hb,numpy as np,cv2,sys
N='/home/claude/w/fonts/';O='/home/claude/w/out/v1100/'
T=[('ɸʃʒɣʔʕ ɖɟɢʛ ƕƾǂǃ ꭓꭔꭕ ꜩꝏꝡ ᴀʙᴄᴅ ꟿ ⱱ'),('𝚖𝚘𝚗𝚘𝚜𝚙𝚊𝚌𝚎 𝙼𝙾𝙽𝙾 𝟶𝟷𝟸 𝒮𝒸𝓇𝒾𝓅𝓉 𝓯𝓳 𝖲𝖺𝗇𝗌 𝔽𝕠𝕣𝕜 𝔉𝔯𝔞𝔨'),('😀🦝🐺🌲🍕🚲 🀀🀁🀂🀇🀏🀙🀡 🁣🂡🂱🃁🃑 🩠🩡'),('☀☂☎☠☢☯♈♔♕♚♠♥⚒⚔⚙ ✂✈✉✏✓✗✪✿❄❦➔➤ 🞄🟀🠀🡒🢂'),('Αλφα Βήτα Жыёӂѧ Ѩӽ ҕ Ᵹ ꞵ')]
def line(p,t,px,W):
    f=freetype.Face(p); f.set_pixel_sizes(0,px); bl=hb.Blob.from_file_path(p); h=hb.Font(hb.Face(bl)); b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(h,b); im=np.full((int(px*1.5),W),255,np.uint8); x=10; k=px/1000; miss=0
    for i,q in zip(b.glyph_infos,b.glyph_positions):
        miss+=i.codepoint==0; f.load_glyph(i.codepoint,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING); m=f.glyph.bitmap
        if m.rows:
            a=np.array(m.buffer,np.uint8).reshape(m.rows,m.pitch)[:,:m.width]; X=int(x+q.x_offset*k)+f.glyph.bitmap_left; Y=int(px*1.1-q.y_offset*k)-f.glyph.bitmap_top
            y0,x0=max(0,Y),max(0,X); y1,x1=min(im.shape[0],Y+m.rows),min(W,X+m.width)
            if x1>x0 and y1>y0: im[y0:y1,x0:x1]=np.minimum(im[y0:y1,x0:x1],255-a[y0-Y:y1-Y,x0-X:x1-X])
        x+=q.x_advance*k
    return im
for fam in('Wodewose','Ringmend'):
    R=[]
    for t in T:
        for d in(O,N): R.append(line(d+fam+'-Color.ttf',t,52,1500)); 
        R.append(np.full((3,1500),120,np.uint8))
    cv2.imwrite(f'/tmp/ba_{fam}.png',np.vstack(R))
