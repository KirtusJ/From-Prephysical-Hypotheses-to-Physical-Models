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
    out("Q28D");out(line);used=0;
}




static const int degree[7][4]={{-3,-1,2,2},{1,1,0,-2},{1,-1,-1,1},
 {1,1,-1,-1},{0,-2,1,1},{0,0,1,-1},{0,2,-2,0}};
static const int d[4]={-15,-12,-28,0},corr[4]={-4,12,8,0};
static const int src[5]={0,2,3,6,4},dst[5]={1,1,2,4,5};
static int experiment(void){
    int count=0;
    for(int n=0;n<=8;n++){
        for(int m=0;m<16;m++){
            int v=0;
            for(int i=0;i<4;i++)v+=(m>>i)&1;
            if(v!=2)continue;
            for(int hi=4;hi<7;hi++)for(int lo=4;lo<7;lo++){
                if(hi==lo)continue;
                int a[7],b[7],x[5]={0},done[7]={0};
                for(int i=0;i<7;i++){
                    a[i]=i<4?((((m>>i)&1)*2-1)*2):2*((i==hi)-(i==lo));
                    for(int j=0;j<4;j++)a[i]+=degree[i][j]*(8*d[j]+(i<4?1:-1)*corr[j]*n);
                    b[i]=a[i];
                }
                for(int l=0;l<5;l++){
                    int found=0;
                    for(int i=0;i<7;i++)if(!done[i]){
                        int k=-1,ct=0;
                        for(int r=0;r<5;r++)if(!done[src[r]]&&!done[dst[r]]&&(src[r]==i||dst[r]==i)){ct++;k=r;}
                        if(ct!=1)continue;
                        int j=src[k]+dst[k]-i;
                        x[k]=src[k]==i?b[i]:-b[i];
                        if(x[k]<=0)return 1;
                        b[j]+=b[i];b[i]=0;done[i]=1;found=1;break;
                    }
                    if(!found)return 2;
                }
                int minimum=9999;
                for(int r=0;r<5;r++){
                    a[src[r]]-=x[r];a[dst[r]]+=x[r];
                    if(x[r]<minimum)minimum=x[r];
                }
                for(int i=0;i<7;i++)if(a[i]||b[i])return 3;
                if(minimum<4)return 4;
                put(n);put(m);put(hi);put(lo);
                for(int i=0;i<5;i++)put(x[i]);
                put(minimum);flush();count++;
            }
        }
    }
    if(count!=324)return 5;
    out("Q28D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
