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
/* Eisenstein coordinates a+b*r for r=exp(-i*pi/3), r*r=r-1. */
typedef struct { int a,b; } Ring;
static Ring add(Ring x,Ring y){return (Ring){x.a+y.a,x.b+y.b};}
static Ring scale(Ring x,int n){return (Ring){n*x.a,n*x.b};}
static Ring rotate(Ring x,int n){
    while(n-->0) x=(Ring){-x.b,x.a+x.b};
    return x;
}
static int norm(Ring x){return x.a*x.a+x.a*x.b+x.b*x.b;}
static int mass(int m,int k,int mixed){
    Ring one={1,0}, rotations=rotate(one,3*m), odd=rotate(one,2*m);
    Ring even=add(one,scale(rotations,2));
    Ring a=add(even,scale(odd,3)), b=add(even,scale(odd,-3));
    Ring d=scale(add(one,scale(rotations,-1)),2);
    return (mixed?norm(a)+norm(b):norm(add(a,rotate(b,8*k))))+2*norm(d);
}
void render(void){
    out("<svg xmlns='http://www.w3.org/2000/svg' width='640' height='340' viewBox='0 0 640 340'>\n");
    out("<rect width='640' height='340' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='24' y='32' font-size='23'>Off-resonant Wilson read on a sixth-root clock</text>\n");
    out("<text x='24' y='60'>Probability of positive loop sign after a pi/3 plaquette pulse</text>\n");
    out("<text x='90' y='89' fill='#146b86'>Coherent</text><text x='260' y='89' fill='#ad5324'>Sector-dephased</text>\n");
    out("<path d='M70 111V255H590' stroke='#567' fill='none'/><text x='45' y='117'>1</text><text x='45' y='258'>0</text>\n");
    for(int k=0;k<3;++k){
        for(int mixed=0;mixed<2;++mixed){
            int h=2*mass(1,k,mixed);
            out("<rect x='");number(112+k*165+42*mixed);out("' y='");number(255-h);
            out("' width='35' height='");number(h);out(mixed?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
        }
        out("<text y='279' x='");number(145+k*165);out("'>");number(k);out("</text>\n");
    }
    out("<text x='140' y='313'>Global electric pulse angle (units of pi/3)</text></g>\n</svg>\n");
    out("RESONANT ");for(int k=0;k<3;++k){number(mass(2,k,0));out(" ");}out("\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
