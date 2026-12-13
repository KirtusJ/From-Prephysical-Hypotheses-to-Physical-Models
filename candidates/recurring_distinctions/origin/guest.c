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
// An independent digitwise subtractor on nested return times.
static unsigned phases(int t, unsigned depth) {
    unsigned result=0, place=1;
    for(unsigned j=0;j<depth;++j){
        int k=t-3;
        int r=(k%8+8)%8;
        result+=place*(unsigned)r;
        t=(k-r)/8;
        place*=8;
    }
    return result;
}
void test(void){
    unsigned bad=0;
    for(int m=1,M=8;m<=5;++m,M*=8){
        int c=3*((M-1)/7);
        unsigned eq=0,extra=0,wrong=0;
        for(int t=-M;t<M;++t){
            unsigned v=phases(t,m),w=phases(t,m+1);
            eq+=v==((unsigned)(t-c)&(M-1));
            extra+=w!=((unsigned)(t-c)&(8*M-1));
            wrong+=v!=((unsigned)(t-c-1)&(M-1));
        }
        out("ORIGIN ");number(m);out(" ");number(eq);out(" ");number(extra);out(" ");number(wrong);out("\n");
        bad+=eq!=2u*M || extra!=eq || wrong!=eq;
    }
    syscall3(60,bad,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
