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
#define Q 1000000000L
#define PI 3141592654L
static long divr(long a,long b){return (a+(a<0?-b/2:b/2))/b;}
static long mult(long a,long b){return divr(a*b,Q);}
typedef struct {long x,y,z;} State;
static State slope(State v,long c,long s){
    /* State amplitudes are (x, y, -i*z) on |e,10>, |e,01>, |g,11>. */
    return (State){-mult(c,v.z),mult(s,v.z),mult(c,v.x)-mult(s,v.y)};
}
static State stage(State v,State k,long h){
    return (State){v.x+mult(h,k.x),v.y+mult(h,k.y),v.z+mult(h,k.z)};
}
static long mean(long a,long b,long c,long d){return divr(a+2*b+2*c+d,6);}
static int prob[41];
void render(void){
    for(int j=0;j<=40;j++){
        long t=divr(PI*j,160),c=Q,s=t,ct=Q,st=t;
        for(int n=1;n<=7;n++){
            ct=-divr(mult(mult(ct,t),t),(2*n)*(2*n-1));
            st=-divr(mult(mult(st,t),t),(2*n)*(2*n+1));
            c+=ct;s+=st;
        }
        for(int m=64;m<=128;m*=2){
            long h=divr(PI,2*m);State v={c,s,0};
            for(int tick=0;tick<m;tick++){
                State a=slope(v,c,s);
                State b=slope(stage(v,a,divr(h,2)),c,s);
                State f=slope(stage(v,b,divr(h,2)),c,s);
                State d=slope(stage(v,f,h),c,s);
                State k={mean(a.x,b.x,f.x,d.x),mean(a.y,b.y,f.y,d.y),mean(a.z,b.z,f.z,d.z)};
                v=stage(v,k,h);
            }
            long p=mult(v.z,v.z),norm=mult(v.x,v.x)+mult(v.y,v.y)+p;
            int readout=divr(p,1000),weight=divr(norm,1000);
            out("PPM ");number(m==64?0:1);out(" ");number(j);out(" ");number(readout);out("\n");
            out("PPM ");number(m==64?2:3);out(" ");number(j);out(" ");number(weight);out("\n");
            if(m==128)prob[j]=readout;
        }
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='790' height='410' viewBox='0 0 790 410'><rect width='790' height='410' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='26' y='34' font-size='23'>Probe emission into two spins with a prepared excitation</text><text x='26' y='62'>Orthogonal preparation and probe profiles; resonant exchange pulse of area pi/2</text>\n");
    out("<text x='50' y='102'>De-excitation probability</text><path d='M85 122V316H730 M85 219H730' fill='none' stroke='#aabcc0'/><text x='49' y='129'>1.0</text><text x='49' y='224'>0.5</text><text x='61' y='320'>0</text>\n");
    out("<polyline fill='none' stroke='#176785' stroke-width='3' points='");
    for(int j=0;j<=40;j++){number(85+16*j);out(",");number(316-194L*prob[j]/1000000);out(" ");}
    out("'/><text x='83' y='341'>0</text><text x='388' y='341'>pi/8</text><text x='707' y='341'>pi/4</text><text x='245' y='378'>Spin-wave mixing angle (radians)</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
