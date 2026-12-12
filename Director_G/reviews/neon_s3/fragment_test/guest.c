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
/* Use twice-real root weights 2,-1,-1 to contract the qutrit Bell overlap.
   In the phase encoding any accessible symbol k supplies its correction. */
static int numerator(int phase,int mask){
    int sum=0;
    for(int j=0;j<3;j++)for(int l=0;l<3;l++)for(int k=0;k<3;k++){
        if(!phase){
            if(mask==15 || j==l)sum+=2;
        }else{
            int e=mask?0:((j==k)-(l==k));
            sum+=e? -1:2;
        }
    }
    return sum; /* denominator 2*3^3 */
}
static int ppm(long a,long b){return (a*1000000+b/2)/b;}
static int vals[4][41];
void render(void){
    for(int j=0;j<=40;j++){
        long acc[4]={0,0,0,0};
        for(int mask=0;mask<16;mask++){
            long weight=1;
            for(int b=0;b<4;b++)weight*=((mask>>b)&1)?j:40-j;
            for(int ph=0;ph<2;ph++){
                int f=numerator(ph,mask),g=(ph?mask==15:mask!=0)?54:18;
                if(j==0){out("MASK ");number(ph);out(" ");number(mask);out(" ");number(f);out(" ");number(g);out("\n");}
                acc[ph]+=weight*f;
                acc[2+ph]+=weight*g;
            }
        }
        for(int m=0;m<4;m++){
            vals[m][j]=ppm(acc[m],54L*40*40*40*40);
            out("PPM ");number(m);out(" ");number(j);out(" ");number(vals[m][j]);out("\n");
        }
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='840' height='445' viewBox='0 0 840 445'><rect width='840' height='445' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='26' y='36' font-size='24'>Recovering a qutrit from four record fragments</text><text x='26' y='65'>Each fragment is independently accessible with probability q; the access pattern is known.</text>\n");
    out("<text x='95' y='111'>Entanglement fidelity</text><text x='455' y='111'>Guessing the recorded label</text><text x='159' y='400' fill='#17577a'>Repeated copy</text><text x='412' y='400' fill='#b65226'>Phase-encoded GHZ record</text>\n");
    for(int panel=0;panel<2;panel++){
        int x=84+388*panel;
        out("<path fill='none' stroke='#b6c2c7' d='M");number(x);out(" 135v175h300'/>\n");
        out("<text x='");number(x-30);out("' y='143'>1</text><text x='");number(x-38);out("' y='313'>1/3</text><text x='");number(x-3);out("' y='334'>0</text><text x='");number(x+142);out("' y='334'>0.5</text><text x='");number(x+292);out("' y='334'>1</text>\n");
        for(int ph=0;ph<2;ph++){
            out("<polyline fill='none' stroke-width='3' stroke='");out(ph?"#b65226":"#17577a");out("' points='");
            for(int j=0;j<=40;j++){number(x+300*j/40);out(",");number(310-175L*(3*vals[2*panel+ph][j]-999999)/2000001);out(" ");}
            out("'/>\n");
        }
    }
    out("<text x='240' y='365'>Single-fragment access probability q</text><text x='26' y='428'>Recovery uses the retained qutrit and available fragments; guessing uses the fragments alone.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
