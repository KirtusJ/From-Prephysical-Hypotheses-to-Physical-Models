/* Q29.B. Ambient Laurent characters, quadratic charge sums and holomorphic degrees. */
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
static const int U[3][3]={{-2,1,1},{0,1,-1},{2,-2,0}};
static int charged(int dual){
    int total=0;
    for(int i=0;i<3;i++){
        int k[3],q=0,n=0,ts=0,tw=0,tsw=0;
        for(int a=0;a<3;a++){
            k[a]=(dual?-1:1)*U[i][a];
            if(k[a]<-1)q++;
        }
        for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++)for(int z=-2;z<=2;z++){
            int e[3]={x,y,z},ok=1,fixed=1;
            for(int a=0;a<3;a++){
                int t=k[a]-e[a];
                if((e[a]<0)!=(t<0))ok=0;
                if(e[a]!=t)fixed=0;
            }
            if(!ok)continue;
            if(q!=1)fail=1;
            int chi=i?-1:1;
            int sig=chi*((x+y+z)%2?-1:1);
            int sw=chi*(q%2?-1:1)*fixed;
            n++;ts+=sig;tw+=sw;tsw+=sig*sw;
        }
        int dim=n+ts+tw+tsw;
        if(dim%4)fail=1;
        append("Q29B line");put(dual);put(i+1);
        put(n);put(ts);put(tw);put(tsw);put(dim/4);flush();
        total+=dim/4;
    }
    return total;
}
typedef struct {int n,t2,u2;} Rep;
static void add(Rep *r,int h,int u){
    r->n++;r->t2+=h*h;r->u2+=u*u;
}
static int index_sum(Rep r,int which){
    if(r.t2%8)fail=1;
    if(which>=3&&r.u2!=3*r.t2)fail=1;
    append("Q29B rep");put(which);put(r.n);put(r.t2);put(r.u2);put(r.t2/8);flush();
    return r.t2/8;
}
static void gauge(int n27,int nbar){
    Rep v={0},s={0},a={0},e={0},d={0};
    for(int i=0;i<5;i++){
        add(&a,0,0);
        for(int p=-1;p<=1;p+=2){
            int h=i?0:2*p;
            add(&v,h,0);add(&e,h,-2);
            for(int j=0;j<i;j++)for(int z=-1;z<=1;z+=2)
                add(&a,h+(j?0:2*z),0);
        }
    }
    d=a;add(&d,0,0);add(&e,0,4);
    for(int m=0;m<32;m++){
        int parity=0;
        for(int j=0;j<5;j++)parity^=(m>>j)&1;
        if(parity)continue;
        int h=(m&1)?-1:1;
        add(&s,h,0);add(&e,h,1);
        add(&d,h,-3);add(&d,-h,3);
    }
    int tv=index_sum(v,0),ts=index_sum(s,1),ta=index_sum(a,2);
    int te=index_sum(e,3),td=index_sum(d,4);
    for(int q=3;q>=0;q--){
        int w=3*ts+q*tv;
        append("Q29B spin");put(q);put(w);put(3*ta-w);put(ta-w);flush();
    }
    for(int pairs=nbar;pairs>=0;pairs--){
        int w=(n27-nbar+2*pairs)*te;
        append("Q29B hidden");put(pairs);put(w);put(3*td-w);put(td-w);flush();
    }
    if(n27!=2||nbar!=1||3*ta-3*ts-3*tv!=15||3*td-(n27+nbar)*te!=27)fail=1;
}
static void grades(void){
    int count=0;
    /* Only charge and dimension tests. No assertion of nonzero flavour contractions. */
    for(int a=0;a<=3;a++)for(int b=0;b<=6;b++)for(int c=0;c<=2;c++)
    for(int d=0;d<=3;d++)for(int e=0;e<=3;e++){
        if(2*b+2*c+4*d+4*e!=12||2*a+b+3*c+2*e!=6)continue;
        int n=a+b+c+d+e;
        if(n<3)fail=1;
        append("Q29B grade");put(++count);put(a);put(b);put(c);put(d);put(e);put(n);flush();
    }
}
void check_all(void){
    int n=charged(0),b=charged(1);
    gauge(n,b);grades();
    append(fail?"Q29B fail 1":"Q29B fail 0");flush();
    transfer(60,fail,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
