/* U10. Scalar weights, support, exact top-trajectory and running controls. */
typedef long long I;
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;while(s[n])n++;
    while(n){
        long k=call(1,1,s,n);if(k<=0){bad=1;return;}
        s+=k;n-=k;
    }
}
static void put(I x){
    char b[24];int i=23;b[i]=0;int neg=x<0;
    if(neg)x=-x;
    do{b[--i]='0'+x%10;x/=10;}while(x);
    if(neg)b[--i]='-';
    b[--i]=' ';send(b+i);
}
#define FOR(i,n) for(int i=0;i<(n);i++)

static const int colors[]={3,3,1,3,1,1}, weak[]={2,1,1,1,2,2};
static const int h[]={1,-4,6,2,-3,3};
static I x[6],y[6],cap[6],a[32],b[32];

static void weights(void){
    I rx=0,ry=0;
    FOR(i,6){
        I c=colors[i],l=weak[i],p=h[i]*h[i];
        /* Complex scalar beta coefficients in units of 1/180. */
        I j1=c*l*p,j2=30*c*(l==2),j3=30*l*(c==3);
        I j=-5*j1+3*j2+2*j3,k=5*(-j1+3*j2-2*j3);
        if(j%180||k%180)bad=1;
        x[i]=j/180;y[i]=k/180;
        /* Casimir sum times 60. 8*(.05)^2*.15/60 = 50 ppm. */
        cap[i]=50*(p+45*(l==2)+80*(c==3));
        if(i<5){rx+=h[i]*x[i];ry+=h[i]*y[i];}
        send("U10 0");put(i);put(j1);put(j2);put(j3);put(x[i]);put(y[i]);put(cap[i]);send("\n");
    }
    if(rx||ry)bad=1;
}
static void box(void){
    int blind=0;
    FOR(m,32){
        FOR(i,5)if((m>>i)&1){a[m]+=x[i];b[m]+=y[i];}
        int exact=(m%8==0||m%8==7)&&(m/8==0||m/8==3);
        if(exact&&(a[m]||b[m]))bad=1;
        blind+=!a[m]&&!b[m];
        send("U10 1");put(m);put(a[m]);put(b[m]);put(exact);send("\n");
    }
    if(blind!=4)bad=1;
    for(int s=-5;s<=5;s++)for(int t=0;t<=2;t++){
        if(t==0&&s!=1)continue;
        I mx=-999,mn=999,count=0,sx=0,sy=0;
        FOR(m,32){
            I z=s*a[m]+t*b[m];
            if(z>mx){mx=z;count=0;sx=0;sy=0;}
            if(z==mx){count++;sx+=a[m];sy+=b[m];}
            if(z<mn)mn=z;
        }
        if(mx!=-mn)bad=1;
        send("U10 2");put(s);put(t);put(mx);put(count);put(sx);put(sy);send("\n");
    }
}
static void top(void){
    /* 25*T = n. For kappa=1/2, r=(2*n+25)/(12*n). */
    I best=0,bn=0,bd=1;
    for(I n=16;n<=36;n++){
        I e=12*n,q=e-(2*n+25),u=e-2*(2*n+25);
        I xn=q*q,xd=e*u,yn=q*q*q*q,yd=e*u*u*u;
        I fn=u*e*e,fd=q*q*q;
        if(u<=0||xn<xd||2*q-u!=e||27*fn>32*fd)bad=1;
        if(fn*bd>fd*bn){bn=fn;bd=fd;best=n;}
        send("U10 3");put(n);put(xn);put(xd);put(yn);put(yd);put(fn);put(fd);send("\n");
    }
    if(best!=25||27*bn!=32*bd)bad=1;
}
static void running(void){
    /* All squared masses and A in respective millionths. */
    const I unit=1000000,amax=184*50*15;
    I extra=cap[0]+cap[1]+cap[5]+amax*amax/unit;
    I d12=(3*unit+extra+11)/12,q0=unit-d12,u0=unit+cap[1]-unit/2;
    I dmin=(640000-400)/2,dmax=dmin+cap[1]/2;
    I pmin=2280000*15/100-amax*amax/unit;
    I q=640000-dmax,hu=unit-3*dmax;
    if(2280000+extra>=2313000||q0<747200||u0>504800)bad=1;
    if(6*dmin*100<=82*2313000||6*dmax*100>=85*2280000)bad=1;
    if(pmin<=320000||hu<=0||cap[1]*1000>=4*34*320000*15/100)bad=1;
    if(16100LL*16100<=400*(640000+cap[2])||
       (unit+cap[1])*(unit+cap[2])>=1007000*unit||
       q*unit<=19*16100LL*1007000)bad=1;
    send("U10 4");put(amax);put(extra);put(d12);put(q0);put(u0);
    put(dmin);put(dmax);put(pmin);put(q);put(hu);send("\n");
}
void check_all(void){
    weights();box();top();running();
    send(bad?"U10 fail 1\n":"U10 fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
