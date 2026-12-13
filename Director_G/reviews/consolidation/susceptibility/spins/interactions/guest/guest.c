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
typedef struct {long num,den;} Rat;
static long gcd(long a,long b){if(a<0)a=-a;while(b){long r=a%b;a=b;b=r;}return a;}
static Rat rational(long x,long y){
    if(y<0){x=-x;y=-y;}
    long g=gcd(x,y);return (Rat){x/g,y/g};
}
static Rat add(Rat a,Rat b){return rational(a.num*b.den+b.num*a.den,a.den*b.den);}
static Rat divide(Rat a,Rat b){return rational(a.num*b.den,a.den*b.num);}
static Rat mul(Rat a,Rat b){return rational(a.num*b.num,a.den*b.den);}
static Rat scale(Rat a,int k){return rational(a.num*k,a.den);}
static Rat coefficient[5][4],E[5];
static Rat fourth(Rat gap,int a,int b){
    /* Intermediate normalization: all higher-order vectors have vacuum entry zero. */
    for(int n=0;n<5;n++){E[n]=rational(0,1);for(int k=0;k<4;k++)coefficient[n][k]=rational(0,1);}
    coefficient[0][0]=rational(1,1);
    for(int n=1;n<=4;n++){
        Rat kicked[4];
        for(int k=0;k<4;k++)kicked[k]=add(scale(coefficient[n-1][k^1],-a),scale(coefficient[n-1][k^2],-b));
        E[n]=kicked[0];
        if(n==4)break;
        for(int k=1;k<4;k++){
            Rat from_energy=rational(0,1);
            for(int r=1;r<=n;r++)from_energy=add(from_energy,mul(E[r],coefficient[n-r][k]));
            coefficient[n][k]=divide(add(from_energy,scale(kicked[k],-1)),k==3?gap:rational(1,1));
        }
    }
    return E[4];
}
static Rat curvature[41];
static void signednum(long n){if(n<0)out("-");number(n<0?-n:n);}
void render(void){
    int prepared[4]={0,1,0,0};int created[4]={0,0,0,0};
    for(int k=0;k<4;k++)if(!(k&2))created[k|2]+=prepared[k];
    int strength=0;for(int k=0;k<4;k++)strength+=created[k]*created[k];
    for(int j=0;j<=40;j++){
        Rat delta=rational(10+j,10);
        Rat ab=fourth(delta,1,1),a=fourth(delta,1,0),b=fourth(delta,0,1);
        Rat mixed=add(ab,scale(add(a,b),-1));
        curvature[j]=scale(mixed,-4);
        Rat modes[]={a,b,ab,curvature[j],rational(strength,1)};
        for(int m=0;m<5;m++){out("MODE ");number(j);out(" ");number(m);out(" ");signednum(modes[m].num);out(" ");number(modes[m].den);out("\n");}
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='810' height='420' viewBox='0 0 810 420'><rect width='810' height='420' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='25' y='35' font-size='24'>Disjoint spin ports with tunable double occupation energy</text><text x='25' y='65'>Single-spin gap = 1. The left curve is the bias curvature of static B susceptibility.</text>\n");
    const char *title[]={"Static curvature","Probe-addition strength"};
    for(int p=0;p<2;p++){
        int x=77+400*p;
        out("<text x='");number(x);out("' y='107' font-size='19'>");out(title[p]);out("</text><path d='M");number(x);out(" 130v168h275' stroke='#afbec2' fill='none'/>\n");
        out("<text x='");number(x-34);out("' y='139'>");out(p?"1.2":"8");out("</text><text x='");number(x-34);out("' y='302'>");out(p?"0":"-6");out("</text>\n");
        if(!p){out("<path d='M");number(x);out(" 226h275' stroke='#87979c' stroke-dasharray='4 5'/><text x='47' y='231'>0</text>\n");}
        out("<polyline fill='none' stroke-width='3' stroke='");out(p?"#af562a":"#176785");out("' points='");
        for(int j=0;j<=40;j++){
            Rat z=curvature[j];number(x+27*j/4);out(",");number(p?298-140*strength:226-12*z.num/z.den);out(" ");
        }
        out("'/><text x='");number(x-2);out("' y='323'>1</text><text x='");number(x+130);out("' y='323'>3</text><text x='");number(x+265);out("' y='323'>5</text>\n");
    }
    out("<text x='255' y='357'>Double occupation energy, Delta</text><text x='25' y='396'>Static curvature crosses zero at Delta = 2. The right panel reports an integrated matrix-element strength.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");

