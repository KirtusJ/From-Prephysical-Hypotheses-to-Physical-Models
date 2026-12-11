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
typedef long long val;
typedef struct {val a,b,c;} V;
#define N 120
#define ONE 1000000000LL
static V data[2][N+1][N+1];
static unsigned prob[N+1];
static val scatter(V v,val incoming){
    val num=2*(v.a+v.b+v.c);
    return (num+(num<0?-1:1))/3-incoming;
}
static void walk(void){
    data[0][0][0]=(V){ONE,0,0};
    for(int n=1;n<=N;n++){
        V (*cur)[N+1]=data[(n-1)%2], (*next)[N+1]=data[n%2];
        for(int a=0;a<=n;a++)for(int b=0;b<=n-a;b++){
            int c=n-a-b;
            V outv={0,0,0};
            if(a){V v=cur[a-1][b];outv.a=scatter(v,v.a);}
            if(b){V v=cur[a][b-1];outv.b=scatter(v,v.b)*(((a-c)%2)?-1:1);}
            if(c){V v=cur[a][b];outv.c=scatter(v,v.c)*(((a-c+1)%2)?-1:1);}
            next[a][b]=outv;
        }
        if(n%3==0){
            V v=next[n/3][n/3];
            prob[n]=(unsigned)((v.a*v.a+v.b*v.b+v.c*v.c+500000000000LL)/1000000000000LL);
        }
    }
}
void render(void){
    walk();
    out("<svg xmlns='http://www.w3.org/2000/svg' width='760' height='350' viewBox='0 0 760 350'>\n");
    out("<rect width='760' height='350' fill='white'/><g font-family='sans-serif' fill='#203443'>");
    out("<text x='24' y='30' font-size='22'>Return to the injection junction at pi flux per cell</text>");
    out("<text x='24' y='56'>All return rails, through 120 ticks. Other ticks have zero return.</text>");
    out("<text x='75' y='82' fill='#146b86'>Ticks 6, 12, 18, ...</text><text x='376' y='82' fill='#ad5324'>Ticks 3, 9, 15, ...</text>");
    out("<path d='M68 103V268H710' stroke='#456' fill='none'/><text x='43' y='111'>1</text><text x='43' y='273'>0</text>");
    out("<path d='M68 185H710' stroke='#d6dde0'/><text x='25' y='190'>0.5</text>");
    for(int odd=0;odd<2;odd++){
        out("<polyline fill='none' stroke-width='2.2' stroke='");out(odd?"#ad5324":"#146b86");out("' points='");
        for(int n=odd?3:6;n<=N;n+=6){
            number(68+640*n/N);out(",");number(268-(165*prob[n]+500000)/1000000);out(" ");
        }
        out("'/>");
        for(int n=odd?3:6;n<=N;n+=6){
            out("<circle r='2' cx='");number(68+640*n/N);out("' cy='");
            number(268-(165*prob[n]+500000)/1000000);out("' fill='");out(odd?"#ad5324":"#146b86");out("'/>");
        }
    }
    for(int n=0;n<=N;n+=24){out("<text x='");number(62+640*n/N);out("' y='291'>");number(n);out("</text>");}
    out("<text x='325' y='325'>Network ticks</text></g>\n</svg>\n");
    for(int n=3;n<=N;n+=3){out("PPM ");number(n);out(" ");number(prob[n]);out("\n");}
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
