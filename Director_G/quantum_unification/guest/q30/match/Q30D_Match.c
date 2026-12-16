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
    out("Q30D");out(line);used=0;
}




static int experiment(void){
    const I grid[]={0,1,25,38,39,50,100,150,200,220,225,235,250};
    int count=0;
    for(int k=0;k<9;k++){
        I a=k==8?12793:(k&4?12810:12780);
        I s=k==8?23122:(k&2?23150:23100);
        I g=k==8?118:(k&1?120:116);
        I m=50000000*g;
        I x=(300000-8*s)*a*g, y=5*a*s*g-50000000000LL;
        for(int i=0;i<13;i++){
            I u=grid[i]*(m/100);
            I v=5*x+2*y-44*u;
            I z=36*y-138*u-3*v;
            I l=218*y-115*x;
            if(180*x!=1308*u+30*v-2*z)return 1;
            if(l<1170*m||l>1266*m)return 2;
            if(grid[i]>=38 && 1000*(z-v)<=299*36*m)return 3;
            if(grid[i]==38 && (1000*(z+v)<=3290*108*m || 2*v<=z))return 4;
            if(grid[i]==235 && 2*v>=z)return 5;
            if(v<=0||z<=0)return 6;
            put(k);put(a);put(s);put(g);put(grid[i]);put(m);put(x);put(y);
            put(v);put(z);put(l);put(z-v);put(2*v-z);put(z+v);
            put(z<=2*v);put(z<=v);flush();count++;
        }
    }
    if(count!=117)return 7;
    out("Q30D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
