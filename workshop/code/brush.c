// brush.c -- the Critter Brush Engine
// Inks centre-line strokes with one of two modelled brushes and traces the wet ink into TrueType outlines.
//   style W (Wodewose): a flat, splitting nib held at an angle. Swept quads, wobbling edges, dry slits, splinter lifts.
//   style R (Ringmend): a fat round tail. Swelling pressure, flared tufts, ring gaps that a variable axis can mend.
// Build: gcc -O3 -march=native -ffast-math -o brush brush.c -lm
// Usage: brush STYLE in.skb out.oub [name=value ...]
// Licence: OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0, see LICENSING.md in the repository
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

typedef struct { float x,y,w; } Pt;
typedef struct { uint8_t kind,st,en,fl; int n; Pt*p; float ang; } Stroke;
// stroke kinds
enum { K_STROKE=0, K_DOT=1, K_FILL=2, K_CUT=3, K_HAIR=4 };
// stroke flags
enum { F_CLOSED=1, F_CONS=2, F_CONE=4, F_PLAIN=8, F_NOLIM=16, F_NEWGRP=32, F_THIN=64, F_RAW=128 };
// terminal types: 0 auto, 1 blunt, 2 taper, 3 splinter/tuft, 4 round
static float P_H=46, P_R=7.5f, P_ANG=40, P_CELL=4, P_TOL=1.3f, P_RHO=0.34f, P_HMIN=9;
static float P_GAP=0.17f, P_GAPMIN=11, P_GAPMAX=26, P_PITCH=0.74f, P_NMAX=4, P_COVER=0.62f, P_BOW=0.34f, P_TOOTH=0.20f, P_FLARE=0.16f;
static float P_ROUGH=1.0f, P_SLIT=1.0f, P_SPLAT=0.0f, P_MOAT=0, P_AXIS=1, P_BLEED=14, P_FRAC=0, P_BLUR=0, P_TIP=0.42f, P_ROOT=0.70f, P_THORN=0, P_MINA=46, P_NICK=0, P_PCT=0.36f, P_KAP=1.24f, P_NEAR=9, P_WEXP=0.5f, P_WEDGE=0, P_TURN=0;
static char STYLE='W';
static struct {const char*n; float*v;} PARAMS[]={{"H",&P_H},{"R",&P_R},{"ANG",&P_ANG},{"CELL",&P_CELL},{"TOL",&P_TOL},{"RHO",&P_RHO},{"HMIN",&P_HMIN},{"GAP",&P_GAP},{"GAPMIN",&P_GAPMIN},{"GAPMAX",&P_GAPMAX},{"PITCH",&P_PITCH},{"NMAX",&P_NMAX},{"COVER",&P_COVER},{"BOW",&P_BOW},{"TOOTH",&P_TOOTH},{"FLARE",&P_FLARE},{"ROUGH",&P_ROUGH},{"SLIT",&P_SLIT},{"SPLAT",&P_SPLAT},{"MOAT",&P_MOAT},{"AXIS",&P_AXIS},{"BLEED",&P_BLEED},{"FRAC",&P_FRAC},{"BLUR",&P_BLUR},{"TIP",&P_TIP},{"ROOT",&P_ROOT},{"THORN",&P_THORN},{"MINA",&P_MINA},{"NICK",&P_NICK},{"PCT",&P_PCT},{"KAP",&P_KAP},{"NEAR",&P_NEAR},{"WEXP",&P_WEXP},{"WEDGE",&P_WEDGE},{"TURN",&P_TURN},{0,0}};

static uint32_t hsh(uint32_t a){ a^=a>>16; a*=0x7feb352dU; a^=a>>15; a*=0x846ca68bU; a^=a>>16; return a; }
static float rnd(uint32_t s,uint32_t k){ return (hsh(s*2654435761U+k*40503U+17U)&0xffffff)/(float)0x1000000; }
static float vnoise(uint32_t s,float x){ int i=(int)floorf(x); float f=x-i; f=f*f*(3-2*f); float a=rnd(s,(uint32_t)i),b=rnd(s,(uint32_t)(i+1)); return (a+(b-a)*f)*2-1; }
static inline float clampf(float v,float a,float b){ return v<a?a:(v>b?b:v); }

// ---- grid -----------------------------------------------------------------
static float *F,*S,*AX,*AY; static int32_t *NX; static size_t CAP; static int GW,GH; static float OX,OY,C;
static void ensure(size_t n){ if(n>CAP){ CAP=n*5/4+4096; F=realloc(F,CAP*4); S=realloc(S,CAP*4); AX=realloc(AX,CAP*4); AY=realloc(AY,CAP*4); NX=realloc(NX,CAP*8); if(!F||!S||!AX||!AY||!NX){fprintf(stderr,"oom\n");exit(3);} } }
#define FAR (-1000.f)

// ---- resampling -----------------------------------------------------------
typedef struct { float x,y,w,s,tx,ty,h,ha,hb; } Sm;
static Sm *SM; static int SMC;
static int resample(Stroke*st,float step,float*Lout){
  int n=st->n; float L=0; int closed=st->fl&F_CLOSED; int m=closed?n:n-1;
  for(int i=0;i<m;i++){ Pt*a=&st->p[i],*b=&st->p[(i+1)%n]; L+=hypotf(b->x-a->x,b->y-a->y); }
  int k=(int)ceilf(L/step)+1; if(k<2)k=2; if(k>20000)k=20000;
  if(k+64>SMC){ SMC=k*2+256; SM=realloc(SM,sizeof(Sm)*SMC); }
  float ds=L/(k-1); int i=0; float acc=0; Pt*a=&st->p[0],*b=&st->p[1%n]; float sl=hypotf(b->x-a->x,b->y-a->y);
  for(int j=0;j<k;j++){ float t=ds*j; while(i<m-1 && t>acc+sl){ acc+=sl; i++; a=&st->p[i]; b=&st->p[(i+1)%n]; sl=hypotf(b->x-a->x,b->y-a->y);} float q=sl>1e-6f?clampf((t-acc)/sl,0,1):0; SM[j].x=a->x+(b->x-a->x)*q; SM[j].y=a->y+(b->y-a->y)*q; SM[j].w=a->w+(b->w-a->w)*q; SM[j].s=t; }
  for(int j=0;j<k;j++){ int p=j>0?j-1:(closed?k-2:0), q=j<k-1?j+1:(closed?1:k-1); float dx=SM[q].x-SM[p].x,dy=SM[q].y-SM[p].y,l=hypotf(dx,dy); if(l<1e-6f){dx=1;dy=0;l=1;} SM[j].tx=dx/l; SM[j].ty=dy/l; }
  *Lout=L; return k;
}

// ---- clearance limiter: how fat may each stroke be here ----------------------
typedef struct { float x,y,tx,ty,s; int st; } Ls;
static Ls*LS; static int LSN,LSC; static int*HASH; static int*NEXT; static int NC_;
static float HG=0; static float **LIM; static int *LIMN; static float *LIML;
static void build_limits(Stroke*st,int ns,float H){
  LSN=0; const float step=10;
  LIM=realloc(LIM,sizeof(float*)*(ns+1)); LIMN=realloc(LIMN,sizeof(int)*(ns+1)); LIML=realloc(LIML,sizeof(float)*(ns+1));
  int*start=malloc(sizeof(int)*(ns+1));
  for(int i=0;i<ns;i++){ LIM[i]=0; LIMN[i]=0; LIML[i]=0; start[i]=LSN; if(st[i].kind==K_FILL||st[i].kind==K_CUT) continue; float L; if(st[i].n<2) continue; int k=resample(&st[i],step,&L); LIML[i]=L; LIMN[i]=k; LIM[i]=malloc(sizeof(float)*k);
    if(LSN+k>LSC){ LSC=(LSN+k)*2+1024; LS=realloc(LS,sizeof(Ls)*LSC); NEXT=realloc(NEXT,sizeof(int)*LSC);} for(int j=0;j<k;j++){ LS[LSN].x=SM[j].x; LS[LSN].y=SM[j].y; LS[LSN].tx=SM[j].tx; LS[LSN].ty=SM[j].ty; LS[LSN].s=SM[j].s; LS[LSN].st=i; LSN++; } }
  if(!HASH){ HASH=malloc(sizeof(int)*4096);} for(int i=0;i<4096;i++) HASH[i]=-1;
  float R=H*3.0f; float cs=R>20?R:20;
  #define HK(ix,iy) ((((ix)*73856093)^((iy)*19349663))&4095)
  for(int i=0;i<LSN;i++){ int ix=(int)floorf(LS[i].x/cs),iy=(int)floorf(LS[i].y/cs); int h=HK(ix,iy); NEXT[i]=HASH[h]; HASH[h]=i; }
  static float *JM,*JX; static int JC; static float *WG; static int WGC; int wedge=P_WEDGE>0&&ns<=400;
  if(wedge){ // pairs of strokes that spring from one place and then part company: a fork, not a pair of rails
    if(JC<ns*ns){ JC=ns*ns+64; JM=realloc(JM,sizeof(float)*JC); JX=realloc(JX,sizeof(float)*JC); } for(int i=0;i<ns*ns;i++){ JM[i]=1e9; JX[i]=0; }
    if(WGC<LSN){ WGC=LSN*2+64; WG=realloc(WG,sizeof(float)*WGC); } for(int i=0;i<LSN;i++) WG[i]=1e9;
    for(int i=0;i<LSN;i++){ Ls*a=&LS[i]; static float md[400]; for(int q=0;q<ns;q++) md[q]=1e9; for(int j=0;j<LSN;j++){ Ls*b=&LS[j]; if(b->st==a->st) continue; float d=hypotf(b->x-a->x,b->y-a->y); if(d<md[b->st]) md[b->st]=d; } for(int q=0;q<ns;q++) if(md[q]<1e8){ float*m=&JM[a->st*ns+q],*x=&JX[a->st*ns+q]; if(md[q]<*m)*m=md[q]; if(md[q]>*x)*x=md[q]; } } }
  #define FORK(A,B) (wedge&&JM[(A)*ns+(B)]<P_WEDGE&&JX[(A)*ns+(B)]>fmaxf(H*1.5f,2.2f*JM[(A)*ns+(B)]))
  for(int i=0;i<LSN;i++){ Ls*a=&LS[i]; float best=1e9; float contact=1e9; int ix=(int)floorf(a->x/cs),iy=(int)floorf(a->y/cs);
    for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++){ for(int j=HASH[HK(ix+dx,iy+dy)];j>=0;j=NEXT[j]){ Ls*b=&LS[j]; float vx=b->x-a->x,vy=b->y-a->y; float d2=vx*vx+vy*vy; if(d2>R*R) continue; if(b->st==a->st){ float ds=fabsf(b->s-a->s); float LL=LIML[a->st]; if((st[a->st].fl&F_CLOSED)&&LL-ds<ds) ds=LL-ds; if(ds<H*3.2f) continue; }
        float d=sqrtf(d2); if(d<P_NEAR && b->st!=a->st) { contact=0; continue; }
        float lat=fabsf(-a->ty*vx+a->tx*vy); if(lat<0.55f*d) continue; float par=fabsf(a->tx*b->tx+a->ty*b->ty); if(par<0.80f) continue; if(b->st!=a->st&&FORK(a->st,b->st)&&(par<0.985f||lat<JM[a->st*ns+b->st]*1.6f+14)){ if(lat<WG[i]) WG[i]=lat; continue; } if(lat<best) best=lat; } }
    float lim=best>1e8?1e6f:best*(1-P_RHO)*0.5f; if(contact==0) lim=-1; LIM[a->st][i-start[a->st]]=lim; }
  // one weight for the whole glyph: the clearance most of its strokes can afford
  HG=H; { int m=0; static float*tv=0; static int tc=0; if(tc<LSN){tc=LSN*2+64;tv=realloc(tv,sizeof(float)*tc);} int tot=0; for(int i=0;i<ns;i++){ if(st[i].fl&F_NOLIM) continue; int kk=LIMN[i]; int skip=(int)(H*0.8f/step)+1; if(skip>kk/4) skip=kk/4; int*dc=malloc(sizeof(int)*(kk+1)); int last=-9999; for(int j=0;j<kk;j++){ if(LIM[i][j]<0) last=j; dc[j]=j-last; } last=99999; for(int j=kk-1;j>=0;j--){ if(LIM[i][j]<0) last=j; if(last-j<dc[j]) dc[j]=last-j; } for(int j=0;j<kk;j++){ float v=LIM[i][j]; if(v<0||dc[j]<=skip) continue; tot++; tv[m++]=v>H*1.6f?H*1.6f:v; } free(dc); } if(m>6){ // nth element by counting
      int cnt[128]; memset(cnt,0,sizeof cnt); float top=H*1.6f; for(int i=0;i<m;i++){ int k=(int)(tv[i]/top*127.99f); if(k<0)k=0; if(k>127)k=127; cnt[k]++; } int want=(int)(m*P_PCT),acc=0,k=0; for(;k<128;k++){ acc+=cnt[k]; if(acc>want) break; } float q=(k+0.5f)/128*top; float h=q*P_KAP; if(h<HG) HG=h; if(HG<P_HMIN) HG=P_HMIN; } }
  if(wedge) for(int i=0;i<LSN;i++) if(WG[i]<1e8){ float v=WG[i]*(1-P_RHO)*0.5f; if(v<HG*0.74f) v=HG*0.74f; float*l=&LIM[LS[i].st][i-start[LS[i].st]]; if(*l>v) *l=v; }
  { float H0=H; H=HG; for(int i=0;i<ns;i++) for(int j=0;j<LIMN[i];j++) if(LIM[i][j]>H*4) LIM[i][j]=H*4; (void)H0; }
  // relax near contacts, then smooth
  for(int i=0;i<ns;i++){ int k=LIMN[i]; if(!k) continue; float*l=LIM[i]; float*o=malloc(sizeof(float)*k); float st_=LIML[i]/(k-1>0?k-1:1);
    for(int j=0;j<k;j++){ float dc=1e9; for(int q=0;q<k;q++) if(l[q]<0){ float dd=fabsf((float)(q-j))*st_; if(dd<dc) dc=dd; } float v=l[j]<0?H*4:l[j]; if(dc<1e8){ float rel=H*(1-dc/(2.6f*H)); if(rel>v) v=rel; } o[j]=v; }
    for(int it=0;it<3;it++){ for(int j=0;j<k;j++){ float m=o[j]; float slope=0.30f*st_; if(j>0&&o[j-1]+slope<m) m=o[j-1]+slope; o[j]=m; } for(int j=k-1;j>=0;j--){ float m=o[j]; float slope=0.30f*st_; if(j<k-1&&o[j+1]+slope<m) m=o[j+1]+slope; o[j]=m; } }
    memcpy(l,o,sizeof(float)*k); free(o); }
  free(start);
}
static float limit_at(int i,float s){ int k=LIMN[i]; if(!k) return 1e9; float u=s/(LIML[i]>1e-3f?LIML[i]:1)*(k-1); int a=(int)u; if(a<0)a=0; if(a>k-1)a=k-1; int b=a+1<k?a+1:a; float f=clampf(u-a,0,1); return LIM[i][a]+(LIM[i][b]-LIM[i][a])*f; }

// ---- merging one stroke's field into the glyph ----------------------------------
static int bx0,by0,bx1,by1; // current stroke window in cells
static void win_reset(void){ bx0=GW; by0=GH; bx1=-1; by1=-1; }
static void win_open(float x0,float y0,float x1,float y1){ int a=(int)floorf((x0-OX)/C)-1,b=(int)floorf((y0-OY)/C)-1,c=(int)ceilf((x1-OX)/C)+1,d=(int)ceilf((y1-OY)/C)+1; if(a<0)a=0; if(b<0)b=0; if(c>GW-1)c=GW-1; if(d>GH-1)d=GH-1; bx0=a;by0=b;bx1=c;by1=d; for(int j=b;j<=d;j++){ float*r=S+(size_t)j*GW; for(int i=a;i<=c;i++) r[i]=FAR; } }
static void merge_union(int withaxis,float moat){ for(int j=by0;j<=by1;j++){ size_t o=(size_t)j*GW; for(int i=bx0;i<=bx1;i++){ float v=S[o+i]; if(v<=FAR+1) continue; if(moat>0){ float m=-v-moat; if(F[o+i]>m&&F[o+i]>FAR) F[o+i]=m; } if(v>F[o+i]) F[o+i]=v; } } }
static void merge_cut(void){ for(int j=by0;j<=by1;j++){ size_t o=(size_t)j*GW; for(int i=bx0;i<=bx1;i++){ float v=S[o+i]; if(v<=FAR+1) continue; if(-v<F[o+i]) F[o+i]=-v; } } }

// ---- axis displacement of the ring edges, kept per cell for the winning stroke ----
static float *TX,*TY,*TS,*TN,*TH,*TD; static size_t TCAP;
static void tensure(size_t n){ if(n>TCAP){ TCAP=n*5/4+4096; TX=realloc(TX,TCAP*4);TY=realloc(TY,TCAP*4);TS=realloc(TS,TCAP*4);TN=realloc(TN,TCAP*4);TH=realloc(TH,TCAP*4);TD=realloc(TD,TCAP*4);} }

static void put_capcut(float ax,float ay,float ha,float bx,float by,float hb){ float hm=fmaxf(ha,hb)+C*2.0f; int ia=(int)ceilf((fminf(ax,bx)-hm-OX)/C),ib=(int)floorf((fmaxf(ax,bx)+hm-OX)/C),ja=(int)ceilf((fminf(ay,by)-hm-OY)/C),jb=(int)floorf((fmaxf(ay,by)+hm-OY)/C); if(ia<bx0)ia=bx0; if(ib>bx1)ib=bx1; if(ja<by0)ja=by0; if(jb>by1)jb=by1; float dx=bx-ax,dy=by-ay,l2=dx*dx+dy*dy; for(int j=ja;j<=jb;j++)for(int i=ia;i<=ib;i++){ float px=OX+i*C-ax,py=OY+j*C-ay; float t=l2>1e-9f?clampf((px*dx+py*dy)/l2,0,1):0; float d=hypotf(px-t*dx,py-t*dy); float f=d-(ha+(hb-ha)*t); size_t o=(size_t)j*GW+i; if(f<S[o]) S[o]=f; } }
// ===================== RINGMEND ===============================================
static float tri(float x){ x=x-floorf(x); return x<0.5f?4*x-1:3-4*x; }
static void ink_tail(Stroke*st,int si,float H,uint32_t seed,int dense){
  float L; int k=resample(st,C*1.6f>8?8:C*1.6f,&L); int closed=st->fl&F_CLOSED; float hmean=0,wm=0;
  int consS=(st->fl&F_CONS)!=0, consE=(st->fl&F_CONE)!=0;
  if(consS||consE){ // run past the glyph edge so joined scripts really join
    if(k+16>SMC){ SMC=k*2+64; SM=realloc(SM,sizeof(Sm)*SMC);} }
  for(int i=0;i<k;i++){ float lim=(st->fl&F_NOLIM)?1e9:limit_at(si,SM[i].s); float h=H*powf(clampf(SM[i].w,0.10f,3.0f),P_WEXP); if(h>lim) h=lim; if(h<P_HMIN) h=P_HMIN; if(st->fl&F_THIN) h*=0.55f; SM[i].h=h; hmean+=h; wm+=SM[i].w; } hmean/=k;
  // pressure: root -> belly -> tip
  float root=P_ROOT, tip=P_TIP; float up=fmaxf(L*0.34f,hmean*1.2f), dn=clampf(L*0.42f,hmean*1.3f,hmean*4.2f);
  if(st->st==1||st->st==4) root=0.96f; if(st->st==2) root=0.40f; if(st->en==1||st->en==4) tip=0.92f; if(st->en==2) tip=0.20f;
  if(L<hmean*2.4f){ root=fmaxf(root,0.84f); tip=fmaxf(tip,0.62f); }
  if(!closed) for(int i=0;i<k;i++){ float s=SM[i].s, e=L-s; float a=consS?1:root+(1-root)*sinf(clampf(s/up,0,1)*1.5708f); float b=consE?1:tip+(1.06f-tip)*sinf(clampf(e/dn,0,1)*1.5708f); SM[i].h*=a*b*(1+0.045f*P_ROUGH*vnoise(seed+91,s/(hmean*2.2f))); }
  // rings
  float gc[32],gg[32]; int ng=0; float w2=2*hmean; float gap=clampf(w2*P_GAP,fminf(P_GAPMIN,hmean*0.62f),P_GAPMAX); float pitch=fmaxf(w2*P_PITCH,gap*2.6f);
  if(!(st->fl&F_PLAIN)){
    float usable=L*P_COVER; float first=consE?pitch*0.75f:fmaxf(w2*0.62f,pitch*0.8f); int nm=(int)P_NMAX;
    if(closed){ int n=(int)(L/(pitch*1.9f)); if(n>nm+2)n=nm+2; float off=rnd(seed,5)*L; for(int i=0;i<n;i++){ gc[ng]=fmodf(off+L*i/n,L); gg[ng]=gap*0.5f; ng++; } }
    else for(int i=0;i<nm;i++){ float c=L-first-pitch*i*(1+0.05f*i); if(c<L-usable||c<w2*0.75f) break; gc[ng]=c+(rnd(seed,60+i)-0.5f)*pitch*0.10f; gg[ng]=gap*0.5f*(1-0.07f*i); ng++; }
    // flare: every band is a little skirt, wider at its lower hem
    if(!closed&&ng) for(int i=0;i<k;i++){ float s=SM[i].s; float lo=-1,hi=-1; for(int j=0;j<ng;j++){ if(gc[j]<=s&&(lo<0||gc[j]>lo)) lo=gc[j]; if(gc[j]>s&&(hi<0||gc[j]<hi)) hi=gc[j]; } if(lo<0&&hi>0) lo=hi-pitch*1.3f; if(hi<0) continue; if(lo>0){ float q=clampf((s-lo)/(hi-lo),0,1); SM[i].h*=1-P_FLARE*0.62f+P_FLARE*1.25f*q; } }
  }
  float pad=C*2.6f; float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; if(consS||consE){ int ex=4; if(consE){ Sm z=SM[k-1]; for(int q=1;q<=ex;q++){ SM[k-1+q]=z; SM[k-1+q].x+=z.tx*5*q; SM[k-1+q].y+=z.ty*5*q*((st->fl&F_RAW)?1:0.3f); SM[k-1+q].s=L; } k+=ex; } if(consS){ memmove(SM+ex,SM,sizeof(Sm)*k); Sm z=SM[ex]; for(int q=1;q<=ex;q++){ SM[ex-q]=z; SM[ex-q].x-=z.tx*5*q; SM[ex-q].y-=z.ty*5*q*((st->fl&F_RAW)?1:0.3f); SM[ex-q].s=0; } k+=ex; } }
  for(int i=0;i<k;i++){ float h=SM[i].h+pad; if(SM[i].x-h<x0)x0=SM[i].x-h; if(SM[i].x+h>x1)x1=SM[i].x+h; if(SM[i].y-h<y0)y0=SM[i].y-h; if(SM[i].y+h>y1)y1=SM[i].y+h; }
  win_open(x0,y0,x1,y1);
  for(int i=0;i+1<k;i++){ Sm*a=&SM[i],*b=&SM[i+1]; float hm=fmaxf(a->h,b->h)+pad; int ia=(int)ceilf((fminf(a->x,b->x)-hm-OX)/C),ib=(int)floorf((fmaxf(a->x,b->x)+hm-OX)/C),ja=(int)ceilf((fminf(a->y,b->y)-hm-OY)/C),jb=(int)floorf((fmaxf(a->y,b->y)+hm-OY)/C); if(ia<bx0)ia=bx0; if(ib>bx1)ib=bx1; if(ja<by0)ja=by0; if(jb>by1)jb=by1; float dx=b->x-a->x,dy=b->y-a->y,l2=dx*dx+dy*dy; float il2=l2>1e-9f?1/l2:0;
    for(int j=ja;j<=jb;j++){ float py=OY+j*C-a->y; size_t o=(size_t)j*GW; for(int q=ia;q<=ib;q++){ float px=OX+q*C-a->x; float t=(px*dx+py*dy)*il2; t=t<0?0:(t>1?1:t); float ex=px-t*dx,ey=py-t*dy; float d=sqrtf(ex*ex+ey*ey); float h=a->h+(b->h-a->h)*t; if(S[o+q]<=FAR+1||d<TD[o+q]-1e-4f){ TD[o+q]=d; S[o+q]=h-d; TS[o+q]=a->s+(b->s-a->s)*t; TN[o+q]=(dx*ey-dy*ex)>=0?d:-d; TX[o+q]=a->tx; TY[o+q]=a->ty; TH[o+q]=h; } } } }
  // fur fringe at the very tip
  if(!closed&&!consE&&st->en!=1&&st->en!=4&&hmean>26&&L>hmean*2.2f){ Sm z=SM[k-1]; int nh=2; for(int q=0;q<nh;q++){ float side=q?1:-1; float an=atan2f(z.ty,z.tx)+side*(0.42f+0.25f*rnd(seed,700+q)); float bx=z.x-z.tx*z.h*0.7f,by=z.y-z.ty*z.h*0.7f; float len=z.h*(1.45f+0.5f*rnd(seed,710+q)),h0=z.h*0.55f; float cx=cosf(an)*len,cy=sinf(an)*len; int m=10; for(int e=0;e<=m;e++){ float t=e/(float)m; float hx=bx+cx*t,hy=by+cy*t,hh=h0*(1-t)+1.5f; int ia=(int)ceilf((hx-hh-pad-OX)/C),ib=(int)floorf((hx+hh+pad-OX)/C),ja=(int)ceilf((hy-hh-pad-OY)/C),jb=(int)floorf((hy+hh+pad-OY)/C); if(ia<bx0)ia=bx0; if(ib>bx1)ib=bx1; if(ja<by0)ja=by0; if(jb>by1)jb=by1; for(int j=ja;j<=jb;j++)for(int i=ia;i<=ib;i++){ float d=hypotf(OX+i*C-hx,OY+j*C-hy); float f=hh-d; size_t o=(size_t)j*GW+i; if(f>S[o]){ if(S[o]<=FAR+1){TS[o]=L;TN[o]=0;TX[o]=z.tx;TY[o]=z.ty;TH[o]=z.h;} S[o]=f; } } } } }
  // fur nicks: a few short partings combed along the coat
  if(P_NICK>0&&!closed&&hmean>40&&!(st->fl&F_PLAIN)){ float lastring=ng?gc[ng-1]-pitch*0.55f:L*0.8f; float a0=hmean*0.55f; int nn=(int)((lastring-a0)/(hmean*1.05f)*P_NICK+rnd(seed,500)); if(nn>5)nn=5; for(int q=0;q<nn;q++){ float sc=a0+(lastring-a0)*(q+0.25f+0.5f*rnd(seed,510+q))/nn; float side=((q+(int)(rnd(seed,501)*2))&1)?1:-1; float off=side*(0.22f+0.36f*rnd(seed,520+q)); float len=hmean*(0.34f+0.30f*rnd(seed,530+q)); float w=hmean*0.055f+0.8f; float px=0,py=0,pw=0; int have=0; for(int i=0;i<k;i++){ float u=(SM[i].s-(sc-len*0.5f))/len; if(u<0||u>1){ if(u>1) break; continue; } float o=(off+side*0.14f*u)*SM[i].h; float x=SM[i].x-SM[i].ty*o,y=SM[i].y+SM[i].tx*o; float ww=w*powf(sinf(3.14159f*clampf(u*0.92f+0.04f,0,1)),0.8f)+0.2f; if(have) put_capcut(px,py,pw,x,y,ww); px=x;py=y;pw=ww;have=1; } } }
  // cut rings, remember which way each hem has to move to mend
  float ph=rnd(seed,9);
  for(int j=by0;j<=by1;j++){ size_t o=(size_t)j*GW; for(int i=bx0;i<=bx1;i++){ size_t c=o+i; float f=S[c]; if(f<=FAR+1) continue; float dx=0,dy=0; if(ng){ float h=TH[c]>1?TH[c]:1; float q=clampf(TN[c]/h,-1.25f,1.25f); float se=TS[c]-P_BOW*h*(1-q*q); for(int g=0;g<ng;g++){ float cc=gc[g]; float s2=se; if(closed){ if(s2-cc>L*0.5f) s2-=L; if(cc-s2>L*0.5f) s2+=L; } float zig=h>24?P_TOOTH*h*tri(q*1.45f+ph)*0.5f:0; float a=(cc-gg[g]+zig)-s2, b=s2-(cc+gg[g]); float fg=a>b?a:b; if(fg<f+3.2f){ if(a>b){ float m=(gg[g]-zig)+3.0f; dx=TX[c]*m; dy=TY[c]*m; } else { float m=-(gg[g]+3.0f); dx=TX[c]*m; dy=TY[c]*m; } } if(fg<f) f=fg; } }
      if(P_MOAT>0){ float m=-f-P_MOAT; float e=fminf(TS[c],L-TS[c]); float lead=clampf((e-hmean*0.9f)/(hmean*0.8f),0,1); if(lead>0.02f&&S[c]>-P_MOAT*1.5f){ m=-S[c]-P_MOAT*lead; if(F[c]>m) F[c]=m; } }
      if(f>F[c]){ F[c]=f; AX[c]=dx; AY[c]=dy; } } }
}
static void ink_ball(float x,float y,float r,uint32_t seed,int plain){ float pad=C*2.6f; win_open(x-r*1.2f-pad,y-r*1.2f-pad,x+r*1.2f+pad,y+r*1.2f+pad); float hx=x-r*0.34f,hy=y+r*0.36f; float a0=rnd(seed,3)*6.28f; for(int j=by0;j<=by1;j++)for(int i=bx0;i<=bx1;i++){ float px=OX+i*C-x,py=OY+j*C-y; float d=hypotf(px,py); float an=atan2f(py,px); float rr=r*(1+0.045f*P_ROUGH*sinf(an*3+a0)+(r>30?0.05f*tri(an/6.2832f*9+a0)*(py<0?1:0.2f):0)); float f=rr-d; float dx=0,dy=0; if(r>26&&!plain){ // nose highlight, a small lens
        float ux=(OX+i*C-hx),uy=(OY+j*C-hy); float c=0.7071f; float u=(ux+uy)*c,v=(-ux+uy)*c; float e=1-(u*u/(r*r*0.095f)+v*v/(r*r*0.026f)); float g=e*r*0.16f; if(-g<f+3){ float l=hypotf(ux,uy)+1e-3f; dx=-ux/l*r*0.2f; dy=-uy/l*r*0.2f; } if(-g<f) f=-g; }
    size_t o=(size_t)j*GW+i; if(f>F[o]){ F[o]=f; AX[o]=dx; AY[o]=dy; } } }

// ===================== WODEWOSE ===============================================
static inline float seg2(float px,float py,float ax,float ay,float bx,float by){ float dx=bx-ax,dy=by-ay; float l=dx*dx+dy*dy; float t=l>1e-9f?((px-ax)*dx+(py-ay)*dy)/l:0; t=t<0?0:(t>1?1:t); float ex=px-ax-t*dx,ey=py-ay-t*dy; return ex*ex+ey*ey; }
static inline float sdtri(float px,float py,float ax,float ay,float bx,float by,float cx,float cy){ float d=seg2(px,py,ax,ay,bx,by),e=seg2(px,py,bx,by,cx,cy),g=seg2(px,py,cx,cy,ax,ay); if(e<d)d=e; if(g<d)d=g; d=sqrtf(d); float c1=(bx-ax)*(py-ay)-(by-ay)*(px-ax),c2=(cx-bx)*(py-by)-(cy-by)*(px-bx),c3=(ax-cx)*(py-cy)-(ay-cy)*(px-cx); int in=(c1>=0&&c2>=0&&c3>=0)||(c1<=0&&c2<=0&&c3<=0); return in?-d:d; }
static void put_tri(float ax,float ay,float bx,float by,float cx,float cy,float r){ float pad=r+C*2.2f; float x0=fminf(ax,fminf(bx,cx))-pad,x1=fmaxf(ax,fmaxf(bx,cx))+pad,y0=fminf(ay,fminf(by,cy))-pad,y1=fmaxf(ay,fmaxf(by,cy))+pad; int ia=(int)ceilf((x0-OX)/C),ib=(int)floorf((x1-OX)/C),ja=(int)ceilf((y0-OY)/C),jb=(int)floorf((y1-OY)/C); if(ia<bx0)ia=bx0; if(ib>bx1)ib=bx1; if(ja<by0)ja=by0; if(jb>by1)jb=by1; for(int j=ja;j<=jb;j++){ size_t o=(size_t)j*GW; float py=OY+j*C; for(int i=ia;i<=ib;i++){ float f=r-sdtri(OX+i*C,py,ax,ay,bx,by,cx,cy); if(f>S[o+i]) S[o+i]=f; } } }
static void put_cap(float ax,float ay,float ha,float bx,float by,float hb){ float hm=fmaxf(ha,hb)+C*2.0f; int ia=(int)ceilf((fminf(ax,bx)-hm-OX)/C),ib=(int)floorf((fmaxf(ax,bx)+hm-OX)/C),ja=(int)ceilf((fminf(ay,by)-hm-OY)/C),jb=(int)floorf((fmaxf(ay,by)+hm-OY)/C); if(ia<bx0)ia=bx0; if(ib>bx1)ib=bx1; if(ja<by0)ja=by0; if(jb>by1)jb=by1; float dx=bx-ax,dy=by-ay,l2=dx*dx+dy*dy; for(int j=ja;j<=jb;j++)for(int i=ia;i<=ib;i++){ float px=OX+i*C-ax,py=OY+j*C-ay; float t=l2>1e-9f?clampf((px*dx+py*dy)/l2,0,1):0; float d=hypotf(px-t*dx,py-t*dy); float f=(ha+(hb-ha)*t)-d; size_t o=(size_t)j*GW+i; if(f>S[o]) S[o]=f; } }
static void ink_nib(Stroke*st,int si,float H,uint32_t seed){
  float turn=0; if(P_TURN>0&&st->ang>900&&st->n>1){ float c2=0,s2=0; for(int i=0;i+1<st->n;i++){ float dx=st->p[i+1].x-st->p[i].x,dy=st->p[i+1].y-st->p[i].y,l=hypotf(dx,dy); if(l<1e-3f) continue; float a=2*atan2f(dy,dx); c2+=l*cosf(a); s2+=l*sinf(a); } float d=atan2f(s2,c2)*28.6479f-P_ANG; while(d>90)d-=180; while(d<-90)d+=180; float ad=fabsf(d); float ln=0; for(int i=0;i+1<st->n;i++) ln+=hypotf(st->p[i+1].x-st->p[i].x,st->p[i+1].y-st->p[i].y); float coh=ln>1?sqrtf(c2*c2+s2*s2)/ln:0; if(ad<P_TURN) turn=(d>-9?-1:1)*(P_TURN-ad)*0.9f*clampf((coh-0.60f)/0.25f,0,1); }
  float ang=(st->ang<900?st->ang:P_ANG+turn)+(rnd(seed,1)-0.5f)*3.0f*P_ROUGH; float ux=cosf(ang*0.0174533f),uy=sinf(ang*0.0174533f);
  float L; int k=resample(st,C*1.8f>8?8:C*1.8f,&L); int closed=st->fl&F_CLOSED; if(k+32>SMC){ SMC=k*2+64; SM=realloc(SM,sizeof(Sm)*SMC);} float hm=0;
  int consS=(st->fl&F_CONS)!=0,consE=(st->fl&F_CONE)!=0;
  for(int i=0;i<k;i++){ Sm*m=&SM[i]; float lim=(st->fl&F_NOLIM)?1e9:limit_at(si,m->s); // the nib shows a width that depends on direction
    float show=fabsf(-m->ty*ux+m->tx*uy); float h=H*powf(clampf(m->w,0.10f,3.0f),P_WEXP*1.2f); float vis=h*show+P_R*0.8f; if(vis>lim){ h*=clampf(lim/vis,0.22f,1); } if(h<P_HMIN) h=P_HMIN; if(st->fl&F_THIN) h*=0.35f; m->h=h; hm+=h; } hm/=k;
  float r=clampf(P_R*hm/P_H*1.0f,3.6f,P_R*1.35f);
  float e=P_ROUGH; for(int i=0;i<k;i++){ Sm*m=&SM[i]; float s=m->s; float na=0.055f*vnoise(seed+11,s/64)+0.030f*vnoise(seed+12,s/19), nb=0.055f*vnoise(seed+21,s/71)+0.030f*vnoise(seed+22,s/17); float sw=1; if(!closed){ // the brush lands, spreads, lifts
      if(!consS) sw*=0.86f+0.14f*sinf(clampf(s/(hm*1.5f),0,1)*1.5708f); if(!consE&&st->en!=1) sw*=0.80f+0.20f*sinf(clampf((L-s)/(hm*1.8f),0,1)*1.5708f); if(st->en==2) sw*=0.25f+0.75f*clampf((L-s)/(L*0.65f),0,1); if(st->st==2) sw*=0.25f+0.75f*clampf(s/(L*0.5f),0,1); }
    m->ha=m->h*sw*(1+na*e*1.3f); m->hb=m->h*sw*(1+nb*e*1.3f); }
  if(!closed&&!consE&&st->en!=1&&st->en!=2){ // splinter lift: one corner of the nib leaves last
    int ex=6; Sm z=SM[k-1]; float len=hm*(0.42f+0.38f*rnd(seed,31)); int side=(z.ty<-0.3f)? 0 : 1; for(int q=1;q<=ex;q++){ float t=q/(float)ex; Sm*m=&SM[k-1+q]; *m=z; m->x+=z.tx*len*t; m->y+=z.ty*len*t; m->s=L; if(side){ m->ha=z.ha*(1-t*1.82f); m->hb=z.hb*(1-0.06f*t); } else { m->hb=z.hb*(1-t*1.82f); m->ha=z.ha*(1-0.06f*t);} } k+=ex; }
  if(consE){ int ex=4; Sm z=SM[k-1]; for(int q=1;q<=ex;q++){ SM[k-1+q]=z; SM[k-1+q].x+=z.tx*5*q; SM[k-1+q].y+=z.ty*1.5f*q; SM[k-1+q].s=L; } k+=ex; }
  if(consS){ int ex=4; memmove(SM+ex,SM,sizeof(Sm)*k); Sm z=SM[ex]; for(int q=1;q<=ex;q++){ SM[ex-q]=z; SM[ex-q].x-=z.tx*5*q; SM[ex-q].y-=z.ty*1.5f*q; SM[ex-q].s=0; } k+=ex; }
  float pad=C*2.6f+r+(P_THORN>0?60:0); float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; for(int i=0;i<k;i++){ float h=fmaxf(fabsf(SM[i].ha),fabsf(SM[i].hb))+pad; if(SM[i].x-h<x0)x0=SM[i].x-h; if(SM[i].x+h>x1)x1=SM[i].x+h; if(SM[i].y-h<y0)y0=SM[i].y-h; if(SM[i].y+h>y1)y1=SM[i].y+h; } win_open(x0,y0,x1,y1);
  for(int i=0;i+1<k;i++){ Sm*a=&SM[i],*b=&SM[i+1]; float ax=a->x-a->ha*ux,ay=a->y-a->ha*uy,bx=a->x+a->hb*ux,by=a->y+a->hb*uy,cx=b->x+b->hb*ux,cy=b->y+b->hb*uy,dx=b->x-b->ha*ux,dy=b->y-b->ha*uy; put_tri(ax,ay,bx,by,cx,cy,r); put_tri(ax,ay,cx,cy,dx,dy,r); }
  // bramble: thorns off the stem
  if(P_THORN>0&&hm>18&&!(st->fl&F_PLAIN)){ int nt=(int)(L/(150)*P_THORN+rnd(seed,801)); for(int q=0;q<nt;q++){ int i=(int)((0.12f+0.76f*(q+rnd(seed,810+q))/nt)*(k-1)); if(i<1||i>k-2) continue; Sm*m=&SM[i]; float side=rnd(seed,820+q)<0.5f?1:-1; float nx=-m->ty*side,ny=m->tx*side; float proj=(ux*nx+uy*ny); float hh=(proj>0?m->hb:-m->ha)*proj; if(hh<0)hh=-hh; float bx=m->x+nx*(hh-2),by=m->y+ny*(hh-2); float len=17+22*rnd(seed,830+q); float gx=nx*len-m->tx*len*0.55f,gy=ny*len-m->ty*len*0.55f; put_cap(bx,by,9.5f,bx+gx*0.45f,by+gy*0.45f+2,5.2f); put_cap(bx+gx*0.45f,by+gy*0.45f+2,5.2f,bx+gx,by+gy,0.6f); } }
  // dry slits: bristles part where the ink runs out
  if(P_SLIT>0&&hm>21&&L>hm*2.6f&&!(st->fl&F_PLAIN)&&!closed){ float lam=P_SLIT*clampf(L/(hm*7.0f),0.25f,2.2f); int ns=(int)lam+(rnd(seed,40)<lam-(int)lam?1:0); if(ns>3)ns=3; for(int q=0;q<ns;q++){ float sg=(rnd(seed,50+q)*1.3f-0.65f); if(q&&fabsf(sg-(rnd(seed,49+q)*1.3f-0.65f))<0.25f) sg=-sg; int tail=rnd(seed,60+q)<0.62f; float t1=tail?1.0f:0.45f+0.45f*rnd(seed,70+q); float len=clampf((0.20f+0.34f*rnd(seed,80+q))*L,hm*1.1f,hm*5.0f); float s1=t1*L+(tail?hm:0),s0=s1-len; if(s0<hm*0.5f) s0=hm*0.5f; float wmax=clampf(hm*(0.060f+0.075f*rnd(seed,90+q)),2.0f,7.0f); float px=0,py=0,pw=0; int have=0; for(int i=0;i<k;i++){ float s=SM[i].s+(SM[i].s>=L-0.01f?(i>0?hypotf(SM[i].x-SM[k-1].x,SM[i].y-SM[k-1].y)*0:0):0); if(s<s0||s>s1) { have=0; continue; } float t=(s-s0)/(s1-s0); float w=tail?wmax*powf(t,0.7f):wmax*sinf(3.14159f*t); float jig=0.05f*vnoise(seed+300+q,s/40); float hh=sg>0?SM[i].hb:SM[i].ha; float x=SM[i].x+(sg+jig)*hh*ux,y=SM[i].y+(sg+jig)*hh*uy; if(have) put_capcut(px,py,pw,x,y,w); px=x;py=y;pw=w;have=1; } } }
  merge_union(0,0);
  // splatter
  if(P_SPLAT>0&&hm>26&&L>hm*2&&!(st->fl&F_PLAIN)&&rnd(seed,900)<P_SPLAT*0.34f){ Sm z=SM[k-1]; int nd=1+(int)(rnd(seed,901)*2.2f); for(int q=0;q<nd;q++){ float d=hm*(1.0f+1.7f*rnd(seed,910+q)); float a=atan2f(z.ty,z.tx)+(rnd(seed,920+q)-0.5f)*1.7f; float rr=3.6f+hm*0.13f*rnd(seed,930+q); float x=z.x+cosf(a)*d,y=z.y+sinf(a)*d; win_open(x-rr*2.4f-pad,y-rr*2.4f-pad,x+rr*2.4f+pad,y+rr*2.4f+pad); put_cap(x,y,rr,x+z.tx*rr*1.1f,y+z.ty*rr*1.1f,rr*0.55f); merge_union(0,0); } }
}
static void ink_diamond(float x,float y,float r,uint32_t seed){ float ang=P_ANG+(rnd(seed,1)-0.5f)*7*P_ROUGH; float ux=cosf(ang*0.0174533f),uy=sinf(ang*0.0174533f); float vx=uy,vy=-ux; float h=r*0.93f,l=r*0.86f; float rr=clampf(r*0.17f,3.0f,9.0f); float pad=C*3+rr+r*0.6f; win_open(x-r*1.5f-pad,y-r*1.5f-pad,x+r*1.5f+pad,y+r*1.5f+pad); float j1=1+(rnd(seed,2)-0.5f)*0.22f*P_ROUGH,j2=1+(rnd(seed,3)-0.5f)*0.22f*P_ROUGH; float ax=x-h*ux-l*vx,ay=y-h*uy-l*vy,bx=x+h*j1*ux-l*vx,by=y+h*j1*uy-l*vy,cx=x+h*ux+l*j2*vx,cy=y+h*uy+l*j2*vy,dx=x-h*j2*ux+l*j1*vx,dy=y-h*j2*uy+l*j1*vy; put_tri(ax,ay,bx,by,cx,cy,rr); put_tri(ax,ay,cx,cy,dx,dy,rr); if(r>20) put_cap(cx,cy,rr*0.9f,cx+vx*r*0.42f+ux*r*0.1f,cy+vy*r*0.42f+uy*r*0.1f,0.8f); merge_union(0,0); }

// ===================== solid shapes ===============================================
static float n2(uint32_t s,float x,float y){ int i=(int)floorf(x),j=(int)floorf(y); float f=x-i,g=y-j; f=f*f*(3-2*f); g=g*g*(3-2*g); float a=rnd(s,i*7919+j*104729),b=rnd(s,(i+1)*7919+j*104729),c=rnd(s,i*7919+(j+1)*104729),d=rnd(s,(i+1)*7919+(j+1)*104729); return (a+(b-a)*f+(c-a)*g+(a-b-c+d)*f*g)*2-1; }
static void ink_fill(Stroke*st,int nst,uint32_t seed,float H){ // nst consecutive polygons, nonzero winding
  float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; int tot=0; for(int q=0;q<nst;q++) for(int i=0;i<st[q].n;i++){ Pt*p=&st[q].p[i]; if(p->x<x0)x0=p->x; if(p->x>x1)x1=p->x; if(p->y<y0)y0=p->y; if(p->y>y1)y1=p->y; tot++; } if(tot<3) return; float pad=C*4+4; win_open(x0-pad,y0-pad,x1+pad,y1+pad);
  float band=C*3.0f; int w=bx1-bx0+1; float*xs=malloc(sizeof(float)*(tot+4)); int*wd=malloc(sizeof(int)*(tot+4));
  for(int j=by0;j<=by1;j++){ float y=OY+j*C+0.0137f; int m=0; for(int q=0;q<nst;q++){ int n=st[q].n; for(int i=0;i<n;i++){ Pt*a=&st[q].p[i],*b=&st[q].p[(i+1)%n]; if((a->y<=y)!=(b->y<=y)){ float x=a->x+(y-a->y)*(b->x-a->x)/(b->y-a->y); int k=m++; int d=b->y>a->y?1:-1; while(k>0&&xs[k-1]>x){ xs[k]=xs[k-1]; wd[k]=wd[k-1]; k--; } xs[k]=x; wd[k]=d; } } } int wn=0,k=0; size_t o=(size_t)j*GW; for(int i=bx0;i<=bx1;i++){ float x=OX+i*C; while(k<m&&xs[k]<=x){ wn+=wd[k]; k++; } S[o+i]=wn?band:-band; } } free(xs); free(wd); (void)w;
  for(int q=0;q<nst;q++){ int n=st[q].n; for(int i=0;i<n;i++){ Pt*a=&st[q].p[i],*b=&st[q].p[(i+1)%n]; int ia=(int)ceilf((fminf(a->x,b->x)-band-OX)/C),ib=(int)floorf((fmaxf(a->x,b->x)+band-OX)/C),ja=(int)ceilf((fminf(a->y,b->y)-band-OY)/C),jb=(int)floorf((fmaxf(a->y,b->y)+band-OY)/C); if(ia<bx0)ia=bx0; if(ib>bx1)ib=bx1; if(ja<by0)ja=by0; if(jb>by1)jb=by1; for(int j=ja;j<=jb;j++)for(int c=ia;c<=ib;c++){ float d=sqrtf(seg2(OX+c*C,OY+j*C,a->x,a->y,b->x,b->y)); size_t o=(size_t)j*GW+c; if(d<fabsf(S[o])) S[o]=S[o]>0?d:-d; } } }
  float sz=fminf(x1-x0,y1-y0); float amp=clampf(sz*0.012f,0.6f,4.0f)*P_ROUGH; int plain=st->fl&F_PLAIN;
  float per=STYLE=='R'?clampf(sz*0.30f,64,150):clampf(sz*0.24f,40,120);
  for(int j=by0;j<=by1;j++)for(int i=bx0;i<=bx1;i++){ size_t o=(size_t)j*GW+i; float x=OX+i*C,y=OY+j*C; float f=S[o]; if(f<=-band+0.01f) continue; f+=amp*n2(seed+5,x/26,y/26); float dx=0,dy=0;
    if(!plain&&sz>120){ if(STYLE=='R'){ // stripes bend round the body like tail rings
        float cx=(x0+x1)*0.5f; float bend=(x-cx)/(0.5f*(x1-x0)+1); float v=(y-y0)+0.16f*sz*bend*bend+0.03f*sz*bend; float ph=v/per-0.42f; float fr=ph-floorf(ph+0.5f); int id=(int)floorf(ph+0.5f); float g=clampf(per*0.085f,5.5f,11); float zig=0.05f*per*tri(x/(per*0.5f)+rnd(seed,id+77)); float dd=fabsf(fr*per+zig*0.5f)-g; if(id>=0){ if(dd<f+3){ float s=fr>0?-1:1; dy=s*(g+3); } if(dd<f) f=dd; } }
      else { // starved bristle marks along the sweep
        float a=0.42f; float u=x*cosf(a)+y*sinf(a),v=-x*sinf(a)+y*cosf(a); float ph=v/per; int id=(int)floorf(ph); float fr=(ph-id)*per; float off=per*(0.25f+0.5f*rnd(seed,id+31)); float um=rnd(seed,id+51)*0.7f; float c0=(x0+(x1-x0)*um)*cosf(a)+(y0+(y1-y0)*0.5f)*sinf(a); float hl=sz*(0.12f+0.22f*rnd(seed,id+71)); float q=(u-c0)/hl; if(fabsf(q)<1){ float ww=clampf(sz*0.011f,2.2f,6.5f)*(1-q*q); float dd=fabsf(fr-off+3*vnoise(seed+id,u/40))-ww; if(dd<f) f=dd; } } }
    if(f>F[o]){ F[o]=f; AX[o]=dx; AY[o]=dy; } }
}

// ===================== contour tracing ===============================================
typedef struct { float x,y; } V2;
static V2*VP; static int VN,VC; static int32_t*TOUCH; static int TN_,TC;
static inline V2 edgept(int e){ int c=e>>1; int i=c%GW,j=c/GW; V2 v; if(e&1){ float a=F[c],b=F[c+GW]; float t=a/(a-b); v.x=OX+i*C; v.y=OY+(j+t)*C; } else { float a=F[c],b=F[c+1]; float t=a/(a-b); v.x=OX+(i+t)*C; v.y=OY+j*C; } return v; }
typedef struct { float x,y; int on; } Op; static Op*OP; static int ON,OC;
static void emit(float x,float y,int on){ if(ON>=OC){ OC=OC*2+1024; OP=realloc(OP,sizeof(Op)*OC);} OP[ON].x=x; OP[ON].y=y; OP[ON].on=on; ON++; }
static V2 tangent(V2*p,int n,int i,int dir,int closed){ // one-sided (dir +-1) or centred (0)
  V2 a,b; int r=3; if(dir==0){ a=p[((i-2)%n+n)%n]; b=p[(i+2)%n]; } else { int m=i+dir*r; if(!closed){ if(m<0)m=0; if(m>n-1)m=n-1; } m=((m%n)+n)%n; if(dir>0){a=p[i];b=p[m];}else{a=p[m];b=p[i];} } V2 t={b.x-a.x,b.y-a.y}; float l=hypotf(t.x,t.y); if(l<1e-6f){t.x=1;t.y=0;}else{t.x/=l;t.y/=l;} return t; }
static void fitq(V2*p,int a,int b,V2 t0,V2 t1,float tol,int depth){ // p[a..b] open, tangents forward
  V2 A=p[a],B=p[b]; float dx=B.x-A.x,dy=B.y-A.y,L=hypotf(dx,dy); float md=0; int mi=(a+b)/2; if(L<1e-4f) L=1e-4f; for(int i=a+1;i<b;i++){ float d=L>C*1.5f?fabsf((p[i].x-A.x)*dy-(p[i].y-A.y)*dx)/L:hypotf(p[i].x-A.x,p[i].y-A.y); if(d>md){md=d;mi=i;} }
  if(md<tol*0.62f||b-a<2){ emit(B.x,B.y,1); return; }
  float cr=t0.x*t1.y-t0.y*t1.x; int ok=0; V2 c={0,0}; if(fabsf(cr)>0.02f&&L>C*1.5f){ float s=(dx*t1.y-dy*t1.x)/cr; float u=(dx*t0.y-dy*t0.x)/cr; u=-u; // A + s t0 = B - u t1
    c.x=A.x+s*t0.x; c.y=A.y+s*t0.y; if(s>0.12f*L&&u>0.12f*L&&s<1.6f*L&&u<1.6f*L) ok=1; }
  if(ok&&L>1e-3f){ float q=((c.x-A.x)*dx+(c.y-A.y)*dy)/L,hh=fabsf((c.x-A.x)*dy-(c.y-A.y)*dx)/L,o=q-L>-q?q-L:-q; if(o>3&&o>1.5f*hh) ok=0; }      // no curve shoots past its end: that left hairlines at corners
  if(L<=C*1.5f) ok=0;
  if(!ok&&b-a>=2&&L>C*1.5f){ // fall back: control from the widest point
    c.x=2*p[mi].x-0.5f*(A.x+B.x); c.y=2*p[mi].y-0.5f*(A.y+B.y); ok=1; float q=((c.x-A.x)*dx+(c.y-A.y)*dy)/L,hh=fabsf((c.x-A.x)*dy-(c.y-A.y)*dx)/L,o=q-L>-q?q-L:-q; if(o>3&&o>1.5f*hh) ok=0; }
  float err=0; int ei=mi; if(ok){ V2 q[17]; for(int k=0;k<=16;k++){ float t=k/16.f,m=1-t; q[k].x=m*m*A.x+2*m*t*c.x+t*t*B.x; q[k].y=m*m*A.y+2*m*t*c.y+t*t*B.y; } int hint=0; for(int i=a+1;i<b;i++){ float best=1e9; int s0=hint>2?hint-2:0; int s1=hint+5<16?hint+5:16; for(int k=s0;k<s1;k++){ float d=seg2(p[i].x,p[i].y,q[k].x,q[k].y,q[k+1].x,q[k+1].y); if(d<best){best=d;hint=k;} } if(best>err){err=best;ei=i;} } err=sqrtf(err); if(err<tol){ emit(c.x,c.y,0); emit(B.x,B.y,1); return; } }
  if(depth>14||b-a<4){ emit(p[mi].x,p[mi].y,1); emit(B.x,B.y,1); return; }
  int m=mi; if(m-a<2)m=a+2; if(b-m<2)m=b-2; (void)ei; V2 tm={p[m+1].x-p[m-1].x,p[m+1].y-p[m-1].y}; if(m-a>=2&&b-m>=2){ tm.x=p[m+2].x-p[m-2].x; tm.y=p[m+2].y-p[m-2].y; } float l=hypotf(tm.x,tm.y); if(l>1e-6f){tm.x/=l;tm.y/=l;}
  fitq(p,a,m,t0,tm,tol,depth+1); fitq(p,m,b,tm,t1,tol,depth+1); }
static V2*W1; static int W1C;
static FILE*fo; static void w16(int v){ int16_t a=(int16_t)v; fwrite(&a,2,1,fo);} static void w32(uint32_t v){ fwrite(&v,4,1,fo);}
static void sample_axis(float x,float y,float*dx,float*dy){ // find displacement stored at the nearest inked cell
  int i=(int)floorf((x-OX)/C),j=(int)floorf((y-OY)/C); float bx=0,by=0,bs=1e9; for(int b=-1;b<=2;b++)for(int a=-1;a<=2;a++){ int q=i+a,r=j+b; if(q<0||r<0||q>=GW||r>=GH) continue; size_t c=(size_t)r*GW+q; if(F[c]<-C*0.8f) continue; float d=hypotf(OX+q*C-x,OY+r*C-y)+fabsf(F[c])*0.6f; if(d<bs){bs=d;bx=AX[c];by=AY[c];} } *dx=bx;*dy=by; }
static void grad(float x,float y,float*gx,float*gy){ float u=(x-OX)/C,v=(y-OY)/C; int i=(int)floorf(u),j=(int)floorf(v); if(i<1)i=1; if(j<1)j=1; if(i>GW-3)i=GW-3; if(j>GH-3)j=GH-3; float sx=0,sy=0; for(int b=0;b<2;b++)for(int a=0;a<2;a++){ size_t c=(size_t)(j+b)*GW+i+a; float l=F[c-1],r=F[c+1],d=F[c-GW],t=F[c+GW]; l=clampf(l,-3*C,3*C); r=clampf(r,-3*C,3*C); d=clampf(d,-3*C,3*C); t=clampf(t,-3*C,3*C); sx+=r-l; sy+=t-d; } float l=hypotf(sx,sy); if(l<1e-6f){*gx=0;*gy=0;return;} *gx=-sx/l; *gy=-sy/l; }

typedef struct { int nc,np; } Cnt; static int *EP; static int EPC;
static void trace_and_write(uint32_t key,float adv,float tol){
  // zero-level safety
  size_t N=(size_t)GW*GH; for(size_t c=0;c<N;c++) if(F[c]==0) F[c]=1e-4f;
  TN_=0; for(int j=0;j+1<GH;j++){ size_t o=(size_t)j*GW; for(int i=0;i+1<GW;i++){ size_t c=o+i; int k=(F[c]>0)|((F[c+1]>0)<<1)|((F[c+GW+1]>0)<<2)|((F[c+GW]>0)<<3); if(k==0||k==15) continue; int B=(int)(c*2),T=(int)((c+GW)*2),Lf=(int)(c*2+1),R=(int)((c+1)*2+1); int s[2],e[2],n=1; switch(k){ case 1:s[0]=Lf;e[0]=B;break; case 2:s[0]=B;e[0]=R;break; case 3:s[0]=Lf;e[0]=R;break; case 4:s[0]=R;e[0]=T;break; case 6:s[0]=B;e[0]=T;break; case 7:s[0]=Lf;e[0]=T;break; case 8:s[0]=T;e[0]=Lf;break; case 9:s[0]=T;e[0]=B;break; case 11:s[0]=T;e[0]=R;break; case 12:s[0]=R;e[0]=Lf;break; case 13:s[0]=R;e[0]=B;break; case 14:s[0]=B;e[0]=Lf;break; case 5:{ float m=F[c]+F[c+1]+F[c+GW]+F[c+GW+1]; n=2; if(m>0){s[0]=Lf;e[0]=T;s[1]=R;e[1]=B;}else{s[0]=Lf;e[0]=B;s[1]=R;e[1]=T;} break;} default:{ float m=F[c]+F[c+1]+F[c+GW]+F[c+GW+1]; n=2; if(m>0){s[0]=B;e[0]=Lf;s[1]=T;e[1]=R;}else{s[0]=B;e[0]=R;s[1]=T;e[1]=Lf;} } }
      for(int q=0;q<n;q++){ if(TN_>=TC){TC=TC*2+4096;TOUCH=realloc(TOUCH,4*TC);} NX[s[q]]=e[q]; TOUCH[TN_++]=s[q]; } } }
  static int32_t*xs=0,*ys=0; static uint8_t*onf=0; static int oc=0; int np=0,nc=0; int minx=32767,miny=32767,maxx=-32768,maxy=-32768;
  for(int q=0;q<TN_;q++){ int st=TOUCH[q]; if(NX[st]<0) continue; VN=0; int e=st; while(NX[e]>=0){ int nx=NX[e]; NX[e]=-1; if(VN>=VC){VC=VC*2+4096;VP=realloc(VP,sizeof(V2)*VC);} VP[VN++]=edgept(e); e=nx; if(e==st) break; }
    if(VN<6) continue; double ar=0; for(int i=0;i<VN;i++){ V2 a=VP[i],b=VP[(i+1)%VN]; ar+=a.x*b.y-b.x*a.y; } ar*=0.5; if(fabs(ar)<P_MINA) continue;
    // drop coincident points
    int m=0; for(int i=0;i<VN;i++){ if(m&&hypotf(VP[i].x-VP[m-1].x,VP[i].y-VP[m-1].y)<C*0.16f) continue; VP[m++]=VP[i]; } while(m>3&&hypotf(VP[0].x-VP[m-1].x,VP[0].y-VP[m-1].y)<C*0.16f) m--; int n=m; if(n<6) continue;
    if(W1C<n*2+16){ W1C=n*3+256; W1=realloc(W1,sizeof(V2)*W1C); }
    // corners
    static uint8_t*cor=0; static int cc=0; static float*cv=0; if(cc<n){ cc=n*2+64; cor=realloc(cor,cc); cv=realloc(cv,sizeof(float)*cc);} int r=n>24?3:2; for(int i=0;i<n;i++){ V2 a=VP[(i-r+n)%n],b=VP[i],c=VP[(i+r)%n]; float ux=b.x-a.x,uy=b.y-a.y,vx=c.x-b.x,vy=c.y-b.y; float d=(ux*vx+uy*vy)/(hypotf(ux,uy)*hypotf(vx,vy)+1e-6f); cv[i]=d; }
    int nco=0; for(int i=0;i<n;i++){ cor[i]=0; if(cv[i]<0.70f){ int mx=1; for(int z=-r;z<=r;z++){ int w=(i+z+n)%n; if(cv[w]<cv[i]||(cv[w]==cv[i]&&z<0)){mx=0;break;} } if(mx){cor[i]=1;nco++;} } }
    // smooth everything but the corners
    for(int it=0;it<2;it++){ for(int i=0;i<n;i++){ if(cor[i]){W1[i]=VP[i];continue;} V2 a=VP[(i-1+n)%n],b=VP[i],c=VP[(i+1)%n]; W1[i].x=(a.x+2*b.x+c.x)*0.25f; W1[i].y=(a.y+2*b.y+c.y)*0.25f; } memcpy(VP,W1,sizeof(V2)*n); }
    // sharpen corners by meeting the two flanks
    for(int i=0;i<n&&n>14;i++) if(cor[i]){ V2 a=VP[(i-5+n)%n],b=VP[(i-2+n)%n],c=VP[(i+2)%n],d=VP[(i+5)%n]; float ux=b.x-a.x,uy=b.y-a.y,vx=c.x-d.x,vy=c.y-d.y; float cr=ux*vy-uy*vx; if(fabsf(cr)>1e-3f){ float t=((d.x-a.x)*vy-(d.y-a.y)*vx)/cr; V2 p={a.x+ux*t,a.y+uy*t}; float dd=hypotf(p.x-VP[i].x,p.y-VP[i].y); if(dd<C*1.5f){ VP[i]=p; } } }
    // rotate so that we start on a corner
    int s0=0; for(int i=0;i<n;i++) if(cor[i]){s0=i;break;} for(int i=0;i<n;i++) W1[i]=VP[(i+s0)%n]; W1[n]=W1[0]; W1[n+1]=W1[1]; ON=0; int*ci=malloc(sizeof(int)*(nco+3)); int k=0; if(nco){ for(int i=0;i<n;i++) if(cor[(i+s0)%n]) ci[k++]=i; ci[k]=n; } else { ci[0]=0; k=2; ci[1]=n/2; ci[2]=n; }
    for(int z=0;z<k;z++){ int a=ci[z],b=ci[z+1]; if(b<=a) continue; V2 t0,t1; if(nco){ int f=a+3<b?a+3:b; int g=b-3>a?b-3:a; t0.x=W1[f].x-W1[a].x; t0.y=W1[f].y-W1[a].y; t1.x=W1[b].x-W1[g].x; t1.y=W1[b].y-W1[g].y; } else { V2 u=W1[(a+2)%n],v=W1[(a-2+n)%n]; t0.x=u.x-v.x; t0.y=u.y-v.y; u=W1[(b+2)%n]; v=W1[(b-2+n)%n]; t1.x=u.x-v.x; t1.y=u.y-v.y; } float l=hypotf(t0.x,t0.y)+1e-9f; t0.x/=l;t0.y/=l; l=hypotf(t1.x,t1.y)+1e-9f; t1.x/=l;t1.y/=l; fitq(W1,a,b,t0,t1,tol,0); }
    free(ci); if(ON<2) continue;
    // drop on-curve points that TrueType can imply, round, drop repeats
    int base=np; if(np+ON+4>oc){ oc=(np+ON)*2+1024; xs=realloc(xs,4*oc); ys=realloc(ys,4*oc); onf=realloc(onf,oc); }
    for(int i=0;i<ON;i++){ Op*o=&OP[i]; if(o->on){ Op*a=&OP[(i-1+ON)%ON],*b=&OP[(i+1)%ON]; if(!a->on&&!b->on){ float mx=(a->x+b->x)*0.5f,my=(a->y+b->y)*0.5f; if(hypotf(mx-o->x,my-o->y)<0.9f) continue; } } int X=(int)lrintf(o->x),Y=(int)lrintf(o->y); if(np>base&&xs[np-1]==X&&ys[np-1]==Y&&onf[np-1]==o->on) continue; xs[np]=X; ys[np]=Y; onf[np]=o->on; np++; }
    while(np-base>1&&xs[np-1]==xs[base]&&ys[np-1]==ys[base]&&onf[np-1]==onf[base]) np--; if(np-base<3){ int onn=0; for(int i=base;i<np;i++) onn+=onf[i]; if(np-base<2||onn>1||np-base<3){ np=base; continue; } }
    if(nc>=EPC){EPC=EPC*2+256;EP=realloc(EP,4*EPC);} EP[nc++]=np-1; for(int i=base;i<np;i++){ if(xs[i]<minx)minx=xs[i]; if(xs[i]>maxx)maxx=xs[i]; if(ys[i]<miny)miny=ys[i]; if(ys[i]>maxy)maxy=ys[i]; } }
  if(!np){minx=miny=maxx=maxy=0;}
  w32(key); w16((int)lrintf(adv)); w16(minx);w16(miny);w16(maxx);w16(maxy); w16(nc); w16(np); w16((int)P_AXIS); for(int i=0;i<nc;i++) w16(EP[i]); fwrite(onf,1,np,fo); for(int i=0;i<np;i++) w16(xs[i]); for(int i=0;i<np;i++) w16(ys[i]);
  if(P_AXIS>0){ static int16_t*ax=0,*ay=0; static int ac=0; if(ac<np){ac=np*2+64;ax=realloc(ax,2*ac);ay=realloc(ay,2*ac);} for(int i=0;i<np;i++){ float dx=0,dy=0; if(STYLE=='R') sample_axis(xs[i],ys[i],&dx,&dy); else { grad(xs[i],ys[i],&dx,&dy); dx*=P_BLEED; dy*=P_BLEED; } ax[i]=(int16_t)lrintf(dx); ay[i]=(int16_t)lrintf(dy); } fwrite(ax,2,np,fo); fwrite(ay,2,np,fo); }
}

// fracture: turn a soft curve into the broken straights of a textura hand
static int rdp_mark(Pt*p,uint8_t*k,int a,int b,float eps){ if(b-a<2) return 0; float dx=p[b].x-p[a].x,dy=p[b].y-p[a].y,L=hypotf(dx,dy); float md=-1; int mi=a; for(int i=a+1;i<b;i++){ float d=L>1e-3f?fabsf((p[i].x-p[a].x)*dy-(p[i].y-p[a].y)*dx)/L:hypotf(p[i].x-p[a].x,p[i].y-p[a].y); if(d>md){md=d;mi=i;} } if(md>eps){ k[mi]=1; rdp_mark(p,k,a,mi,eps); rdp_mark(p,k,mi,b,eps); return 1; } return 0; }
static void fracture(Stroke*s,float eps){ int n=s->n; if(n<4||(s->fl&F_RAW)) return; float L=0; for(int i=0;i+1<n;i++) L+=hypotf(s->p[i+1].x-s->p[i].x,s->p[i+1].y-s->p[i].y); eps=fminf(eps,L*0.075f); if(eps<3) return; uint8_t*k=calloc(n,1); k[0]=k[n-1]=1; if(s->fl&F_CLOSED){ // split a loop at its extremes
    int a=0,b=0; for(int i=0;i<n;i++){ if(s->p[i].x+s->p[i].y*0.8f<s->p[a].x+s->p[a].y*0.8f)a=i; if(s->p[i].x+s->p[i].y*0.8f>s->p[b].x+s->p[b].y*0.8f)b=i; } if(a>b){int t=a;a=b;b=t;} k[a]=k[b]=1; rdp_mark(s->p,k,a,b,eps); Pt*r=malloc(sizeof(Pt)*(n+1)); uint8_t*kk=calloc(n+1,1); int m=0; for(int i=b;i!=a;i=(i+1)%n) r[m++]=s->p[i]; r[m]=s->p[a]; kk[0]=kk[m]=1; rdp_mark(r,kk,0,m,eps); for(int i=0;i<=m;i++) if(kk[i]) k[(b+i)%n]=1; free(r);free(kk); } else rdp_mark(s->p,k,0,n-1,eps);
  // keep a breath of the original curve so that it reads as written, not as cut
  int prev=-1; for(int i=0;i<n;i++) if(k[i]){ if(prev>=0){ Pt a=s->p[prev],b=s->p[i]; float l=0; for(int q=prev;q<i;q++) l+=hypotf(s->p[q+1].x-s->p[q].x,s->p[q+1].y-s->p[q].y); float c=0; Pt last=s->p[prev]; for(int q=prev+1;q<i;q++){ Pt o=s->p[q]; c+=hypotf(o.x-last.x,o.y-last.y); last=o; float t=l>0?c/l:0; float lx=a.x+(b.x-a.x)*t,ly=a.y+(b.y-a.y)*t; s->p[q].x=lx+(o.x-lx)*0.24f; s->p[q].y=ly+(o.y-ly)*0.24f; } } prev=i; } free(k); }

int main(int c,char**v){ if(c<4){fprintf(stderr,"usage\n");return 1;} STYLE=v[1][0]; for(int i=4;i<c;i++){ char*e=strchr(v[i],'='); if(!e) continue; *e=0; int ok=0; for(int q=0;PARAMS[q].n;q++) if(!strcmp(PARAMS[q].n,v[i])){*PARAMS[q].v=atof(e+1);ok=1;} if(!ok){fprintf(stderr,"bad param %s\n",v[i]);return 2;} }
  FILE*fi=fopen(v[2],"rb"); fo=fopen(v[3],"wb"); if(!fi||!fo){perror("open");return 1;} static char bi[1<<20],bo[1<<20]; setvbuf(fi,bi,_IOFBF,1<<20); setvbuf(fo,bo,_IOFBF,1<<20); char mg[4]; uint32_t cnt; if(fread(mg,1,4,fi)!=4||fread(&cnt,4,1,fi)!=1) return 1; fwrite("OUB1",1,4,fo); w32(cnt);
  Stroke*st=0; int sc=0; for(uint32_t g=0;g<cnt;g++){ uint32_t key,seed; float hs,adv; uint16_t gf,ns; if(fread(&key,4,1,fi)!=1) break; if(fread(&seed,4,1,fi)!=1||fread(&hs,4,1,fi)!=1||fread(&adv,4,1,fi)!=1||fread(&gf,2,1,fi)!=1||fread(&ns,2,1,fi)!=1) break; if(ns+1>sc){ st=realloc(st,sizeof(Stroke)*(ns*2+8)); for(int i=sc;i<ns*2+8;i++) st[i].p=0; sc=ns*2+8; }
    float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; for(int i=0;i<ns;i++){ uint8_t h[4]; uint16_t n; float a; if(fread(h,1,4,fi)!=4||fread(&n,2,1,fi)!=1||fread(&a,4,1,fi)!=1) return 5; st[i].kind=h[0]; st[i].st=h[1]; st[i].en=h[2]; st[i].fl=h[3]; st[i].n=n; st[i].ang=a; st[i].p=realloc(st[i].p,sizeof(Pt)*(n+2)); if(fread(st[i].p,sizeof(Pt),n,fi)!=n) return 5; for(int q=0;q<n;q++){ Pt*p=&st[i].p[q]; float ex=st[i].kind==K_DOT?p->w*1.4f:0; if(p->x-ex<x0)x0=p->x-ex; if(p->x+ex>x1)x1=p->x+ex; if(p->y-ex<y0)y0=p->y-ex; if(p->y+ex>y1)y1=p->y+ex; } }
    if(!ns){ w32(key); w16((int)lrintf(adv)); for(int i=0;i<4;i++) w16(0); w16(0);w16(0);w16((int)P_AXIS); continue; }
    float H=P_H*hs; C=P_CELL; if((gf&1)) C=P_CELL*0.75f; float m=H*2.1f+26+(P_THORN>0?40:0); if((x1-x0+2*m)*(y1-y0+2*m)/(C*C)>6e6f) C=sqrtf((x1-x0+2*m)*(y1-y0+2*m)/6e6f); OX=floorf((x0-m)/C)*C+0.013f; OY=floorf((y0-m)/C)*C+0.017f; GW=(int)ceilf((x1+m-OX)/C)+2; GH=(int)ceilf((y1+m-OY)/C)+2; size_t N=(size_t)GW*GH; ensure(N); tensure(N); for(size_t i=0;i<N;i++) F[i]=FAR; memset(AX,0,N*4); memset(AY,0,N*4); for(size_t i=0;i<N*2;i++) NX[i]=-1;
    if(P_FRAC>0) for(int i=0;i<ns;i++) if(st[i].kind==K_STROKE) fracture(&st[i],P_FRAC*clampf(H/46.f,0.5f,1.2f));
    build_limits(st,ns,H); float Hw=HG;
    for(int i=0;i<ns;i++){ uint32_t sd=hsh(seed*31+i*7+key*13); switch(st[i].kind){ case K_FILL:{ int j=i+1; while(j<ns&&st[j].kind==K_FILL&&!(st[j].fl&F_NEWGRP)) j++; ink_fill(st+i,j-i,sd,H); i=j-1; break; }
        case K_DOT: if(STYLE=='R') ink_ball(st[i].p[0].x,st[i].p[0].y,st[i].p[0].w,sd,st[i].fl&F_PLAIN); else ink_diamond(st[i].p[0].x,st[i].p[0].y,st[i].p[0].w,sd); break;
        case K_CUT:{ float L; int k=resample(&st[i],C*1.6f,&L); float px0=1e9,py0=1e9,px1=-1e9,py1=-1e9,mh=0; for(int q=0;q<k;q++){ float h=SM[q].w; if(h>mh)mh=h; } mh+=C*3; for(int q=0;q<k;q++){ if(SM[q].x-mh<px0)px0=SM[q].x-mh; if(SM[q].x+mh>px1)px1=SM[q].x+mh; if(SM[q].y-mh<py0)py0=SM[q].y-mh; if(SM[q].y+mh>py1)py1=SM[q].y+mh; } win_open(px0,py0,px1,py1); for(int q=0;q+1<k;q++) put_cap(SM[q].x,SM[q].y,SM[q].w,SM[q+1].x,SM[q+1].y,SM[q+1].w); merge_cut(); break; }
        case K_HAIR:{ float L; int k=resample(&st[i],C*1.6f,&L); float px0=1e9,py0=1e9,px1=-1e9,py1=-1e9,mh=0; for(int q=0;q<k;q++) if(SM[q].w>mh)mh=SM[q].w; mh+=C*3; for(int q=0;q<k;q++){ if(SM[q].x-mh<px0)px0=SM[q].x-mh; if(SM[q].x+mh>px1)px1=SM[q].x+mh; if(SM[q].y-mh<py0)py0=SM[q].y-mh; if(SM[q].y+mh>py1)py1=SM[q].y+mh; } win_open(px0,py0,px1,py1); for(int q=0;q+1<k;q++) put_cap(SM[q].x,SM[q].y,SM[q].w,SM[q+1].x,SM[q+1].y,SM[q+1].w); merge_union(0,0); break; }
        default: if(st[i].n<2){ if(STYLE=='R') ink_ball(st[i].p[0].x,st[i].p[0].y,H*st[i].p[0].w,sd,0); else ink_diamond(st[i].p[0].x,st[i].p[0].y,H*st[i].p[0].w,sd); } else { float hh=(st[i].fl&F_NOLIM)?H:Hw; if(STYLE=='R') ink_tail(&st[i],i,hh,sd,0); else ink_nib(&st[i],i,hh,sd); } } }
    for(int i=0;i<ns;i++) if(LIM[i]) free(LIM[i]);
    if(P_BLUR>0){ for(int it=0;it<(int)P_BLUR;it++){ for(int j=1;j+1<GH;j++){ size_t o=(size_t)j*GW; for(int i=1;i+1<GW;i++){ size_t q=o+i; float a=clampf(F[q],-9,9); S[q]=(4*a+2*(clampf(F[q-1],-9,9)+clampf(F[q+1],-9,9)+clampf(F[q-GW],-9,9)+clampf(F[q+GW],-9,9))+clampf(F[q-GW-1],-9,9)+clampf(F[q-GW+1],-9,9)+clampf(F[q+GW-1],-9,9)+clampf(F[q+GW+1],-9,9))/16; } } for(int j=1;j+1<GH;j++) memcpy(F+(size_t)j*GW+1,S+(size_t)j*GW+1,(GW-2)*4); } }
    trace_and_write(key,adv,(gf&1)?P_TOL*0.8f:P_TOL); }
  fclose(fo); fclose(fi); return 0; }
