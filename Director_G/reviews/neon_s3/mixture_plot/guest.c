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
typedef struct { int v[3]; } Perm;
static Perm mul(Perm a,Perm b){Perm p;for(int i=0;i<3;i++)p.v[i]=a.v[b.v[i]];return p;}
static Perm inv(Perm a){Perm p;for(int i=0;i<3;i++)p.v[a.v[i]]=i;return p;}
static int character(Perm p){int k=-1;for(int i=0;i<3;i++)k+=(p.v[i]==i);return k;}
static int cosine[]={1000000,965926,866025,707107,500000,258819,0,-258819,-500000,-707107,-866025,-965926,-1000000,-965926,-866025,-707107,-500000,-258819,0,258819,500000,707107,866025,965926};
static int table[6][6],chi[6],letter[216][6],parity[216];
static unsigned count[6],errors[6],hashes[6];
static int fringe[2][24];
static int indexof(Perm p,Perm *g){
    for(int i=0;i<6;i++)if(p.v[0]==g[i].v[0] && p.v[1]==g[i].v[1])return i;
    return -1;
}
static void prepare(void){
    Perm e={{0,1,2}},r={{1,2,0}},s={{0,2,1}},r2=mul(r,r);
    Perm g[]={e,r,r2,s,mul(r,s),mul(r2,s)};
    for(int i=0;i<6;i++){
        chi[i]=character(g[i]);
        for(int j=0;j<6;j++)table[i][j]=indexof(mul(g[i],g[j]),g);
    }
    for(int i=0;i<216;i++){
        int value=i;
        for(int j=0;j<3;j++){
            int d=value%6;value/=6;
            letter[i][j]=d;letter[i][j+3]=indexof(inv(g[d]),g);
            parity[i]^=(d>=3);
        }
    }
}
static void totals(unsigned char *states,int *sums){
    sums[0]=0;sums[1]=0;
    for(int i=0;i<216;i++)sums[parity[i]]+=chi[states[i]];
}
static void append(unsigned char *before,unsigned char *after,int l){
    for(int i=0;i<216;i++)after[i]=table[before[i]][letter[i][l]];
}
static void enumerate(unsigned char *states,int n){
    int sums[2];totals(states,sums);count[n]++;
    if(sums[0]!=sums[1])errors[n]++;
    hashes[n]=(hashes[n]^(unsigned)(sums[0]+216))*16777619u;
    if(n==5)return;
    for(int l=0;l<6;l++){unsigned char next[216];append(states,next,l);enumerate(next,n+1);}
}
static unsigned char initial[216],current[216];
void render(void){
    prepare();
    for(int j=0;j<6;j++)hashes[j]=2166136261u;
    enumerate(initial,0);
    for(int j=0;j<6;j++){
        out("AUDIT ");number(j);out(" ");number(count[j]);out(" ");number(errors[j]);out(" ");number(hashes[j]);out("\n");
        append(j==0?initial:current,current,j/2);
    }
    int sums[2];totals(current,sums);
    for(int k=0;k<2;k++)for(int j=0;j<24;j++){
        fringe[k][j]=(216000000L+(long)sums[k]*cosine[j]+216)/432;
        out("PPM ");number(k);out(" ");number(j);out(" ");number(fringe[k][j]);out("\n");
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='780' height='415' viewBox='0 0 780 415'><rect width='780' height='415' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='28' y='36' font-size='24'>A six-traversal test of reflection-count parity</text><text x='28' y='65'>All 9,331 signed words through length five give equal standard-color fringes.</text><text x='28' y='95'>Bright-port probability for the word a&#178;b&#178;c&#178;</text>\n");
    out("<path d='M95 132V310H725 M95 221H725' fill='none' stroke='#aab8be'/><text x='40' y='138'>0.65</text><text x='40' y='226'>0.50</text><text x='40' y='311'>0.35</text>\n");
    for(int k=0;k<2;k++){
        out("<polyline fill='none' stroke-width='3' stroke='");out(k?"#ba5726":"#1c6484");out("' points='");
        for(int j=0;j<=24;j++){number(95+26*j);out(",");number(310-(long)(fringe[k][j%24]-350000)*178/300000);out(" ");}
        out("'/>\n");
    }
    out("<text x='88' y='334'>0</text><text x='399' y='334'>pi</text><text x='690' y='334'>2 pi</text><text x='288' y='359'>Reference phase (radians)</text><text x='112' y='393' fill='#1c6484'>Even number of reflection slots</text><text x='402' y='393' fill='#ba5726'>Odd number of reflection slots</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
