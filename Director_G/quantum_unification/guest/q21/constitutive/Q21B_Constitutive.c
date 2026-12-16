/* Q21.B. Mixed two-form principal rows plus one dual H one-form.
 * Inertia of the reduced system is not used in this modular rank test. */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[256];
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
enum {prime=1000003};
static I z[23][16],work[23][16];
static I norm(I v){v%=prime;return v<0?v+prime:v;}
static int nullity(int omit){
    int r=0;
    for(int i=0;i<23;i++){
        if(omit==1 && i>=12 && i<=15)continue; /* missing temporal consistency */
        if(omit==2 && i==22)continue; /* missing d_D H */
        for(int j=0;j<16;j++)work[r][j]=norm(z[i][j]);
        r++;
    }
    int n=0;
    for(int j=0;j<16;j++){
        int a=n;
        while(a<r && !work[a][j])a++;
        if(a==r)continue;
        for(int l=j;l<16;l++){
            I v=work[n][l];work[n][l]=work[a][l];work[a][l]=v;
        }
        for(int i=n+1;i<r;i++)if(work[i][j]){
            I p=work[n][j],q=work[i][j];
            for(int l=j;l<16;l++)work[i][l]=norm(p*work[i][l]-q*work[n][l]);
        }
        n++;
    }
    return 16-n;
}
static const int rays[3][4]={{0,0,1,1},{-1,2,2,3},{3,4,0,5}};
static const int sym[2][2]={{1,-1},{-1,2}},v[2]={1,2},u[2]={2,-1};
static void probe(int family,int p,int q,int axis,int a,int b){
    const int *w=rays[axis];
    int k[3]={b*w[0],b*w[1],b*w[2]},omega=a*w[3];
    for(int i=0;i<23;i++)for(int j=0;j<16;j++)z[i][j]=0;
    for(int i=0;i<2;i++){
        int t=8*i;
        for(int j=0;j<3;j++){
            z[t+j][6+3*i+j]=omega;
            z[t+3][6+3*i+j]=k[j];
            for(int l=0;l<3;l++){
                int cross=(l-j+3)%3;
                int K=cross==0 ? 0 : (cross==1 ? -1 : 1)*k[3-j-l];
                z[t+j][3*i+l]=K;
                for(int c=0;c<2;c++){
                    int A=family ? 2*p*q*(i==c) : q*q*v[i]*v[c]+p*p*u[i]*u[c];
                    int C=(family ? 2*p*q : 5*p*p)*(i==c);
                    int D=sym[i][c]+family*(p*p-q*q)*(c-i);
                    int Dt=sym[c][i]+family*(p*p-q*q)*(i-c);
                    z[t+4+j][3*c+l]=omega*A*(j==l)+K*Dt;
                    z[t+4+j][6+3*c+l]=omega*D*(j==l)-K*C;
                    z[t+7][3*c+l]=k[l]*A;
                    z[t+7][6+3*c+l]=k[l]*D;
                }
                z[19+j][13+l]=K;
            }
            z[16+j][12]=k[j];
            z[16+j][13+j]=omega;
            z[22][13+j]=k[j];
        }
    }
    z[22][12]=omega;
    int full=nullity(0),partial=nullity(1),dual=nullity(2);
    if(full>5 || partial<full || dual<full)fail=1;
    append("Q21B");put(family);put(p);put(q);put(axis);put(a);put(b);
    put(full);put(partial);put(dual);flush();
}
void check_all(void){
    const int cases[5][2]={{1,1},{1,2},{2,1},{2,3},{3,2}};
    const int speeds[7][2]={{0,1},{1,1},{1,2},{2,1},{2,3},{3,2},{4,3}};
    for(int f=0;f<2;f++)for(int pair=0;pair<5;pair++)for(int ax=0;ax<3;ax++)
        for(int s=0;s<7;s++)for(int sign=1;sign>=(s ? -1 : 1);sign-=2)
            probe(f,cases[pair][0],cases[pair][1],ax,sign*speeds[s][0],speeds[s][1]);
    append(fail ? "Q21B fail 1" : "Q21B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
