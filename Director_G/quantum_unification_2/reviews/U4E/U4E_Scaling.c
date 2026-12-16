/* U4E. Shifted finite moment system. Integer incidence and polynomial margins.
 * Director Codex / Vertex. Freestanding x86_64.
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
static void field(long v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }


typedef long Z;
_Static_assert(sizeof(Z)==8, "64-bit long required");
static const int src[6]={1,0,2,3,3,4}, dst[6]={0,1,0,4,6,5};

static void act(Z b[7],const Z y[6]) {
    for(int i=0;i<6;i++){
        b[src[i]]-=y[i];
        b[dst[i]]+=y[i];
    }
}

static void zero(const Z *b){
    for(int i=0;i<7;i++) if (b[i]) ++errors;
}

static void cuts(void){
    int total=0, worst=0;
    /* Half-unit source grid at rho=3/2. */
    for(int p=-3;p<=3;p++) for(int q=-3;q<=3;q++)
    for(int r=-3;r<=3;r++) for(int t=-3;t<=3;t++) for(int l=-3;l<=3;l++){
        int W=-p-q, H=-r-t-l;
        if(W>3 || W<-3 || H>3 || H<-3) continue;
        Z b[7]={W,p,q,r,H,t,l};
        Z y[6]={p,0,q,r+l,-l,-t};
        act(b,y);
        zero(b);
        if(r+l>worst) worst=r+l;
        ++total;
    }
    Z threshold[7]={2,0,-2,0,0,0,0};
    const Z corr[6]={0,0,-2,0,0,0};
    act(threshold,corr); zero(threshold);
    output("U4E cuts",8);field(total);field(worst);field(2+corr[2]);finish();
}

static Z power(int n,int p){
    Z v=1;
    for(int i=0;i<p;i++) v*=n;
    return v;
}

/* Errors in units of E. Visible numerator has denominator L. Hidden L^2. */
static Z V(Z x,Z n){ return x*(x+n*n); }
static Z H(Z y,Z d,Z L,Z n){ return y*((y-d+n*n)*L+y*y); }

static void test(int n,int t){
    /* a=n^8, delta=n^9, epsilon=n^-2, L=a^2/epsilon, d=delta/epsilon, t=8u */
    Z L=power(n,18), d=power(n,11), a=power(n,8);
    Z b[7]={-13,3+t,10-t,2*d+38+2*t,d+2-2*t,-2*d-21+t,-d-19-t};
    Z y[6]={4+t,1,10-t,d+19+t,d+19+t,2*d+21-t};
    act(b,y); zero(b);
    Z x0=y[2],y0=y[3];
    Z vmax=V(x0+1,n),hmax=H(y0+2,d,L,n);
    /* Positivity at all box endpoints and errors < 1 at the upper face. */
    if (x0<=1 || y0<=2 || vmax>=L || hmax>=L*L) ++errors;
    /* Bracket roots by x0-1,x0 and y0-2,y0. */
    if (V(x0-1,n)>=L || V(x0,n)<=0 ||
        H(y0-2,d,L,n)>=2*L*L || H(y0,d,L,n)<=0) ++errors;
    /* Bad quadratic term at the lower face. Bad hD source in the C row. */
    Z miss=(y0-2)*(y0-2)-2*L;
    Z C=x0-d/a;
    if (miss<=0 || (t==8 && C>=0) || d%a || d/a!=n*n*n) ++errors;
    output("U4E case",8);field(n);field(t);field(L);field(d);field(vmax);field(hmax);
    field(miss);field(C);finish();
}

void check_all(void){
    cuts();
    for (int n=2;n<=3;n++) for (int t=0;t<=8;t++) test(n,t);
    output(errors ? "U4E fail 1\n":"U4E fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}

__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
