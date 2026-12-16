/* Director Codex / Vertex. Q27.C.
 * Coefficient of the projected triple Massey product in ambient Cech cochains.
 * Factor states 0, 1, 2 are the two charts and their overlap, respectively.
 * Enumerate all ordered polynomial pairs and all 16 contracting chart choices.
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
static int wt[20]={2,3,5,7,11,13,17,19,19,17,13,11,7,5,3,2,1,1,1,1};
static const Exp ae[2]={{{-1,-1,0,0}},{{-4,-2,0,0}}};
static const Exp se={{1,0,-1,0}},ke[2]={{{-1,-1,1,1}},{{-3,-1,1,3}}};
static const Exp A={{-3,-1,2,2}},T={{-1,-1,0,2}},TN={{-3,-3,-2,0}},KN={{-6,-4,0,2}};
/* a=u+h*e, d(e)=P, s the ambient ten.
 * r=w+j*e and z=v+k*e satisfy d(r)=a*s and d(z)=s*a.
 * o gives the primitive of the normal part of a*z+r*a. */
static Co h,s,j,k,u[20],w[20],v[20],o[20],z,tmp;
static void prepare(int pole){
    Exp ea=ae[pole],er=sum(ea,se);
    clear(&tmp);times(&tmp,&h,&s,-1);contract(&j,&tmp,TN,er,1);
    clear(&tmp);times(&tmp,&s,&h,1);contract(&k,&tmp,TN,er,1);
    for(int i=0;i<20;++i){
        Exp b=sum(ea,mon[i]),c=sum(er,mon[i]);
        contract(&u[i],&h,A,b,-1);
        clear(&tmp);times(&tmp,&u[i],&s,1);add(&tmp,&j,-1);
        contract(&w[i],&tmp,T,c,1);
        clear(&tmp);times(&tmp,&s,&u[i],1);add(&tmp,&k,-1);
        contract(&v[i],&tmp,T,c,1);
        clear(&tmp);times(&tmp,&u[i],&k,1);times(&tmp,&h,&v[i],-1);
        times(&tmp,&w[i],&h,1);times(&tmp,&j,&u[i],-1);
        contract(&o[i],&tmp,KN,sum(ea,c),1);
    }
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
    for(pref=0;pref<16;++pref)for(int a=0;a<2;++a){
        prepare(a);
        int count=0;
        clear(&z);
        for(int b=0;b<2;++b)for(int l=0;l<2;++l)
        for(int i=0;i<20;++i)for(int r=0;r<20;++r){
            Exp e=sum(sum(sum(ae[a],ae[b]),se),sum(mon[i],mon[r]));
            if(!same(e,ke[l]))continue;
            if(b!=a||a!=l||(i>=16)+(r>=16)!=1){++errors;continue;}
            if(!pref){output("Q27C P",6);field(a);field(i);field(r);finish();}
            int f=wt[i]*wt[r]*(l ? -1 : 1);
            times(&z,&u[i],&v[r],f);
            times(&z,&w[i],&u[r],f);
            add(&z,&o[i],-f);
            ++count;
        }
        if(count!=2)++errors;
        output("Q27C M",6);field(pref);field(a);
        for(int i=0;i<2;++i)for(int r=0;r<2;++r){
            int value=z.c[8+i*9+r*27];
            field(value);
            if(value!=-11)++errors;
        }
        finish();
    }
    output(errors ? "Q27C fail 1\n" : "Q27C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
