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
static void number(unsigned long n) {
    char s[24]; int i=23; s[i]=0;
    do { s[--i]='0'+n%10; n/=10; } while(n);
    out(s+i);
}
#define SCALE 1000000000000000L
typedef struct {long y,v;} State;
static long divr(long a,long b){return (a+(a>=0?b/2:-b/2))/b;}
static State slope(State u,int b){
    return (State){u.v,SCALE-divr(24*u.v+(16*b+5)*u.y,16)};
}
static State stage(State u,State k,long divisor){
    return (State){u.y+divr(k.y,divisor),u.v+divr(k.v,divisor)};
}
static State step(State u,int b,int m){
    State k=slope(u,b),l=slope(stage(u,k,2*m),b),p=slope(stage(u,l,2*m),b),q=slope(stage(u,p,m),b);
    return (State){u.y+divr(k.y+2*l.y+2*p.y+q.y,6*m),
                   u.v+divr(k.v+2*l.v+2*p.v+q.v,6*m)};
}
static long values[2][4],limit[2];
void render(void){
    int ts[]={4,8,16,32};
    for(int h=0;h<2;h++){
        int b=h?4:1;
        limit[h]=divr(16*SCALE,16*b+5);
        for(int m=64;m<=256;m*=2){
            State u={0,0};int elapsed=0;
            for(int j=0;j<4;j++){
                while(elapsed<ts[j]*m){u=step(u,b,m);elapsed++;}
                if(m==256)values[h][j]=u.y;
                out("RAMP ");number(b);out(" ");number(m);out(" ");number(ts[j]);out(" ");number(u.y);out("\n");
            }
        }
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='810' height='405' viewBox='0 0 810 405'><rect width='810' height='405' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='25' y='35' font-size='23'>Finite exponential-ramp readouts approach the steady forced response</text><text x='25' y='62'>Unit damping, ramp rate 1/4. Shaded points are computed at T = 4, 8, 16 and 32.</text>\n");
    const char *names[]={"b = 1","b = 4"};
    for(int p=0;p<2;p++){
        int x=85+p*390;long lo=p?225000000000000L:755000000000000L,span=p?10000000000000L:60000000000000L;
        out("<text x='");number(x);out("' y='100' font-size='19'>");out(names[p]);out("</text><path d='M");number(x);out(" 127v154h285' fill='none' stroke='#afbbc3'/><text x='");number(x-61);out("' y='134'>");out(p?"0.235":"0.815");out("</text><text x='");number(x-61);out("' y='285'>");out(p?"0.225":"0.755");out("</text>\n");
        int target=281-154L*(limit[p]-lo)/span;
        out("<path stroke='#596872' stroke-dasharray='5 4' d='M");number(x);out(" ");number(target);out("h285'/>\n");
        for(int j=0;j<4;j++){
            unsigned X=x+10*(ts[j]-4),Y=281-154L*(values[p][j]-lo)/span;
            out("<circle cx='");number(X);out("' cy='");number(Y);out("' r='4.8' fill='#176785'/><text x='");number(X-5);out("' y='304'>");number(ts[j]);out("</text>\n");
        }
    }
    out("<text x='265' y='338'>Ramp duration T (model time units)</text><text x='27' y='378'>Dashed line: infinite-duration response 1/(b + 5/16). The two panels use different vertical scales.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
