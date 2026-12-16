/* Q24.B: quartic spinor coordinates on a Pati-Salam section.
 * Exact first derivatives for all 24 singlet components, including zeros.
 * Evaluate epsilon contractions in integer arithmetic. */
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
static I z[3][2][4];
typedef I Matrix[3][3];
static int epsilon(int i,int j,int k,int l){
    int p[4]={i,j,k,l},s=1;
    for(int a=0;a<4;a++)for(int b=0;b<a;b++){
        if(p[a]==p[b])return 0;
        if(p[a]<p[b])s=-s;
    }
    return s;
}
static I wedge(I *u,I *v,I *w,I *x){
    I total=0;
    for(int i=0;i<4;i++)if(u[i])
    for(int j=0;j<4;j++)if(v[j])
    for(int k=0;k<4;k++)if(w[k])
    for(int l=0;l<4;l++)if(x[l])
        total+=epsilon(i,j,k,l)*u[i]*v[j]*w[k]*x[l];
    return total;
}
static void quartic(Matrix T){
    for(int a=0;a<3;a++)for(int b=0;b<3;b++){
        I sum=0;
        for(int p=0;p<2;p++)for(int q=0;q<2;q++)
        for(int i=0;i<2;i++)for(int j=0;j<2;j++){
            I x=wedge(z[(a+1+p)%3][i],z[(a+2-p)%3][j],
                      z[(b+1+q)%3][1-i],z[(b+2-q)%3][1-j]);
            sum+=((p+q+i+j)&1) ? -x:x;
        }
        T[a][b]=2*sum;
    }
}
static I cofactor(Matrix T,int i,int j){
    int a=(i+1)%3,b=(i+2)%3,c=(j+1)%3,d=(j+2)%3;
    return T[a][c]*T[b][d]-T[a][d]*T[b][c];
}
static void probe(int t,int a,int b,int d){
    Matrix T,R;
    z[0][0][0]=a;z[0][1][1]=t;
    z[1][0][2]=t;z[1][1][3]=a;
    z[2][0][0]=d;z[2][0][3]=b;
    z[2][1][0]=-b;z[2][1][3]=d;
    quartic(T);
    I D=0;
    for(int j=0;j<3;j++)D+=T[0][j]*cofactor(T,0,j);
    append("Q24B ray");put(t);put(a);put(b);put(d);
    for(int i=0;i<3;i++)for(int j=i;j<3;j++){
        if(T[i][j]!=T[j][i])fail=1;
        put(T[i][j]);
    }
    put(D);
    I dot=0;
    for(int i=0;i<3;i++)for(int j=0;j<2;j++)for(int k=0;k<4;k++){
        /* A single component occurs at most linearly in each minor. */
        z[i][j][k]++;
        quartic(R);
        z[i][j][k]--;
        I g=0;
        for(int l=0;l<3;l++)for(int m=0;m<3;m++)
            g+=cofactor(T,l,m)*(R[l][m]-T[l][m]);
        put(g);
        dot+=g*z[i][j][k];
    }
    put(dot);flush();
    if(dot!=12*D)fail=1;
}
void check_all(void){
    int regular=0,singular=0;
    for(int t=1;t<=6;t++)for(int a=0;a<=t;a++)
    for(int b=0;b<=t;b++)for(int d=-t;d<=t;d++){
        if(a*a+b*b+d*d!=t*t)continue;
        if(a*b)regular++;else singular++;
        probe(t,a,b,d);
    }
    append("Q24B cases");put(regular);put(singular);flush();
    append(fail ? "Q24B fail 1":"Q24B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
