static long syscall3(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=syscall3(1,1,s,n); if(k<=0) return; s+=k; n-=k;}
}
static void number(unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]='0'+n%10; n/=10; } while(n);
    out(s+i);
}
typedef unsigned long long Word;
static const unsigned state[8]={0,1,2,5,3,7,6,4};
static const unsigned bit[8]={1,0,1,1,0,1,0,0};
static unsigned bad;
static unsigned step(unsigned m,unsigned q,unsigned u){
    return ((2*q+u)&7) ^ ((((m>>q)&1)*(u^bit[q]))<<2);
}

// A rotation invariant fingerprint of the single output stream.
static Word rotate(Word a){return (a<<1)|(a>>63);}
static Word trace[255], least[255];
void test(void){
    unsigned distinct=0, full=0;
    for(unsigned m=0;m<255;m++){
        Word best=~0ULL;
        for(unsigned initial=0; initial<8; initial++){
            unsigned q=initial, old=0; Word w=0;
            for(unsigned i=0;i<128;i++){
                unsigned k=i&63;
                unsigned e=(k==14 || k==25 || k==36 || k==47 || k==58);
                q=step(m,q,e^bit[state[i&7]]);
                if(i==63)old=q;
                if(i>=64)w=2*w+(q>>2);
            }
            if(old!=q)bad++;
            if(!initial)trace[m]=w;
            if(trace[m]!=w)bad++;
        }
        Word a=trace[m];
        unsigned period=0;
        do{
            if(a<best)best=a;
            a=rotate(a);period++;
        }while(a!=trace[m]);
        if(period==64)full++;
        least[m]=best;
        unsigned found=0;
        for(unsigned j=0;j<m;j++)if(least[j]==best)found=1;
        distinct+=1-found;
    }
    Word diff=trace[0]^trace[1];
    for(unsigned j=0;j<40;j++)diff=rotate(diff);
    if(diff!=1 || full!=255 || distinct!=255)bad++;
    out("BLIND ");number(full);out(" ");number(distinct);out(" ");
    number(diff==1);out(" ");number(bad);out("\n");
    syscall3(60,bad!=0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
