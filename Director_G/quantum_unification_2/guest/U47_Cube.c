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
    out("U47");out(line);used=0;
}




/* Products as paths in a Boolean lattice. u/v give the first/last
   corners of the cube face. Bit 4 of the odd mask is Koszul degree. */
enum { M=6144, HN=8192, zero=8*33825 };
typedef struct { int u,v,e,f; I c; } Entry;
typedef struct { int n; Entry a[M]; int h[HN]; } Form;
static Form a,b,x,y,c,w,z;
static int error,option,polynomial[81],coef[81],nmon;
static const int letters[3][3]={{1,0,-1},{1,0,1},{0,1,0}};
static int parity(int x){ x^=x>>4;x^=x>>2;x^=x>>1;return x&1; }
static void reset(Form *p){
    p->n=0;
    for(int i=0;i<HN;i++)p->h[i]=0;
}
static int indexOf(Form *p,int u,int v,int e,int f,int grow){
    unsigned code=(unsigned)f*512u+(unsigned)(e*256+v*16+u);
    int j=(int)((code*0x9e3779b9u)>>19);
    while(p->h[j]){
        int t=p->h[j]-1;
        Entry *m=p->a+t;
        if(m->u==u && m->v==v && m->e==e && m->f==f)return t;
        j=(j+1)&(HN-1);
    }
    if(!grow)return -1;
    if(p->n==M){error=1;return 0;}
    int t=p->n++;
    p->h[j]=t+1;
    Entry *m=p->a+t;
    m->u=u;m->v=v;m->e=e;m->f=f;m->c=0;
    return t;
}
static void putTerm(Form *p,int u,int v,int e,int f,I k){
    int j=indexOf(p,u,v,e,f,1);
    p->a[j].c+=k;
}
static int sign(int x,int y){
    int t=0;
    while(x){ x>>=1;t^=x; }
    return 1-2*parity(t&y);
}
static void compose(Form *p,Form *q,Form *t){
    for(int i=0;i<p->n;i++){
        Entry *l=p->a+i;
        if(!l->c)continue;
        for(int j=0;j<q->n;j++){
            Entry *r=q->a+j;
            if(!r->c||r->u!=l->v||r->e+l->e>1)continue;
            int sg=sign((l->v-l->u)+16*l->e,r->v-r->u);
            putTerm(t,l->u,r->v,l->e+r->e,l->f+r->f-zero,sg*l->c*r->c);
        }
    }
}
static I pair(Form *p,Form *q){
    I ans=0;
    for(int i=0;i<p->n;i++){
        Entry *l=p->a+i;
        if(l->u||!l->c)continue;
        int j=indexOf(q,l->v,15,1-l->e,2*zero-33825-l->f,0);
        if(j>=0)ans+=sign(l->v+16*l->e,15-l->v)*l->c*q->a[j].c;
    }
    return ans;
}
/* Homotopy in the first contractible moving coordinate. For previous
   axes with global sections, the retained patch is duplicated. */
static void lift(Form *p,int u,int v,int e,int f,I coeff,int *k){
    int choices=0;
    for(int j=0;j<4;j++){
        int m=1<<j, r=((f>>(5*j))&31)-8;
        int left=r>=0,right=r<=k[j];
        if(!((u^v)&m)){
            if(!left||!right|| (!!(u&m))==option)return;
            choices|=m;
        }else{
            if(!left&&!right){coeff=-coeff;continue;}
            int last=right&&(!left||option);
            int a0=(u&~choices)|(last?m:0), b0=(v&~choices)&(last?15:15-m);
            int q=choices;
            for(;;){
                putTerm(p,a0|q,b0|q,e,f,last?coeff:-coeff);
                if(!q)break;
                q=(q-1)&choices;
            }
            return;
        }
    }
}
static void begin(Form *p,int mask,int i,int j){
    reset(p);
    int k[4];
    for(int l=0;l<4;l++)k[l]=(mask>>l&1)?-2:2;
    int m=mask&-mask, n=mask-m;
    int a0=1,b0=1;
    for(int z=1;z<m;z<<=1)a0*=32;
    for(int z=1;z<n;z<<=1)b0*=32;
    for(int a=0;a<3;a+=2)for(int b=0;b<3;b+=2){
        int t=letters[i][a]*letters[j][b];
        int r=zero-(1+a)*a0-(1+b)*b0;
        for(int u=0;u<16;u++)if(!(u&mask)){
            putTerm(p,u,u|mask,1,r,t);
            for(int j=0;j<nmon;j++)
                lift(p,u,u|mask,0,r+polynomial[j],-t*coef[j],k);
        }
    }
}
static void solve(Form *a,Form *b,Form *p){
    int k[4]={-2,-2,-2,-2},o[4]={0,0,0,0};
    reset(&c);
    compose(a,b,&c);
    reset(p);
    for(int i=0;i<c.n;i++){
        Entry *l=c.a+i;
        if(!l->c)continue;
        lift(p,l->u,l->v,l->e,l->f,l->c,l->e?k:o);
    }
    int limit=p->n;
    for(int i=0;i<limit;i++){
        Entry *l=p->a+i;
        if(l->e&&l->c)
            for(int j=0;j<nmon;j++)
                lift(p,l->u,l->v,0,l->f+polynomial[j],-l->c*coef[j],o);
    }
}
static I trace(int h){
    begin(&a,h?9:3,0,!h);
    begin(&b,h?6:12,1,h);
    solve(&a,&b,&x);
    solve(&b,&a,&y);
    reset(&w);
    compose(&x,&a,&w);compose(&a,&y,&w);
    I val=pair(&w,&b);
    reset(&z);
    compose(&y,&b,&z);compose(&b,&x,&z);
    if(val!=pair(&z,&a))error=1;
    return val;
}
static int basis[14][4];
static void make(int a,int b,int c){
    nmon=0;
    for(int e=0;e<81;e++){
        int f=0,t=0;
        for(int j=0;j<14;j++)if(j==a||j==b||j==c){
            int v=1,m=e;
            f=0;
            for(int k=3;k>=0;k--){
                f=32*f+m%3;
                v*=letters[basis[j][k]][m%3];
                m/=3;
            }
            t+=v;
        }
        if(t){
            polynomial[nmon]=f;
            coef[nmon++]=t;
        }
    }
}
static int experiment(void){
    int n=0,valid=0;
    for(int i=0;i<81;i++){
        int x=i/27,y=i/9%3,z=i/3%3,w=i%3;
        if((x^y^z^w)||(!x&&y==1)||(z==1&&!w)||(!x&&!w)||(y==1&&z==1))continue;
        if(n>=14)return 1;
        basis[n][0]=x;basis[n][1]=y;basis[n][2]=z;basis[n][3]=w;n++;
    }
    for(int i=0;i<n;i++)for(int j=i;j<n;j++)for(int k=j;k<n;k++){
        int ok=1;
        for(int l=0;l<4;l++)if((basis[i][l]^basis[j][l]^basis[k][l])!=3)ok=0;
        if(!ok)continue;
        valid++;
        make(i,j,k);
        for(option=0;option<2;option++){
            I q=trace(0),r=trace(1);
            if(!q||q+r)error=1;
            put(0);put(i);put(j);put(k);put(option);put(nmon);put(q);put(r);flush();
        }
    }
    put(1);put(n);put(valid);flush();
    if(error||n!=14||valid!=3){out("U47 fail 1\n");return 1;}
    out("U47 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
