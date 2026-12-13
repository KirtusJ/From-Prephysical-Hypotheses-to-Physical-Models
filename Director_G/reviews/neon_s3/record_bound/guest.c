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
/* Integer square root, rounded down. All radicands fit signed 64 bits. */
static long root(long x){
    long a=0,b=4000001;
    while(b-a>1){long mid=(a+b)/2;if(mid*mid<=x)a=mid;else b=mid;}
    return a;
}
static int p[3][121];
void render(void){
    int ns[]={2,3,6};
    for(int j=0;j<3;j++)for(int k=0;k<=120;k++){
        int n=ns[j];
        long scale=1440000L;
        long cross=root((long)(n-1)*k*(120-k)*(scale/120)*(scale/120));
        long num=(k+(n-1)*(120-k))*(scale/120)+2*cross;
        p[j][k]=(1000000L*num+(n*scale)/2)/(n*scale);
        out("PPM ");number(j);out(" ");number(k);out(" ");number(p[j][k]);out("\n");
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='825' height='453' viewBox='0 0 825 453'><rect width='825' height='453' fill='white'/><g font-family='sans-serif' fill='#20313e'>\n");
    out("<text x='26' y='36' font-size='25'>How well can the pointer identify an orbit label?</text><text x='26' y='65'>Maximum single-shot guessing probability at each coherent orbit return F</text>\n");
    out("<text x='131' y='99' fill='#196283'>2 labels</text><text x='268' y='99' fill='#ab5427'>3 labels</text><text x='406' y='99' fill='#327855'>6 labels</text><text x='534' y='99'>Diamond: sign-phase tag</text>\n");
    out("<path d='M90 124V350H755 M90 237H755' stroke='#b5c2c6' fill='none'/><text x='55' y='130'>1.0</text><text x='55' y='242'>0.5</text><text x='67' y='354'>0</text>\n");
    const char *color[]={"#196283","#ab5427","#327855"};
    for(int j=0;j<3;j++){
        out("<polyline fill='none' stroke='");out(color[j]);out("' stroke-width='2.8' points='");
        for(int k=0;k<=120;k++){number(90+11*k/2);out(",");number(350-226L*p[j][k]/1000000);out(" ");}
        out("'/>\n");
    }
    out("<path d='M90 306l6 6-6 6-6-6Z' fill='#392448'/><text x='85' y='379'>0</text><text x='411' y='379'>0.5</text><text x='742' y='379'>1</text><text x='307' y='407'>Coherent orbit return F</text><text x='28' y='437'>Uniform label priors, pure controlled tags, optimal pointer-only measurement.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
