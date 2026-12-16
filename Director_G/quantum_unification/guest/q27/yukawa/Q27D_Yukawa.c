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
    out("Q27D");out(line);used=0;
}




/* A twist is coded by 1 for negative Z, 2 for negative S.
   Multiplication of characters is XOR. Keep both Serre signs. */
static int sign(int bit){return bit ? -1:1;}
static int experiment(void){
    int ok=0,live=0;
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)
    for(int c=0;c<4;c++)for(int d=0;d<4;d++){
        int t=c^d,m[4][2]={{0}},e[2]={0},h=0;
        for(int k=0;k<=2;k++){
            if(((k+1)&1)!=(t&1))continue;
            int ts= -sign(t&2);
            if(k>1 || (k==1 && ts<0))continue;
            h++;
            /* First representative of B has first y power zero. */
            for(int y=0;y<2;y++){
                if(((1+y)&1)!=(b&1)) continue;
                for(int r=0;r<2;r++)for(int u=0;u<=(k!=1);u++){
                    int j=r+(u?2-k:k);
                    m[j][r?1-y:y]+=(r?-sign(b&2):1)*(u?ts:1);
                }
            }
        }
        for(int j=0;j<=1;j++)for(int y=0;y<2;y++){
            if(((j+y)&1)!=(a&1))continue;
            e[j]=m[j][y]+sign(a&2)*m[3-j][1-y];
        }
        int det=a^b^t,rank=(e[0]||e[1])?2:0;
        if(h>1 || (det && rank))return 1;
        if(!det){ok++;if(rank)live++;}
        put(a);put(b);put(c);put(d);put(det);put(h);
        put(e[0]);put(e[1]);put(rank);flush();
    }
    if(ok!=64 || live!=48)return 2;
    out("Q27D fail 0\n");return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
