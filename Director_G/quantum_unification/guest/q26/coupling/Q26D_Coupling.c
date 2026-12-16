#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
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
    out("Q26D");out(line);used=0;
}




/* Compare a generic kernel with the new zero modes in a finite free model.
   All polynomial products in this test have degree < 24. */
#ifndef HOST
void *memcpy(void *dst,const void *src,__SIZE_TYPE__ n){
    volatile unsigned char *a=dst;
    const unsigned char *b=src;
    for(__SIZE_TYPE__ i=0;i<n;i++)a[i]=b[i];
    return dst;
}
void *memset(void *dst,int ch,__SIZE_TYPE__ n){
    volatile unsigned char *a=dst;
    for(__SIZE_TYPE__ i=0;i<n;i++)a[i]=(unsigned char)ch;
    return dst;
}
#endif
#define N 24
typedef struct{I v[N];} Poly;
static Poly mon(int i,I k){Poly p={{0}};p.v[i]=k;return p;}
static Poly add(Poly x, Poly y,I f){
    for(int i=0;i<N;i++)x.v[i]+=f*y.v[i];
    return x;
}
static Poly mul(Poly x,Poly y){
    Poly p={{0}};
    for(int i=0;i<N;i++)if(x.v[i])
        for(int j=0;j<N-i;j++)p.v[i+j]+=x.v[i]*y.v[j];
    return p;
}
static int ord(Poly x){for(int i=0;i<N;i++)if(x.v[i])return i;return N;}
static Poly dot(Poly v[3],Poly w[3]){
    Poly p={{0}};
    for(int i=0;i<3;i++)p=add(p,mul(v[i],w[i]),1);
    return p;
}
static int test(int p,int q,int a,int b){
    Poly f=add(mon(0,1),mon(1,1),1);
    Poly g=add(mon(0,2),mon(1,1),-1);
    Poly u[3]={mon(0,1),f,mul(f,g)},v[3]={mon(0,0),mon(0,1),g};
    Poly ker[3]={mon(0,0),add(mon(0,0),g,-1),mon(0,1)};
    Poly m[3][3],j[2][3];
    for(int i=0;i<3;i++){
        for(int k=0;k<3;k++){
            m[i][k]=add(mul(mon(p,1),mul(u[i],u[k])),mul(mon(q,1),mul(v[i],v[k])),1);
        }
        j[0][i]=mul(mon(a,1),u[i]);j[1][i]=mul(mon(b,1),v[i]);
    }
    for(int i=0;i<3;i++)if(ord(dot(ker,m[i]))!=N)return 1;
    Poly det=add(mul(m[0][0],m[1][1]),mul(m[0][1],m[1][0]),-1);
    int d=ord(det),vi=N;
    if(d==N)return 2;
    for(int i=0;i<2;i++){
        if(ord(dot(ker,j[i]))!=N)return 3;
        Poly x=add(mul(m[1][1],j[i][0]),mul(m[0][1],j[i][1]),-1);
        Poly y=add(mul(m[0][0],j[i][1]),mul(m[1][0],j[i][0]),-1);
        if(ord(x)<vi)vi=ord(x);
        if(ord(y)<vi)vi=ord(y);
        if(ord(add(add(mul(m[2][0],x),mul(m[2][1],y),1),mul(det,j[i][2]),-1))!=N)return 4;
    }
    put(p);put(q);put(a);put(b);put(d);put(d>vi?d-vi:0);
    put(j[0][0].v[0]);put(j[1][1].v[0]);flush();
    return 0;
}
static int experiment(void){
    for(int p=1;p<=4;p++)for(int q=p;q<=4;q++)
        for(int a=0;a<=4;a++)for(int b=0;b<=4;b++)if(test(p,q,a,b))return 1;
    out("Q26D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
