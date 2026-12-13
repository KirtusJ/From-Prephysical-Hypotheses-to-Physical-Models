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
static int ppm(long n,long d){return (1000000*n+d/2)/d;}
static int twice_real(int exponent){return exponent%3==0?2:-1;}
static int p[6][25];
void render(void){
    /* One retained branch supplies the first correction in the independent control;
       the three other uniformly independent records are discarded. */
    int residual=0;
    for(int k=0;k<27;k++)for(int j=0;j<3;j++)for(int l=0;l<3;l++){
        int key=k,exp=0;
        for(int m=0;m<3;m++){int z=key%3;key/=3;exp+=(z==j)-(z==l);}
        residual+=twice_real(exp);
    }
    for(int v=0;v<=24;v++){
        /* Density in |kkkk> support after correction: diagonal 1/3,
           each off-diagonal v/(24*3); overlap with uniform GHZ. */
        int sum=0;
        for(int k=0;k<3;k++)for(int z=0;z<3;z++)sum+=(k==z?24:v);
        p[0][v]=1000000; /* identical shared key cancels the entire error */
        p[1][v]=ppm(residual,2*9*27);
        p[2][v]=ppm(sum,24*9); /* orthogonal tag measurement */
        p[3][v]=ppm(1,3); /* proper marginal */
        p[4][v]=ppm(sum,24*9); /* coherent inverse */
        p[5][v]=ppm(1,3); /* destructive key measurement */
        for(int t=0;t<6;t++){out("PPM ");number(t);out(" ");number(v);out(" ");number(p[t][v]);out("\n");}
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='890' height='415' viewBox='0 0 890 415'><rect width='890' height='415' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='26' y='34' font-size='23'>A shared correction key and a coherent record carry different resources</text><text x='26' y='65'>Four qutrit fragments; v interpolates from a classical shared key to a pure GHZ key.</text>\n");
    const char *title[]={"Bell fidelity","Original-label guessing","Record GHZ fidelity"};
    const char *up[]={"Shared key","All fragments","Coherent inverse"};
    const char *low[]={"Independent keys","Proper subset","Measured key"};
    for(int panel=0;panel<3;panel++){
        int x=68+281*panel;
        out("<text x='");number(x);out("' y='106' font-size='18'>");out(title[panel]);out("</text>\n");
        out("<path fill='none' stroke='#b5c3c6' d='M");number(x);out(" 132v165h222'/><text x='");number(x-26);out("' y='139'>1</text><text x='");number(x-33);out("' y='301'>1/3</text>\n");
        for(int c=0;c<2;c++){
            out("<polyline fill='none' stroke-width='3' stroke='");out(c?"#b65226":"#17577a");out("' points='");
            for(int j=0;j<=24;j++){number(x+9*j);out(",");number(297-165L*(3*p[2*panel+c][j]-999999)/2000001);out(" ");}
            out("'/>\n");
        }
        out("<text x='");number(x);out("' y='323'>0</text><text x='");number(x+206);out("' y='323'>1</text><text x='");number(x);out("' y='353' fill='#17577a'>");out(up[panel]);out("</text><text x='");number(x);out("' y='378' fill='#b65226'>");out(low[panel]);out("</text>\n");
    }
    out("<text x='27' y='404'>Horizontal axis: v. Bell fidelity uses one available fragment and the retained system.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
