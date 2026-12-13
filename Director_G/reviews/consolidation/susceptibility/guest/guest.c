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
/* Exact rational arithmetic on 2 <= n <= 32. Denominators are normalized. */
typedef struct {long num,den;} Rat;
static long gcd(long a,long b){if(a<0)a=-a;while(b){long r=a%b;a=b;b=r;}return a;}
static Rat rational(long x,long y){
    if(y<0){x=-x;y=-y;}
    long g=gcd(x,y);return (Rat){x/g,y/g};
}
static Rat add(Rat a,Rat b){return rational(a.num*b.den+b.num*a.den,a.den*b.den);}
static Rat divide(Rat a,Rat b){return rational(a.num*b.den,a.den*b.num);}
static Rat chi(int n,int s){
    Rat residue[]={rational((n-1)*(4*n-1),(2*n-1)*(8*n-1)),rational(n,3*(2*n-1)),rational(14*n,3*(8*n-1))};
    Rat detuning[]={rational(1-s*n,n),rational(2-s,1),rational(8-s,1)};
    Rat sum=rational(0,1);
    for(int i=0;i<3;i++)sum=add(sum,divide(residue[i],detuning[i]));
    return sum;
}
static Rat values[3][31];
void render(void){
    int probes[]={0,1,4};
    for(int i=0;i<3;i++)for(int n=2;n<=32;n++){
        Rat z=chi(n,probes[i]);values[i][n-2]=z;
        out("RAT ");number(probes[i]);out(" ");number(n);out(" ");
        if(z.num<0)out("-");number(z.num<0?-z.num:z.num);out(" ");number(z.den);out("\n");
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='820' height='465' viewBox='0 0 820 465'><rect width='820' height='465' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='26' y='35' font-size='24'>Two fixed response zeros coexist with increasing static susceptibility</text><text x='26' y='66'>Exact three-mode sum at s = 0, 1 and 4; lowest squared resonance a = 1/n</text>\n");
    out("<path d='M85 104V339H766 M85 221H766' fill='none' stroke='#adbdc2'/><text x='55' y='111'>8</text><text x='55' y='226'>4</text><text x='55' y='344'>0</text><text x='38' y='90'>Response</text>\n");
    for(int i=0;i<3;i++){
        out("<polyline fill='none' stroke='");out(i==0?"#176787":i==1?"#b4542a":"#553e83");out(i==2?"' stroke-dasharray='5 6' stroke-width='2' points='":"' stroke-width='3' points='");
        for(int j=0;j<31;j++){Rat z=values[i][j];number(85+22*j);out(",");number(339-(235*z.num)/(8*z.den));out(" ");}
        out("'/>\n");
    }
    out("<text x='80' y='365'>2</text><text x='384' y='365'>16</text><text x='733' y='365'>32</text><text x='276' y='394'>Inverse lowest squared resonance, n</text><text x='90' y='429' fill='#176787'>Static s = 0</text><text x='280' y='429' fill='#773d4d'>Coincident probe curves: s = 1 and s = 4</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
