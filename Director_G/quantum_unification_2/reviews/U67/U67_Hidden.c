/* U67. Canonical hidden five, two tests on exact mass blocks and
 * one independent Gaussian integer expansion of the angular obstruction. */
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

typedef struct { I x,y; } Z;
static Z add(Z a,Z b){return (Z){a.x+b.x,a.y+b.y};}
static Z scale(I c,Z z){return (Z){c*z.x,c*z.y};}
static Z bar(Z z){return (Z){z.x,-z.y};}
static Z mul(Z a,Z b){return (Z){a.x*b.x-a.y*b.y,a.y*b.x+a.x*b.y};}
static I mod2(Z a){return a.x*a.x+a.y*a.y;}

static void angles(void){
    I count=0,minimum=0,total=0;
    for(I a=1;a<=6;++a)for(I b=-a;b<=a;++b)for(I c=-a;c<=a;++c){
        Z z={b,c},z2=mul(z,z),z3=mul(z,z2),one={a*a*a,0};
        I r=mod2(z);
        if(r==0||r>a*a)continue;
        I u=a*a+r;
        Z q=scale(a,z),g=add(one,z3),j=add(one,scale(-1,z3));
        Z h=add(scale(a,z2),scale(-a*a,bar(z)));
        Z k=add(scale(a,bar(z2)),scale(a*a,z));
        Z R=add(mul(bar(q),g),scale(2,mul(q,k)));
        if(mod2(add(add(mul(bar(q),h),scale(a*a-r,k)),scale(-1,mul(q,bar(j))))))bad=1;
        Z T=add(scale(-10*mod2(j)*u,q),
                scale(12,add(mul(mul(q,q),mul(h,bar(j))),scale(-1,mul(R,R)))));
        I x=-mul(T,bar(q)).x,M=mod2(q);
        I y=10*u*u*u*u*M+30*M*M*u*u+(12*u*u*u+28*M*u)*mul(mul(q,q),q).x;
        I gap=4*x-31*M*u*u*u*u;
        if(x!=y||gap<0)bad=1;
        if(!count||gap<minimum)minimum=gap;
        count++;total+=x;
    }
    write_text("U67 angles");number(count);number(minimum);number(total);write_text("\n");
}

static void masses(I n){
    I A=2*n*n+1;
    I B=3*A*A+4*A*n, C=n*n+16*A*A;
    I plus=2*(C-B)-12*A*A;
    I minus=2*(C+B)-12*A*A;
    I gap=C-B-n*n-12*A*A;
    I adverse=2*(n*n+4*A*A-3*A*A-2*A*n)-12*A*A;
    if(plus<=0||minus<=0||gap<=0||adverse>=0)bad=1;
    write_text("U67 masses");number(n);number(plus);number(minus);number(gap);number(adverse);
    write_text("\n");
    /* Sixth derivative on a unit ray in units of m/P.
       At m=1 PeV use 10 < sqrt(103) < 11 in the two sign tests. */
    I vertex=40*n*n*(8*n*n*n+2*n*n+4*n+1);
    I den=2435000000000LL*103;
    I status=(vertex>11*den)-(vertex<10*den);
    if((n==25&&status!=-1)||(n==500&&status!=1))bad=1;
    write_text("U67 sixth");number(n);number(vertex);number(status);write_text("\n");
}
void examine(void){
    angles();
    masses(11);masses(20);masses(25);masses(50);masses(100);masses(250);masses(500);
    write_text(bad?"U67 fail 1\n":"U67 fail 0\n");
    service(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call examine\n ud2\n");
