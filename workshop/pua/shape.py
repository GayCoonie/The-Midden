"""shape.py FONT OUT.png [-s SIZE] [-w WIDTH] [-f feat,feat] LINE... - sets lines of text with HarfBuzz and draws them. '#label' at the start of a line prints a small label. A line may name its own features: {ss01,ss02}text"""
import sys,re,uharfbuzz as hb,cairocffi as cairo
def setup(p): b=hb.Blob.from_file_path(p); f=hb.Font(hb.Face(b)); return f
def line(font,t,feats={},lang=None):
    b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(font,b,feats); return b
def draw(cr,font,b,x,y,s,cache={}):
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        k=(id(font),i.codepoint)
        if k not in cache:
            L=[]; f=hb.DrawFuncs(); f.set_move_to_func(lambda a,b,d:d.append(('m',a,b))); f.set_line_to_func(lambda a,b,d:d.append(('l',a,b)))
            f.set_quadratic_to_func(lambda c,e,a,b,d:d.append(('q',c,e,a,b))); f.set_cubic_to_func(lambda c,e,g,h,a,b,d:d.append(('c',c,e,g,h,a,b))); f.set_close_path_func(lambda d:d.append(('z',))); font.draw_glyph(i.codepoint,f,L); cache[k]=L
        X=x+p.x_offset*s; Y=y-p.y_offset*s; u=lambda a,b:(X+a*s,Y-b*s); cur=(0,0)
        for q in cache[k]:
            if q[0]=='m': cr.move_to(*u(q[1],q[2])); cur=q[1:]
            elif q[0]=='l': cr.line_to(*u(q[1],q[2])); cur=q[1:]
            elif q[0]=='q': c=(q[1],q[2]); e=(q[3],q[4]); a=[cur[j]+2/3*(c[j]-cur[j]) for j in(0,1)]; d=[e[j]+2/3*(c[j]-e[j]) for j in(0,1)]; cr.curve_to(*u(*a),*u(*d),*u(*e)); cur=e
            elif q[0]=='c': cr.curve_to(*u(q[1],q[2]),*u(q[3],q[4]),*u(q[5],q[6])); cur=q[5:]
            else: cr.close_path()
        cr.set_fill_rule(cairo.FILL_RULE_WINDING); cr.fill(); x+=p.x_advance*s; y-=p.y_advance*s
    return x
def sheet(fonts,out,lines,size=60,width=1900,feats={},lead=1.6):
    if not isinstance(fonts,list): fonts=[fonts]
    F=[setup(f) for f in fonts]; up=F[0].face.upem; s=size/up; h=int(size*lead); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,width,h*len(lines)*len(F)+30); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint(); y=h*.72; miss={}
    for t in lines:
        lab=''; fe=dict(feats); m=re.match(r'#([^ ]*) ?(.*)',t)
        if m: lab,t=m.groups()
        m=re.match(r'\{([^}]*)\}(.*)',t)
        if m: fe.update({k:True for k in m[1].split(',')}); t=m[2]
        for f in F:
            x=20
            if lab: cr.set_source_rgb(.5,.5,.5); cr.select_font_face('DejaVu Sans'); cr.set_font_size(13); cr.move_to(4,y-size*.95); cr.show_text(lab)
            cr.set_source_rgb(0,0,0); b=line(f,t,fe); n=[t[i.cluster] for i in b.glyph_infos if i.codepoint==0]
            if n: miss.setdefault(lab or t[:9],set()).update(n)
            e=draw(cr,f,b,x,y,s); y+=h
            if e>width: print('too wide',lab or t[:12],int(e))
    sf.write_to_png(out); print('missing',miss)
if __name__=='__main__':
    a=sys.argv[1:]; o={'-s':60,'-w':1900,'-f':''}
    while any(x in o for x in a): i=next(i for i,x in enumerate(a) if x in o); o[a[i]]=a[i+1]; del a[i:i+2]
    sheet(a[0].split(','),a[1],a[2:],int(o['-s']),int(o['-w']),{k:True for k in o['-f'].split(',') if k})
