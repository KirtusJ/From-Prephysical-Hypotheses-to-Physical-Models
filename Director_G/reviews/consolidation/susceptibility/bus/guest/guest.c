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
#define Q 1000000000L
#define H 707106781L
#define D (16L*40*Q)
static int ppm(long z){return (z*1000000+D/2)/D;}
static int S[41];
void render(void){
    for(int j=0;j<=40;j++){
        long total=0;
        for(int a=0;a<2;a++)for(int b=0;b<2;b++){
            long E=0;
            for(int i=0;i<4;i++){
                int u=(i&2)?-1:1,v=(i&1)?-1:1;
                /* Sum |01> and |10> populations; add their off-diagonal pair. */
                long p=0;
                for(int c=0;c<2;c++){
                    int z=c?-1:1;
                    p+=40L*(1+u*(a?0:z))*(Q+v*z*H);
                }
                if(a)p+=2L*j*u*v*(b?-H:H);
                if(i==0)p+=D/2; /* both 2:0 and 0:2 sectors deterministically ++ */
                E+=u*v*p;
                out("PPM ");number(4*(2*a+b)+i);out(" ");number(j);out(" ");number(ppm(p));out("\n");
            }
            total+=(a&&b)?-E:E;
        }
        S[j]=ppm(total);
        out("PPM 16 ");number(j);out(" ");number(S[j]);out("\n");
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='790' height='405' viewBox='0 0 790 405'><rect width='790' height='405' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='28' y='35' font-size='24'>Two balanced launches with every outcome counted</text><text x='28' y='64'>Fixed logical analyzers; each local zero- or two-excitation outcome is assigned +1.</text>\n");
    out("<path d='M88 118V306H718' fill='none' stroke='#aabcc0'/><text x='34' y='126'>2.5</text><text x='34' y='216'>2.0</text><text x='34' y='310'>1.5</text><text x='46' y='98'>CHSH S</text><path d='M88 212H718' stroke='#b05b2c' stroke-dasharray='6 5'/>\n");
    out("<polyline fill='none' stroke='#176785' stroke-width='3' points='");
    for(int j=0;j<=40;j++){number(88+15*j);out(",");number(306-(S[j]-1500000)*188L/1000000);out(" ");}
    out("'/><text x='86' y='332'>0</text><text x='378' y='332'>0.5</text><text x='683' y='332'>1</text><text x='230' y='360'>Phase correlation between launches, d</text><text x='27' y='391'>Dashed line: local bound. The fixed analyzers cross it at d = sqrt(2) &#8722; 1.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
