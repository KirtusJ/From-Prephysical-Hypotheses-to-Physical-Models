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
/* Each of the four deflections has modulus 1/2. Enumerate histories
   before taking the squared norm of their coherent sum by output port. */
#include "phase_table.h"
#define Q 100000000L
struct amplitude { long re, im; };
static struct amplitude at_origin[6];
static const int dx[3]={1,0,-1},dy[3]={0,1,-1};
static long rounded(long n,long d){return (n>=0?n+d/2:n-d/2)/d;}
static void paths(int left,int x,int y,int port,struct amplitude a,int j){
    if(!left){
        if(!x && !y){at_origin[port].re+=a.re;at_origin[port].im+=a.im;}
        return;
    }
    for(int b=0;b<6;b++){
        int delta=(b%3-port%3+3)%3;
        if(!delta)continue;
        long re,im;
        if(port/3==b/3){
            re=b<3?cs[j]:-cs[j]; im=sn[j];
        }else{
            re=(((b<3) == (delta==2))?Q:-Q); im=0;
        }
        struct amplitude next={rounded(re*a.re-im*a.im,2*Q),rounded(im*a.re+re*a.im,2*Q)};
        paths(left-1,x+dx[b%3],y+dy[b%3],b,next,j);
    }
}
static unsigned result[2][25];
void render(void){
    for(int j=0;j<25;j++)for(int n=0;n<2;n++){
        for(int b=0;b<6;b++)at_origin[b]=(struct amplitude){0,0};
        paths(3*(n+1),0,0,0,(struct amplitude){Q,0},j);
        long norm=0;for(int b=0;b<6;b++){long r=at_origin[b].re,i=at_origin[b].im;norm+=r*r+i*i;}
        result[n][j]=rounded(norm,Q*Q/1000000);
        out("PPM ");number(j);out(" ");number(3*(n+1));out(" ");number(result[n][j]);out("\n");
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 760 390' width='760' height='390'><rect width='760' height='390' fill='white'/><g font-family='sans-serif' fill='#233340'>\n");
    out("<text x='30' y='35' font-size='23'>Return to the launch junction</text><text x='30' y='64'>Single unprimed input port, zero forward scattering and zero magnetic flux</text>\n");
    out("<path d='M84 95V310H708 M84 202H708 M84 95H708' fill='none' stroke='#bdc9cd'/><text x='38' y='101'>1.0</text><text x='38' y='207'>0.5</text><text x='52' y='313'>0</text>\n");
    for(int n=0;n<2;n++){
        out("<g fill='none' stroke='");out(n?"#aa542c":"#17688a");out("' stroke-width='2.5'><polyline points='");
        for(int j=0;j<25;j++){number(84+26*j);out(",");number(310-rounded(215L*result[n][j],1000000));out(" ");}
        out("'/></g>\n");
    }
    out("<text x='210' y='115' fill='#17688a'>3 ticks</text><text x='315' y='115' fill='#aa542c'>6 ticks</text><text x='80' y='335'>0</text><text x='374' y='335'>pi/4</text><text x='685' y='335'>pi/2</text><text x='284' y='371'>Deflection phase (radians)</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
