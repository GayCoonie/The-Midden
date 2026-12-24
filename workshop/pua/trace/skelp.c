// skel.c -- finds the pen path hidden inside a filled glyph.
// Reads SKB glyphs made of filled polygons (kind 2) and/or capsules (kind 4), writes SKB glyphs made of
// centre-line strokes with a relative width at every point, dots, and solid shapes where a shape really is solid.
// Build: gcc -O3 -march=native -ffast-math -o skel skel.c -lm
// Usage: skel in.skb out.skb [RREF=45] [CELL=3.5] [BLOB=95] [SM=0.5]
// Glyph header field `hs` carries a per-glyph reference stroke radius when > 1.5, otherwise RREF is used.
// gflags: 2 = symbol (keep small solids as shapes, not dots), 4 = never make solids, 8 = Unifont style bitmap input
// Licence: OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0, see LICENSING.md in the repository
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef struct { float x,y,w; } Pt;
typedef struct { uint8_t kind,st,en,fl; int n; Pt*p; float ang; } Stroke;
static float RREF=45,CELL=3.5f,BLOB=95,SM=0.5f,EXT=0.62f,PRUNE=1.45f,TIP=0;
static int W,H; static float C,OX,OY; static uint8_t*B; static float*D; static size_t CAP=0; static int*Q1,*Q2; static uint8_t*V; static int*LAB;
static float seg2(float px,float py,float ax,float ay,float bx,float by){ float dx=bx-ax,dy=by-ay; float l=dx*dx+dy*dy; float t=l>1e-9f?((px-ax)*dx+(py-ay)*dy)/l:0; t=t<0?0:(t>1?1:t); float ex=px-ax-t*dx,ey=py-ay-t*dy; return ex*ex+ey*ey; }
static void edt(const uint8_t*b,float*d,int inv){ // distance (cells) from every pixel with b!=inv?.. to nearest pixel where (b?1:0)==inv
  int n=W>H?W:H; float*f=malloc(4*n),*z=malloc(4*(n+1)),*g=malloc(4*n); int*v=malloc(4*n); const float INF=1e12f;
  for(int x=0;x<W;x++){ for(int y=0;y<H;y++) f[y]=((b[(size_t)y*W+x]?1:0)==inv)?0:INF; int k=0; v[0]=0; z[0]=-1e20f; z[1]=1e20f; for(int q=1;q<H;q++){ float s; for(;;){ int r=v[k]; s=((f[q]+(float)q*q)-(f[r]+(float)r*r))/(2.f*q-2.f*r); if(s<=z[k]&&k>0) k--; else break; } if(s<=z[k]&&k==0){ v[0]=q; z[0]=-1e20f; z[1]=1e20f; } else { k++; v[k]=q; z[k]=s; z[k+1]=1e20f; } } k=0; for(int q=0;q<H;q++){ while(z[k+1]<q) k++; float e=q-v[k]; g[q]=e*e+f[v[k]]; } for(int y=0;y<H;y++) d[(size_t)y*W+x]=g[y]; }
  for(int y=0;y<H;y++){ float*r0=d+(size_t)y*W; for(int x=0;x<W;x++) f[x]=r0[x]; int k=0; v[0]=0; z[0]=-1e20f; z[1]=1e20f; for(int q=1;q<W;q++){ float s; for(;;){ int r=v[k]; s=((f[q]+(float)q*q)-(f[r]+(float)r*r))/(2.f*q-2.f*r); if(s<=z[k]&&k>0) k--; else break; } if(s<=z[k]&&k==0){ v[0]=q; z[0]=-1e20f; z[1]=1e20f; } else { k++; v[k]=q; z[k]=s; z[k+1]=1e20f; } } k=0; for(int q=0;q<W;q++){ while(z[k+1]<q) k++; float e=q-v[k]; g[q]=e*e+f[v[k]]; } for(int x=0;x<W;x++) r0[x]=sqrtf(g[x]); }
  free(f);free(z);free(g);free(v); }
static const int NXO[8]={1,1,0,-1,-1,-1,0,1},NYO[8]={0,1,1,1,0,-1,-1,-1};
static inline int nbv(int p,int k){ return B[p+NXO[k]+NYO[k]*W]?1:0; }
static int simple(int p){ int x[8]; int s=0; for(int k=0;k<8;k++){ x[k]=!nbv(p,k); s+=!x[k]; } if(s<2) return 0; int n=0; for(int k=0;k<8;k+=2) n+=x[k]-x[k]*x[(k+1)&7]*x[(k+2)&7]; return n==1; }
static int cnt(int p){ int s=0; for(int k=0;k<8;k++) s+=nbv(p,k); return s; }
static float SLOPE=0.54f; static uint8_t*AN=0; static size_t ANC=0;
static void thin(void){ // ridge anchors first, homotopic thinning in order of depth, then a gentle four-way tidy
  size_t N=(size_t)W*H; if(N>ANC){ANC=N*5/4;AN=realloc(AN,ANC);} memset(AN,0,N);
  static const int RX[24]={1,1,0,-1,-1,-1,0,1, 2,2,1,0,-1,-2,-2,-2,-1,0,1,2, 3,0,-3,0}, RY[24]={0,1,1,1,0,-1,-1,-1, 0,1,2,2,2,1,0,-1,-2,-2,-2,-1, 0,3,0,-3}; float inv[24]; int off[24]; for(int k=0;k<24;k++){ inv[k]=1/hypotf(RX[k],RY[k]); off[k]=RX[k]+RY[k]*W; }
  for(int y=3;y<H-3;y++)for(int x=3;x<W-3;x++){ int p=y*W+x; if(!B[p]||D[p]<1.5f) continue; float d=D[p]; int ok=1; for(int k=0;k<24;k++) if((D[p+off[k]]-d)*inv[k]>=SLOPE){ ok=0; break; } AN[p]=ok; }
  int NB=1024; int*head=malloc(4*NB); for(int i=0;i<NB;i++) head[i]=-1; int*nx=Q1; for(size_t p=0;p<N;p++) if(B[p]){ int k=(int)(D[p]*5); if(k>=NB)k=NB-1; nx[p]=head[k]; head[k]=(int)p; V[p]=1; }
  for(int k=0;k<NB;k++){ while(head[k]>=0){ int p=head[k]; head[k]=nx[p]; V[p]=0; if(!B[p]||AN[p]||(!simple(p)&&cnt(p)!=1)) continue; B[p]=0; for(int q=0;q<8;q++){ int r=p+NXO[q]+NYO[q]*W; if(B[r]&&!V[r]){ int kk=(int)(D[r]*5); if(kk>=NB)kk=NB-1; if(kk<=k){ nx[r]=head[k]; head[k]=r; V[r]=1; } } } } } free(head);
  int d4[4]={-W,W,1,-1}; for(int it=0;it<60;it++){ int ch=0; for(int d=0;d<4;d++){ int n=0; for(int y=1;y<H-1;y++){ int o=y*W; for(int x=1;x<W-1;x++) if(B[o+x]&&!B[o+x+d4[d]]) Q1[n++]=o+x; } for(int i=0;i<n;i++){ int p=Q1[i]; if(simple(p)){ B[p]=0; ch++; } } } if(!ch) break; } }
typedef struct { float x,y,r; } P3;
typedef struct { int a,b; P3*p; int n,cap; int dead; float len; int next[2]; int nend[2]; } Edge; // p runs a->b, node centres excluded
typedef struct { float x,y,r; int deg; int dead; } Node;
static Edge*E; static int EN,EC; static Node*Nd; static int NN,NCp;
static int addnode(float x,float y,float r){ if(NN>=NCp){NCp=NCp*2+256;Nd=realloc(Nd,sizeof(Node)*NCp);} Nd[NN].x=x;Nd[NN].y=y;Nd[NN].r=r;Nd[NN].deg=0;Nd[NN].dead=0; return NN++; }
static Edge*addedge(int a,int b){ if(EN>=EC){EC=EC*2+256;E=realloc(E,sizeof(Edge)*EC);} Edge*e=&E[EN++]; memset(e,0,sizeof(*e)); e->a=a;e->b=b; return e; }
static void push(Edge*e,float x,float y,float r){ if(e->n>=e->cap){e->cap=e->cap*2+32;e->p=realloc(e->p,sizeof(P3)*e->cap);} e->p[e->n].x=x;e->p[e->n].y=y;e->p[e->n].r=r;e->n++; }
static float elen(Edge*e){ float l=0; float x,y; if(e->a>=0){x=Nd[e->a].x;y=Nd[e->a].y;}else{x=e->p[0].x;y=e->p[0].y;} for(int i=0;i<e->n;i++){ l+=hypotf(e->p[i].x-x,e->p[i].y-y); x=e->p[i].x;y=e->p[i].y; } if(e->b>=0) l+=hypotf(Nd[e->b].x-x,Nd[e->b].y-y); return l; }
static void degs(void){ for(int i=0;i<NN;i++) Nd[i].deg=0; for(int i=0;i<EN;i++) if(!E[i].dead){ if(E[i].a>=0)Nd[E[i].a].deg++; if(E[i].b>=0)Nd[E[i].b].deg++; } }
static void graph(void){ size_t N=(size_t)W*H; EN=NN=0; for(size_t p=0;p<N;p++){ LAB[p]=-1; V[p]=0; }
  // junction clusters, end points
  for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){ int p=y*W+x; if(!B[p]||LAB[p]>=0) continue; int c=cnt(p); if(c==2) continue; if(c<=1){ LAB[p]=addnode(x,y,D[p]); continue; } int id=addnode(0,0,0); int t=0,h=0; Q2[t++]=p; LAB[p]=id; float sx=0,sy=0,mr=0; while(h<t){ int q=Q2[h++]; sx+=q%W; sy+=q/W; if(D[q]>mr)mr=D[q]; for(int k=0;k<8;k++){ int r=q+NXO[k]+NYO[k]*W; if(B[r]&&LAB[r]<0&&cnt(r)>=3){ LAB[r]=id; Q2[t++]=r; } } } Nd[id].x=sx/t; Nd[id].y=sy/t; Nd[id].r=mr; }
  // edges
  for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){ int p=y*W+x; if(!B[p]||LAB[p]<0) continue; for(int k=0;k<8;k++){ int q=p+NXO[k]+NYO[k]*W; if(!B[q]) continue; if(LAB[q]>=0){ if(LAB[q]!=LAB[p]&&p<q){ int dup=0; for(int i=EN-1;i>=0&&i>EN-12;i--) if(E[i].n==0&&((E[i].a==LAB[p]&&E[i].b==LAB[q])||(E[i].b==LAB[p]&&E[i].a==LAB[q]))) dup=1; if(!dup) addedge(LAB[p],LAB[q]); } continue; } if(V[q]) continue;
      // a path pixel touching two pixels of the same cluster would start twice; V guards it
      Edge*e=addedge(LAB[p],-1); int prev=p,cur=q; for(;;){ V[cur]=1; push(e,cur%W,cur/W,D[cur]); int nxt=-1,node=-1; for(int m=0;m<8;m++){ int r=cur+NXO[m]+NYO[m]*W; if(!B[r]||r==prev) continue; if(LAB[r]>=0){ if(LAB[r]!=LAB[p]||e->n>2) node=LAB[r]; } else if(!V[r]) nxt=r; } if(node>=0&&(nxt<0||1)){ e->b=node; break; } if(nxt<0){ // dead end beside its own start
            e->b=addnode(cur%W,cur/W,D[cur]); break; } prev=cur; cur=nxt; } } }
  // pure loops
  for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){ int p=y*W+x; if(!B[p]||LAB[p]>=0||V[p]) continue; Edge*e=addedge(-1,-1); int cur=p; for(;;){ V[cur]=1; push(e,cur%W,cur/W,D[cur]); int nxt=-1; for(int m=0;m<8;m++){ int r=cur+NXO[m]+NYO[m]*W; if(B[r]&&!V[r]&&LAB[r]<0){ nxt=r; if(!(m&1)) break; } } if(nxt<0) break; cur=nxt; } } }
static void rev(Edge*e){ for(int i=0,j=e->n-1;i<j;i++,j--){ P3 t=e->p[i];e->p[i]=e->p[j];e->p[j]=t; } int t=e->a;e->a=e->b;e->b=t; }
static void prune(float rr){ for(int it=0;it<12;it++){ degs(); int ch=0; for(int n=0;n<NN;n++){ if(Nd[n].deg<3) continue; int cand[16],k=0,tot=0; int longest=-1; float ll=0; for(int i=0;i<EN&&k<16;i++){ Edge*e=&E[i]; if(e->dead) continue; if(e->a!=n&&e->b!=n) continue; tot++; int o=e->a==n?e->b:e->a; if(o==n||o<0||Nd[o].deg!=1) continue; float L=elen(e); float rj=Nd[n].r; float ref=rj>rr?rj:rr; int kill=L<PRUNE*ref&&(!TIP||Nd[o].r<TIP*rr||L<0.3f*ref); if(TIP&&!kill&&L<PRUNE*ref) continue; if(!kill&&L<3.3f*ref&&e->n>5){ int i3=(int)(e->n*0.3f),i7=(int)(e->n*0.72f); float a3,a7; if(e->a==n){a3=e->p[i3].r;a7=e->p[i7].r;} else {a3=e->p[e->n-1-i3].r;a7=e->p[e->n-1-i7].r;} if(a7<a3*0.62f) kill=1; } if(kill){ cand[k++]=i; if(L>ll){ll=L;longest=i;} } }
      if(!k) continue; if(k==tot){ // a blob or a very short dash: keep the two longest if the thing is elongated
        // find two longest
        int a=-1,b=-1; for(int q=0;q<k;q++){ if(a<0||elen(&E[cand[q]])>elen(&E[cand[a]])) a=q; } for(int q=0;q<k;q++) if(q!=a&&(b<0||elen(&E[cand[q]])>elen(&E[cand[b]]))) b=q; for(int q=0;q<k;q++) if(q!=a&&q!=b){ E[cand[q]].dead=1; ch=1; } } else for(int q=0;q<k;q++){ E[cand[q]].dead=1; ch=1; } (void)longest; }
    degs();
    // stitch degree-2 nodes
    for(int n=0;n<NN;n++){ if(Nd[n].deg!=2) continue; int f=-1,g=-1; for(int i=0;i<EN;i++){ if(E[i].dead) continue; if(E[i].a==n||E[i].b==n){ if(f<0) f=i; else g=i; if(E[i].a==n&&E[i].b==n) g=i; } } if(f<0||g<0) continue; if(f==g){ // loop back on itself
          Edge*e=&E[f]; push(e,Nd[n].x,Nd[n].y,Nd[n].r); e->a=e->b=-1; Nd[n].deg=0; continue; } if(E[f].a==n) rev(&E[f]); if(E[g].b==n) rev(&E[g]); push(&E[f],Nd[n].x,Nd[n].y,Nd[n].r); for(int i=0;i<E[g].n;i++) push(&E[f],E[g].p[i].x,E[g].p[i].y,E[g].p[i].r); E[f].b=E[g].b; E[g].dead=1; ch=1; degs(); }
    if(!ch) break; }
  // merge twin junctions (an X read as two Ys)
  for(int it=0;it<3;it++){ degs(); int ch=0; for(int i=0;i<EN;i++){ Edge*e=&E[i]; if(e->dead||e->a<0||e->b<0||e->a==e->b) continue; if(Nd[e->a].deg<3||Nd[e->b].deg<3) continue; float r=(Nd[e->a].r+Nd[e->b].r)*0.5f; if(r<rr*0.6f)r=rr*0.6f; if(elen(e)<r*0.95f){ int a=e->a,b=e->b; Nd[a].x=(Nd[a].x+Nd[b].x)*0.5f; Nd[a].y=(Nd[a].y+Nd[b].y)*0.5f; if(Nd[b].r>Nd[a].r)Nd[a].r=Nd[b].r; e->dead=1; for(int q=0;q<EN;q++) if(!E[q].dead){ if(E[q].a==b)E[q].a=a; if(E[q].b==b)E[q].b=a; } degs(); ch=1; } } if(!ch) break; } }
static void dirat(Edge*e,int end,float reach,float*dx,float*dy){ // direction leaving the node at this end
  int n=end?e->b:e->a; float x=Nd[n].x,y=Nd[n].y; float bx=x,by=y; if(!end){ for(int i=0;i<e->n;i++){ bx=e->p[i].x;by=e->p[i].y; if(hypotf(bx-x,by-y)>=reach) break; } if((e->n==0||hypotf(bx-x,by-y)<reach)&&e->b>=0){bx=Nd[e->b].x;by=Nd[e->b].y;} } else { for(int i=e->n-1;i>=0;i--){ bx=e->p[i].x;by=e->p[i].y; if(hypotf(bx-x,by-y)>=reach) break; } if((e->n==0||hypotf(bx-x,by-y)<reach)&&e->a>=0){bx=Nd[e->a].x;by=Nd[e->a].y;} } float l=hypotf(bx-x,by-y); if(l<1e-6f){*dx=1;*dy=0;}else{*dx=(bx-x)/l;*dy=(by-y)/l;} }
static void pairup(float rr){ for(int i=0;i<EN;i++){E[i].next[0]=E[i].next[1]=-1;} for(int n=0;n<NN;n++){ int ei[24],en[24],k=0; for(int i=0;i<EN&&k<24;i++){ if(E[i].dead) continue; if(E[i].a==n){ei[k]=i;en[k++]=0;} if(E[i].b==n&&k<24){ei[k]=i;en[k++]=1;} } if(k<2) continue; float dx[24],dy[24]; float R=Nd[n].r>rr?Nd[n].r:rr; for(int q=0;q<k;q++) dirat(&E[ei[q]],en[q],R*2.1f,&dx[q],&dy[q]); int used[24]={0}; for(;;){ float best=-0.70f; int ba=-1,bb=-1; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){ if(used[a]||used[b]||(ei[a]==ei[b])) continue; float d=dx[a]*dx[b]+dy[a]*dy[b]; if(d<best){best=d;ba=a;bb=b;} } if(ba<0) break; used[ba]=used[bb]=1; E[ei[ba]].next[en[ba]]=ei[bb]; E[ei[ba]].nend[en[ba]]=en[bb]; E[ei[bb]].next[en[bb]]=ei[ba]; E[ei[bb]].nend[en[bb]]=en[ba]; } } }
// ---- output
static FILE*fo; typedef struct { char*d; size_t n,cap; int ns; } Buf; static Buf OB;
static void bput(const void*p,size_t n){ if(OB.n+n>OB.cap){OB.cap=(OB.n+n)*2+4096;OB.d=realloc(OB.d,OB.cap);} memcpy(OB.d+OB.n,p,n); OB.n+=n; }
static void putstroke(int kind,int st,int en,int fl,Pt*p,int n){ uint8_t h[4]={kind,st,en,fl}; if(n>65000)n=65000; uint16_t m=n; float a=999; bput(h,4); bput(&m,2); bput(&a,4); bput(p,sizeof(Pt)*n); OB.ns++; }
static int rdp(Pt*p,uint8_t*k,int a,int b,float eps){ if(b-a<2) return 0; float md=0;int mi=a; for(int i=a+1;i<b;i++){ float d=seg2(p[i].x,p[i].y,p[a].x,p[a].y,p[b].x,p[b].y); if(d>md){md=d;mi=i;} } if(md>eps*eps){ k[mi]=1; rdp(p,k,a,mi,eps); rdp(p,k,mi,b,eps);} return 0; }
static float ADV; static float*COREd; static float opR; static int hasop;
static int inked(float x,float y){ int i=(int)lrintf((x-OX)/C),j=(int)lrintf((y-OY)/C); if(i<0||j<0||i>=W||j>=H) return 0; return LAB[(size_t)j*W+i]==-7; }
static uint8_t*B0;
static int ink0(float x,float y){ int i=(int)lrintf((x-OX)/C),j=(int)lrintf((y-OY)/C); if(i<0||j<0||i>=W||j>=H) return 0; return B0[(size_t)j*W+i]; }
static void outpath(P3*q,int n,int closed,int freeA,int freeB,float rr,int gf){ // q in cells
  if(n<1) return; Pt*p=malloc(sizeof(Pt)*(n+4)); int m=0; for(int i=0;i<n;i++){ p[m].x=OX+q[i].x*C; p[m].y=OY+q[i].y*C; p[m].w=q[i].r*C/rr; m++; }
  // smooth along the path
  float sg=SM*rr/C; if(gf&8) sg=0.95f*rr/C; int hw=(int)(sg*2.5f)+1; if(hw>m/2) hw=m/2; if(m>4&&hw>=1){ Pt*o=malloc(sizeof(Pt)*m); for(int i=0;i<m;i++){ float sx=0,sy=0,sw=0,wt=0,ww=0; int lim=hw; if(!closed){ int e=i<m-1-i?i:m-1-i; if(e<lim) lim=e; } for(int d=-hw;d<=hw;d++){ int j=i+d; if(closed) j=((j%m)+m)%m; else if(j<0||j>=m) continue; float g=expf(-0.5f*d*d/(sg*sg+1e-3f)); if(abs(d)<=lim){ sx+=p[j].x*g; sy+=p[j].y*g; wt+=g; } sw+=p[j].w*g; ww+=g; } o[i].x=sx/wt; o[i].y=sy/wt; o[i].w=sw/ww; } memcpy(p,o,sizeof(Pt)*m); free(o); }
  float L=0; for(int i=0;i+1<m;i++) L+=hypotf(p[i+1].x-p[i].x,p[i+1].y-p[i].y); float wm=0; for(int i=0;i<m;i++) wm+=p[i].w; wm/=m; float rmean=wm*rr;
  int fl=closed?1:0;
  if(!closed&&freeA&&freeB&&L<rmean*0.95f){ // a dot
    Pt d; d.x=d.y=0; for(int i=0;i<m;i++){d.x+=p[i].x;d.y+=p[i].y;} d.x/=m;d.y/=m; d.w=rmean+L*0.30f; putstroke(1,0,0,0,&d,1); free(p); return; }
  int consA=0,consB=0;
  if(!closed&&m>6){ // corner whiskers: cut an end back to where the pen was still at full width
    float*tmp=malloc(4*m); for(int i=0;i<m;i++) tmp[i]=p[i].w; for(int a=1;a<m;a++){ float t=tmp[a]; int b=a-1; if(m>400) break; while(b>=0&&tmp[b]>t){tmp[b+1]=tmp[b];b--;} tmp[b+1]=t; } float med=m>400?wm:tmp[m/2]; free(tmp); int lo=0,hi=m-1; if(freeA){ float d=0; for(int i=0;i<m/2;i++){ if(i) d+=hypotf(p[i].x-p[i-1].x,p[i].y-p[i-1].y); if(d>2.0f*med*rr) break; if(p[i].w>=0.86f*med){ lo=i; break; } lo=i; } if(p[lo].w<0.86f*med) lo=0; } if(freeB){ float d=0; for(int i=m-1;i>m/2;i--){ if(i<m-1) d+=hypotf(p[i].x-p[i+1].x,p[i].y-p[i+1].y); if(d>2.0f*med*rr) break; if(p[i].w>=0.86f*med){ hi=i; break; } hi=i; } if(p[hi].w<0.86f*med) hi=m-1; } if(hi-lo>4){ m=hi-lo+1; memmove(p,p+lo,sizeof(Pt)*m); } }
  if(!closed){ for(int z=0;z<2;z++){ int fr=z?freeB:freeA; if(!fr) continue; int e=z?m-1:0; int bk=(int)(1.3f*rr/C); int f=z?(m-1-bk<0?0:m-1-bk):(bk>m-1?m-1:bk); float dx=p[e].x-p[f].x,dy=p[e].y-p[f].y,l=hypotf(dx,dy); if(l<1e-3f){dx=1;dy=0;l=1;} dx/=l;dy/=l; float r=p[e].w*rr; // does the drawing run off the glyph edge here?
        int edge=0; if(!(gf&2)&&fabsf(dx)>0.55f){ if(dx<0&&p[e].x<r*1.7f+6&&p[e].x>-r*1.2f-6){ for(int s=-2;s<=2;s++) if(ink0(0.5f*C,p[e].y+s*r*0.4f)) edge=1; if(edge){ dy=dy/fabsf(dx); dx=-1; float t=p[e].x+4; p[e].x=-4; p[e].y+=dy*t*0.4f; } } else if(dx>0&&p[e].x>ADV-r*1.7f-6&&p[e].x<ADV+r*1.2f+6){ for(int s=-2;s<=2;s++) if(ink0(ADV-0.5f*C,p[e].y+s*r*0.4f)) edge=1; if(edge){ dy=dy/fabsf(dx); float t=ADV+4-p[e].x; p[e].x=ADV+4; p[e].y+=dy*t*0.4f; } } }
        if(edge){ if(z)consB=1; else consA=1; } else { p[e].x+=dx*r*EXT; p[e].y+=dy*r*EXT; } } }
  // root at the joint or top left, tip at the free end
  int flip=0; if(!closed){ if(freeA&&!freeB) flip=1; else if(freeA==freeB){ float dx=p[m-1].x-p[0].x,dy=p[m-1].y-p[0].y; if(fabsf(dx)>fabsf(dy)*0.85f) flip=dx<0; else flip=dy>0; } }
  if(flip){ for(int i=0,j=m-1;i<j;i++,j--){Pt t=p[i];p[i]=p[j];p[j]=t;} int t=consA;consA=consB;consB=t; } if(consA)fl|=2; if(consB)fl|=4;
  // thin out
  uint8_t*k=calloc(m,1); k[0]=k[m-1]=1; float acc=0; rdp(p,k,0,m-1,C*0.32f); if(closed&&m>8){ k[m/3]=k[2*m/3]=1; rdp(p,k,0,m/3,C*0.32f); rdp(p,k,m/3,2*m/3,C*0.32f); rdp(p,k,2*m/3,m-1,C*0.32f);} for(int i=1;i<m;i++){ acc+=hypotf(p[i].x-p[i-1].x,p[i].y-p[i-1].y); if(k[i]) acc=0; else if(acc>26){k[i]=1;acc=0;} } int o=0; for(int i=0;i<m;i++) if(k[i]) p[o++]=p[i]; free(k); putstroke(0,0,0,fl,p,o); free(p); }
static void emitcut(P3*q,int n,int closed,int fa,int fb,float rr,int gf){ // drop the parts that lie inside solids
  if(!hasop){ outpath(q,n,closed,fa,fb,rr,gf); return; } int i=0; int any=0; for(int j=0;j<n;j++){ int c=(int)lrintf(q[j].y)*W+(int)lrintf(q[j].x); if(COREd[c]<=opR) any=1; } if(!any){ outpath(q,n,closed,fa,fb,rr,gf); return; } while(i<n){ while(i<n){ int c=(int)lrintf(q[i].y)*W+(int)lrintf(q[i].x); if(COREd[c]>opR) break; i++; } int s=i; while(i<n){ int c=(int)lrintf(q[i].y)*W+(int)lrintf(q[i].x); if(COREd[c]<=opR) break; i++; } if(i-s>(int)(0.8f*rr/C)){ int s0=s>4?s-4:0,e0=i+4<n?i+4:n; outpath(q+s0,e0-s0,0,s==0?fa:0,i==n?fb:0,rr,gf); } } }
static void solid(uint8_t*m,int first){ // trace a mask into polygons (kind 2)
  size_t N=(size_t)W*H; int32_t*nx=malloc(8*N); for(size_t i=0;i<2*N;i++) nx[i]=-1; int*to=malloc(4*2*N>4?4*2*N:4); int tn=0; for(int j=0;j+1<H;j++)for(int i=0;i+1<W;i++){ size_t c=(size_t)j*W+i; int k=(m[c]?1:0)|(m[c+1]?2:0)|(m[c+W+1]?4:0)|(m[c+W]?8:0); if(k==0||k==15) continue; int Bt=(int)(c*2),T=(int)((c+W)*2),Lf=(int)(c*2+1),R=(int)((c+1)*2+1); int s[2],e[2],n=1; switch(k){case 1:s[0]=Lf;e[0]=Bt;break;case 2:s[0]=Bt;e[0]=R;break;case 3:s[0]=Lf;e[0]=R;break;case 4:s[0]=R;e[0]=T;break;case 6:s[0]=Bt;e[0]=T;break;case 7:s[0]=Lf;e[0]=T;break;case 8:s[0]=T;e[0]=Lf;break;case 9:s[0]=T;e[0]=Bt;break;case 11:s[0]=T;e[0]=R;break;case 12:s[0]=R;e[0]=Lf;break;case 13:s[0]=R;e[0]=Bt;break;case 14:s[0]=Bt;e[0]=Lf;break;case 5:n=2;s[0]=Lf;e[0]=Bt;s[1]=R;e[1]=T;break;default:n=2;s[0]=Bt;e[0]=R;s[1]=T;e[1]=Lf;} for(int q=0;q<n;q++){nx[s[q]]=e[q];to[tn++]=s[q];} }
  for(int q=0;q<tn;q++){ int st=to[q]; if(nx[st]<0) continue; Pt*p=0; int n=0,cap=0; int e=st; while(nx[e]>=0){ int z=nx[e]; nx[e]=-1; if(n>=cap){cap=cap*2+64;p=realloc(p,sizeof(Pt)*cap);} int c=e>>1; float x=c%W,y=c/W; if(e&1) y+=0.5f; else x+=0.5f; p[n].x=OX+x*C;p[n].y=OY+y*C;p[n].w=1;n++; e=z; if(e==st) break; } if(n>=8){ // relax the pixel stairs, then thin
      Pt*o=malloc(sizeof(Pt)*(n+1)); for(int it=0;it<3;it++){ for(int i=0;i<n;i++){ Pt a=p[(i-1+n)%n],b=p[i],c=p[(i+1)%n]; o[i].x=(a.x+2*b.x+c.x)/4; o[i].y=(a.y+2*b.y+c.y)/4; o[i].w=1; } memcpy(p,o,sizeof(Pt)*n); } uint8_t*k=calloc(n,1); k[0]=k[n/4]=k[n/2]=k[3*n/4]=1; rdp(p,k,0,n/4,C*0.45f); rdp(p,k,n/4,n/2,C*0.45f); rdp(p,k,n/2,3*n/4,C*0.45f); rdp(p,k,3*n/4,n-1,C*0.45f); k[n-1]=1; int m2=0; for(int i=0;i<n;i++) if(k[i]) o[m2++]=p[i]; double ar=0; for(int i=0;i<m2;i++) ar+=o[i].x*o[(i+1)%m2].y-o[(i+1)%m2].x*o[i].y; if(fabs(ar)*0.5>60) { putstroke(2,0,0,first?32:0,o,m2); first=0; } free(o);free(k);} free(p); }
  free(nx);free(to); }
int main(int c,char**v){ for(int i=3;i<c;i++){ char*e=strchr(v[i],'='); if(!e) continue; float f=atof(e+1); if(!strncmp(v[i],"RREF=",5))RREF=f; else if(!strncmp(v[i],"TIP=",4))TIP=f; else if(!strncmp(v[i],"CELL=",5))CELL=f; else if(!strncmp(v[i],"BLOB=",5))BLOB=f; else if(!strncmp(v[i],"SM=",3))SM=f; else if(!strncmp(v[i],"EXT=",4))EXT=f; else if(!strncmp(v[i],"PRUNE=",6))PRUNE=f; else if(!strncmp(v[i],"SLOPE=",6))SLOPE=f; }
  FILE*fi=fopen(v[1],"rb"); fo=fopen(v[2],"wb"); if(!fi||!fo) return 1; char mg[4]; uint32_t cntg; if(fread(mg,1,4,fi)!=4||fread(&cntg,4,1,fi)!=1) return 1; fwrite("SKB1",1,4,fo); fwrite(&cntg,4,1,fo); Stroke*st=0; int sc=0;
  for(uint32_t g=0;g<cntg;g++){ uint32_t key,seed; float hs,adv; uint16_t gf,ns; if(fread(&key,4,1,fi)!=1) break; if(fread(&seed,4,1,fi)!=1||fread(&hs,4,1,fi)!=1||fread(&adv,4,1,fi)!=1||fread(&gf,2,1,fi)!=1||fread(&ns,2,1,fi)!=1) break; if(ns+1>sc){ st=realloc(st,sizeof(Stroke)*(ns*2+8)); for(int i=sc;i<ns*2+8;i++) st[i].p=0; sc=ns*2+8; }
    float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; for(int i=0;i<ns;i++){ uint8_t h[4]; uint16_t n; float a; if(fread(h,1,4,fi)!=4||fread(&n,2,1,fi)!=1||fread(&a,4,1,fi)!=1) return 5; st[i].kind=h[0]; st[i].n=n; st[i].p=realloc(st[i].p,sizeof(Pt)*(n+2)); if(fread(st[i].p,sizeof(Pt),n,fi)!=n) return 5; for(int q=0;q<n;q++){ Pt*p=&st[i].p[q]; float e=h[0]==4?p->w:0; if(p->x-e<x0)x0=p->x-e; if(p->x+e>x1)x1=p->x+e; if(p->y-e<y0)y0=p->y-e; if(p->y+e>y1)y1=p->y+e; } }
    float rr=hs>1.5f?hs:RREF; ADV=adv; OB.n=0; OB.ns=0; float one=1.0f; uint16_t zf=0;
    if(ns&&x1>x0){ C=CELL*(rr<30?0.72f:1); if((x1-x0)*(y1-y0)/(C*C)>4e6f) C=sqrtf((x1-x0)*(y1-y0)/4e6f); OX=x0-4*C; OY=y0-4*C; W=(int)((x1-x0)/C)+10; H=(int)((y1-y0)/C)+10; size_t N=(size_t)W*H; if(N>CAP){ CAP=N*5/4+1024; B=realloc(B,CAP);B0=realloc(B0,CAP);V=realloc(V,CAP);memset(V,0,CAP);D=realloc(D,CAP*4);Q1=realloc(Q1,CAP*4);Q2=realloc(Q2,CAP*4);LAB=realloc(LAB,CAP*4);COREd=realloc(COREd,CAP*4); }
      memset(B,0,N); int tot=0; for(int i=0;i<ns;i++) tot+=st[i].n; float*xs=malloc(4*(tot+4)); int*wd=malloc(4*(tot+4));
      for(int j=1;j<H-1;j++){ float y=OY+j*C+0.0131f; int m=0; for(int q=0;q<ns;q++) if(st[q].kind==2){ int n=st[q].n; for(int i=0;i<n;i++){ Pt*a=&st[q].p[i],*b=&st[q].p[(i+1)%n]; if((a->y<=y)!=(b->y<=y)){ float x=a->x+(y-a->y)*(b->x-a->x)/(b->y-a->y); int k=m++; int d=b->y>a->y?1:-1; while(k>0&&xs[k-1]>x){xs[k]=xs[k-1];wd[k]=wd[k-1];k--;} xs[k]=x;wd[k]=d; } } } int wn=0,k=0; for(int i=1;i<W-1;i++){ float x=OX+i*C; while(k<m&&xs[k]<=x){wn+=wd[k];k++;} if(wn) B[(size_t)j*W+i]=1; } } free(xs);free(wd);
      for(int q=0;q<ns;q++) if(st[q].kind==4) for(int i=0;i+1<st[q].n||(i==0&&st[q].n==1);i++){ Pt a=st[q].p[i],b=st[q].n>1?st[q].p[i+1]:a; float r=a.w; int ia=(int)((fminf(a.x,b.x)-r-OX)/C),ib=(int)((fmaxf(a.x,b.x)+r-OX)/C)+1,ja=(int)((fminf(a.y,b.y)-r-OY)/C),jb=(int)((fmaxf(a.y,b.y)+r-OY)/C)+1; if(ia<1)ia=1;if(ja<1)ja=1;if(ib>W-2)ib=W-2;if(jb>H-2)jb=H-2; for(int j=ja;j<=jb;j++)for(int k=ia;k<=ib;k++) if(seg2(OX+k*C,OY+j*C,a.x,a.y,b.x,b.y)<=r*r) B[(size_t)j*W+k]=1; }
      memcpy(B0,B,N); edt(B,D,0); float mx=0; for(size_t i=0;i<N;i++) if(B[i]&&D[i]>mx) mx=D[i];
      hasop=0; float br=(rr>30?BLOB:BLOB*rr/30)/C; if(!(gf&4)&&mx>br){ uint8_t*m=calloc(N,1); for(size_t i=0;i<N;i++) m[i]=B[i]&&D[i]>=br*0.82f; edt(m,COREd,1); opR=br*0.82f; for(size_t i=0;i<N;i++) m[i]=B[i]&&COREd[i]<=opR; solid(m,1); hasop=1; free(m); }
      if((gf&2)&&!hasop){ // symbol fonts: keep compact solid pieces as shapes. label components, test compactness
        for(size_t i=0;i<N;i++) LAB[i]=-1; int id=0; for(size_t s=0;s<N;s++) if(B[s]&&LAB[s]<0){ int t=0,h=0; Q2[t++]=(int)s; LAB[s]=id; float mr=0; while(h<t){ int p=Q2[h++]; if(D[p]>mr)mr=D[p]; for(int k=0;k<8;k++){ int r=p+NXO[k]+NYO[k]*W; if(B[r]&&LAB[r]<0){LAB[r]=id;Q2[t++]=r;} } } float area=t; if(area<mr*mr*5.6f&&mr*C>rr*1.05f){ uint8_t*m=calloc(N,1); for(int i=0;i<t;i++) m[Q2[i]]=1; solid(m,1); for(int i=0;i<t;i++) B[Q2[i]]=0; free(m);} id++; } }
      thin(); graph(); degs(); for(int i=0;i<NN;i++) if(Nd[i].deg==0){ // a round dot thins to one single pixel
        Pt d; d.x=OX+Nd[i].x*C; d.y=OY+Nd[i].y*C; d.w=Nd[i].r*C; if(!hasop||COREd[(size_t)((int)Nd[i].y)*W+(int)Nd[i].x]>opR) putstroke(1,0,0,0,&d,1); }
      prune(rr/C); degs(); pairup(rr/C);
      // walk the chains
      for(int i=0;i<EN;i++) E[i].len=0; for(int pass=0;pass<2;pass++) for(int i=0;i<EN;i++){ Edge*e=&E[i]; if(e->dead||e->len>0) continue; if(e->a<0&&e->b<0){ e->len=1; if(e->n>3) emitcut(e->p,e->n,1,0,0,rr,gf); continue; } int se=-1; if(e->next[0]<0) se=0; else if(e->next[1]<0) se=1; if(se<0&&pass==0) continue; if(se<0) se=0; P3*q=0; int n=0,cap=0;
          #define PUT(X,Y,R) do{ if(n>=cap){cap=cap*2+128;q=realloc(q,sizeof(P3)*cap);} q[n].x=X;q[n].y=Y;q[n].r=R;n++; }while(0)
          int cur=i,en=se; int fa=0,fb=0,closed=0; { int nd=en?e->b:e->a; fa=Nd[nd].deg<=1; PUT(Nd[nd].x,Nd[nd].y,fa?Nd[nd].r:Nd[nd].r); } for(;;){ Edge*f=&E[cur]; f->len=1; if(!en) for(int z=0;z<f->n;z++) PUT(f->p[z].x,f->p[z].y,f->p[z].r); else for(int z=f->n-1;z>=0;z--) PUT(f->p[z].x,f->p[z].y,f->p[z].r); int oe=!en; int nd=oe?f->b:f->a; int nx=f->next[oe]; PUT(Nd[nd].x,Nd[nd].y,Nd[nd].r); if(nx<0||E[nx].len>0){ fb=Nd[nd].deg<=1; if(nx==i&&E[nx].len>0) closed=1; break; } en=f->nend[oe]; cur=nx; }
          if(closed) n--; // node radii are inflated at joints; borrow the neighbours
          for(int z=0;z<n;z++){ int a=z>2?z-3:0,b=z<n-3?z+3:n-1; float m=q[a].r<q[b].r?q[a].r:q[b].r; if(q[z].r>m*1.35f&&n>8) q[z].r=m*1.1f; }
          emitcut(q,n,closed,fa,fb,rr,gf); free(q); }
      for(int i=0;i<EN;i++) free(E[i].p);
    }
    uint16_t on=OB.ns; fwrite(&key,4,1,fo); fwrite(&seed,4,1,fo); fwrite(&one,4,1,fo); fwrite(&adv,4,1,fo); fwrite(&zf,2,1,fo); fwrite(&on,2,1,fo); fwrite(OB.d,1,OB.n,fo); }
  fclose(fo); fclose(fi); return 0; }
