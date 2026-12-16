/* Research application for a single measured PCP-OS instance.
   The first part of the translation unit is the pinned Ethernet client
   through pull(). The program below interprets arithmetic data only. */
#include "transport.h"
typedef long long Int;
typedef struct { Int n, d; } Ratio;
enum { CAP = 1000000000, TOKENS = 72, LINES = 20, DEPTH = 32, PACK = 4096 };
static Ratio bank[26], workstack[DEPTH];
static u8 results[PACK];
static u32 used;
static void demand(int good) { check(good, "LAB REJECTED PROGRAM\n"); }
static Int mag(Int n) { return n<0 ? -n : n; }
static Ratio reduced(Int n, Int d) {
    demand(d!=0);
    if(d<0){n=-n; d=-d;}
    Int a=mag(n), b=d;
    while(b){Int c=a%b;a=b;b=c;}
    n/=a; d/=a;
    demand(mag(n)<=CAP && d<=CAP);
    return (Ratio){n,d};
}
static int word(const u8 *p, u32 n, const char *s) {
    for(u32 j=0;j<n;j++) if(!s[j] || p[j]!=(u8)s[j]) return 0;
    return !s[n];
}
/* Reduced inputs are bounded by 1e9, so the sum of two cross-products
   is bounded by 2e18 and fits in a signed 64-bit integer. */
static void token(const u8 *p, u32 n, u32 *sz) {
    u32 d=*sz;
    demand(n>0 && n<=11);
    if(n==1 && *p>='A' && *p<='Z') {
        Ratio a=bank[*p-'A'];
        demand(a.d>0 && d<DEPTH);
        workstack[d]=a;*sz=d+1;return;
    }
    if((*p=='-' && n>=2) || (*p>='0' && *p<='9')){
        Int v=0;
        for(u32 j=(*p=='-');j<n;j++){
            demand(p[j]>='0' && p[j]<='9');
            v=10*v+p[j]-'0';
            demand(v<=CAP);
        }
        demand(d<DEPTH);
        workstack[d]=reduced(*p=='-'?-v:v,1);*sz=d+1;return;
    }
    demand(d>=1);
    Ratio b=workstack[d-1];
    if(word(p,n,"sq")) {workstack[d-1]=reduced(b.n*b.n,b.d*b.d);return;}
    if(word(p,n,"neg")) {workstack[d-1]=reduced(-b.n,b.d);return;}
    if(word(p,n,"abs")) {workstack[d-1]=reduced(mag(b.n),b.d);return;}
    demand(d>=2);
    Ratio a=workstack[d-2];
    Int x=a.n*b.d, y=a.d*b.n;
    Ratio c={0,0};
    if(word(p,n,"+")) c=reduced(x+y,a.d*b.d);
    else if(word(p,n,"-")) c=reduced(x-y,a.d*b.d);
    else if(word(p,n,"*")) c=reduced(a.n*b.n,a.d*b.d);
    else if(word(p,n,"/")) c=reduced(x,y);
    else if(word(p,n,"lt")) c=reduced(x<y,1);
    else if(word(p,n,"eq")) c=reduced(x==y,1);
    else demand(0);
    workstack[d-2]=c;*sz=d-1;
}
static void append(u8 ch){ demand(used<PACK);results[used++]=ch; }
static void decimal(Int n) {
    if(n<0){append('-');n=-n;}
    u8 tmp[16];u32 k=0;
    do{tmp[k++]='0'+n%10;n/=10;}while(n);
    while(k) append(tmp[--k]);
}
static void program(u32 n) {
    u32 i=0,lines=0;used=0;
    demand(n>0 && n<=PACK && answer[n-1]=='\n');
    while(i<n){
        demand(++lines<=LINES && n-i>=9 && word(answer+i,5,"EVAL "));
        u8 a=answer[i+5]; i+=6;
        demand(a>='A' && a<='Z' && !bank[a-'A'].d && answer[i++]==' ');
        u32 d=0,k=0;
        for(;;){
            u32 j=i;
            while(i<n && answer[i]!=' ' && answer[i]!='\n') i++;
            demand(i<n && ++k<=TOKENS);
            token(answer+j,i-j,&d);
            if(answer[i++]=='\n')break;
        }
        demand(d==1);
        Ratio r=workstack[0];
        bank[a-'A']=r;
        append(a);append('=');decimal(r.n);append('/');decimal(r.d);append('\n');
    }
}
void run(void) {
    net=call(2,(long)"/dev/ethernet",(const void *)2,0);
    if(net<0){say("GUEST NO ETHERNET GRANT\n");exit_app(3);}
    say("GUEST ETHERNET OPEN\n");arp();
    push(1,question,sizeof question);
    say("LAB READY\n");
    for(int round=0;round<5;++round) {
        u32 n=pull();
        push(5,answer,n);
        if(word(answer,n,"STOP\n")){
            say("LAB CLEAN EXIT\n");exit_app(0);
        }
        if(n>5 && word(answer,5,"NOTE ")){
            say("LAB REVIEW RETURNED\n");continue;
        }
        program(n);
        say("LAB CALCULATION\n");
        u32 off=0;
        while(off<used){
            long take=call(1,1,results+off,used-off);
            demand(take>0 && (u32)take<=used-off);
            off+=(u32)take;
        }
        push(7,results,used);
    }
    exit_app(4);
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call run\n ud2\n");
