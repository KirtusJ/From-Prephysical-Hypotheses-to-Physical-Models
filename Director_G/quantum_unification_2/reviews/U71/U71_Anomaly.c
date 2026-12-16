/* U71. Anomaly trace, frozen coefficient boxes and the hidden Schur test.
 * No floating point. All printed numbers use the scales in report.md. */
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

static void trace_test(I k){
    I H=k==0,D=k==1,S=k==2,T=k==3,Q=k==4,F=k==5;
    I heavy=-(H+D+10*S+3*T+6*Q+3*F);
    I As=3*S, Bs=2*S, Ah=H+D+S, Bh=H+D;
    I U=5*heavy+50*(As-Bs)+2*Bh;
    I W=5*(heavy+6*As-4*Bs);
    I C=5*(heavy+4*As-Bs+Bh);
    if(As-Bs-Ah+Bh || C!=-15*(T+2*Q+F) || W!=C-5*(H+D)||U!=C-3*(H+D))bad=1;
    write_text("U71 trace");number(k);number(U);number(W);number(C);write_text("\n");
}

static void envelope(int which){
    /* GUT G,Y,P,J ; lower a,b,c,h,L, all in 1/1000 ; eta in 1/100000000. */
    static const I low[2][10]={
        {388,270,557,1570,247,372,592,471,-963,633257},
        {388,270,557,1570,247,372,590,470,-1002,633257}
    };
    static const I high[2][10]={
        {391,274,562,1590,248,374,594,473,-962,633258},
        {391,274,562,1590,249,374,592,472,-1001,633258}
    };
    I xmin[5],xmax[5];
    for(int mask=0;mask<1024;++mask){
        I x[10];
        for(int j=0;j<10;++j)x[j]=(mask&(1<<j)) ? high[which][j]:low[which][j];
        I G=x[0],Y=x[1],P=x[2],J=x[3],a=x[4],b=x[5],c=x[6],h=x[7],L=x[8],eta=x[9];
        /* Five times high anomalous-dimension entries, top, other ten and antifive. */
        I up=15*Y+24*(P-G),down=24*(P-G),T=15*Y-36*G,Q=-36*G,F=-24*G;
        I adj=5*P+21*J-50*G;
        I row[5];
        row[0]=(1000+L)*500000000LL;
        row[1]=eta*(9*a+125*b+120*c-30*h);
        row[2]=eta*(up+down+3*T+6*Q+3*F);
        row[3]=eta*(3*adj);
        row[4]=row[0]+row[1]+row[2];
        if(row[1]+row[0]<=0||row[3]<=0||(which ? row[4]>=0:row[4]<=0))bad=1;
        for(int j=0;j<5;++j){
            if(!mask||row[j]<xmin[j])xmin[j]=row[j];
            if(!mask||row[j]>xmax[j])xmax[j]=row[j];
        }
    }
    write_text("U71 box");number(which);
    for(int j=0;j<5;++j){number(xmin[j]);number(xmax[j]);}
    write_text("\n");
}

static void hidden(void){
    const I scale=1000000;
    I min_gap=0,max_adverse=0;
    for(I k=0;k<16;++k){
        I g=(k&1)?999100:998900,p=(k&2)?40000:39900;
        I h=(k&4)?4800:4700,delta=(k&8)?200:180;
        I S=(125*h-100*p-2500*scale+delta)*scale+2*p*h-p*p;
        I X=100*scale-4*h+2*p;
        I gap=g*1600*5004*(5004-25)+3*(h*h+S-X*X);
        I adverse=2*(g*1600*(625+2502*(2502-25))+3*(h*h+S))-3*X*X;
        if(S>=0||gap<=0||adverse>=0)bad=1;
        if(k==0||gap<min_gap)min_gap=gap;
        if(k==0||adverse>max_adverse)max_adverse=adverse;
    }
    write_text("U71 hidden");number(min_gap);number(max_adverse);write_text("\n");
}

void examine(void){
    for(I k=0;k<6;++k)trace_test(k);
    envelope(0);envelope(1);hidden();
    write_text(bad?"U71 fail 1\n":"U71 fail 0\n");
    service(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call examine\n ud2\n");
