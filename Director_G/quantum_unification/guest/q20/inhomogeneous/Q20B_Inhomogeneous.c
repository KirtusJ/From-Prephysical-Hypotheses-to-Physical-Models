/* Q20.B. Real (cos,sin) Fourier planes. Time is conformal.
 * m=a=gw=2 at the event. e=v/8, b=1/2.
 * The integer residue numerator is (16 V)(16 m ell) before
 * division by 3 m 16^2 lambda'. I has squared norm 3. */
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
static int T(int i,int u,int z){return -eps(i,u,z);}
static I S[9][9],D[9][9],K[18][18],V[36][2],L[2][36],R[36][36];
static void event(int v,int k){
    I tr=0,tr2=0;
    for(int i=0;i<9;i++)for(int j=0;j<9;j++){
        int a=i/3,b=j/3,u=i%3,z=j%3;
        int x=0,y=0;
        for(int h=0;h<3;h++){
            x+=eps(a,b,h)*T(h,u,z);
            y+=T(a,h,u)*T(b,h,z);
        }
        S[i][j]=64*(i==j)+32*x+v*v*y;
        D[i][j]=v*(2*x-y);
        if(i==j)tr+=S[i][j];
        tr2+=S[i][j]*S[i][j];
        for(int p=0;p<2;p++)for(int q=0;q<2;q++){
            int h=0;
            for(int d=0;d<3;d++)
                h+=eps(a,d,b)*((p==q)*2*T(d,u,z)+(d==2 && u==z)*(q-p)*k);
            K[9*p+i][9*q+j]=h;
        }
    }
    for(int i=0;i<9;i++)if(S[i][0]+S[i][4]+S[i][8])fail=1;
    for(int i=0;i<18;i++)for(int j=0;j<18;j++)if(K[i][j]!=K[j][i])fail=1;
    for(int t=0;t<2;t++)for(int i=0;i<18;i++){
        I ky=0,kp=0,dy=0,dp=0;
        for(int j=0;j<9;j+=4){
            ky+=K[i][9*t+j];kp+=K[9*t+j][i];
            if(i/9==t){dy+=D[j][i%9];dp+=D[j][i%9];}
        }
        V[i][t]=16*ky;V[i+18][t]=2*dp;
        L[t][i]=-2*dy;L[t][i+18]=16*kp;
    }
    I sq=0,diag=0;
    for(int i=0;i<36;i++)for(int j=0;j<36;j++){
        R[i][j]=V[i][0]*L[0][j]+V[i][1]*L[1][j];
        sq+=R[i][j]*R[i][j];
        if(i==j)diag+=R[i][j];
    }
    for(int i=0;i<36;i++)for(int j=0;j<36;j++){
        I x=0;
        for(int l=0;l<36;l++)x+=R[i][l]*R[l][j];
        if(x)fail=1;
    }
    I minor=R[0][18]*R[9][27]-R[0][27]*R[9][18];
    if(!minor || diag || !R[0][28])fail=1;
    append("Q20B");put(v);put(k);put(tr);put(tr2);
    put(V[0][0]);put(V[10][0]);put(V[18][0]);put(L[0][0]);put(L[0][28]);
    put(R[0][28]);put(R[10][28]);put(R[18][28]);put(minor);put(diag);put(sq);
    flush();
}
void check_all(void){
    for(int v=-4;v<=4;v++)for(int k=1;k<=12;k++)event(v,k);
    append(fail ? "Q20B fail 1" : "Q20B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
