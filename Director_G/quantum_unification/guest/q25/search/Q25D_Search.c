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
    out("Q25D");out(line);used=0;
}




/* Index/slope classification of all four visible summands. */
typedef struct{int v[4];int n;} Row;
static Row pool[343];
static int init(int a,int b,int c){
    int d=-a-b-c;
    if(d<-3||d>3)return 0;
    int q=(a+b)*(a+c)*(b+c);
    if(q<0||q>6||q%2)return 0;
    return q+1;
}
static int experiment(void){
    int n=0,count=0;
    for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++)for(int k=-3;k<=3;k++){
        int r=init(i,j,k);
        if(r){
            Row t={{i,j,k,-i-j-k},(r-1)/2};
            pool[n++]=t;
        }
    }
    for(int i=0;i<n;i++)for(int j=i;j<n;j++)for(int k=j;k<n;k++){
        Row *a=&pool[i],*b=&pool[j],*c=&pool[k];
        int d[4],s[4],ok=1;
        for(int t=0;t<4;t++){
            int x=a->v[t],y=b->v[t],z=c->v[t];
            d[t]=-x-y-z;
            s[t]=x*x+y*y+z*z+d[t]*d[t];
            if(s[t]>12){ok=0;break;}
        }
        if(!ok)continue;
        for(int t=0;t<4;t++)if(d[t]!=c->v[t]){ok=(d[t]>c->v[t]);break;}
        if(!ok)continue;
        int h=init(d[0],d[1],d[2]);
        if(!h||a->n+b->n+c->n+(h-1)/2!=3)continue;
        int det=0;
        for(int t=0;t<3;t++){
            int u=(t+1)%3,v=(t+2)%3;
            det+=a->v[t]*(b->v[u]*c->v[v]-b->v[v]*c->v[u]);
        }
        put(i);put(j);put(k);put((h-1)/2);put(det);
        for(int t=0;t<4;t++)put(s[t]);
        flush();count++;
    }
    if(n!=175||count!=328)return 4;
    out("Q25D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
