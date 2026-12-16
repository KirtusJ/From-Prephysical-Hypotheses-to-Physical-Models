/* Director Codex / Vertex. Q29.C.
 * Character-polarized triple products on P29, two tensor contractions.
 * Radicals computed in the Laurent basis, with mixed poles retained.
 * Q27.C tensor Cech routines. States 0,1 are charts, 2 is overlap.
 */
static int errors;

static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void output(const char *s,long n) {
    while (n>0) {
        long k=transfer(1,1,s,n);
        if (k<=0 || k>n) { ++errors; return; }
        s+=k; n-=k;
    }
}
static char row[220];
static int pos;
static void field(int v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }


typedef struct {int v[4];} Exp;
typedef struct {int c[81];} Co;
static int power[4]={1,3,9,27};
static int state[81][4],prod[81][81];
static int parity[81][4];
static int pref;

static Exp sum(Exp a,Exp b){
    for(int i=0;i<4;++i)a.v[i]+=b.v[i];
    return a;
}
static int same(Exp a,Exp b){
    for(int i=0;i<4;++i)if(a.v[i]!=b.v[i])return 0;
    return 1;
}
static void init(void){
    for(int i=0;i<81;++i){
        int n=i,d=1;
        for(int j=0;j<4;++j){
            parity[i][j]=d;
            state[i][j]=n%3; n/=3;
            if(state[i][j]==2)d=-d;
        }
    }
    for(int i=0;i<81;++i)for(int j=0;j<81;++j){
        int k=0,d=1;
        for(int r=0;r<4;++r){
            int a=state[i][r],b=state[j][r],u;
            if(a==2 && b==1){u=2;d*=parity[j][r];}
            else if(a==0 && b==2)u=2;
            else if(a==b && a<2)u=a;
            else {d=0;break;}
            k+=u*power[r];
        }
        prod[i][j]=(k+1)*d;
    }
}
static void clear(Co *x){
    for(int i=0;i<81;++i)x->c[i]=0;
}
static void times(Co *z, const Co *a,const Co *b,int factor){
    for(int i=0;i<81;++i)if(a->c[i])for(int j=0;j<81;++j)if(b->c[j]){
        int k=prod[i][j],v=a->c[i]*b->c[j]*factor;
        if(k>0)z->c[k-1]+=v;
        if(k<0)z->c[-k-1]-=v;
    }
}
static void add(Co *z,const Co *x,int factor){
    for(int i=0;i<81;++i)z->c[i]+=factor*x->c[i];
}
/* Tensor contraction. A monomial y^e x^(k-e) is regular on the
 * first chart for e>=0, on the second for e<=k. */
static void contract(Co *z,const Co *x,Exp k,Exp e,int factor){
    clear(z);
    for(int i=0;i<81;++i)if(x->c[i]){
        int choices[16],n=1;choices[0]=i;
        for(int j=0;j<4;++j){
            int a=e.v[j]>=0,b=e.v[j]<=k.v[j],c=state[i][j],side=(pref>>j)&1;
            if(c==2){
                if(!a&&!b)continue;
                int t=!a ? 1 : (!b ? 0 : side);
                for(int r=0;r<n;++r)
                    z->c[choices[r]+(t-2)*power[j]]+=
                        (2*t-1)*parity[i][j]*factor*x->c[i];
            }else if(a&&b&&c!=side){
                for(int r=0;r<n;++r)choices[n+r]=choices[r]+(1-2*c)*power[j];
                n*=2;continue;
            }
            break;
        }
    }
}
static Exp mon[20];
static int wt[20]={2,3,5,7,11,13,17,19,19,17,13,11,7,5,3,2,29,29,29,29};
static const Exp A={{-3,-1,2,2}},T={{-1,-1,0,2}},TN={{-3,-3,-2,0}},KN={{-6,-4,0,2}};
static const Exp end={{-1,-1,-1,-1}};
static int xsign(int c){return (c&1)?-1:1;}
/* Native character c on an A family normal form or a B family. */
static Exp pole(int c,int n){
    Exp e={{-1-n,-1-((c>>1)^(n&1)),0,0}};
    return e;
}
static Exp bterm(int c,int n){
    Exp e={{n,1^(c>>1)^n,0,-1}};
    return e;
}
static Exp sten(int tau,int n){
    Exp e={{tau==1 ? 1 : 2*n,0,-1,0}};
    return e;
}
static int tenweight(int tau,int n){
    return !n ? 1 : tau==1 ? 0 : -xsign(tau);
}
static int split(int tau,int c,int j){
    int v=0;
    for(int a=0;a<2;++a)for(int b=0;b<2;++b)for(int t=0;t<2;++t){
        Exp e=sum(pole(c,a ? 3-j : j),sum(bterm(c^tau,b),sten(tau,t)));
        if(same(e,end))v-=(a?xsign(c):1)*(b?-xsign(c^tau):1)*tenweight(tau,t);
    }
    return v; /* overlaps 1,2,4,3 */
}
static int radical(int c,int n,const int *splitrow){
    int v=n==0 || n==3 ? splitrow[1] : -splitrow[0];
    if(v%2)++errors;
    return (n>1 ? xsign(c):1)*v/2;
}
/* Pair an ambient AB* coefficient with the prescribed BA* normal cycle.
 * Last two coordinates are the Serre-dual polynomial labels. */
static int pair(int omega,Exp e){
    static const int coeff[2][3][5]={
        {{0,60,0,-79,0},{-131,0,-60,0,79},{0,11,0,180,0}},
        {{0,-180,0,-107,0},{257,0,180,0,107},{0,103,0,180,0}}
    };
    if((e.v[0]!=-1 && e.v[0]!=-3) || e.v[1]!=-1)return 0;
    int j=e.v[2],k=e.v[3],sgn=1;
    if(j<0||j>2||k<0||k>4)return 0;
    if(e.v[0]==-3){j=2-j;k=4-k;sgn=xsign(omega);}
    if(omega==1)return (j==1 && k==1) ? sgn : 0;
    return sgn*coeff[omega-2][j][k];
}
static Co h,s,j,k,u[20],w[20],v[20],ub[20],o[20],z,tmp;
static void prepare(Exp a,Exp b,Exp g){
    Exp ag=sum(a,g),bg=sum(b,g);
    clear(&tmp);times(&tmp,&h,&s,-1);contract(&j,&tmp,TN,ag,1);
    clear(&tmp);times(&tmp,&s,&h,1);contract(&k,&tmp,TN,bg,1);
    for(int i=0;i<20;++i){
        contract(&u[i],&h,A,sum(a,mon[i]),-1);
        contract(&ub[i],&h,A,sum(b,mon[i]),-1);
        clear(&tmp);times(&tmp,&u[i],&s,1);add(&tmp,&j,-1);
        contract(&w[i],&tmp,T,sum(ag,mon[i]),1);
        clear(&tmp);times(&tmp,&s,&ub[i],1);add(&tmp,&k,-1);
        contract(&v[i],&tmp,T,sum(bg,mon[i]),1);
        clear(&tmp);times(&tmp,&u[i],&k,1);times(&tmp,&h,&v[i],-1);
        times(&tmp,&w[i],&h,1);times(&tmp,&j,&ub[i],-1);
        contract(&o[i],&tmp,KN,sum(ag,sum(b,mon[i])),1);
    }
}
static void lifted(int omega,int tau,int r){
    int ca=r^omega,cb=r^tau;
    int sa[2]={split(tau,ca,0),split(tau,ca,1)};
    int sb[2]={split(tau,cb,0),split(tau,cb,1)};
    long total[4]={0,0,0,0};
    if(!sa[1] || !sb[1])++errors;
    for(int ia=0;ia<4;++ia)for(int ib=0;ib<4;++ib)for(int t=0;t<2;++t){
        int c=radical(ca,ia,sa)*radical(cb,ib,sb)*tenweight(tau,t);
        if(!c)continue;
        Exp a=pole(ca,ia),b=pole(cb,ib),g=sten(tau,t);
        prepare(a,b,g);
        Exp y=sum(a,sum(b,g));
        for(int i=0;i<20;++i)for(int l=0;l<20;++l){
            int f=pair(omega,sum(y,sum(mon[i],mon[l])));
            if(!f)continue;
            clear(&z);
            times(&z,&u[i],&v[l],1);
            times(&z,&w[i],&ub[l],1);
            add(&z,&o[i],-1);
            for(int m=0;m<4;++m)
                total[m]-=(long)wt[i]*wt[l]*c*f*z.c[8+9*(m&1)+27*(m>>1)];
        }
    }
    output("Q29C Y",6);field(pref);field(omega);field(tau);field(r);
    field(sa[0]);field(sa[1]);field(sb[0]);field(sb[1]);
    for(int i=0;i<4;++i){
        if(total[i]!=total[0] || total[i]<-1000000 || total[i]>1000000)++errors;
        field((int)total[i]);
    }
    finish();
}
/* Multiply an invariant AD orbit by the CD* singlet on slot four.
 * Tag r is the physical character for representative lifts (omega,0,omega,0). */
static void tens(int omega,int r){
    int ca=r^omega;
    int map[2][4]={{0,0,0,0},{0,0,0,0}};
    for(int i=0;i<2;++i)for(int n=0;n<2;++n){
        int e=1^(ca>>1)^i;
        map[i][e+(omega==1 ? 1 : 2*n)]+=(i ? -xsign(ca):1)*tenweight(omega,n);
    }
    int norm=0;
    output("Q29C D",6);field(omega);field(r);
    for(int i=0;i<2;++i)for(int b=0;b<4;++b){
        int val=map[i][b];
        norm+=val*val;field(val);
    }
    if(!norm)++errors;
    finish();
}
void check_all(void){
    init();
    for(int i=0;i<16;++i)for(int r=0;r<4;++r)mon[i].v[r]=2*((i>>r)&1);
    mon[16]=(Exp){{0,1,0,1}};mon[17]=(Exp){{2,1,2,1}};
    mon[18]=(Exp){{0,1,1,2}};mon[19]=(Exp){{2,1,1,0}};
    for(int i=0;i<81;++i){
        int *q=state[i];
        h.c[i]=(q[0]==2 && q[1]==2 && q[2]<2 && q[3]<2);
        s.c[i]=(q[0]<2 && q[1]<2 && q[2]==2 && q[3]<2);
    }
    for(int w0=1;w0<=3;++w0)for(int r=0;r<4;++r)tens(w0,r);
    for(pref=0;pref<=15;pref+=15)for(int w0=1;w0<=3;++w0)
    for(int t=1;t<=3;++t)for(int r=0;r<4;++r)lifted(w0,t,r);
    output(errors ? "Q29C fail 1\n" : "Q29C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
