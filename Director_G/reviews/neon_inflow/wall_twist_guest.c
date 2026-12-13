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
/* Real rails. One forward tick or its transpose at zero twist. */
#define MAX 80
#define ONE 1000000LL
typedef long long val;
typedef struct {val a,b;} V;
static V rotv(V v,val c,val s){
    return (V){(c*v.a-s*v.b)/ONE,(s*v.a+c*v.b)/ONE};
}
static void tick(const V *in,V *out,int n,int back){
    V a[MAX],b[MAX];
    for(int j=0;j<n;j++){
        int sign=j<n/2?1:-1;
        a[j]=back?rotv(in[j],866025,-sign*500000):rotv(in[j],500000,866025);
    }
    for(int j=0;j<n;j++) b[j]=back?(V){a[j].a,a[(j+n-1)%n].b}:(V){a[(j+n-1)%n].a,a[j].b};
    for(int j=0;j<n;j++)a[j]=rotv(b[j],500000,back?866025:-866025);
    for(int j=0;j<n;j++) b[j]=back?(V){a[(j+1)%n].a,a[j].b}:(V){a[j].a,a[(j+1)%n].b};
    for(int j=0;j<n;j++)out[j]=back?rotv(b[j],500000,-866025):rotv(b[j],866025,(j<n/2?1:-1)*500000);
}
static void filter(V *v,int n){
    V f[MAX],b[MAX];
    for(int t=0;t<800;t++){
        tick(v,f,n,0);tick(v,b,n,1);
        for(int j=0;j<n;j++){
            v[j].a=(2*v[j].a+f[j].a+b[j].a)/4;
            v[j].b=(2*v[j].b+f[j].b+b[j].b)/4;
        }
    }
}
static val dot(V x,V y){return x.a*y.a+x.b*y.b;}
static val response(int n,int differential){
    V u[MAX],v[MAX];
    for(int j=0;j<n;j++){u[j]=(V){0,0};v[j]=(V){0,0};}
    u[0].a=ONE;v[n/2-1].b=ONE;
    filter(u,n);filter(v,n);
    val aa=0,ab=0,bb=0,au=0,av=0,bv=0;
    for(int j=0;j<n;j++){
        int sign=!differential||j<n/4||j>=n-n/4?1:-1;
        /* (X+R X R^T)/2 = [sqrt(3)/4,1/4;1/4,-sqrt(3)/4]. */
        V gu={(433013*u[j].a+250000*u[j].b)/ONE,(250000*u[j].a-433013*u[j].b)/ONE};
        V gv={(433013*v[j].a+250000*v[j].b)/ONE,(250000*v[j].a-433013*v[j].b)/ONE};
        aa+=dot(u[j],u[j])/ONE;ab+=dot(u[j],v[j])/ONE;bb+=dot(v[j],v[j])/ONE;
        au+=sign*dot(u[j],gu)/ONE;av+=sign*dot(u[j],gv)/ONE;bv+=sign*dot(v[j],gv)/ONE;
    }
    val det=aa*bb-ab*ab;
    if(det<=0)return -999999;
    return 10000*(bb*au+aa*bv-2*ab*av)/(2*det);
}
void render(void){
    int lengths[]={8,12,20,32};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='665' height='330' viewBox='0 0 665 330'>\n");
    out("<rect width='665' height='330' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='24' y='33' font-size='22'>Opposite wall twists reveal a common phase shift</text>\n");
    out("<text x='24' y='62'>Mean eigenphase slope of the two interface modes</text>\n");
    out("<text x='75' y='90' fill='#146b86'>Uniform twist</text><text x='290' y='90' fill='#ad5324'>Opposite twists</text>\n");
    out("<path d='M65 112V250H620' fill='none' stroke='#456'/><text x='29' y='118'>0.5</text><text x='44' y='253'>0</text>\n");
    for(int j=0;j<4;j++){
        for(int mode=0;mode<2;mode++){
            val result=response(lengths[j],mode);
            if(result< -10 || result>5000){out("filter error");syscall3(60,1,0,0);}
            int height=result>0?(int)(result*276/10000):0;
            out("<rect x='");number(99+138*j+36*mode);out("' y='");number(250-height);
            out("' width='30' height='");number(height);out(mode?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
            if(!height){out("<circle cy='250' r='3' cx='");number(114+138*j+36*mode);out("' fill='#146b86'/>\n");}
        }
        out("<text y='275' x='");number(124+138*j);out("'>");number(lengths[j]);out("</text>\n");
    }
    out("<text x='172' y='307'>Number of transverse lattice sites</text></g>\n</svg>\n");
    for(int j=0;j<4;j++){out("RESPONSE ");number(lengths[j]);out(" ");number(response(lengths[j],1));out("\n");}
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
