/* U74. Helicity tensors, generator multiplicities and analytic error controls.
 * All calculations are in signed 64-bit integers. */
typedef long long I;
static int bad;

static long service(long nr,long x,const char *p,long n){
    long result;
    __asm__ volatile("syscall":"=a"(result):"a"(nr),"D"(x),"S"(p),"d"(n):"rcx","r11","memory");
    return result;
}
static void write_text(const char *p){
    long n=0;
    while(p[n])++n;
    while(n){
        long step=service(1,1,p,n);
        if(step<=0 || step>n){bad=1;return;}
        p+=step;
        n-=step;
    }
}
static void number(I x){
    char b[24];
    int pos=23,neg=x<0;
    b[pos]=0;
    if(neg)x=-x;
    do{b[--pos]=(char)('0'+x%10);x/=10;}while(x);
    if(neg)b[--pos]='-';
    b[--pos]=' ';
    write_text(b+pos);
}


typedef struct {I a,b;} Z;
static Z add(Z x,Z y){return (Z){x.a+y.a,x.b+y.b};}
static Z mul(Z x,Z y){return (Z){x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a};}
static Z scale(I n,Z x){return (Z){n*x.a,n*x.b};}
static I norm(Z x){return x.a*x.a+x.b*x.b;}
static Z dot(const Z *x,const Z *y){
    Z z={0,0};
    for(int i=0;i<4;i++)z=add(z,scale(i? -1:1,mul(x[i],y[i])));
    return z;
}
static Z dual(const Z *a,const Z *b,const Z *c,const Z *d){
    Z z={0,0};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int k=0;k<4;k++){
        if(i==j||i==k||j==k)continue;
        int l=6-i-j-k;
        I parity=(j-i)*(k-i)*(l-i)*(k-j)*(l-j)*(l-k)/12;
        z=add(z,scale(parity,mul(mul(a[i],b[j]),mul(c[k],d[l]))));
    }
    return z;
}
static Z even(const Z *p,const Z *u,const Z *q,const Z *v){
    return add(mul(dot(p,q),dot(u,v)),scale(-1,mul(dot(p,v),dot(q,u))));
}
static void helicity(void){
    static const Z p[]={{1,0},{0,0},{0,0},{1,0}};
    static const Z q[]={{1,0},{0,0},{0,0},{-1,0}};
    for(I a=-1;a<2;a+=2)for(I b=-1;b<2;b+=2){
        Z u[]={{0,0},{1,0},{0,a},{0,0}};
        Z v[]={{0,0},{1,0},{0,-b},{0,0}};
        Z s=even(p,u,q,v),t=dual(p,u,q,v);
        if(norm(dot(p,p))+norm(dot(q,q))+norm(dot(p,u))+norm(dot(q,v)))bad=1;
        if(norm(dual(p,p,q,v))+norm(dual(p,u,q,q))+norm(even(p,p,q,v))+norm(even(p,u,q,q)))bad=1;
        if(s.a!=-2*(1+a*b)||t.b!=-2*(a+b)||s.b||t.a)bad=1;
        write_text("U74 helicity");number(a);number(b);number(s.a);number(t.b);write_text("\n");
    }
}
static Z generator(int k,int i,int j){
    /* Twice the usual T^a with an extra sqrt(3) on the last diagonal. */
    if(k==7)return (Z){i!=j?0:(i==2?-2:1),0};
    if(k==6)return (Z){i!=j?0:(i==0?1:i==1?-1:0),0};
    int u=k<4?0:1,v=k<2?1:2;
    if(!(i==u&&j==v)&&!(i==v&&j==u))return (Z){0,0};
    return (k&1)?(Z){0,i<j?-1:1}:(Z){1,0};
}
static void color(void){
    I sum=0,selected=0,cross=0;
    for(int a=0;a<8;a++)for(int b=0;b<8;b++){
        Z z={0,0};
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){
            Z x=mul(generator(a,i,j),generator(b,j,i));
            Z y=mul(generator(b,i,j),generator(a,j,i));
            z=add(z,scale(i==2?-2:1,add(x,y)));
        }
        if(z.b)bad=1;
        I d=(a==7?3:1)*(b==7?3:1);
        if(norm(z)%d)bad=1;
        sum+=norm(z)/d;
        if(a==0&&b==0)selected=z.a;
        if(a!=b)cross+=norm(z);
    }
    if(sum!=5*selected*selected||selected!=4||cross)bad=1;
    write_text("U74 color");number(selected);number(sum);number(cross);write_text("\n");
}
static I power(I v,I n){I z=1;for(I i=0;i<n;++i)z*=v;return z;}
static void chord(void){
    I val=0,left=0,right=0;
    static const I poly[]={0,36,-3,-2};
    for(I n=1;n<=7;n++){
        I d=power(2,n)-power(-3,n),a=n*power(2,n-1),b=n*power(-3,n-1);
        I err=2*d-5*(a+b);
        if((n<3&&err)||(n==3&&err!=-125))bad=1;
        if(n<=3){val+=poly[n]*d;left+=poly[n]*b;right+=poly[n]*a;}
        write_text("U74 chord");number(n);number(d);number(a);number(b);number(err);write_text("\n");
    }
    if(val!=125||left||right)bad=1;
    write_text("U74 cubic");number(val);number(left);number(right);write_text("\n");
}
static void bound(I n,I d){
    /* tau in [660,662] ppm. u <= 1/d at hidden vev 1/25. */
    I slack=(625-n)*1000000000000LL-(25*d*d+5)*662*662*625*n;
    I den=power(d,4)-1;
    I ppm=(4000000*d+den-1)/den;
    I first=6000*power(660-ppm,2)/(11*660*660);
    I second=6000*power(1584-ppm,2)/(11*660*660);
    if(slack<=0||ppm>257||first<200||second<2200)bad=1;
    write_text("U74 bound");number(n);number(d);number(slack);
    number(ppm);number(first);number(second);write_text("\n");
}
void examine(void){
    helicity();color();chord();bound(103,27);bound(114,25);
    write_text(bad?"U74 fail 1\n":"U74 fail 0\n");
    service(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call examine\n ud2\n");
