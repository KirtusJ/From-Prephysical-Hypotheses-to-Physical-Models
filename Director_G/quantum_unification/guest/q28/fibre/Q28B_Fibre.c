/* Q28.B. Rank strata of the fibre connecting map, including a collision control.
 * Coordinates [1:y] for y=0..p-1, followed by [0:1]. */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[960];
static int used;
static void append(const char *s){while(*s)line[used++]=*s++;}
static void put(I x){
    char buf[24];int i=0;
    line[used++]=' ';
    if(x<0){line[used++]='-';x=-x;}
    do{buf[i++]=(char)('0'+x%10);x/=10;}while(x);
    while(i)line[used++]=buf[--i];
}
static void flush(void){
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=transfer(1,1,line+i,used-i);
        if(n<=0){fail=1;break;}
        i+=(int)n;
    }
    used=0;
}
static const int primes[]={11,13,17,47};
static int mod(I z,int p){int r=z%p;return r<0?r+p:r;}
static void projective(int p,int k){
    int regular=0,ng=0,nd=0,both=0,multiple=0,annihilated=0;
    for(int t=0;t<=p;t++){
        I x=t==p?0:1,y=t==p?1:t;
        I g=x*x+y*y,h=x*x-y*y,z=x*y;
        I a=g+2*h,b=k*z,c=-k*z,d=2*h-g;
        I D=a*d-b*c;
        int Gzero=!mod(g,p),Dzero=!mod(D,p);
        if(!Gzero&&!Dzero){regular++;continue;}
        ng+=Gzero;nd+=Dzero;both+=Gzero*Dzero;
        /* d/dy of G det M on the affine chart */
        if(t==p)fail=1;
        I deriv=2*y*D+g*(-2*y*d-6*y*a-k*x*c+k*x*b);
        int simple=mod(deriv,p)!=0;
        multiple+=!simple;
        int kernel=0;
        for(int j=0;j<=p;j++){
            int w=j==p?0:1,v=j==p?1:j;
            kernel+=!mod(a*w+b*v,p)&&!mod(c*w+d*v,p);
        }
        if(kernel!=Dzero)fail=1;
        annihilated+=kernel;
        append("Q28B root");put(p);put(k);put(t);
        put(mod(g,p));put(mod(D,p));put(mod(deriv,p));put(kernel);flush();
    }
    if(regular+ng+nd-both!=p+1||annihilated!=nd)fail=1;
    if(k==3&&(multiple||both))fail=1;
    if(k==4&&(multiple!=ng||both!=ng))fail=1;
    append("Q28B counts");put(p);put(k);put(regular);put(ng);put(nd);
    put(both);put(multiple);put(annihilated);flush();
}
static const int line_degrees[7][4]={
    {-3,-1,2,2},{1,1,0,-2},{1,-1,-1,1},{1,1,-1,-1},
    {0,-2,1,1},{0,0,1,-1},{0,2,-2,0}
};
static const int direction[4]={-15,-12,-28,0};
static const int delta[4]={4,-12,-8,0};
static void slopes(int corrected){
    int s[7];
    append("Q28B degree");put(corrected);
    for(int i=0;i<7;i++){
        s[i]=0;
        for(int j=0;j<4;j++)s[i]+=line_degrees[i][j]*
            (direction[j]+(i<4?-1:1)*corrected*delta[j]);
        put(s[i]);
    }
    if(s[0]+s[1]+s[2]+s[3]||s[4]+s[5]+s[6])fail=1;
    int flows[5]={s[0],s[2]+s[3],s[3],s[6],-s[5]};
    for(int i=0;i<5;i++){
        put(flows[i]);if(flows[i]<=0)fail=1;
    }
    flush();
}
void check_all(void){
    for(int i=0;i<4;i++)for(int k=3;k<=4;k++)projective(primes[i],k);
    slopes(0);slopes(1);
    append(fail ? "Q28B fail 1":"Q28B fail 0");flush();
    transfer(60,fail,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
