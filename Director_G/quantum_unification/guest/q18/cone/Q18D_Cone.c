/* Q18.1 explicitly stipulated candidate with givens, for disproof.
   Compute a transverse characteristic determinant from the two blocks.
   Test algebra at an event. No field evolution is simulated. */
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
    out("Q18D");out(line);used=0;
}




typedef struct { I m[3][3]; } Mat;
static Mat mul(Mat a,Mat b){
    Mat c={{{0}}};
    for(int i=0;i<3;++i) for(int j=0;j<3;++j)
        for(int k=0;k<3;++k) c.m[i][j]+=a.m[i][k]*b.m[k][j];
    return c;
}
static I det(Mat a){
    I s=0;
    for(int j=0;j<3;j++){
        int k=(j+1)%3,l=(j+2)%3;
        s+=a.m[0][j]*(a.m[1][k]*a.m[2][l]-a.m[1][l]*a.m[2][k]);
    }
    return s;
}
static I stand(int r,int s,int u,int v,int t){
    int d=r*r-s*s;
    Mat cross={{{0,-v,0},{v,0,-u},{0,u,0}}};
    Mat magnetic={{{r,-s,0},{-s,r,0},{0,0,r}}};
    Mat auxiliary={{{r*r,-r*s,0},{-r*s,r*r,0},{0,0,d}}};
    Mat a=mul(cross,mul(auxiliary,mul(cross,magnetic)));
    if(!t) for(int i=0;i<3;i++) for(int j=0;j<3;j++) put(a.m[i][j]);
    for(int i=0;i<3;++i) a.m[i][i]+=(I)r*d*t;
    return det(a);
}
static int experiment(void){
    int ts[4]={0,1,5,12};
    for(int r=2;r<=7;++r)for(int s=1-r;s<r;++s)
    for(int u=0;u<=2;++u)for(int v=0;v<=2;++v){
        if(!u&&!v) continue;
        put(r);put(s);put(u);put(v);
        for(int j=0;j<4;j++){I value=stand(r,s,u,v,ts[j]); put(value);}
        flush();
    }
    out("Q18D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
