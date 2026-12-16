/* Q19.A. Conformal component test in units g=4 pi G=1, m=2.
 * Assemble curvatures and the full time-space matrix of three colors.
 * The seven unused colors contribute seven unmodified Minkowski blocks. */
typedef long long I;
typedef __int128 W;
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[800];
static int used;
static void put(I x){
    char str[24];int j=0;
    line[used++]=' ';
    if(x<0){line[used++]='-';x=-x;}
    do{str[j++]='0'+x%10;x/=10;}while(x);
    while(j)line[used++]=str[--j];
}
static void send(const char *s,int n){
    while(n>0){
        long k=call(1,1,s,n);
        if(k<=0){bad=1;return;}
        s+=k;n-=(int)k;
    }
}
static I checked(W x){
    if(x>((W)1<<62)||x< -((W)1<<62)){bad=1;return 0;}
    return (I)x;
}
#define COLOR(k) for(int k=0;k<3;k++)
#define SPACETIME(k) for(int k=0;k<4;k++)
#define ALL(k) for(int k=0;k<12;k++)
static int eta(int a){return a?1:-1;}
static int gen(int a,int i,int j){
    int k=a-1;
    return a?-(i-k)*(j-k)*(j-i)/2:0;
}
static int A[4][3][3],F[4][4][3][3];
static I L[12][12],B[12][12],C[12][12];
static void polynomial(void){
    /* Faddeev-LeVerrier: coefficients of det(xI-L), highest first. */
    ALL(i)ALL(j)B[i][j]=(i==j);
    int rank=0;
    for(int k=1;k<=12;k++){
        W tr=0;
        ALL(i)ALL(j){
            W x=0;
            ALL(l)x+=(W)L[i][l]*B[l][j];
            C[i][j]=checked(x);
            if(i==j)tr+=x;
        }
        I t=checked(tr);
        if(t%k)bad=1;
        I v=-t/k;
        if(v)rank=k;
        put(v);
        ALL(i)ALL(j)B[i][j]=checked((W)C[i][j]+(i==j?v:0));
    }
    ALL(i)ALL(j)if(B[i][j])bad=1;
    put(rank+28);
}
static void sample(int w,int v,int d){
    put(w);put(v);put(d);
    SPACETIME(a)COLOR(i)COLOR(j)A[a][i][j]=w*gen(a,i,j);
    SPACETIME(a)SPACETIME(b)COLOR(i)COLOR(j){
        int q=v*((a==0)*gen(b,i,j)-(b==0)*gen(a,i,j));
        COLOR(k)q+=A[a][i][k]*A[b][k][j]-A[b][i][k]*A[a][k][j];
        F[a][b][i][j]=q;
        L[3*a+i][3*b+j]=2*d*eta(a)*(a==b)*(i==j)+eta(a)*eta(b)*q;
    }
    ALL(i)ALL(j)if(L[i][j]!=L[j][i])bad=1;

    int norm=0;
    SPACETIME(a)SPACETIME(b)COLOR(i)for(int j=i+1;j<3;j++)
        norm+=eta(a)*eta(b)*F[a][b][i][j]*F[a][b][i][j];
    if(norm%2)bad=1;
    SPACETIME(a)SPACETIME(b){
        int t=-(a==b)*eta(a)*(norm/2);
        SPACETIME(c)COLOR(i)for(int j=i+1;j<3;j++)
            t+=2*eta(c)*F[a][c][i][j]*F[b][c][i][j];
        if(a==b)put(t);else if(t)bad=1;
    }
    /* Squared spatial commutator term in D^a F_ab before adding
     * the time derivative. Retain its sign at one oriented entry. */
    int qsum=0;
    SPACETIME(b)COLOR(i)for(int j=i+1;j<3;j++){
        int q=0;
        SPACETIME(a)COLOR(k)q+=eta(a)*(A[a][i][k]*F[a][b][k][j]-F[a][b][i][k]*A[a][k][j]);
        if(q+2*w*w*w*gen(b,i,j))bad=1;
        if(b==1&&i==1&&j==2)put(q);
        qsum+=q*q;
    }
    put(qsum);
    put(L[1][3+2]);
    polynomial();
    line[used++]='\n';send("Q19A",4);send(line,used);used=0;
}
void check_all(void){
    for(int w=-2;w<=2;w+=2)for(int v=-3;v<=3;v+=3)
        for(int d=1;d<=8;d++)sample(w,v,d);
    send(bad?"Q19A fail 1\n":"Q19A fail 0\n",12);
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
