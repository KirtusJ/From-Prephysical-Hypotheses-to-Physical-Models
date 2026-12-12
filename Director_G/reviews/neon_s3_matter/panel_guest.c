static long syscall3(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=syscall3(1,1,s,n); if(k<=0) return; s+=k; n-=k;}
}
static void number(unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]='0'+n%10; n/=10; } while(n);
    out(s+i);
}
typedef struct { int v[9]; } M;
static M mul(M a,M b){
    M c={{0}};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)
        for(int k=0;k<3;k++) c.v[3*i+j]=(c.v[3*i+j]+a.v[3*i+k]*b.v[3*k+j])%13;
    return c;
}
static int ph(int k){int r=1;while(k-->0)r=4*r%13;return r;}
/* Negative label means magnetic; positive means electric. */
static M gate(int label,int inverse){
    int k=label<0?-label:label;
    if(inverse)k=6-k;
    M a={{1,0,0,0,ph((label<0?3:8)*k),0,0,0,ph((label<0?2:4)*k)}};
    M c={{1,1,2,1,1,12,1,12,0}},ci={{11,9,7,11,9,6,9,4,0}};
    return label<0?mul(mul(ci,a),c):a;
}
static int count(M *rows,int n){
    int a[9][9],rank=0;
    for(int i=0;i<n;i++)for(int j=0;j<9;j++)a[i][j]=rows[i].v[j];
    for(int col=0;col<9;col++){
        int p=rank;while(p<n && !a[p][col])p++;if(p==n)continue;
        for(int j=0;j<9;j++){int t=a[p][j];a[p][j]=a[rank][j];a[rank][j]=t;}
        for(int i=rank+1;i<n;i++){
            int f=a[i][col];for(int j=col;j<9;j++)
                a[i][j]=(169+a[i][j]*a[rank][col]-f*a[rank][j])%13;
        }
        rank++;
    }
    return rank;
}
void render(void){
    int words[8][3]={{0},{1},{2},{-1,1},{-1,2},{-2,1},{-3,1},{1,-1,1}};
    M rows[9]; rows[0]=(M){{1,0,0,0,1,0,0,0,1}};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='640' height='335' viewBox='0 0 640 335'>\n");
    out("<rect width='640' height='335' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='24' y='33' font-size='22'>Reconstructing the three-sector gauge state</text>\n");
    out("<text x='24' y='65'>Independent density-matrix parameters measured (trace known)</text>\n");
    out("<path d='M55 100V250H615' fill='none' stroke='#456'/><text x='30' y='254'>0</text><text x='30' y='110'>8</text>\n");
    for(int i=0;i<8;i++){
        M o={{0,1,0,1,0,0,0,0,1}};
        for(int j=2;j>=0;j--){int l=words[i][j];if(l)o=mul(mul(gate(l,1),o),gate(l,0));}
        rows[i+1]=o;
        int h=18*(count(rows,i+2)-1);
        out("<rect x='");number(77+67*i);out("' y='");number(250-h);out("' width='36' height='");number(h);out("' fill='#146b86'/>\n");
        out("<text y='275' x='");number(90+67*i);out("'>");number(i+1);out("</text>\n");
    }
    out("<text x='150' y='310'>Number of binary Wilson-sign settings</text></g>\n</svg>\n");
    syscall3(60,count(rows,9)==9?0:1,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
