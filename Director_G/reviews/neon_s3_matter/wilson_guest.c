/* Freestanding PCP-OS renderer. Enumerate both colors and sum amplitudes
   before squaring. The serial transport carries a complete standalone SVG. */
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
/* Each parity configuration stands for 3^4 equiprobable group configurations.
   Pointer states (5,0) and (x,y) have squared norm 25. */
static int positive_percent(int x,int y) {
    int good=0,total=0;
    for(int g=0;g<16;++g) {
        int sign=1;
        for(int bit=0;bit<4;++bit) if(g & (1<<bit)) sign=-sign;
        int first=5+sign*x, second=sign*y;
        int mass=first*first+second*second;
        total+=mass;
        if(sign==1) good+=mass;
    }
    return 100*good/total;
}
void render(void) {
    int x[]={-5,-3,0,3,5}, y[]={0,4,5,4,0};
    const char *names[]={"-1","-0.6","0","0.6","1"};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='680' height='335' viewBox='0 0 680 335'>\n");
    out("<rect width='680' height='335' fill='white'/><g font-family='sans-serif' fill='#233341'>\n");
    out("<text x='25' y='33' font-size='22'>Reading coherence after undoing the matter echo</text>\n");
    out("<text x='25' y='66'>Probability of positive closed-loop sign</text>\n");
    out("<text x='72' y='94' fill='#146b86'>Bars: coherent, equal phase</text><text x='335' y='94'>Dashed: equal mixture</text>\n");
    out("<path d='M70 115V255H650' stroke='#465561' fill='none'/><text x='42' y='121'>1</text><text x='30' y='190'>0.5</text><text x='42' y='258'>0</text>\n");
    for(int i=0;i<5;++i) {
        int height=positive_percent(x[i],y[i])*140/100;
        out("<rect x='"); number(96+115*i); out("' y='"); number(255-height);
        out("' height='"); number(height); out("' width='46' fill='#146b86'/>\n");
        if(!height) out("<circle cx='119' cy='255' r='3' fill='#146b86'/>\n");
        out("<text text-anchor='middle' y='278' x='"); number(119+115*i); out("'>"); out(names[i]); out("</text>\n");
    }
    out("<path d='M70 185H650' stroke='#8e461b' stroke-width='2' stroke-dasharray='7 5'/>\n");
    out("<text x='180' y='311'>Signed overlap of the two detector states</text></g>\n</svg>\n");
    syscall3(60,0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
