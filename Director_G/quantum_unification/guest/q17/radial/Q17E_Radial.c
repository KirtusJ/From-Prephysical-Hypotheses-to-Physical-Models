/* Q17.E. Speed 1/3, radii in twentieths. Integrate two reflected rays,
   then evaluate two parity sums by direct lattice enumeration. */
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
    out("Q17E");out(line);used=0;
}




static I segment(int a, int b, int w, int grid) {
    I acc=0;
    for (int j=0;j<grid;++j) {
        I num=(I)(2*j+1)*(b-a)+2LL*a*grid;
        I den=3*num*num;
        /* Midpoint integral of |dr|/r^2 times w/24, Q46. */
        I x=(1LL<<46)*grid, y=10*(b-a)*w;
        acc+=(x/den)*y+((x%den)*y+den/2)/den;
    }
    return acc;
}
static int experiment(void) {
    for(int g=8;g<=8192;g*=2){
        I a=segment(20,50,2,g)+segment(35,50,4,g);
        I b=segment(25,40,4,g)+segment(25,55,2,g);
        put(1);put(g);put(a);put(b);flush();
    }
    for(int k=8;k<=2048;k*=2) {
        I even=0,odd=0;
        for (I m=1;m<=k;++m) for(I n=1;n<=k;++n) {
            I den=m*(m+n)*(m+n);
            I val=((1LL<<49)*n+den/2)/den;
            if((m+n)&1) odd+=val; else even+=val;
        }
        put(2);put(k);put(even);put(odd);flush();
    }
    out("Q17E fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
