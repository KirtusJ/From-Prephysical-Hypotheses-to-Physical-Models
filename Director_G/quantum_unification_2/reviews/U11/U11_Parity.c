/* Director Codex / Vertex. U11. SU(5) chiral singlets through degree four.
 * Syscall-only PCP-OS payload. Types 1=T, 2=F, 3=N, 4=H, 5=Hbar, 6=Sigma. */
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

/* w[0] is a padding symbol. Weight indices are ordinary GL5 exponents,
 * modulo a common scalar on restriction to SU5. */
typedef struct {int tag,deg,x[5];} Weight;
static Weight w[83];
static int len, count[6667], totals[5][2];

static void put(int tag,int i,int j,int c) {
    if (++len>82) {errors++;return;}
    w[len].tag=tag;
    if (i>=0) {w[len].x[i]++; w[len].deg++;}
    if (j>=0) {w[len].x[j]+=c; w[len].deg+=c;}
}

static int term(int a,int b,int c,int d) {
    int v=w[a].deg+w[b].deg+w[c].deg+w[d].deg;
    if (v%5) return 0;
    int seen=0, sign=1;
    for(int i=0;i<5;i++) {
        int p=i+v/5-(w[a].x[i]+w[b].x[i]+w[c].x[i]+w[d].x[i]);
        if (p<0 || p>4 || (seen&(1<<p))) return 0;
        for (int t=seen>>(p+1);t;t>>=1) if(t&1) sign=-sign;
        seen|=1<<p;
    }
    return sign;
}
static void inventory(void) {
    for(int r=0;r<3;r++) for(int i=0;i<5;i++) for(int j=i+1;j<5;j++) put(1,i,j,1);
    for(int r=0;r<3;r++) for(int i=0;i<5;i++) put(2,-1,i,-1);
    for(int r=0;r<3;r++) put(3,-1,-1,0);
    for(int i=0;i<5;i++) put(4,i,-1,0);
    for(int i=0;i<5;i++) put(5,-1,i,-1);
    for(int i=0;i<5;i++) for(int j=0;j<5;j++) if(i!=j) put(6,i,j,-1);
    for(int j=0;j<4;j++) put(6,-1,-1,0);
    if(len!=82){errors++; return;}
    int n=0;
    for(int a=0;a<=len;a++) for(int b=a;b<=len;b++)
    for(int c=b;c<=len;c++) for(int d=c;d<=len;d++) {
        int tag=1000*w[a].tag+100*w[b].tag+10*w[c].tag+w[d].tag;
        count[tag]+=term(a,b,c,d);
        n++;
    }
    output("U11 tuples",10);field(n);finish();
    for(int tag=0;tag<=6666;tag++) if(count[tag]) {
        int p=0,deg=0;
        for(int t=tag;t;t/=10) { p^=(t%10<=3); deg++; }
        errors+=count[tag]<0;
        totals[deg][p]+=count[tag];
        output("U11 term",8);field(tag);field(p);field(count[tag]);finish();
    }
    for(int k=0;k<=4;k++) {
        output("U11 degree",10);field(k);field(totals[k][0]);field(totals[k][1]);finish();
    }
    errors+=(count[1112]!=24 || count[1223]!=27 || count[2244]!=6 || count[0]!=1);
}
/* Family-independent phase control. t=10, r=theta, s=Sigma in additive
 * units mod m. h,b,f,n from Yukawas and Higgs bilinear. */
static void phases(void) {
    int all=0,forbid=0,odd=0;
    for(int m=2;m<=50;m++) for(int r=0;r<m;r++) for(int s=0;s<m;s++) {
        int k=2*r;
        if((2*s-k)%m || (3*s-k)%m) continue;
        for(int t=0;t<m;t++) {
            int h=k-2*t, b=k-h, f=k-b-t, n=k-f-h;
            if((2*n-k)%m) continue;
            all++; forbid+=((3*t+f-k)%m!=0);
            odd+=((t+2*f-k)%m!=0);
            errors+=(s!=0 || k%m || (2*f+2*h-k)%m);
        }
    }
    errors+=forbid;
    output("U11 phases",10);field(all);field(forbid);field(odd);finish();
}
void check_all(void) {
    inventory();phases();
    output(errors?"U11 fail 1\n":"U11 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
