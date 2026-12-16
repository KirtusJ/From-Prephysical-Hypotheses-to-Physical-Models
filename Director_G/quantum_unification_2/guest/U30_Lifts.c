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
    out("U30");out(line);used=0;
}




/* Twice orthonormal coordinates for E8 representatives, ordinary
   orthonormal coordinates for the integral D8 columns in the two tests. */
static const int columns[2][2][4][8]={
 {{{-1,-1,0,0,2},{-1,0,0,2,-1},{0,1,1,-1,-1},{2,0,-1,-1,0}},
  {{0,0,1,1,2},{0,1,0,1,-2},{-1,1,-1,-2,1},{1,-2,0,0,-1}}},
 {{{2,2,2},{-2,-2,-2},{0},{0}},
  {{0},{0},{2,2,2},{-2,-2,-2}}}};
static I count[2][2048];
static int pos[256][8],q[256],tag[2][256],base[240][8];
static int dot(const int *a,const int *b){
    int t=0;
    for(int j=0;j<8;j++)t+=a[j]*b[j];
    return t;
}
static int weights(void){
    int n=0;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)
        for(int a=-2;a<=2;a+=4)for(int b=-2;b<=2;b+=4){
            base[n][i]=a;base[n][j]=b;n++;
        }
    for(int m=0;m<256;m++){
        int d=0;
        for(int i=0;i<8;i++)d+=m>>i&1;
        if(d%2==0){
            for(int i=0;i<8;i++)base[n][i]=(m>>i&1)?1:-1;
            n++;
        }
    }
    if(n!=240)return 1;
    int s=0;
    for(int m=0;m<256;m++){
        /* An E8 basis. Root differences in the last seven entries,
           their last pair sum and a spinor. */
        for(int i=0;i<8;i++)pos[m][i]=m&1;
        for(int i=1;i<=6;i++)if(m>>i&1){
            pos[m][i]+=2;pos[m][i+1]-=2;
        }
        if(m>>7&1){pos[m][6]+=2;pos[m][7]+=2;}
        int d=dot(pos[m],pos[m]);
        if(d%8)return 1;
        q[m]=d/8&1;
        s+=q[m]?-1:1;
        for(int u=0;u<m;u++){
            int eq=1;
            for(int j=0;j<240 && eq;j++){
                int t=dot(pos[m],base[j])-dot(pos[u],base[j]);
                if(t%4)return 1;
                if(t%8)eq=0;
            }
            if(eq)return 1;
        }
    }
    put(0);put(n);put(s);flush();
    return s!=16;
}

static int census(int z){
    volatile I *s0=count[0],*s1=count[1];
    for(int j=0;j<2048;j++)s0[j]=s1[j]=0;
    for(int a=0;a<2;a++){
        const int (*v)[8]=columns[z][a];
        for(int x=0;x<256;x++){
            int t=0;
            for(int i=0;i<4;i++){
                int r=dot(pos[x],v[i]);
                if(r%2)return 1;
                t=2*t+(r%4!=0);
            }
            tag[a][x]=t;
        }
        for(int x=0;x<256;x++)for(int y=0;y<256;y++){
            int d=dot(pos[x],pos[y]);
            if(d%4)return 1;
            int key=(tag[a][x]*16+tag[a][y])*8+4*q[x]+2*q[y]+(d%8!=0);
            count[a][key]++;
        }
    }
    I n=0,t=0;
    for(int i=0;i<2048;i++)n+=count[0][i]*count[1][i^(2*z)];
    for(int x=0;x<256;x++)for(int y=0;y<256;y++)t+=(tag[0][x]==tag[1][y]);
    put(1); put(z); put(t); put(n); flush();
    return n*8!=t*t+(3-4*z)*256*t+(z?0:4)*65536;
}
static int nr,un[240];
static int kept(const int *s,const int *t){
    int c=0;
    for(int i=0;i<nr;i++){
        const int *r=base[un[i]];
        if(dot(r,s)%8==0 && dot(r,t)%8==0)c++;
    }
    return c;
}
static int hidden(void){
    int b[16]={0},h=0;
    for(int j=0;j<240;j++){
        int f=0;
        for(int i=0;i<4;i++)f|=dot(base[j],columns[0][1][i])!=0;
        if(!f)un[nr++]=j;
    }
    if(nr!=12)return 1;
    for(int x=0;x<256;x++)if(!tag[1][x]&&!q[x])
        for(int y=0;y<256;y++)if(!tag[1][y]&&q[y]&&dot(pos[x],pos[y])%8==0){
            b[kept(pos[x],pos[y])]++;
            h++;
        }
    put(2);put(nr);put(h);
    for(int i=0;i<=12;i++)put(b[i]);
    flush();
    return h!=136;
}
/* Check the conjugacy class at every fixed point. These two examples
   have zero column sum and untwisted action of the sign generator. */
static const int tw[3][8]={
    {0},{0,0,0,0,0,2,-2,0},{0,2,-2,2,0,-2,2,2}};
static int test(int z,int vi,int hi){
    I n[3]={0};
    for(int g=0;g<3;g++)for(int r=0;r<16;r++){
        int sq=0;
        for(int a=0;a<2;a++){
            for(int j=0;j<8;j++){
                int u=tw[g?(a?hi:vi):0][j];
                for(int i=0;i<4;i++)if((r>>i)&1)u+=2*columns[z][a][i][j];
                sq+=u*u;
            }
        }
        if(sq%8)return 1;
        if(((sq/8)&1)!=(g?z:0))n[g]++;
    }
    put(3);put(z);put(vi);put(hi);
    put(n[0]);put(n[1]);put(n[2]);put(z?-1:kept(tw[0],tw[hi]));flush();
    return 0;
}
static int experiment(void){
    int bad=weights()||census(0)||hidden()||census(1);
    for(int z=0;z<2;z++)for(int i=0;i<2;i++)for(int j=0;j<(z?2:3);j++)
        bad|=test(z,i,j);
    if(bad){out("U30 fail 1\n");return 1;}
    out("U30 fail 0\n");return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
