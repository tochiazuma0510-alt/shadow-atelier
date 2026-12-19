/* External-owner GF(3) worker v9. Durable files are read-only inputs. */
#include <errno.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

#define HLEN 88u
#define MAX_WIDTH 36288u
#define MAX_COMPANION_WIDTH 48384u
#define MAX_RANK 4095u
static uint8_t SUB[3][81][81], SCALE2[81], FIRST[81];
static uint8_t *WIRE_BODY; static size_t WIRE_BODY_CAP;
static uint16_t *LEDGER;
static void init_tables(void) {
    unsigned a,b,c,i; for(a=0;a<81u;++a){
        unsigned x=a; for(i=0;i<4u;++i){ if(x%3u){FIRST[a]=(uint8_t)i;break;} x/=3u; }
        x=a; for(i=0;i<4u;++i){ unsigned d=(2u*(x%3u))%3u; SCALE2[a]=(uint8_t)(SCALE2[a]+d*(i==0?1u:i==1?3u:i==2?9u:27u)); x/=3u; }
        for(b=0;b<81u;++b) for(c=0;c<81u;++c){ unsigned q=0,aa=a,bb=b; for(i=0;i<4u;++i){ int z=(int)(aa%3u)-(int)(bb%3u); z=(z%3+3)%3; q+=(unsigned)z*(i==0?1u:i==1?3u:i==2?9u:27u); aa/=3u;bb/=3u; } SUB[0][b][c]=(uint8_t)b; SUB[1][b][c]=(uint8_t)q; q=0; aa=b;bb=c; for(i=0;i<4u;++i){ int z=(int)(aa%3u)-2*(int)(bb%3u); z=(z%3+3)%3; q+=(unsigned)z*(i==0?1u:i==1?3u:i==2?9u:27u); aa/=3u;bb/=3u; } SUB[2][b][c]=(uint8_t)q; }
    }
}
typedef struct { uint8_t *p, *g; uint64_t lead, id; } Pivot;

/* 1=full, 0=clean zero-byte EOF, -1=partial/error. */
static int read_full(FILE *f, void *v, size_t n) {
    uint8_t *p = (uint8_t *)v; size_t k = 0, got;
    while (k < n) { got = fread(p + k, 1, n - k, f); if (!got) return k ? -1 : (feof(f) ? 0 : -1); k += got; }
    return 1;
}
static int write_full(FILE *f, const void *v, size_t n) { return n == 0 || fwrite(v, 1, n, f) == n; }
static uint64_t get64(const uint8_t *p) {
    uint64_t x = 0; unsigned i; for (i = 0; i < 8; ++i) x |= ((uint64_t)p[i]) << (8u * i); return x;
}
static void put64(uint8_t *p, uint64_t x) {
    unsigned i; for (i = 0; i < 8; ++i) p[i] = (uint8_t)(x >> (8u * i));
}
static void put16(uint8_t *p, uint16_t x) { p[0] = (uint8_t)x; p[1] = (uint8_t)(x >> 8); }
static int u64(const char *s, uint64_t *out) {
    char *e; unsigned long long x; const char *p;
    if (!s || !*s) return 0;
    for (p=s; *p; ++p) if (*p < '0' || *p > '9') return 0;
    errno = 0; e = NULL; x = strtoull(s, &e, 10);
    if (errno == ERANGE || e == s || *e) return 0;
    *out = (uint64_t)x; return 1;
}
static int trit(const uint8_t *r, uint64_t t) {
    static const unsigned w[4] = {1u, 3u, 9u, 27u};
    return (int)((r[t / 4u] / w[t % 4u]) % 3u);
}
static uint8_t pack4(const int *v) { return (uint8_t)(v[0] + 3*v[1] + 9*v[2] + 27*v[3]); }
static uint8_t subbyte(uint8_t a, int c, uint8_t b) {
    static const unsigned w[4] = {1u, 3u, 9u, 27u}; int x[4], y[4], z[4], i;
    if (a<=80u && b<=80u && c>=1 && c<=2) return SUB[c][a][b];
    for (i = 0; i < 4; ++i) {
        x[i] = (a / w[i]) % 3; y[i] = (b / w[i]) % 3;
        z[i] = (x[i] - c*y[i]) % 3; if (z[i] < 0) z[i] += 3;
    }
    return pack4(z);
}
static uint8_t twice(uint8_t a) {
    static const unsigned w[4] = {1u, 3u, 9u, 27u}; int z[4], i;
    if(a<=80u) return SCALE2[a];
    for (i = 0; i < 4; ++i) z[i] = (2 * ((a / w[i]) % 3)) % 3;
    return pack4(z);
}
static uint64_t first(const uint8_t *r, uint64_t width) {
    uint64_t b, n=(width+3u)/4u; for(b=0;b<n;++b) if(r[b]) return b*4u+FIRST[r[b]]; return width;
}
static uint64_t first_from(const uint8_t *r, uint64_t width, uint64_t *cursor) {
    uint64_t b=*cursor, n=(width+3u)/4u; if(b>n)b=n; for(;b<n;++b) if(r[b]) {*cursor=b; return b*4u+FIRST[r[b]];} *cursor=n; return width;
}
static int bytes_ok(const uint8_t *r, uint64_t n) {
    uint64_t i; for (i = 0; i < n; ++i) if (r[i] > 80u) return 0; return 1;
}
static int add_ok(uint64_t a, uint64_t b, uint64_t cap, uint64_t *z) {
    if (b > UINT64_MAX-a || a+b > cap) return 0; *z = a+b; return 1;
}
static int mul_u64(uint64_t a, uint64_t b, uint64_t *z) {
    if (b && a > UINT64_MAX / b) return 0; *z = a*b; return 1;
}
static int size_ok(uint64_t a, size_t *z) {
    if (a > (uint64_t)SIZE_MAX) return 0; *z = (size_t)a; return 1;
}
static int response(uint8_t status, uint64_t id, uint64_t offers, uint64_t accepted,
                    uint64_t pivot, uint64_t lead, uint64_t lc, uint64_t scale,
                    uint64_t nq, const uint16_t *q, const uint8_t *primary, uint64_t pn,
                    const uint8_t *companion, uint64_t cn) {
    uint8_t h[HLEN] = {0}; uint64_t i, body_len;
    if (nq > MAX_RANK || (primary && !bytes_ok(primary,pn)) || (companion && !bytes_ok(companion,cn))) return 0;
    memcpy(h, "EOW9", 4); h[4] = 9; h[5] = status;
    put64(h+8,id); put64(h+16,offers); put64(h+24,accepted); put64(h+32,pivot);
    put64(h+40,lead); put64(h+48,lc); put64(h+56,scale); put64(h+64,nq);
    put64(h+72,pn); put64(h+80,cn);
    if (!write_full(stdout,h,HLEN)) return 0;
    if (!add_ok(2u*nq,pn,UINT64_MAX,&body_len)||!add_ok(body_len,cn,UINT64_MAX,&body_len)||body_len>(uint64_t)WIRE_BODY_CAP) return 0;
    for (i=0;i<nq;++i) put16(WIRE_BODY+2u*i,q[i]);
    if (pn) memcpy(WIRE_BODY+2u*nq,primary,(size_t)pn); if (cn) memcpy(WIRE_BODY+2u*nq+(size_t)pn,companion,(size_t)cn);
    if (!write_full(stdout,WIRE_BODY,(size_t)body_len)) return 0;
    return fflush(stdout)==0;
}
static int file_len(FILE *f, uint64_t *n) {
    long a; if (fseek(f,0,SEEK_END)!=0) return 0; a=ftell(f);
    if (a<0 || fseek(f,0,SEEK_SET)!=0) return 0; *n=(uint64_t)a; return 1;
}
static int load_state(const char *bp,const char *gp,const char *lp,Pivot *b,int64_t *map,
                      uint64_t accepted,uint64_t width,uint64_t cp,uint64_t cap) {
    FILE *bf=NULL,*gf=NULL,*lf=NULL; uint64_t bl=0,gl=0,ll=0,i,lead,id;
    uint8_t *p=NULL,*g=NULL,rec[16]; int ok=0; size_t pn,cn; uint64_t product;
    if (!size_ok(width/4u,&pn)||!size_ok(cp/4u,&cn)) return 0;
    if (!accepted) {
        if (bp && (bf=fopen(bp,"rb"))) { if (!file_len(bf,&bl)||bl) goto done; fclose(bf); bf=NULL; }
        if (gp && (gf=fopen(gp,"rb"))) { if (!file_len(gf,&gl)||gl) goto done; fclose(gf); gf=NULL; }
        if (lp && (lf=fopen(lp,"rb"))) { if (!file_len(lf,&ll)||ll) goto done; fclose(lf); lf=NULL; }
        return 1;
    }
    if (!bp||!lp||accepted>cap) return 0;
    bf=fopen(bp,"rb"); lf=fopen(lp,"rb"); if(cp) gf=gp?fopen(gp,"rb"):NULL;
    if(!bf||!lf||(cp&&!gf)||!file_len(bf,&bl)||!file_len(lf,&ll)||(cp&&!file_len(gf,&gl))) goto done;
    if(!mul_u64(accepted,(uint64_t)pn,&product)||bl!=product||!mul_u64(accepted,16u,&product)||ll!=product||
       (cp&&(!mul_u64(accepted,(uint64_t)cn,&product)||gl!=product))) goto done;
    p=(uint8_t*)malloc(pn); if(cp) g=(uint8_t*)malloc(cn); if(!p||(cp&&!g)) goto done;
    for(i=0;i<accepted;++i) {
        if(read_full(bf,p,pn)!=1||(cp&&read_full(gf,g,cn)!=1)||read_full(lf,rec,16)!=1) goto done;
        if(!bytes_ok(p,pn)||(cp&&!bytes_ok(g,cn))) goto done;
        lead=get64(rec); id=get64(rec+8);
        if(lead>=width||first(p,width)!=lead||trit(p,lead)!=1||map[lead]>=0) goto done;
        { uint64_t j; for(j=0;j<i;++j) if(b[j].id==id) goto done; }
        b[i].p=(uint8_t*)malloc(pn); if(cp) b[i].g=(uint8_t*)malloc(cn);
        if(!b[i].p||(cp&&!b[i].g)) goto done;
        memcpy(b[i].p,p,pn); if(cp) memcpy(b[i].g,g,cn);
        b[i].lead=lead; b[i].id=id; map[lead]=(int64_t)i;
    }
    ok=1;
done:
    free(p); free(g); if(bf)fclose(bf); if(gf)fclose(gf); if(lf)fclose(lf); return ok;
}
int main(int ac,char **av) {
    uint64_t width=0,cp=0,rankcap=0,offercap=0,bytes=0,session=0,offers=0,accepted=0,logical=0,i;
    const char *bp=NULL,*gp=NULL,*lp=NULL; int serve=0; int64_t *map=NULL; uint8_t h[HLEN],*w=NULL,*g=NULL;
    Pivot *basis=NULL;
    for(i=1;i<(uint64_t)ac;++i) {
        const char *k=av[i]; uint64_t v;
        if(!strcmp(k,"--serve")) serve=1;
        else if(i+1>=(uint64_t)ac) return 2;
        else if(!strcmp(k,"--width")) {if(!u64(av[++i],&v))return 2;width=v;}
        else if(!strcmp(k,"--companion-width")) {if(!u64(av[++i],&v))return 2;cp=v;}
        else if(!strcmp(k,"--rank-cap")) {if(!u64(av[++i],&v))return 2;rankcap=v;}
        else if(!strcmp(k,"--offer-cap")) {if(!u64(av[++i],&v))return 2;offercap=v;}
        else if(!strcmp(k,"--byte-cap")) {if(!u64(av[++i],&v))return 2;bytes=v;}
        else if(!strcmp(k,"--session")) {if(!u64(av[++i],&v))return 2;session=v;}
        else if(!strcmp(k,"--committed-offers")) {if(!u64(av[++i],&v))return 2;offers=v;}
        else if(!strcmp(k,"--committed-accepted")) {if(!u64(av[++i],&v))return 2;accepted=v;}
        else if(!strcmp(k,"--logical-bytes")) {if(!u64(av[++i],&v))return 2;logical=v;}
        else if(!strcmp(k,"--basis")) bp=av[++i];
        else if(!strcmp(k,"--companion")) gp=av[++i];
        else if(!strcmp(k,"--leads")) lp=av[++i];
        else return 2;
    }
    (void)session; init_tables();
    if(!serve||!width||width>MAX_WIDTH||width%4u||cp>MAX_COMPANION_WIDTH||cp%4u||!rankcap||rankcap>MAX_RANK||!offercap||!bytes||
       accepted>rankcap||offers>offercap||accepted>offers||logical>bytes) return 2;
#ifdef _WIN32
    _setmode(_fileno(stdin),_O_BINARY); _setmode(_fileno(stdout),_O_BINARY);
#endif
    { size_t sw,sp,sr; uint64_t z;
      if(!size_ok(width,&sw)||!size_ok(width/4u,&sp)||!size_ok(cp/4u,&sr)||
         !mul_u64(width,sizeof(*map),&z)||!size_ok(z,&sw)||!mul_u64(rankcap,sizeof(*basis),&z)||!size_ok(z,&sw)) return 2;
      map=(int64_t*)malloc((size_t)width*sizeof(*map)); basis=(Pivot*)calloc((size_t)rankcap,sizeof(*basis));
      w=(uint8_t*)malloc(sp); if(cp)g=(uint8_t*)malloc(sr);
      if(!mul_u64(rankcap,2u,&z)||!add_ok(z,width/4u,UINT64_MAX,&z)||!add_ok(z,cp/4u,UINT64_MAX,&z)||!size_ok(z,&WIRE_BODY_CAP)) { free(map);free(basis);free(w);free(g);return 2; }
      WIRE_BODY=(uint8_t*)malloc(WIRE_BODY_CAP);
      if(!mul_u64(rankcap,2u,&z)||!size_ok(z,&sw)) { free(map);free(basis);free(w);free(g);free(WIRE_BODY);return 2; }
      LEDGER=(uint16_t*)malloc(sw);
    }
    if(!map||!basis||!w||(cp&&!g)||!WIRE_BODY||!LEDGER) { free(map); free(basis); free(w); free(g); free(WIRE_BODY); free(LEDGER); return 5; }
    for(i=0;i<width;++i)map[i]=-1;
    if(!load_state(bp,gp,lp,basis,map,accepted,width,cp,rankcap)) { free(map); free(basis); free(w); free(g); free(WIRE_BODY); return 5; }
    for(;;) {
        uint64_t id,co,ca,n,lead,lc,scale,charge,next,scan=0; uint16_t *q=LEDGER; int valid=1;
        size_t pn=(size_t)(width/4u),cn=(size_t)(cp/4u);
        { int rh=read_full(stdin,h,HLEN); if(rh==0) goto clean_cleanup; if(rh!=1) { goto fatal_cleanup; } }
        if(memcmp(h,"EOR9",4)||h[4]!=9||h[6]||h[7]) goto fatal_cleanup;
        id=get64(h+8);co=get64(h+16);ca=get64(h+24);
        if(co!=offers||ca!=accepted) {if(!response(3,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; goto fatal_cleanup;}
        if(h[5]==2||h[5]==3) {
            if(id||get64(h+32)||get64(h+40)||get64(h+48)||get64(h+56)||get64(h+64)||get64(h+72)||get64(h+80)) {
                if(!response(3,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; goto fatal_cleanup;
            }
            if(!response(h[5]==2?5:6,0,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup;
            if(h[5]==3)break; continue;
        }
        if(h[5]!=1||get64(h+32)||get64(h+40)||get64(h+48)||get64(h+56)||get64(h+64)||
           get64(h+72)!=(uint64_t)pn||get64(h+80)!=(uint64_t)cn) {
            if(!response(3,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; goto fatal_cleanup;
        }
        if(read_full(stdin,w,pn)!=1||(cp&&read_full(stdin,g,cn)!=1)) goto fatal_cleanup;
        if(!bytes_ok(w,pn)||(cp&&!bytes_ok(g,cn))) {if(!response(3,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; goto fatal_cleanup;}
        {
            n=0;
            while((lead=first_from(w,width,&scan))<width) {
                uint64_t pi=(uint64_t)map[lead]; int c;
                if(map[lead]<0||pi>=accepted)break; c=trit(w,lead);
                if(c<1||c>2||n>=accepted){valid=0;break;}
                q[n++]=(uint16_t)(2u*pi+(uint64_t)c-1u);
                for(i=0;i<pn;++i)w[i]=subbyte(w[i],c,basis[pi].p[i]);
                if(cp)for(i=0;i<cn;++i)g[i]=subbyte(g[i],c,basis[pi].g[i]);
            }
            if(!valid) {q=NULL;if(!response(4,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; goto fatal_cleanup;}
            if(first_from(w,width,&scan)==width) {
                if(!add_ok(56u,2u*n,UINT64_MAX,&charge)||!add_ok(charge,8u,UINT64_MAX,&charge)) { q=NULL; goto fatal_cleanup; }
                if(!add_ok(logical,charge,bytes,&next)||offers>=offercap) {free(q); q=NULL; if(!response(2,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; continue;}
                offers++;logical=next;if(!response(0,id,offers,accepted,0,0,0,0,n,q,NULL,0,g,cn)) goto fatal_cleanup;
                continue;
            }
            lead=first_from(w,width,&scan);lc=(uint64_t)trit(w,lead);scale=lc==1?1:2;
            if(!add_ok(56u,2u*n,UINT64_MAX,&charge)||!add_ok(charge,8u,UINT64_MAX,&charge)) { q=NULL; goto fatal_cleanup; }
            { uint64_t extra; if(!add_ok((uint64_t)pn,(uint64_t)cn,UINT64_MAX,&extra)||!add_ok(extra,16u,UINT64_MAX,&extra)||!add_ok(charge,extra,UINT64_MAX,&charge)) goto fatal_cleanup; }
            if(!add_ok(logical,charge,bytes,&next)||offers>=offercap||accepted>=rankcap) {free(q); q=NULL; if(!response(2,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; continue;}
            if(scale==2){for(i=0;i<pn;++i)w[i]=twice(w[i]);if(cp)for(i=0;i<cn;++i)g[i]=twice(g[i]);}
            basis[accepted].p=(uint8_t*)malloc(pn);if(cp)basis[accepted].g=(uint8_t*)malloc(cn);
            if(!basis[accepted].p||(cp&&!basis[accepted].g)){free(basis[accepted].p);free(basis[accepted].g);q=NULL;if(!response(4,id,offers,accepted,0,0,0,0,0,NULL,NULL,0,NULL,0)) goto fatal_cleanup; goto fatal_cleanup;}
            memcpy(basis[accepted].p,w,pn);if(cp)memcpy(basis[accepted].g,g,cn);
            basis[accepted].lead=lead;basis[accepted].id=id;map[lead]=(int64_t)accepted;accepted++;offers++;logical=next;
            if(!response(1,id,offers,accepted,accepted-1,lead,lc,scale,n,q,w,pn,g,cn)){q=NULL;goto fatal_cleanup;}
        }
    }
clean_cleanup:
    for(i=0;i<accepted;++i){free(basis[i].p);free(basis[i].g);}free(map);free(basis);free(w);free(g);free(WIRE_BODY);free(LEDGER);return 0;
fatal_cleanup:
    for(i=0;i<accepted;++i){free(basis[i].p);free(basis[i].g);}free(map);free(basis);free(w);free(g);free(WIRE_BODY);free(LEDGER);return 6;
}
