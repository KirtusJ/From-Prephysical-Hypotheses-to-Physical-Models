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
void render(void){
    long prev=3, cur=-1, denom=3;
    out("<svg xmlns='http://www.w3.org/2000/svg' width='710' height='335' viewBox='0 0 710 335'>\n");
    out("<rect width='710' height='335' fill='white'/><g font-family='sans-serif' fill='#172d40'>\n");
    out("<text x='25' y='32' font-size='22'>Sign-loop population under repeated clock pulses</text>\n");
    out("<text x='25' y='63'>One iteration applies E4 then B4 on the effective eighth-root clock.</text>\n");
    out("<path d='M60 96V246H670 M60 171H670' stroke='#a9b6bf' fill='none'/>\n");
    out("<text x='35' y='101'>1</text><text x='17' y='176'>0.5</text><text x='35' y='250'>0</text>\n");
    for(int n=1;n<=16;n++){
        long diff=denom-cur, q=4*denom*denom;
        unsigned h=(unsigned)((150*diff*diff+q/2)/q);
        out("<rect x='");number(66+37*(n-1));out("' y='");number(246-h);
        out("' height='");number(h);out("' width='24' fill='#146b86'/>\n");
        out("<text y='268' x='");number(70+37*(n-1));out("'>");number(n);out("</text>\n");
        long next=-2*cur-3*prev;
        prev=3*cur;cur=next;denom*=3;
    }
    out("<text x='249' y='310'>Number of iterations</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
