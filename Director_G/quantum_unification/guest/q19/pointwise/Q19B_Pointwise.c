/* Q19.B. Signed inertia by integral symmetric elimination with common
 * positive scaling. Order all matrices time, then spatial, then color.
 * Types: 0 opposite Cartan pairs, 1 and 2 quaternionic blocks. */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[512];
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
static int eps(int i,int j,int k){return (j-i)*(k-i)*(k-j)/2;}
static int J(int a,int i,int j){
    if(i==0)return j==a;
    if(j==0)return -(i==a);
    return eps(i,j,a);
}
static int color(int kind,int electric,int a,int i,int j){
    if(kind==0){
        if(i/2!=j/2 || a!=(electric ? 1 : 3))return 0;
        return (j-i)*(electric && i>=2 ? -1 : 1);
    }
    return J(electric && kind==2 ? a%3+1 : a,i,j);
}
static I z[16][16];
static I absint(I a){return a<0 ? -a : a;}
static I gcd(I a,I b){
    while(b){I c=a%b;a=b;b=c;}
    return a;
}
static void swap_axis(int a,int b,int start){
    for(int i=start;i<16;i++){I t=z[i][a];z[i][a]=z[i][b];z[i][b]=t;}
    for(int i=start;i<16;i++){I t=z[a][i];z[a][i]=z[b][i];z[b][i]=t;}
}
static void inertia(int start){
    int pos=0,neg=0;
    for(int h=start;h<16;h++){
        int p=h;
        while(p<16 && !z[p][p])p++;
        if(p==16){
            /* With zero diagonal, add two coupled basis vectors. */
            int k=-1,l=-1;
            for(int i=h;i<16;i++)for(int j=i+1;j<16;j++)
                if(z[i][j]){k=i;l=j;}
            if(k<0)break;
            for(int i=h;i<16;i++)z[i][k]+=z[i][l];
            for(int i=h;i<16;i++)z[k][i]+=z[l][i];
            p=k;
        }
        if(p!=h)swap_axis(p,h,h);
        I v=z[h][h],d=0;
        if(v>0)pos++;else neg++;
        for(int i=h;i<16;i++)for(int j=h;j<16;j++)
            if(absint(z[i][j])>1000000000LL){fail=1;return;}
        for(int i=h+1;i<16;i++)for(int j=h+1;j<16;j++){
            z[i][j]=absint(v)*z[i][j]-(v>0 ? 1 : -1)*z[i][h]*z[h][j];
            d=gcd(d,absint(z[i][j]));
        }
        if(!d)break;
        for(int i=h+1;i<16;i++)for(int j=h+1;j<16;j++)z[i][j]/=d;
    }
    put(pos);put(neg);put(16-start-pos-neg);
}
static void test(int kind,int d,int e,int b){
    append("Q19B");put(kind);put(d);put(e);put(b);
    /* 0 = Lorentzian L, 1 = Euclidean magnetic completion, 2 = spatial block */
    for(int mode=0;mode<3;mode++){
        for(int r=0;r<16;r++)for(int c=0;c<16;c++){
            int a=r/4,t=c/4,i=r%4,j=c%4;
            int value=(r==c ? (mode==0 && !a ? -d : d) : 0);
            if(a && t){
                for(int k=1;k<=3;k++)value+=eps(a,t,k)*b*color(kind,0,k,i,j);
            }else if(a!=t){
                int scale=mode==0 ? -e : b;
                value+=(a ? -1 : 1)*scale*color(kind,mode==0,a+t,i,j);
            }
            z[r][c]=value;
        }
        inertia(mode==2 ? 4 : 0);
    }
    flush();
}
void check_all(void){
    for(int d=5;d<=6;d++){
        for(int b=-2*d;b<=2*d;b++)for(int e=-2*d;e<=2*d;e+=d)test(0,d,e,b);
        for(int kind=1;kind<=2;kind++)for(int b=-d;b<=d;b++)for(int e=-3;e<=3;e++)test(kind,d,e,b);
    }
    append(fail ? "Q19B fail 1" : "Q19B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
