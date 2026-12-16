/* U77. Independent midpoint trajectories, Hessian caps and SU(4) trace checks. */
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


#define ONE 100000000LL
static I rounded(I a,I b){
    if(b<=0){bad=1;return 0;}
    return a>=0?(a+b/2)/b:-((-a+b/2)/b);
}
static I product(I a,I b){
    I c=(a<0?-a:a),d=(b<0?-b:b);
    if(c && d>9000000000000000000LL/c){bad=1;return 0;}
    return a*b;
}
static I mul(I a,I b){return rounded(product(a,b),ONE);}
static I quot(I a,I b){return rounded(product(a,ONE),b);}
static I root(I x){
    if(x<=0||x>5*ONE){bad=1;return 0;}
    I lo=0,hi=3*ONE;
    while(hi-lo>1){
        I y=(lo+hi)/2;
        if(y*y<=x*ONE)lo=y;else hi=y;
    }
    return x*ONE-lo*lo>lo?hi:lo;
}

static void unified(I *v,I *f){
    I G=v[0],Y=v[1],P=v[2],J=v[3],U=v[4],D=v[5],S=v[6],T=v[7];
    I a=rounded(48*(G-P),5)-3*Y,b=10*G-P-rounded(21*J,5);
    I t=-6*mul(Y,U+2*T),p=-mul(P,U+D+S);
    f[0]=6*mul(G,G);
    f[1]=mul(Y,rounded(48*(4*G-P),5)-18*Y);
    f[2]=2*mul(P,a+b);
    f[3]=6*mul(J,b);
    f[4]=t+rounded(48*p,5);
    f[5]=rounded(48*p,5);
    f[6]=2*p-rounded(126*mul(S,J),5);
    f[7]=t;
    f[8]=mul(a,v[8]);
    f[9]=2*mul(b,v[9]);
}
static void doublet(I *v,I *f){
    /* Direct soft running and hypercharge trace, no scalar factors. */
    I a=v[0],b=v[1],c=v[2],Y=v[3],U=v[4],D=v[5],T=v[6],R=v[7],S=v[8];
    I p=-2*mul(Y,U+T+R),d=rounded(mul(a,S),5);
    (void)D;
    f[0]=-rounded(66*mul(a,a),5);
    f[1]=-2*mul(b,b);
    f[2]=6*mul(c,c);
    f[3]=mul(Y,rounded(26*a+160*c,15)+6*b-12*Y);
    f[4]=3*p-3*d;
    f[5]=3*d;
    f[6]=p-d;
    f[7]=2*p+4*d;
    f[8]=-66*d;
    f[9]=mul(v[9],rounded(3*a,5)+3*b-3*Y);
}
static void integrate(I *v,I length,int low){
    I first[10],half[10],mid[10];
    const I n=512;
    for(int i=0;i<n;i++){
        if(low)doublet(v,first);else unified(v,first);
        for(int j=0;j<10;j++)half[j]=v[j]+rounded(product(length,first[j]),2*n*ONE);
        if(low)doublet(half,mid);else unified(half,mid);
        for(int j=0;j<10;j++)v[j]+=rounded(product(length,mid[j]),n*ONE);
    }
}

static void point(I count,I h,I ell){
    I g=63500000,y=54000000,t=240000000,s=82000000;
    I v[]={mul(g,g),mul(y,y),mul(h,h),mul(ell,ell),s,s,ONE,115000000,ONE,ONE};
    integrate(v,count==103?2335819:2303691,0);
    I G=v[0],U=v[4],D=v[5],S=v[6],T=v[7],Z=v[8],K=v[9];
    I r=3*root(quot(v[2],v[3]));
    I w[]={G,G,G,v[1],U,D,T,T,U-D,ONE};
    integrate(w,14257806,1);
    I u=w[4],d=w[5],R=w[9],tt=mul(t,t);
    /* O(m_Z^2/m^2) is below one fixed-point unit. */
    I p=root(quot(d-mul(tt,u),tt-ONE));
    I yy=u+d+2*mul(p,p),b=quot(mul(t,yy),ONE+tt);
    I px=quot(p,R),bx=quot(b,R);
    I det=mul(U+mul(px,px),D+mul(px,px))-mul(bx,bx);
    I shift=mul(r,2*K-ONE-S);
    I pi=quot(px+mul(r,K-ONE),Z),bi=quot(bx+shift,Z);
    I tr=2*(s+mul(pi,pi)),top=tr/2+bi;
    if(pi<=ONE/2||bi<=2*ONE||top>=4*ONE||tr>=4*ONE||det<=0||yy<=2*b)bad=1;
    I a[]={Z,K,S,shift,pi,bi,tr,top,px,bx,det,p,b,root(yy)};
    write_text("U77 point");number(count);number(h/1000);
    for(int k=0;k<14;k++)number(rounded(a[k],ONE/1000));
    write_text("\n");
}

static void caps(I low){
    I cells=0,trace=0,cap=0,mass=0;
    for(I u=low;u<=144;u++)for(I d=low;d<=144;d++)for(I p=50;p<=120;p++){
        I a=100*u+p*p,c=100*d+p*p;
        if(a+c<=40000){
            cells++;
            if(a*c>trace)trace=a*c;
        }
        I b=(40000-a)*(40000-c);
        if(b>cap)cap=b;
        if(a<=14400 && c<=14400){
            I e=(14400-a)*(14400-c);
            if(e>mass)mass=e;
        }
    }
    if(trace!=400000000)bad=1;
    write_text("U77 caps");number(low);number(cells);number(trace);number(cap);number(mass);write_text("\n");
}

static void other(void){
    /* r = 4A-3, B = 4A. Recover 16 p(A) from traces. */
    write_text("U77 branch");
    for(I r=-2;r<=2;r++){
        I B=r+3;
        I v=10*B*B-5*B*B*B-80+5*B*(3*B-4)*r;
        if(v!=-125+35*r*r+10*r*r*r)bad=1;
        number(v);
    }
    write_text("\n");
}
void examine(void){
    caps(64);caps(80);
    point(103,74685000,54000000);point(103,125000000,82000000);
    point(114,75244000,54000000);point(114,125000000,82000000);
    other();
    write_text(bad?"U77 fail 1\n":"U77 fail 0\n");
    service(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call examine\n ud2\n");
