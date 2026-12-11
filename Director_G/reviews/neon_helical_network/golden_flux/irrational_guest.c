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
typedef struct {val r,i;} Complex;
typedef struct {Complex a,b,c;} Ports;
#define N 60
#define S 1000000000LL
#include "phase_table.h"
static Ports data[2][N+1][N+1];
static unsigned ppm[3][N+1];
static val nearest(val n,val den){
    return (n+(n<0?-den/2:den/2))/den;
}
static Complex scatter(Ports p,Complex incident){
    return (Complex){nearest(2*(p.a.r+p.b.r+p.c.r),3)-incident.r,
                     nearest(2*(p.a.i+p.b.i+p.c.i),3)-incident.i};
}
static Complex rotate(int field,int x,Complex z){
    Complex t=phase_table[field][x<0?-x:x];
    if(x<0)t.i=-t.i;
    return (Complex){nearest(z.r*t.r-z.i*t.i,S),nearest(z.r*t.i+z.i*t.r,S)};
}
static val square(Complex z){return z.r*z.r+z.i*z.i;}
static void walk(int field){
    data[0][0][0]=(Ports){{S,0},{0,0},{0,0}};
    for(int n=1;n<=N;n++){
        Ports (*cur)[N+1]=data[(n-1)%2], (*next)[N+1]=data[n%2];
        for(int a=0;a<=n;a++)for(int b=0;b<=n-a;b++){
            int c=n-a-b;
            Ports z={{0,0},{0,0},{0,0}};
            if(a){Ports p=cur[a-1][b];z.a=scatter(p,p.a);}
            if(b){Ports p=cur[a][b-1];z.b=rotate(field,a-c,scatter(p,p.b));}
            if(c){Ports p=cur[a][b];z.c=rotate(field,-(a-c+1),scatter(p,p.c));}
            next[a][b]=z;
        }
        if(n%3==0){
            Ports z=next[n/3][n/3];
            ppm[field][n]=(unsigned)nearest(square(z.a)+square(z.b)+square(z.c),1000000000000LL);
        }
    }
}
void render(void){
    for(int f=0;f<3;f++)walk(f);
    out("<svg xmlns='http://www.w3.org/2000/svg' width='775' height='346' viewBox='0 0 775 346'>\n");
    out("<rect width='775' height='346' fill='white'/><g font-family='sans-serif' fill='#203443'>");
    out("<text x='24' y='30' font-size='22'>Finite-time triangular junction return at three fluxes</text>");
    out("<text x='24' y='55'>All outgoing rails; localized rail-0 input. Only multiples of three can return.</text>");
    const char * colors[]={"#113e72","#a34428","#26806c"};
    out("<text x='84' y='82' fill='#113e72'>Golden ratio conjugate</text><text x='340' y='82' fill='#a34428'>3/5</text><text x='518' y='82' fill='#26806c'>5/8</text>");
    out("<path d='M62 103V268H719' stroke='#456' fill='none'/><text x='40' y='109'>1</text><text x='40' y='274'>0</text><path d='M62 185H719' stroke='#d6dde0'/><text x='23' y='190'>0.5</text>");
    for(int f=2;f>=0;f--){
        out("<polyline fill='none' stroke-width='2' stroke='");out(colors[f]);out("' points='");
        for(int n=3;n<=N;n+=3){number(62+650*n/N);out(",");number(268-(165*ppm[f][n]+500000)/1000000);out(" ");}
        out("'/>");
        for(int n=3;n<=N;n+=3){out("<circle r='2' cx='");number(62+650*n/N);out("' cy='");number(268-(165*ppm[f][n]+500000)/1000000);out("' fill='");out(colors[f]);out("'/>");}
    }
    for(int n=0;n<=N;n+=12){out("<text x='");number(57+650*n/N);out("' y='292'>");number(n);out("</text>");}
    out("<text x='326' y='325'>Network ticks</text></g>\n</svg>\n");
    for(int f=0;f<3;f++)for(int n=3;n<=N;n+=3){out("PPM ");number(f);out(" ");number(n);out(" ");number(ppm[f][n]);out("\n");}
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
