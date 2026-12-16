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
    out("U59");out(line);used=0;
}




/* Solve full Cartan source equations over F_65521.  The integer
   matrix is 96 times the mass form in the note. */
#define P 65521
static I m[16][18];
static const int visible[4][8]={
    {0,0,2,0,-2},{0,0,0,2,-2},
    {1,1,-1,-1,1,1,1,1},{1,1,-1,-1,-1,-1,-1,-1}
};
static const int hid[11][8]={
    {0,0,2,2},{-2,0,0,0,-2},{0,-2,0,0,2},
    {-1,-1,1,-1,1,-1,-1,-1},{1,1,-1,1,1,-1,-1,-1},{-1,-1,1,1,1,1,1,1},
    {-1,-1,1,-1,1,-1,1,1},{1,1,-1,1,1,-1,1,1},{-1,-1,1,1,1,1,-1,-1},
    {-1,-1,1,1,1,-1,-1,1},{-1,-1,1,1,1,-1,1,-1}
};
static const int flux[4][16]={
    {-1,-1,0,0,2,0,0,0,0,0,1,1,2},
    {-1,-1,1,1,0,0,0,0,1,1,-1,-1,-2},
    {0,2,-1,0,-1,0,0,0,-1,0,-2,0,1},
    {2,0,0,-1,-1,0,0,0,0,-1,2,0,-1}
};
static const int probes[2][8]={{-1,-1,1,-1},{0,0,0,0,0,0,1,1}};
static int bad;
static I mod(I x){x%=P;return x<0?x+P:x;}
static I inv(I x){
    I y=1;
    if(!x)bad++;
    for(int n=P-2;n;n>>=1){if(n&1)y=mod(y*x);x=mod(x*x);}
    return y;
}
static void append(const int *v,int n,int offset,int t){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)
        m[offset+i][offset+j]+=t*v[i]*v[j];
}
static void generate(int h,int n,int test){
    for(int i=0;i<16;i++)for(int j=0;j<18;j++)m[i][j]=0;
    int w[4]={1,1,3,13};
    for(int i=0;i<4;i++)append(visible[i],8,0,24*w[i]);
    int a=h*(2-n)/4,b=h*(2+n)/4;
    int e[11]={24*19,h,h,a,b,24,b,a,24,24-h,24-h};
    for(int i=0;i<11;i++)append(hid[i],8,8,e[i]);
    if(test==1 || test==2){
        for(int i=0;i<4;i++)append(flux[i],16,0,96*(i+1));
        if(test==2){
            int v[16];
            for(int i=0;i<16;i++){
                int c=0;
                for(int j=0;j<4;j++)c+=(j==1?2:-2)*flux[j][i];
                v[i]=i<8?c:-c;
            }
            append(v,16,0,96*5);
        }
    }
    if(test==3)append(flux[2]+8,8,8,96);
    for(int i=0;i<8;i++)for(int j=0;j<2;j++)m[i+8][16+j]=96*probes[j][i];
    for(int i=0;i<16;i++)for(int j=0;j<18;j++)m[i][j]=mod(m[i][j]);
}
static void solve(int label,int n,int test){
    int piv[16],rank=0;
    for(int col=15;col>=0;col--){
        int i=rank;
        while(i<16 && !m[i][col])i++;
        if(i==16)continue;
        for(int j=0;j<18;j++){
            I a=m[rank][j];m[rank][j]=m[i][j];m[i][j]=a;
        }
        I inverse=inv(m[rank][col]);
        for(int j=0;j<18;j++)m[rank][j]=mod(m[rank][j]*inverse);
        for(int r=0;r<16;r++)if(r!=rank){
            I c=m[r][col];
            for(int j=0;j<18;j++)m[r][j]=mod(m[r][j]-c*m[rank][j]);
        }
        piv[rank++]=col;
    }
    for(int i=rank;i<16;i++)if(m[i][16]||m[i][17])++bad;
    I w[2][2]={{0}};
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<rank;k++)
        if(piv[k]>=8)w[i][j]=mod(w[i][j]+probes[i][piv[k]-8]*m[k][16+j]);
    if(w[0][1]!=w[1][0] || !mod(w[0][0]*w[1][1]-w[0][1]*w[1][0]))++bad;
    put(label);put(n);put(test);put(rank);
    put(w[0][0]);put(w[0][1]);put(w[1][1]);flush();
}
static int experiment(void){
    int h[3]={12,8,16};
    for(int i=0;i<3;i++)for(int n=-2;n<=2;n++)for(int k=0;k<4;k++){
        generate(h[i],n,k);solve(i,n,k);
    }
    if(bad){out("U59 fail 1\n");return 1;}
    out("U59 fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
