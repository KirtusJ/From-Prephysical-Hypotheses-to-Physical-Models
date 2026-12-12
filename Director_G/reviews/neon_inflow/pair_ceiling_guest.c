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
/* Enclose the double-angle recurrence on each unit cell of the Q16 grid.
   Every division producing an upper endpoint is rounded upward. */
#define D 65536LL
static long long upper(int lo,int hi){
    long long a=lo,b=hi,p=D;
    for(int i=0;i<4;i++){
        p=(p*(D+b)+2*D-1)/(2*D);
        long long aa=a*a, bb=b*b;
        long long mn=a<=0 && b>=0?0:aa<bb?aa:bb;
        long long mx=aa>bb?aa:bb;
        a=2*mn/D-D;b=(2*mx+D-1)/D-D;
    }
    return p;
}
void render(void){
    const int cuts[]={-256,-136,-16,104,164,194,209,224};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='700' height='320' viewBox='0 0 700 320'>\n");
    out("<rect width='700' height='320' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='25' y='32' font-size='22'>Upper bounds for acceptance outside the wall pair</text>\n");
    out("<text x='25' y='62'>16-term filter; each bar covers a full interval of cos(eigenphase)</text>\n");
    out("<path d='M70 95V240H670' fill='none' stroke='#456'/><path d='M70 100H670' stroke='#a65032' stroke-dasharray='5 4'/>\n");
    out("<text x='19' y='106'>0.05</text><text x='42' y='244'>0</text>\n");
    for(int j=0;j<7;j++){
        long long max=0;
        for(int x=256*cuts[j];x<256*cuts[j+1];x++){
            long long z=upper(x,x+1);if(z>max)max=z;
        }
        if(20*max>=D)syscall3(60,1,0,0);
        int h=(int)((2800*max+D-1)/D);
        out("<rect x='");number(90+82*j);out("' y='");number(240-h);out("' width='45' height='");number(h);out("' fill='#146b86'/>\n");
        out("<text x='");number(96+82*j);out("' y='263'>");
        int end=cuts[j+1];if(end<0){out("-");end=-end;}number(end);out("</text>\n");
    }
    out("<text x='140' y='298'>Right endpoint in units of 1/256 (first interval starts at -1)</text></g>\n</svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
