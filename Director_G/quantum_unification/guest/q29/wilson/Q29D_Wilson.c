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
    out("Q29D");out(line);used=0;
}




/* Character low bit = swap. Positive chirality = even sign parity. */
static int bin[11][11][11];
static int bits(int a){int n=0;while(a){n+=a&1;a>>=1;}return n;}
static int pair(int a,int b){return bits(a&b)&1;}
static int signchar(int j,int b,int g,int h){
    for(int q=0;q<4;q++)if(pair(q,g)==j&&pair(q,h)==b)return q;
    return 4;
}
static int honest(void){
    for(int i=0;i<1024;i++)if(!(bits(i)%4))
    for(int j=0;j<1024;j++)if(!(bits(j)%4)&&!(bits(i&j)%2)){
        int n[4]={0};
        for(int r=0;r<10;r++)n[2*((i>>r)&1)+((j>>r)&1)]++;
        bin[n[0]][n[1]][n[2]]++;
    }
    int count=0;
    for(int a=0;a<=10;a++)for(int b=0;b<=10-a;b++)for(int c=0;c<=10-a-b;c++){
        int d=10-a-b-c, k=bin[a][b][c];if(!k)continue;
        int sizes[4]={a,b,c,d},dim=0,rank=0;
        for(int i=0;i<4;i++){rank+=sizes[i]/2;dim+=sizes[i]*(sizes[i]-1)/2;}
        if(rank!=5)return 1;
        put(0);put(a);put(b);put(c);put(d);put(k);put(dim);put(rank);flush();
        count++;
    }
    return count!=14;
}
static int model(int a,int b,int c,int d){
    int w=a^b,f=c^d,z=w^f,g=1,h=1;
    while(!pair(z,g))g++;
    while(pair(z,h))h++;
    int spin[32]={0},mult[4]={0},vec[10]={0},lab[4]={0},ten[4]={0},rank[4]={0};
    for(int i=0;i<32;i++)if(!(bits(i)&1)){
        int q=5-2*bits(i),r=2-2*bits(i>>3);
        int e=signchar((q-1)!=0,r!=0,g,h);
        if(e>=4)return 2;
        spin[i]=e;mult[e]++;
    }
    for(int j=0;j<10;j++){
        int x=j/2,m=(x>=3)*2+(j&1);
        int e=signchar(j&1,x>=3,g,h);
        if(e>=4)return 3;
        vec[j]=e;lab[m]=e;
    }
    int hits=0,dim=0;
    for(int k=0;k<4;k++){
        int e=lab[k],l=e^f;
        int t=1;for(int x=1;x<4;x++)t+=((w^x)==e)+((f^x)==e);
        ten[k]=t;
        rank[k]=!l?0:((w==2&&l==3)||(w==3&&l==2)?2:3);
        dim+=(k<2?3:2)*t;
    }
    for(int i=0;i<32;i++)if(!(bits(i)&1))for(int j=0;j<32;j++)if(bits(i^j)==4){
        int r=0;while(((i^j)>>r)&1)r++;
        int v=2*r+1-((i>>r)&1);
        if((spin[i]^spin[j]^vec[v])!=z)return 4;
        hits++;
    }
    if(hits!=80 || dim!=26)return 5;
    put(1);put(a);put(b);put(c);put(d);put(z);put(g);put(h);
    for(int i=0;i<4;i++)put(lab[i]);
    for(int i=0;i<4;i++)put(ten[i]);
    for(int i=0;i<4;i++)put(rank[i]);
    for(int i=0;i<4;i++)put(mult[lab[i]]);
    put(hits);put(dim);flush();
    return 0;
}
static int experiment(void){
    if(honest())return 1;
    int n=0;
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)if(a!=b)
    for(int c=0;c<4;c++)for(int d=0;d<4;d++)if(c!=d&&(a^b^c^d)){
        if(model(a,b,c,d))return 2;n++;
    }
    if(n!=96)return 3;
    out("Q29D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
