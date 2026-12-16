/* U4A. Director Codex / Vertex. Integer Gram caps via the three pair sums.
 * Freestanding x86_64. All calculations use signed 64-bit intermediates.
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
_Static_assert(sizeof(Z) == 8, "need 64-bit long");

static Z count[4], total[4], maximum[4], tall[4];

static Z larger(Z x,Z y) { return x>y?x:y; }
static Z mag(Z x) { return larger(x,-x); }

/* Enumerate full supports of size <=2. When the span has dimension two
 * a two-vector optimum must also satisfy the remaining inequality.
 */
static Z faces(Z K[3][3],Z *h,int rank) {
    Z ans=0;
    for (int i=0;i<3;i++) {
        int j=(i+1)%3, k=(i+2)%3;
        Z v=K[i][i], w=K[j][j], s=K[i][j];
        if (v>0 && h[i]>0) ans=larger(ans,h[i]*h[i]/v);
        Z D=v*w-s*s;
        if (D<=0) continue;
        Z x=w*h[i]-s*h[j], y=v*h[j]-s*h[i];
        if (x<0 || y<0) continue;
        if (rank==2 && x*K[i][k]+y*K[j][k]>D*h[k]) continue;
        ans=larger(ans,(x*h[i]+y*h[j])/D);
    }
    return ans;
}

static void test(Z p,Z q,Z r,Z a,Z b,Z c,Z delta) {
    Z s=a+b+c;
    Z K[3][3]={{p+q+2*a,p+s,q+s},{p+s,p+r+2*b,r+s},{q+s,r+s,q+r+2*c}};
    Z h[3]={12+a,12+b,12+c}, adj[3][3], v[3]={0,0,0}, D=0;
    int rank=0;
    for(int i=0;i<3;i++){
        int j=(i+1)%3,k=(i+2)%3;
        adj[i][i]=K[j][j]*K[k][k]-K[j][k]*K[j][k];
        adj[i][j]=adj[j][i]=K[i][k]*K[j][k]-K[i][j]*K[k][k];
        if (adj[i][i]<0) ++errors;
        if (K[i][i] && !rank) rank=1;
        if (adj[i][i]>0) rank=2;
    }
    for(int i=0;i<3;i++){
        D+=adj[0][i]*K[i][0];
        for(int j=0;j<3;j++) v[i]+=adj[i][j]*h[j];
    }
    if (D!=4*delta) ++errors;
    if(D>0) rank=3;
    Z upper=rank?72:0;
    if(rank==2) upper=r+faces(K,h,rank);
    if(rank==3){
        Z m=-larger(-v[0],larger(-v[1],-v[2]));
        Z val=(h[0]*v[0]+h[1]*v[1]+h[2]*v[2])/D;
        if (m<0) upper=r+faces(K,h,rank);
        else upper=val+(2*m<D?r:0);
    }
    count[rank]++;
    total[rank]+=upper;
    maximum[rank]=larger(maximum[rank],upper);
    if((rank==2 && upper>=1784) || (rank==3 && upper>=2162)){
        tall[rank]++;
        output("U4A G",5);
        field(rank); field(p); field(q); field(r); field(a); field(b); field(c);
        field(delta); field(upper); finish();
    }
}

static void sweep(void) {
    for (Z p=0;p<=12;p+=2)
    for (Z q=p;p+q<=24;q+=2)
    for (Z r=q;r<=156;r+=2) {
        if (p+q==24 && (p!=12 || r!=12)) continue;
        for (Z a=-12;a<=12;a++) {
            if(a*a>p*q) continue;
            Z U=p+q+2*a;
            if(U ? U*(r+p-24)>(24-p-q)*(12-p) : r>12+2*p) continue;
            for(Z b=-44;b<=44;b++) {
                if (b*b>p*r) continue;
                for(Z c=larger(-62,-12-a-b);c<=62;c++){
                    if(c*c>q*r) continue;
                    Z delta=p*q*r-p*c*c-q*b*b-r*a*a+2*a*b*c;
                    if (delta>=0) test(p,q,r,a,b,c,delta);
                }
            }
        }
    }
    for (int k=0;k<4;k++){
        output("U4A T",5);field(k);field(count[k]);field(total[k]);
        field(maximum[k]);field(tall[k]);finish();
    }
}

/* Witness vectors entered as rows. The host constructs them as columns. */
static void witness(int n, const Z rows[][4], const Z h[4]) {
    Z H=0, largest=0,d=0, odd=0,c[4]={0,0,0,0};
    for(int i=0;i<4;i++) H+=h[i];
    for(int i=0;i<4;i++) {
        Z sum=0, norm=0;
        for(int t=0;t<n;t++) {
            Z u=rows[t][i], s=0;
            sum+=u; norm+=u*u; largest=larger(largest,mag(u));
            for(int j=0;j<4;j++) if(j!=i) s+=rows[t][j];
            c[i]-=s*s;
            for(int j=0;j<4;j++) if(j!=i) c[i]+=rows[t][j]*rows[t][j];
        }
        if (sum || h[i]<=0 || H<=2*h[i] || c[i]>24) ++errors;
        d=larger(d,norm);
    }
    for(int t=0;t<n;t++) {
        Z s=0,w=0;
        for(int i=0;i<4;i++) {s+=rows[t][i];w+=h[i]*rows[t][i];}
        odd+=mag(s%2);
        if(w) ++errors;
    }
    output("U4A W",5);field(n);field(d);field(largest);field(odd);
    for(int i=0;i<4;i++) field(c[i]);
    finish();
}

void check_all(void){
    sweep();
    witness(2,(const Z[][4]){{-1,0,1,6},{1,0,-1,-6}},(const Z[]){7,7,1,1});
    witness(3,(const Z[][4]){{1,-1,0,-37},{0,1,-5,13},{-1,0,5,24}},(const Z[]){209,172,37,1});
    witness(3,(const Z[][4]){{1,-1,0,-34},{0,1,-5,12},{-1,0,5,22}},(const Z[]){192,158,34,1});
    witness(4,(const Z[][4]){{1,0,-6,10},{-1,1,0,15},{0,-1,5,21},{0,0,1,-46}},
            (const Z[]){266,251,46,1});
    witness(4,(const Z[][4]){{1,0,-6,9},{-1,1,0,16},{0,-1,5,20},{0,0,1,-45}},
            (const Z[]){261,245,45,1});
    witness(4,(const Z[][4]){{1,-1,0,-24},{-1,2,-4,-11},{0,-1,5,-2},{0,0,-1,37}},
            (const Z[]){207,183,37,1});
    output(errors ? "U4A fail 1\n":"U4A fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;) {}
}

__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
