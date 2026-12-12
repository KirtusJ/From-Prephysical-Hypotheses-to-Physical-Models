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
static int mass(int loop,int tau) {
    const int re[]={1,0,-1,0}, im[]={0,-1,0,1};
    int x=0,y=0;
    for(int a=0;a<=1;++a) for(int b=0;b<=1;++b) {
        int n=a+b, e=loop?2-n:n;
        int k=(n+tau*e)%4;
        x+=re[k]; y+=im[k];
    }
    return x*x+y*y;
}
void render(void) {
    out("<svg xmlns='http://www.w3.org/2000/svg' width='600' height='300' viewBox='0 0 600 300'>\n");
    out("<rect width='600' height='300' fill='white'/><g font-family='sans-serif' fill='#172838'>\n");
    out("<text x='24' y='30' font-size='21'>S3 link echo: probability of an empty left site</text>\n");
    out("<text x='24' y='58'>Balanced hop, matter reference = one quarter turn</text>\n");
    out("<text x='24' y='85' fill='#146b86'>Trivial loop</text><text x='145' y='85' fill='#ac4e23'>Sign loop</text>\n");
    out("<path d='M70 110V238H560' fill='none' stroke='#445566'/><text x='42' y='117'>1</text><text x='42' y='241'>0</text>\n");
    for(int t=0;t<4;++t) {
        for(int loop=0;loop<2;++loop) {
            int height=8*mass(loop,t);
            out("<rect x='"); number(99+120*t+30*loop); out("' y='"); number(238-height);
            out("' width='25' height='"); number(height); out(loop?"' fill='#ac4e23'/>\n":"' fill='#146b86'/>\n");
            if(!height) {out("<circle cy='238' r='3' cx='"); number(111+120*t+30*loop); out(loop?"' fill='#ac4e23'/>\n":"' fill='#146b86'/>\n");}
        }
        out("<text y='259' x='"); number(122+120*t); out("'>"); number(t); out("</text>\n");
    }
    out("<text x='160' y='286'>Electric pulse duration (quarter turns)</text></g>\n</svg>\n");
    syscall3(60,0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
