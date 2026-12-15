/* Q18.B. Both normal signatures. The mixed block is divided by g before
 * assembly, so the projected curvature is regular at the g=0 control.
 * Index order is two electric triples followed by two spatial triples. */
typedef long long I;
static int failure;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[2048];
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
        if(n<=0){failure=1;break;}
        i+=(int)n;
    }
    used=0;
}
static int eta(int i){return i ? 1 : -1;}
static int eps(int i,int j,int k){return (j-i)*(k-i)*(k-j)/2;}
static int s,m,g,f;
static int w[4][6][6]; /* Mixed part in the active 4+2 block. */
static int basis[12];
static I raw(int t){
    for(int j=0;j<2;j++)for(int a=0;a<4;a++)for(int b=0;b<4;b++){
        int v=0;
        if(!a && b)v=basis[3*j+b-1];
        if(a && !b)v=-basis[3*j+a-1];
        if(a && b)for(int k=0;k<3;k++)v+=eps(a-1,b-1,k)*basis[6+3*j+k];
        w[a][4+j][b]=t*v;
        w[a][b][4+j]=-eta(b)*s*t*v;
    }
    I twice=0;
    for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){
        int field=(a==1 && b==2 ? f : 0);
        for(int k=0;k<6;k++)
            field+=g*(w[a][4][k]*w[b][k][5]-w[b][4][k]*w[a][k][5]);
        int sum=field*field;
        for(int j=0;j<2;j++)sum+=m*w[a][4+j][b]*w[a][4+j][b];
        twice-=eta(a)*eta(b)*sum;
    }
    return twice;
}
static I coefficient(int i,int j){
    basis[i]=1;basis[j]=1;
    I zero=raw(0),one=raw(1),two=raw(2);
    I num=16*(one-zero)-(two-zero);
    if(num%12)failure=1;
    basis[i]=0;basis[j]=0;
    return num/12;
}
/* Determinants by row expansion. Minors are bounded by 6!*10^6. */
static I a[6][6];
static I det(int rows,int cols){
    if(!rows)return 1;
    int i=0;
    while(!(rows&(1<<i)))i++;
    I value=0,sign=1;
    for(int j=0;j<6;j++)if(cols&(1<<j)){
        if(a[i][j])value+=sign*a[i][j]*det(rows^(1<<i),cols^(1<<j));
        sign=-sign;
    }
    return value;
}
static void hessian(void){
    I diagonal[12],h[12][12];
    for(int i=0;i<12;i++)diagonal[i]=coefficient(i,i);
    for(int i=0;i<12;i++)for(int j=i;j<12;j++){
        I x=i==j ? 2*diagonal[i] : coefficient(i,j)-diagonal[i]-diagonal[j];
        if(x%2)failure=1;
        h[i][j]=h[j][i]=x/2;
        put(x/2);
    }
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        a[i][j]=h[i][j];
        if(h[i+6][j+6]!=-a[i][j] || h[i][j+6])failure=1;
    }
    /* For a real symmetric matrix the largest nonsingular principal
     * minor has size equal to the rank. */
    int rank=0;
    for(int mask=1;mask<64;mask++){
        int n=0;
        for(int q=mask;q;q>>=1)n+=q&1;
        if(n>rank && det(mask,mask))rank=n;
    }
    put(rank);put(det(63,63));
    for(int j=0;j<6;j++){
        for(int i=0;i<6;i++)a[i][j]=i+1;
        put(det(63,63));
        for(int i=0;i<6;i++)a[i][j]=h[i][j];
    }
}

/* Ordered two-jet on the product slice. The symmetric part is arbitrary.
 * 4 pi G=1, sphere curvature f^2. Each column tests one input vector. */
static I jet(int i,int j,int k,int row,int col){
    int u=col/3,v=col%3;
    I x=(i+1)*(j+1)*(k+1)*(row+1)*(col+2);
    if(i==0 && j==1){
        if(row!=u && k==v)x+=(u-row)*g*f;
        if(row==u)x+=eps(k,v,2)*f*f;
    }
    return x;
}
static void commutator(void){
    for(int r=0;r<6;r++)for(int c=0;c<6;c++){
        int i=r%3,u=r/3;
        I y=0;
        for(int j=0;j<3;j++){
            y+=jet(j,j,i,u,c)-jet(i,j,j,u,c);
            for(int k=0;k<3;k++)for(int l=0;l<3;l++)for(int p=0;p<3;p++)
                y+=eps(i,j,k)*eps(k,l,p)*jet(j,l,p,u,c);
        }
        put(y);
    }
}
/* An unconstrained first jet D_i B_ab, antisymmetric only in a,b. */
static int first(int u,int i,int a,int b){
    return (b-a)*((u+1)*(i*i*i+1)+f*i*i+(a+b)*g*i*i+a*b*(s+m*i*i));
}
static void kinetic(void){
    I r=0;
    for(int u=0;u<2;u++)for(int i=0;i<4;i++)for(int a=i+1;a<4;a++)for(int b=a+1;b<4;b++){
        I v=first(u,i,a,b)+first(u,a,b,i)+first(u,b,i,a);
        r-=eta(i)*eta(a)*eta(b)*v*v;
    }
    put(r);
}
void check_all(void){
    for(s=1;s>=-1;s-=2)for(m=2;m<=8;m+=2)for(g=0;g<=2;g++)for(f=-5;f<=5;f++){
        append("Q18B");put(s);put(m);put(g);put(f);
        hessian();commutator();kinetic();flush();
    }
    append(failure ? "Q18B fail 1" : "Q18B fail 0");flush();
    transfer(60,failure,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
