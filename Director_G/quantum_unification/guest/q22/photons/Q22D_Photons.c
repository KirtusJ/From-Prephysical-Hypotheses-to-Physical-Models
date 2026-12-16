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
    out("Q22D");out(line);used=0;
}




/* Full ordered contraction with all momenta incoming. In the scattering
   plane the x,z components of E and y of B are real. Other entries are
   imaginary, represented by their real coefficients of i. */
typedef struct { I ex,ey,ez,bx,by,bz; } Field;

static Field field(I d,I cosine,I sine,I direction,I energy,I hel) {
    I p[3]={energy*direction*sine,0,energy*direction*cosine};
    I e[3]={cosine,d*direction*hel,-sine};
    Field v={energy*d*e[0],energy*d*e[1],energy*d*e[2],
             -p[2]*e[1],p[2]*e[0]-p[0]*e[2],p[0]*e[1]};
    return v;
}
static I dot(Field x,Field y){
    return -x.bx*y.bx+x.by*y.by-x.bz*y.bz-x.ex*y.ex+x.ey*y.ey-x.ez*y.ez;
}
static I halfdual(Field x,Field y){
    return x.ex*y.bx+x.ey*y.by+x.ez*y.bz;
}

static I interaction(Field* f,int* k){
    I g[4][4],t[4][4],v=0;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        g[i][j]=dot(f[i],f[j]);
        t[i][j]=halfdual(f[i],f[j])+halfdual(f[j],f[i]);
    }
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)if(a!=b)
    for(int c=0;c<4;c++)if(c!=a&&c!=b){
        int h=6-a-b-c;
        if(k[a]==k[c]&&k[b]==k[h])v+=g[a][b]*g[c][h]-t[a][b]*t[c][h];
    }
    return v;
}
static int experiment(void){
    const I d=5;
    I cosines[7]={-5,-4,-3,0,3,4,5}, sines[7]={0,3,4,5,4,3,0};
    for(int r=0;r<7;r++)for(int j=0;j<16;j++){
        I h[4];
        for(int i=0;i<4;i++)h[i]=1-2*((j>>i)&1);
        Field p[4]={field(d,d,0,1,1,h[0]),field(d,d,0,-1,1,h[1]),
                    field(d,cosines[r],sines[r],1,-1,-h[2]),
                    field(d,cosines[r],sines[r],-1,-1,-h[3])};
        int k[4]={0,0,0,0},n=0;
        put(r);put(j);
        for(k[1]=0;k[1]<2;k[1]++)for(k[2]=0;k[2]<=k[1]+1;k[2]++)
        for(k[3]=0;k[3]<=1+(k[1]>k[2]?k[1]:k[2]);k[3]++){
           put(interaction(p,k));n++;
        }
        if(n!=15)return 1;
        flush();
    }
    out("Q22D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
