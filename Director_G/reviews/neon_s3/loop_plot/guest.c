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
static const char *label[]={"a","b","c","a^-1 b","a^-1 c","b^-1 c","abc","bac"};
static int p[2][8][24];
void render(void){
    Perm r={{1,2,0}},s={{0,2,1}},a=s,b=mul(r,s);
    for(int k=0;k<2;k++){
        Perm c=k?inv(r):r;
        Perm words[]={a,b,c,mul(inv(a),b),mul(inv(a),c),mul(inv(b),c),mul(mul(a,b),c),mul(mul(b,a),c)};
        for(int w=0;w<8;w++)for(int phase=0;phase<24;phase++){
            int value=(2000000+character(words[w])*cosine[phase]+2)/4;
            p[k][w][phase]=value;
            out("PPM ");number(8*k+w);out(" ");number(phase);out(" ");number(value);out("\n");
        }
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='850' height='505' viewBox='0 0 850 505'><rect width='850' height='505' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='28' y='36' font-size='24'>Rooted S3 loops under a calibrated phase reference</text><text x='28' y='65'>Detection probability at zero reference phase, maximally mixed standard color</text>\n");
    out("<text x='120' y='99' fill='#17577a'>Blue: c = r</text><text x='295' y='99' fill='#bb592b'>Orange: c = inverse r</text><path d='M84 117V285H805' fill='none' stroke='#aebbc1'/><text x='59' y='123'>1</text><text x='49' y='206'>0.5</text><text x='59' y='285'>0</text>\n");
    for(int w=0;w<8;w++){
        for(int k=0;k<2;k++){
            int h=168L*p[k][w][0]/1000000;
            out("<rect x='");number(102+w*89+k*23);out("' y='");number(285-h);out("' width='20' height='");number(h);out("' fill='");out(k?"#bb592b":"#17577a");out("'/>\n");
        }
        out("<text x='");number(121+w*89);out("' y='310' text-anchor='middle'>");out(label[w]);out("</text>\n");
    }
    out("<text x='28' y='352'>Ordered word abc over one full reference-phase cycle</text><path d='M84 374V459H805' fill='none' stroke='#aebbc1'/><text x='54' y='380'>1</text><text x='54' y='458'>0</text>\n");
    for(int k=0;k<2;k++){
        out("<polyline fill='none' stroke-width='3' stroke='");out(k?"#bb592b":"#17577a");out("' points='");
        for(int j=0;j<=24;j++){number(84+30*j);out(",");number(459-85L*p[k][6][j%24]/1000000);out(" ");}
        out("'/>\n");
    }
    out("<text x='79' y='485'>0</text><text x='431' y='485'>pi</text><text x='772' y='485'>2 pi</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
