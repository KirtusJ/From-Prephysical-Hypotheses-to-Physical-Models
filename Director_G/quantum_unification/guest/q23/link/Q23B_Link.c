/* Q23.B: exact Hessian by symmetric finite differences of the raw
 * potential. Gauge masses by the rectangular kinetic map of all 100
 * independent pairs. Indices in this program are zero-based. */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[700];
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
static int f,u,v,l,r;
static int s[10][10];
static void add(int k,int t){
    int a=k/10,b=k%10;
    if(a<10){s[a][b]+=f*t;s[b][a]+=f*t;}
    s[b][b]+=t*t;
}
static I potential(int i,int j,int t){
    for(int a=0;a<10;a++)for(int b=0;b<10;b++)s[a][b]=(a==b)*f*f;
    if(i>=0)add(i,t);
    if(j>=0){
        add(j,t);
        if(i/10==j/10){s[i%10][j%10]+=t*t;s[j%10][i%10]+=t*t;}
    }
    I tr=0,tr2=0;
    for(int a=0;a<10;a++){
        tr+=s[a][a];
        for(int b=0;b<10;b++)tr2+=(I)s[a][b]*s[b][a];
    }
    return u*tr*tr+v*tr2-2*f*f*(10*u+v)*tr;
}
static I second(int i,int j){
    I base=potential(i,j,0);
    I x=potential(i,j,1)+potential(i,j,-1)-2*base;
    I y=potential(i,j,2)+potential(i,j,-2)-2*base;
    if((16*x-y)%12)fail=1;
    return (16*x-y)/12;
}
typedef I Mat[110][110];
static Mat H,Z,J,B,C;
static void product(Mat a,Mat b,Mat c,int n){
    for(int i=0;i<n;i++){
        for(int j=0;j<n;j++)c[i][j]=0;
        for(int k=0;k<n;k++)if(a[i][k])
            for(int j=0;j<n;j++)c[i][j]+=a[i][k]*b[k][j];
    }
}
static void moments(Mat a,int n){
    product(a,a,B,n);product(B,a,C,n);
    I m[6]={0,0,0,0,0,0};
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        I x=a[i][j],y=B[i][j],z=C[i][j];
        if(x!=a[j][i] || z>60000000 || z< -60000000){fail=1;return;}
        if(i==j)m[0]+=x;
        m[1]+=x*x;m[2]+=x*y;m[3]+=y*y;m[4]+=y*z;m[5]+=z*z;
    }
    for(int i=0;i<6;i++)put(m[i]);
}
static void scalar(void){
    for(int i=0;i<110;i++)H[i][i]=second(i,-1);
    for(int i=0;i<110;i++)for(int j=0;j<i;j++){
        I z=second(i,j)-H[i][i]-H[j][j];
        if(z%2)fail=1;
        H[i][j]=H[j][i]=z/2;
    }
}
static void vectors(void){
    int p=0;
    for(int i=0;i<10;i++)for(int j=i+1;j<10;j++,p++){
        J[10*i+j][p]=f*l;J[10*j+i][p]=-f*l;
        J[10*i+j][p+45]=-f*r;J[10*j+i][p+45]=f*r;
    }
    for(int i=0;i<10;i++)J[100+i][90+i]=-f*l;
    for(int i=0;i<100;i++)for(int j=0;j<100;j++){
        I t=0;
        for(int h=0;h<110;h++)t+=J[h][i]*J[h][j];
        Z[i][j]=t;
    }
    for(int i=0;i<110;i++)for(int j=0;j<100;j++){
        I x=0;
        for(int k=0;k<110;k++)x+=H[i][k]*J[k][j];
        if(x)fail=1;
    }
    for(int i=0;i<100;i++)for(int j=0;j<45;j++)
        if(r*Z[i][j]+l*Z[i][j+45])fail=1;
}
static int grade(int x){
    int n=0;
    for(;x;x>>=1)n+=x&1;
    return n;
}
static int sign(int a,int b){
    int p=0;
    for(int i=0;i<10;i++)if(a&(1<<i))p+=grade(b&((1<<i)-1));
    return (p&1)?-1:1;
}
static void center(void){
    int count=0;
    for(int a=0;a<1024;a++)if(!(grade(a)&1)){
        int ok=1;
        for(int i=0;i<10;i++)for(int j=0;j<i;j++){
            int pair=(1<<i)|(1<<j);
            if(sign(a,pair)!=sign(pair,a))ok=0;
        }
        if(ok){
            int flips=0;
            for(int i=0;i<10;i++)flips+=(sign(a,1<<i)!=sign(1<<i,a));
            append("Q23B blade");put(a);put(sign(a,a));put(flips);flush();count++;
        }
    }
    if(count!=2)fail=1;
}
void check_all(void){
    const int quartic[3][2]={{-1,12},{0,3},{1,2}};
    const int coupling[4][2]={{1,1},{3,4},{4,3},{1,5}};
    for(f=1;f<=2;f++)for(int i=0;i<3;i++){
        u=quartic[i][0];v=quartic[i][1];
        scalar();
        append("Q23B link");put(f);put(u);put(v);put(potential(-1,-1,0));
        put(H[0][11]);put(H[1][10]);put(H[100][100]);moments(H,110);flush();
        for(int j=0;j<4;j++){
            l=coupling[j][0];r=coupling[j][1];
            vectors();
            append("Q23B gauge");put(f);put(u);put(v);put(l);put(r);
            put(Z[0][0]);put(Z[0][45]);put(Z[45][45]);put(Z[90][90]);
            moments(Z,100);flush();
        }
    }
    center();
    append(fail ? "Q23B fail 1" : "Q23B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
