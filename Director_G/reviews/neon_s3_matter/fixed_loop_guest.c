/* Freestanding PCP-OS renderer. Evaluate the reduced two-pulse probability
   at five calibrated electric settings. The serial transport carries a complete standalone SVG. */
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
/* Integer coordinates (sqrt(3) x, sqrt(3) y, z) / 2^depth. */
static int best[10];
static void search(int depth,int x,int y,int z) {
    if(x>best[depth]) best[depth]=x;
    if(depth==9) return;
    int nx=2*x, ny=-y-z, nz=3*y-z;
    for(int j=0;j<4;++j) {
        search(depth+1,nx,ny,nz);
        int old=nx; nx=ny; ny=-old;
    }
}
void render(void) {
    int depths[]={1,4,7,8,9}; search(0,0,0,1);
    const char *names[]={"1","4","7","8","9"};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='680' height='335' viewBox='0 0 680 335'>\n");
    out("<rect width='680' height='335' fill='white'/><g font-family='sans-serif' fill='#233341'>\n");
    out("<text x='25' y='33' font-size='22'>Fixed-clock preparation of the coherent loop state</text>\n");
    out("<text x='25' y='66'>Maximum squared overlap at each pulse count</text>\n");
    out("<text x='72' y='94' fill='#146b86'>Resonant magnetic pulse</text><text x='335' y='94'>Electric quarter turns</text>\n");
    out("<path d='M70 111V255H650' stroke='#465561' fill='none'/><text x='42' y='116'>1</text><text x='30' y='188'>.95</text><text x='42' y='258'>.90</text>\n");
    for(int i=0;i<5;++i) {
        int d=depths[i]; int height=(int)((720LL*173205*best[d])/(100000LL*(1<<d)))-576;
        out("<rect x='"); number(96+115*i); out("' y='"); number(255-height);
        out("' height='"); number(height); out("' width='46' fill='#146b86'/>\n");
        if(!height) out("<circle cx='119' cy='255' r='3' fill='#146b86'/>\n");
        out("<text text-anchor='middle' y='278' x='"); number(119+115*i); out("'>"); out(names[i]); out("</text>\n");
    }

    out("<text x='180' y='311'>Number of magnetic pulses (electric turns interleaved)</text></g>\n</svg>\n");
    out("MAXIMA "); for(int d=1;d<=9;++d) {number(best[d]);out(" ");} out("\n"); syscall3(60,0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
