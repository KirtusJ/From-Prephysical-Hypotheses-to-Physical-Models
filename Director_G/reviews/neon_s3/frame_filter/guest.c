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
static int ppm(long n,long d){return (n*1000000+d/2)/d;}
static int results[2][49];
void render(void){
    for(int v=0;v<=48;v++){
        long m[2][2]={{0,0},{0,0}};
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)for(int l=0;l<3;l++){
            int u=(i!=j),w=(k!=l);
            /* Four local contractions yield 1/9 for E, 1/36 for D. */
            m[u][w]+=(u?1:4)*(w?1:4)*(i==k?48:v)*(j==l?48:v);
        }
        long tr=m[0][0]+m[1][1];
        results[0][v]=ppm(tr,9L*36*36*48*48);
        results[1][v]=ppm(tr+m[1][0]+m[0][1],2*tr);
        for(int j=0;j<2;j++){out("PPM ");number(j);out(" ");number(v);out(" ");number(results[j][v]);out("\n");}
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='830' height='415' viewBox='0 0 830 415'><rect width='830' height='415' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='25' y='36' font-size='25'>Two-copy filtering without shared local label frames</text><text x='25' y='64'>Four sites, two aligned copies per site. Both axes begin at the labeled values.</text>\n");
    const char *name[]={"Joint heralding probability","GHZ fidelity given four heralds"};
    for(int t=0;t<2;t++){
        int x=76+400*t;
        out("<text x='");number(x);out("' y='106' font-size='18'>");out(name[t]);out("</text><path d='M");number(x);out(" 136v166h290' fill='none' stroke='#afbec3'/>\n");
        out("<text x='");number(x-49);out("' y='142'>");out(t?"1.00":"2.0%");out("</text><text x='");number(x-49);out("' y='305'>");out(t?"0.50":"0.0%");out("</text>\n");
        out("<polyline fill='none' stroke-width='3' stroke='");out(t?"#aa5125":"#176787");out("' points='");
        for(int v=0;v<=48;v++){number(x+6*v);out(",");number(302-(t?(results[t][v]-500000)*166L/500000:results[t][v]*166L/20000));out(" ");}
        out("'/><text x='");number(x-3);out("' y='328'>0</text><text x='");number(x+281);out("' y='328'>1</text>\n");
    }
    out("<text x='259' y='361'>Input coherence v in each copy</text><text x='25' y='393'>At v = 1, the joint yield is 5/324 and the conditional fidelity is 9/10.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
