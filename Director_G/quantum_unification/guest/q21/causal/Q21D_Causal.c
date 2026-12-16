/* Q21.D: only integer arithmetic. Null chart g_uv=-1, g_xx=g_yy=1.
   Evaluate the WHOLE polynomial on V+s W and use the 5 point second
   derivative. At kappa=1, mu=3 lambda, all field entries use denominator d.
   Six active vector colors and all 15 pair slots. Other colors vanish. */
#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
#else
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}
#endif


typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("Q21D");out(line);used=0;
}





enum { N=6, Q=21 };
typedef struct { I z[4][4]; } Form;
static Form base[Q], shift[Q], current[Q];
static int opp(int x) { return (x<2)?1-x:x; }
static I sig(int x) { return x<2?-1:1; }
static I inner(const Form *p,const Form *q) {
    I s=0;
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
        s+=p->z[i][j]*sig(i)*sig(j)*q->z[opp(i)][opp(j)];
    return s;
}
static I dual(const Form *p,const Form *q) {
    I s=0;
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
        for(int k=0;k<4;k++)for(int l=k+1;l<4;l++){
            I a=(j-i)*(k-i)*(l-i)*(k-j)*(l-j)*(l-k);
            if(a)s-=(a/12)*p->z[i][j]*q->z[k][l];
        }
    return s;
}
static void set(Form *p,int i,int j,I a){p->z[i][j]=a;p->z[j][i]=-a;}
static I cubic(const Form *f,const Form *p,const Form *q) {
    Form c;
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++){
        I a=0;
        for(int k=0;k<4;k++)
            a+=sig(k)*(p->z[i][k]*q->z[j][opp(k)]-p->z[j][k]*q->z[i][opp(k)]);
        set(&c,i,j,a);
    }
    return inner(f,&c);
}
static I density(int s,int d,int mu) {
    for(int a=0;a<Q;a++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
        set(&current[a],i,j,base[a].z[i][j]+s*shift[a].z[i][j]);
    I value=0;
    for(int a=0;a<Q;a++){
        value-=3LL*d*d*inner(current+a,current+a);
        for(int b=0;b<Q;b++){
            I g=inner(current+a,current+b),h=dual(current+a,current+b);
            value+=2LL*mu*(g*g+h*h);
        }
    }
    int a=N;
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)
        value-=6LL*d*cubic(current+a++,current+i,current+j);
    return value; /* 6 d^4 Phi */
}
static I profiles[3][Q];
static void setup(void){
    for(int a=0;a<3;a++){
        for(int j=0;j<N;j++)profiles[a][j]=j/2==a?2:0;
        int id=N;
        for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
            int k=(a+1)%3,l=(a+2)%3;
            profiles[a][id++]=(i/2==k&&j/2==l)-(j/2==k&&i/2==l);
        }
    }
}

static I digit(int a,int j,int seed){
    return ((a+1)*(a+3+seed)+j*(13+seed)+j*j*(5+a)+seed*seed+2)%11-5;
}
static int experiment(void) {
    setup();
    for(int kind=0;kind<3;kind++)for(int r=(kind==2?0:3);r<=(kind==2?23:10);r++){
        int d=(kind==2?32:r*r*r);
        for(int a=0;a<Q;a++){
            int f=0;
            for(int i=0;i<4;i++)for(int j=i+1;j<4;j++,f++){
                set(&base[a],i,j,kind==2?digit(a,f,r):0);
                set(&shift[a],i,j,(kind==2 && i==0)?digit(a,f+6,r):0);
            }
            if(kind<2) {
                set(&base[a],1,2,-r*r*profiles[0][a]+16*kind*profiles[1][a]);
                set(&base[a],0,2,-kind*r*r*profiles[1][a]);
                set(&shift[a],0,2,d*profiles[2][a]);
                set(&shift[a],0,1,4*r*r*profiles[1][a]);
            } else if(r%6==0) {
                set(&base[a],1,2,0);set(&base[a],1,3,0);
                set(&shift[a],0,1,0);
            }
        }
        for(int mu=0;mu<=2;mu++) {
            I z[5];
            for(int i=0;i<5;i++)z[i]=density(i-2,d,mu);
            I s=-z[0]+16*z[1]-30*z[2]+16*z[3]-z[4];
            if(s%24)return 1;
            put(kind);put(r);put(mu);put(d);put(s/24);flush();
        }
    }
    out("Q21D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
