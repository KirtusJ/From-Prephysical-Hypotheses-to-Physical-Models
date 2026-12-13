/* PCP-OS x86-64, or compile with -DHOST on an ordinary C compiler. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
static void number(unsigned n) { printf("%u",n); }
#else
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
#endif
static void field(int n) {out(" ");number((unsigned)n);}
/* Exact propagation on four real phase planes. Each data arm is routed
   separately. Density denominators increase by four per detected bit. */
#define N 16
typedef struct { int e[N][N]; } density;
static int sign(int bit){return bit?-1:1;}
static int pc(int z){return (z&1)+((z>>1)&1)+((z>>2)&1)+((z>>3)&1);}
static void clear(density *a){
    for(int r=0;r<N;r++) for(int c=0;c<N;c++) a->e[r][c]=0;
}
static int tr(const density *a){
    int v=0;
    for(int r=0;r<N;r++) v+=a->e[r][r];
    return v;
}
static void state(density *a,int kind){
    clear(a);
    if(kind>=2) {a->e[kind==2?0:15][kind==2?0:15]=64;return;}
    /* The all-one string has weight four. Phases repeat modulo four. */
    const int real_power[4]={1,0,-1,0};
    for(int x=0;x<8;x++){
        int address=(x&1)?2:1;
        if(((x>>address)&1)!=kind) continue;
        for(int i=0;i<N;i++) for(int j=0;j<N;j++){
            int s=sign(pc((i^j)&(x<<1))&1);
            a->e[i][j]+=s*real_power[(4+pc(i)-pc(j))%4];
        }
    }
}
static const int src[]={0,0,0,1,1,2},dst[]={1,2,3,2,3,3};
static void vectors(const int *input,int *output,int e,int bit){
    int u=1<<src[e],v=1<<dst[e],wire[N];
    for(int i=0;i<N;i++){
        output[i]=input[i];
        wire[i^u]=sign(i&u)*input[i];
    }
    for(int i=0;i<N;i++) output[i^v]-=sign(bit)*sign(i&v)*wire[i];
}
static void gate(const density *a,density *b,int e,int bit){
    int col[N],image[N];
    for(int i=0;i<N;i++) vectors(a->e[i],b->e[i],e,bit);
    for(int j=0;j<N;j++){
        for(int i=0;i<N;i++) col[i]=b->e[i][j];
        vectors(col,image,e,bit);
        for(int i=0;i<N;i++) b->e[i][j]=image[i];
    }
}
static int run(void){
    density a,b,c;
    for(int kind=0;kind<4;kind++){
        state(&a,kind);
        if(tr(&a)!=64) return 2;
        if(kind<2) for(int j=0;j<N;j++) if(a.e[j][j]!=4) return 6;
        for(int u=0;u<6;u++) for(int v=0;v<6;v++){
            int mass=0;
            out("WIRE");field(kind);field(u);field(v);
            for(int i=0;i<2;i++){
                gate(&a,&b,u,i);
                int subtotal=0;
                for(int j=0;j<2;j++){
                    gate(&b,&c,v,j);
                    int w=tr(&c);
                    if(w<0 || (u==v && i!=j && w)) return 3;
                    field(w);
                    subtotal+=w;
                }
                if(subtotal!=4*tr(&b)) return 4;
                mass+=subtotal;
            }
            out("\n");
            if(mass!=1024) return 5;
        }
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
