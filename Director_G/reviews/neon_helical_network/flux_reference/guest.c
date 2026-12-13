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
/* Links have phase exp(2 pi i k/24); all coordinates are on the axial lattice. */
static const int dx[]={1,0,-1}, dy[]={0,1,-1};
static const int C[]={1000000,965926,866025,707107,500000,258819,0,-258819,-500000,-707107,-866025,-965926,-1000000,-965926,-866025,-707107,-500000,-258819,0,258819,500000,707107,866025,965926};
static int mod(int a){int b=a%24;return b<0?b+24:b;}
static int edge(int x,int y,int d){return mod((d+1)*x*x+(d+2)*y+2*x*y+3*d);}
static int loop(int x,int y,int reverse,int shift){
    int sum=0;
    for(int j=0;j<3;j++){
        int d=reverse && j>0 ? 3-j:j;
        sum+=edge(x,y,d)+shift;
        x+=dx[d];y+=dy[d];
    }
    return mod(sum);
}
/* Input magnitudes (3,4)/5; analyzer magnitudes (5,12)/13.
   Their products are 15/65 and 48/65. Relative phase is scanned. */
static int pmixed(int delta){return (int)((2529L*1000000+1440L*C[mod(delta)]+2112)/4225);}
static int pidle(int a){return (1000000+C[mod(a)])/2;}
static int p[4][24];
void render(void){
    for(int b=0;b<4;b++){
        int x=b-1,y=(b*b+1)%3;
        for(int s=0;s<2;s++){
            int a=loop(x,y,0,2*s),z=loop(x,y,1,2*s);
            out("LOOPS ");number(b);out(" ");number(s);out(" ");number(a);out(" ");number(z);out("\n");
            for(int j=0;j<24;j++){
                int rows[]={pmixed(z-a+j),pidle(a+j)};
                for(int k=0;k<2;k++){
                    out("PPM ");number(4*b+2*k+s);out(" ");number(j);out(" ");number(rows[k]);out("\n");
                    if(!b)p[2*k+s][j]=rows[k];
                }
            }
        }
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='840' height='475' viewBox='0 0 840 475'><rect width='840' height='475' fill='white'/><g font-family='sans-serif' fill='#223340'>\n");
    out("<text x='30' y='34' font-size='24'>Which readout sees the common edge phase?</text><text x='30' y='60'>Inhomogeneous triangular links, launch site (&#8722;1, 1). Dashed = shifted field.</text>\n");
    out("<text x='92' y='95'>Two equal-length loops</text><text x='92' y='251'>Triangle and calibrated idle</text><path d='M80 105V210H777 M80 260V365H777' fill='none' stroke='#83929a'/>\n");
    for(int row=0;row<4;row++){
        int top=row<2?105:260;
        out("<polyline fill='none' stroke='");out(row%2?"#e58537":"#215384");out("' stroke-width='");out(row%2?"2.5' stroke-dasharray='6 5":"4");out("' points='");
        for(int j=0;j<=24;j++){number(80+29*j);out(",");number(top+105-(105L*p[row][j%24]+500000)/1000000);out(" ");}
        out("'/>\n");
    }
    out("<text x='52' y='114'>1</text><text x='52' y='211'>0</text><text x='52' y='269'>1</text><text x='52' y='366'>0</text><text x='75' y='393'>0</text><text x='409' y='393'>pi</text><text x='756' y='393'>2 pi</text><text x='297' y='425'>Analyzer phase (radians)</text><text x='30' y='456'>One port probability. Incident and analyzer weights are unequal in the two-loop test.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
