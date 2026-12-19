/* External-owner GF(3) worker v4: no filesystem access by design. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <inttypes.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
#define MAX_RANK 4095ULL
typedef struct{uint8_t*p,*g;uint64_t lead,id;} B;
static uint64_t rd64(const uint8_t*p){uint64_t x=0;for(unsigned i=0;i<8;i++)x|=(uint64_t)p[i]<<(8*i);return x;}
static void wr64(uint8_t*p,uint64_t x){for(unsigned i=0;i<8;i++)p[i]=(uint8_t)(x>>(8*i));}
static int getn(FILE*f,void*p,size_t n){return n==0||fread(p,1,n,f)==n;}
static int trit(const uint8_t*r,uint64_t c){static const unsigned w[4]={1,3,9,27};return(r[c/4]/w[c%4])%3;}
static uint8_t pb(const int*v){return(uint8_t)(v[0]+3*v[1]+9*v[2]+27*v[3]);}
static uint8_t ax(uint8_t a,int c,uint8_t b){int x[4],y[4],z[4];static const unsigned w[4]={1,3,9,27};for(int i=0;i<4;i++){x[i]=(a/w[i])%3;y[i]=(b/w[i])%3;z[i]=(x[i]-c*y[i])%3;if(z[i]<0)z[i]+=3;}return pb(z);}
static uint8_t s2(uint8_t a){int z[4];static const unsigned w[4]={1,3,9,27};for(int i=0;i<4;i++)z[i]=2*((a/w[i])%3)%3;return pb(z);}
static int first(uint8_t a){for(int i=0;i<4;i++)if(trit(&a,(uint64_t)i))return i;return-1;}
static void reply(uint8_t st,uint64_t id,uint64_t pivot,uint64_t lead,uint64_t lc,uint64_t scale,uint64_t n,const uint16_t*q,const uint8_t*g,uint64_t glen){uint8_t h[64]={0};memcpy(h,"EWR4",4);h[4]=st;wr64(h+16,id);wr64(h+24,pivot);wr64(h+32,lead);wr64(h+40,lc);wr64(h+48,scale);wr64(h+56,n);fwrite(h,1,64,stdout);if(q)fwrite(q,2,(size_t)n,stdout);if(g&&glen)fwrite(g,1,(size_t)glen,stdout);if(ferror(stdout)||fflush(stdout)!=0)exit(5);}
int main(int ac,char**av){uint64_t width=0,rank=0,offers=0,cwidth=0;int serve=0;for(int i=1;i<ac;i++){if(!strcmp(av[i],"--serve"))serve=1;else if(!strcmp(av[i],"--width")&&i+1<ac)width=strtoull(av[++i],0,10);else if(!strcmp(av[i],"--rank-cap")&&i+1<ac)rank=strtoull(av[++i],0,10);else if(!strcmp(av[i],"--offer-cap")&&i+1<ac)offers=strtoull(av[++i],0,10);else if(!strcmp(av[i],"--companion-width")&&i+1<ac)cwidth=strtoull(av[++i],0,10);else return 2;}if(!serve||!width||width%4||!rank||rank>=MAX_RANK||!offers||cwidth%4)return 2;
#ifdef _WIN32
_setmode(_fileno(stdin),_O_BINARY);_setmode(_fileno(stdout),_O_BINARY);
#endif
uint64_t p=width/4,cp=cwidth/4;int64_t*map=calloc((size_t)width,sizeof(*map));B*b=calloc((size_t)rank,sizeof(*b));uint8_t*w=malloc((size_t)p),*g=cwidth?malloc((size_t)cp):0;uint64_t accepted=0,count=0;if(!map||!b||!w||(cwidth&&!g))return 5;for(uint64_t i=0;i<width;i++)map[i]=-1;
for(;;){int op=getchar();if(op==EOF)break;if(op==1){uint8_t idb[8];uint64_t id,lead,lc,scale,n=0;uint16_t*q=0;int ok=1;if(!getn(stdin,idb,8)||!getn(stdin,w,(size_t)p)||(cwidth&&!getn(stdin,g,(size_t)cp))){reply(3,0,0,0,0,0,0,0,0);break;}id=rd64(idb);for(uint64_t j=0;j<p;j++)if(w[j]>80)ok=0;if(cwidth)for(uint64_t j=0;j<cp;j++)if(g[j]>80)ok=0;if(!ok){reply(3,id,0,0,0,0,0,0,0);continue;}q=malloc((size_t)(accepted?accepted:1)*sizeof(*q));if(!q){reply(4,id,0,0,0,0,0,0,0);continue;}for(;;){uint64_t cur,pi;int o,c;for(cur=0;cur<p&&w[cur]==0;cur++);if(cur==p)break;o=first(w[cur]);lead=cur*4+(uint64_t)o;if(map[lead]<0)break;pi=(uint64_t)map[lead];c=trit(w,lead);if(c<1||c>2||n>=accepted){ok=0;break;}q[n++]=(uint16_t)(2*pi+c-1);for(uint64_t j=cur;j<p;j++)w[j]=ax(w[j],c,b[pi].p);if(cwidth){if(!b[pi].g){ok=0;break;}for(uint64_t j=0;j<cp;j++)g[j]=ax(g[j],c,b[pi].g[j]);}}if(!ok){free(q);reply(4,id,0,0,0,0,0,0,0);continue;}for(lead=0;lead<p&&w[lead]==0;lead++);if(lead==p){count++;reply(0,id,0,0,0,0,n,q,cwidth?g:0,cwidth?cp:0);free(q);continue;}int o=first(w[lead]);lead=4*lead+(uint64_t)o;lc=trit(w,lead);scale=lc==1?1:2;if(map[lead]>=0||accepted>=rank){free(q);reply(2,id,0,0,0,0,0,0,0);continue;}if(scale==2){for(uint64_t j=0;j<p;j++)w[j]=s2(w[j]);if(cwidth)for(uint64_t j=0;j<cp;j++)g[j]=s2(g[j]);}b[accepted].p=malloc((size_t)p);if(cwidth)b[accepted].g=malloc((size_t)cp);if(!b[accepted].p||(cwidth&&!b[accepted].g)){free(q);reply(4,id,0,0,0,0,0,0,0);continue;}memcpy(b[accepted].p,w,(size_t)p);if(cwidth)memcpy(b[accepted].g,g,(size_t)cp);b[accepted].lead=lead;b[accepted].id=id;map[lead]=(int64_t)accepted;accepted++;count++;reply(1,id,accepted-1,lead,lc,scale,n,q,cwidth?g:0,cwidth?cp:0);free(q);}else if(op==2){reply(5,0,accepted,count,0,0,0,0,0);}else if(op==3){reply(5,0,accepted,count,0,0,0,0,0);break;}else{reply(3,0,0,0,0,0,0,0,0);break;}}
for(uint64_t i=0;i<accepted;i++){free(b[i].p);free(b[i].g);}free(map);free(b);free(w);free(g);return 0;}
