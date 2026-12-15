/* PCP-OS check of the twelve-level clock. Q45 amplitudes, signed effects
 * and reference overlaps. Compute both phase tilts before averaging. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
#else
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}
#endif


typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("Q16C");out(line);used=0;
}


static int bad;


#define Q (1LL<<45)
#define PI 110534964875444LL
typedef __int128 W;

static I mul(I x,I y){
    W a=(W)x*y;
    W b=a<0?-((-a+Q/2)>>45):((a+Q/2)>>45);
    if(b>9223372036854775807LL || b< -9223372036854775807LL){bad=1;return 0;}
    return (I)b;
}
static I posdiv(I x,I d) {
    if(x<0 || d<=0){bad=1;return 0;}
    return (x+d/2)/d;
}
static I scale(I x,I power){
    if(x<0)return -scale(-x,power);
    if(x>512*Q||power<1||power>100000000){bad=1;return 0;}
    return (I)(((W)x*power+Q/2)>>45);
}
static I sine(I t){
    if(t<0 || t>PI){bad=1;return 0;}
    if(2*t>PI)t=PI-t;
    I z=mul(t,t),v=Q;
    for(int i=11;i>=1;i--)v=Q-posdiv(mul(v,z),(2*i)*(2*i+1));
    return mul(v,t);
}
static I cosine(I u){
    if(2*u<=PI) return sine(PI/2-u);
    return -sine(u-PI/2);
}

/* One turn is 131072 units. */
typedef struct { I r,i; } Amp;
static Amp phase(int k){
    int u=(k%131072+131072)%131072;
    I v=(PI*(u%65536)+32768)/65536;
    I s=u>=65536?-1:1;
    return (Amp){s*cosine(v),s*sine(v)};
}
static I divplus(I x,I n){
    return x<0?-posdiv(-x,n):posdiv(x,n);
}
static I half(I x){return divplus(x,2);}
static I inv[12], overlap[12][12];
static const int F[12]={0,623,638,654,705,918,994,1157,1172,1185,1200,1308};
static void setup(void){
    /* inverse coefficient 1/(3 pi m) */
    I a=0, x=Q;
    for(int k=0;k<45;k++){ x*=2;a*=2; if(x>=3*PI){x-=3*PI;++a;} }
    if(2*x>=3*PI)++a;
    for(int k=1;k<12;k++)inv[k]=posdiv(a,k);
    /* Exact truncation count for a flat reference of length 15104. */
    for(int i=0;i<12;i++)for(int j=i+1;j<12;j++){
        int n=0;
        for(int m=0;m<15104;m++)if(m+F[j]-F[i]<15104)++n;
        overlap[i][j]=posdiv(Q*n,15104);
    }
}
static void state(int t,int tilt,I *full,I *ref){
    Amp a[12];
    for(int j=0;j<12;j++)a[j]=phase(F[j]*t+j*tilt*4096);
    I f=0,g=0;
    for(int i=0;i<12;i++)for(int j=i+1;j<12;j+=2){
        I y=mul(a[i].r,a[j].i)-mul(a[i].i,a[j].r);
        I v=mul(y,inv[j-i]); f+=v; g+=mul(v,overlap[i][j]);
    }
    *full=f;*ref=g;
}
static int experiment(void){
    setup();
    for(int a=1;a<=255;a++){
        int first=16*a,end=first+(a==255?17:16);
        I low[5]={Q,Q,Q,Q,Q},code=0;
        for(int t=first;t<end;t++){
            I v[5],g0,g1,g2;
            state(t,0,&v[0],&g0);
            state(t,1,&v[1],&g1);
            state(t,-1,&v[2],&g2);
            v[3]=half(v[1]+v[2]);v[4]=half(g1+g2);
            for(int j=0;j<5;j++){
                if(v[j]<low[j])low[j]=v[j];
                I sample=scale(v[j],1000000);
                code=(code*257+sample+1000000)%1000000007LL;
            }
        }
        put(1);put(a);for(int j=0;j<5;j++)put(scale(low[j],1000000));put(code);flush();
    }
    if(bad){out("Q16C fail 1\n");return 1;}
    out("Q16C fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
