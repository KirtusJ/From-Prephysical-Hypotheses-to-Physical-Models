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
static long weights[2][3],six_chi[2];
static int results[8][17];
static int ppm(long num,long den){return (1000000L*num+den/2)/den;}
void render(void){
    Perm e={{0,1,2}},r={{1,2,0}},s={{0,2,1}},q=mul(r,r);
    Perm g[]={e,r,q,s,mul(r,s),mul(q,s)};
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<6;k++){
        int parity=((i>=3)+(j>=3)+(k>=3))%2;
        Perm h=mul(mul(g[i],g[j]),g[k]);
        int tr=character(h);
        int scalar=tr*tr, alternating=2-character(mul(h,h));
        weights[parity][0]+=scalar;
        weights[parity][1]+=alternating;
        weights[parity][2]+=4-scalar-alternating;
        Perm h6=mul(mul(mul(g[i],g[i]),mul(g[j],g[j])),mul(g[k],g[k]));
        six_chi[parity]+=character(h6);
    }
    for(int v=0;v<=16;v++){
        long correct=0;
        for(int k=0;k<2;k++)for(int t=0;t<3;t++){
            long num=v*weights[k][t]+(16-v)*108*(1+(t==2));
            results[3*k+t][v]=ppm(num,16*108*4);
            if((k==0 && t!=2)||(k==1 && t==2))correct+=num;
        }
        results[6][v]=ppm(correct,2*16*108*4);
        results[7][v]=ppm(432+six_chi[1]-six_chi[0],864);
        for(int t=0;t<8;t++){
            out("PPM ");number(t);out(" ");number(v);out(" ");number(results[t][v]);out("\n");
        }
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='795' height='420' viewBox='0 0 795 420'><rect width='795' height='420' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='27' y='37' font-size='23'>Classifying parity with a retained color partner</text><text x='27' y='64'>One shot, equal priors, maximally entangled pair mixed with white noise</text><text x='83' y='106' fill='#17577a'>3 traversals, joint sector measurement</text><text x='398' y='106' fill='#b65226'>6 traversals, calibrated path read</text>\n");
    out("<path d='M85 137V319H735 M85 228H735' stroke='#a6b3ba' fill='none'/><text x='37' y='143'>1.00</text><text x='37' y='235'>0.75</text><text x='37' y='322'>0.50</text>\n");
    for(int t=6;t<8;t++){
        out("<polyline fill='none' stroke-width='3' stroke='");out(t==6?"#17577a":"#b65226");out("' points='");
        for(int v=0;v<=16;v++){number(85+40*v);out(",");number(319-364L*(results[t][v]-500000)/1000000);out(" ");}
        out("'/>\n");
    }
    out("<text x='79' y='346'>0</text><text x='148' y='346'>1/8</text><text x='389' y='346'>1/2</text><text x='721' y='346'>1</text><text x='265' y='373'>Entangled fraction parameter v</text><text x='35' y='402'>Noise acts on the pair preparation. Both readouts assume ideal transport and detection.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
