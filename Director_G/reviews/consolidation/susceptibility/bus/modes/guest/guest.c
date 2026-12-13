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
#define Q 100000000L
#define ROOT_HALF 70710678L
static int score[2][41];
void render(void){
    for(int h=0;h<2;h++)for(int j=0;j<=40;j++){
        /* p,q,z numerators over 320, where z is an unobserved orthogonal mode. */
        int send=h?1:4,w[]={40*(8-send),j*send,(40-j)*send};
        long chsh=0;
        for(int a=0;a<2;a++)for(int b=0;b<2;b++){
            long E=0;
            for(int i=0;i<3;i++)for(int l=0;l<3;l++){
                /* One ordered population per launch pair. The reciprocal bright
                   alternatives carry their shared conditional Bell correlation.
                   Mixed dark/bright populations average to zero over launch order. */
                long corr=0;
                if(i==l)corr=Q;
                else if(i!=2 && l!=2)corr=(a==1 && b==1)?-ROOT_HALF:ROOT_HALF;
                E+=w[i]*w[l]*corr;
            }
            chsh+=(a==1 && b==1)?-E:E;
        }
        score[h][j]=(chsh+5120000L)/(10240000L);
        out("PPM ");number(h);out(" ");number(j);out(" ");number(score[h][j]);out("\n");
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='780' height='420' viewBox='0 0 780 420'><rect width='780' height='420' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='26' y='34' font-size='24'>Mode overlap needed for an all-launch CHSH violation</text><text x='26' y='63'>Balanced and weak sends, fixed analyzers, unit phase correlation</text>\n");
    out("<text x='147' y='96' fill='#166784'>Send probability 1/2</text><text x='394' y='96' fill='#ae5427'>Send probability 1/8</text><path d='M86 119V332H726 M86 190H726' fill='none' stroke='#a7b7bf'/><text x='42' y='125'>0.5</text><text x='59' y='195'>0</text><text x='30' y='336'>-1.0</text><text x='24' y='99'>S &#8722; 2</text>\n");
    for(int h=0;h<2;h++){
        out("<polyline fill='none' stroke-width='3' stroke='");out(h?"#ae5427":"#166784");out("' points='");
        for(int j=0;j<=40;j++){number(86+16*j);out(",");number(332-(score[h][j]-1000000)*142L/1000000);out(" ");}
        out("'/>\n");
    }
    out("<text x='82' y='353'>0</text><text x='395' y='353'>0.5</text><text x='719' y='353'>1</text><text x='235' y='385'>Squared bright-mode overlap k</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
