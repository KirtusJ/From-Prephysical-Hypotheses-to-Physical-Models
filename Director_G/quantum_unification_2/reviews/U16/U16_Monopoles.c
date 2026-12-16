/* U16. Integer checks of magnetic sectors, radial trial energy and relic
   thresholds. No dynamics or cosmological production is simulated. */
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

static void end(void){append(" .");flush();}
static I ceildiv(I a,I b){return a/b+(a%b!=0);}

/* Box [-6,6] contains every minimizer by integer balancing within each
   unbroken block. The second minimization fixes the neutral fifth slot. */
static void charges(void){
    for(int n=-6;n<=6;n++){
        int low=1000,num=0,em=1000,en=0,pure=0,pureem=0;
        for(int a=-6;a<=6;a++)for(int b=-6;b<=6;b++){
            int c=-n-a-b;
            if(c< -6||c>6)continue;
            for(int d=-6;d<=6;d++){
                int e=n-d;
                if(e< -6||e>6)continue;
                int m2=a*a+b*b+c*c+d*d+e*e;
                if(m2<low){low=m2;num=0;}
                if(m2==low)num++;
                if(e==0){
                    if(m2<em){em=m2;en=0;}
                    if(m2==em)en++;
                }
                if(a==b&&b==c){
                    if(d==e)pure++;
                    if(!e)pureem++;
                }
                if(a+b+c+d+e||2*(a+b+c)-3*(d+e)!=-5*n)fail=1;
            }
        }
        append("U16 flux");put(n);put(low);put(num);put(em);put(en);
        put(pure);put(pureem);end();
    }
}

/* pi/320 units for integrals t^(2j)/(1+t^2)^m. */
static I base_mass,quartic_mass;
static I second_profile;
static void trial(void){
    I u[5][4];
    u[1][0]=160;
    for(int m=2;m<=4;m++){
        I q=u[m-1][0]*(2*m-3);
        if(q%(2*m-2))fail=1;
        u[m][0]=q/(2*m-2);
        for(int j=1;j<m;j++)u[m][j]=u[m-1][j-1]-u[m][j-1];
    }
    I a=6*u[4][1]+2*u[4][2]+u[4][3]/2;
    I b=3*u[3][1]/2;
    I c=3*u[2][1]/40;
    base_mass=108*a+192*b;
    quartic_mass=256*c/3;
    second_profile=64*a+144*b+81*c;
    append("U16 integrals");put(0);put(a);put(b);put(c);end();
    /* At h=j/5, d contains the eigenvalues of 2 Sigma / V. */
    for(int j=0;j<=5;j++){
        I d[5]={4,4,-1+j,-1-j,-6},s=0,f2=0;
        for(int i=0;i<5;i++){d[i]=d[i]*(d[i]+2);s+=d[i];}
        for(int i=0;i<5;i++){I v=5*d[i]-s;f2+=v*v;}
        append("U16 potential");put(j);put(f2);end();
    }
}

/* For the constants here the decimal recurrence keeps the remainder
   below 3e16, and the final nonnegative quotient below 2e16. */
static I digits(I a,I b,int n,int upper){
    I q=a/b,r=a%b;
    while(n--){r*=10;q=10*q+r/b;r%=b;}
    return q+(upper&&r!=0);
}
static I isqrt(I q){
    I l=0,r=1000000000;
    while(r-l>1){I m=(l+r)/2;if(m*m<=q)l=m;else r=m;}
    return l;
}
static I atan_lo(I k){
    I p=k,s=0;
    for(int j=0;p<=1000000000000000LL;j++,p*=k*k){
        I t=(1000000000000000LL/p)/(2*j+1);
        s+=j%2?-t-1:t;
    }
    return s-1;
}
static I pi_lo,pi_hi,decay_lo,decay_hi;
static void constants(void){
    /* 11 or 3 terms, one rounding unit each plus two for the remainder. */
    I a=atan_lo(5),b=atan_lo(239);
    pi_lo=(16*a-4*(b+5))/1000;
    pi_hi=ceildiv(16*(a+13)-4*b,1000);
    /* Enclose exp(3) at 1e14, then 10 exp(-3) at 1e9. */
    I t=100000000000000LL,u=t,s=t,v=t;
    for(int j=1;j<=32;j++){
        t=3*t/j;u=ceildiv(3*u,j);
        s+=t;v+=u;
    }
    v+=u; /* successive ratio at most 3/33 */
    decay_lo=digits(1,v,24,0);
    decay_hi=digits(1,s,24,1);
    append("U16 constants");put(0);put(pi_lo);put(pi_hi);put(decay_lo);put(decay_hi);end();
    for(I j=1;j<=4;j*=2){
        I q=base_mass+quartic_mass*j*j;
        I r=11520*4*10000;
        append("U16 mass");put(j);put(pi_lo*q/r);put(ceildiv(pi_hi*q,r));end();
    }
    /* R=3/2, lambda/g=1/2. Compare Lambda_sp / (2e17)
       with this trial ratio and the reference lower value 5/4. */
    I lo=pi_lo*second_profile/307200000,hi=ceildiv(pi_hi*second_profile,307200000);
    I sp=isqrt(digits(2435*2435,40000*103,16,0));
    if(hi>=sp||sp+1>=125000000)fail=1;
    append("U16 cutoff");put(0);put(lo);put(hi);put(sp);put(sp+1);end();
}

static void budgets(void){
    /* B times 1e18, Ymax times 1e35, beta_max times 1e27 */
    const I s0=2891,q=1264406400000LL;
    I y=q/(2*s0),z=ceildiv(q,2*s0);
    append("U16 budget");put(0);put(q/s0);put(ceildiv(q,s0));put(y);put(z);
    put(4*q/(3*s0));put(ceildiv(4*q,3*s0));end();
    /* Local MACRO flux benchmark times 1e35 in yield units. */
    I den=3*29979245800LL*s0;
    append("U16 local");put(0);put(digits(112*pi_lo,den,9,0));
    put(digits(112*pi_hi,den,9,1));end();
    /* Radiation-era H^3/s at T=1e15, g*=228.75, times 1e19.
       Bound on survival coefficient times 1e25. */
    I rt=isqrt(610000000000000000LL/24);
    I d=4LL*2435*2435*2435;
    I r=digits((pi_lo/10000)*rt,d,3,0);
    I u=digits(ceildiv(pi_hi,10000)*(rt+1),d,3,1);
    append("U16 radiation");put(0);put(r);put(u);
    put(digits(y,u,9,0));put(digits(z,r,9,1));end();
    /* Optional radiation-era rate control. Tstop/TR, then the positive
       slacks proving (TR/M)^.1 < 3/20 and I_R < 1e6. */
    I p=1,t=1;
    for(int j=0;j<10;j++){p*=3;t*=20;}
    I stop=200000000LL/(40*40*60*60);
    I s1=200000000LL*p-t,s2=4000000000LL-27LL*12*1600*2435*3;
    if(stop<1||s1<=0||s2<=0)fail=1;
    append("U16 capture");put(0);put(stop);put(s1);put(s2);end();
    /* M=2e17, H*=1e11, TR=1e9, reduced Planck mass 2435e15.
       Seed yield W_N times 10^(27+N), for one defect per H^-3.
       Test ceilings 1, 1e-2, 1e-6 times the total dark matter budget. */
    I l=100000000000000000LL/(4*2435*2435);
    I h=ceildiv(100000000000000000LL,4*2435*2435);
    for(int n=0;n<=15;n++){
        append("U16 seed");put(n);put(l);put(h);
        I offset=n<14?1:n==14?10:100;
        for(I m=100000000LL;m<=100000000000000LL;m*=m==100000000LL?100:10000){
            I lower=digits(y,m,n,0),upper=digits(z,m,n,1);
            if(h+offset<lower)put(1);
            else if(l>upper)put(0);
            else fail=1;
        }
        end();
        l=l*decay_lo/1000000000;
        h=ceildiv(h*decay_hi,1000000000);
    }
    /* With x>=100 and degeneracy ratio <=1 the equilibrium cap is <3e-41. */
    if(pi_lo<3140000000000LL||decay_hi>=500000000LL)fail=1;
    I lhs=45LL*25*25*25*50*50*50*50;
    I rhs=22LL*7*7*7*157*157*157*157;
    append("U16 guard");put(0);put(rhs-lhs);put(3LL*(1LL<<32)-11000000000LL);
    put(625*10000-2435*2435);end();
}
void check_all(void){
    charges();
    trial();
    constants();
    budgets();
    append(fail?"U16 fail 1":"U16 fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
