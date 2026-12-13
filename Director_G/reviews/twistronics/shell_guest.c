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
    out("<svg xmlns='http://www.w3.org/2000/svg' width='640' height='340' viewBox='0 0 640 340'>\n");
    out("<rect width='640' height='340' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='24' y='32' font-size='23'>Twisted bilayer: the cutoff changes the velocity zero</text>\n");
    out("<text x='24' y='60'>Signed Dirac velocity in units of the uncoupled velocity</text>\n");
    out("<text x='90' y='89' fill='#146b86'>One shell</text><text x='260' y='89' fill='#ad5324'>Two shells</text>\n");
    out("<path d='M70 111V255H590' stroke='#567' fill='none'/><text x='45' y='117'>1</text><text x='45' y='258'>0</text>\n");
    for(int k=0;k<3;++k){
        for(int mixed=0;mixed<2;++mixed){
            int h=mixed?144*(36-30*k+7*k*k)/(36+24*k+13*k*k):144*(2-k)/(2+2*k);
            out("<rect x='");number(112+k*165+42*mixed);out("' y='");number(255-h);
            out("' width='35' height='");number(h);out(mixed?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
        }
        out("<text y='279' x='");number(145+k*165);out("'>");out(k==0?"0":k==1?"0.5":"1");out("</text>\n");
    }
    out("<text x='140' y='313'>Dimensionless coupling, 3 alpha squared</text></g>\n</svg>\n");

    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
