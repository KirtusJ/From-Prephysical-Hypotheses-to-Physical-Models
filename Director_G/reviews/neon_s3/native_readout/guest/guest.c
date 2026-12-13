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
typedef struct {Perm a,b;} Tuple;
static int equal(Perm a,Perm b){return a.v[0]==b.v[0] && a.v[1]==b.v[1];}
static int same(Tuple a,Tuple b){return equal(a.a,b.a)&&equal(a.b,b.b);}
static Perm conj(Perm k,Perm h){return mul(mul(k,h),inv(k));}
static Tuple act(Perm k,Tuple t){return (Tuple){conj(k,t.a),conj(k,t.b)};}
static int p[4][21];
void render(void){
    Perm e={{0,1,2}},r={{1,2,0}},s={{0,2,1}},q=mul(r,r);
    Perm g[]={e,r,q,s,mul(r,s),mul(q,s)};
    Tuple start[]={{r,e},{s,s},{r,s}};
    for(int t=0;t<3;t++){
        Tuple orbit[6];int n=0;
        for(int k=0;k<6;k++){
            Tuple z=act(g[k],start[t]);int found=0;
            for(int i=0;i<n;i++)found|=same(z,orbit[i]);
            if(!found)orbit[n++]=z;
        }
        out("ORBIT ");number(t);out(" ");number(n);out("\n");
        for(int v=0;v<=20;v++){
            int sum=0;
            for(int k=0;k<6;k++)for(int i=0;i<n;i++)
                sum+=20-v+v*same(orbit[i],act(g[k],orbit[i]));
            p[t+1][v]=(1000000L*sum+60*n)/(120*n);
            p[0][v]=1000000;
        }
    }
    for(int t=0;t<4;t++)for(int v=0;v<=20;v++){
        out("PPM ");number(t);out(" ");number(v);out(" ");number(p[t][v]);out("\n");
    }
    out("<svg xmlns='http://www.w3.org/2000/svg' width='860' height='465' viewBox='0 0 860 465'><rect width='860' height='465' fill='white'/><g font-family='sans-serif' fill='#233543'>\n");
    out("<text x='28' y='34' font-size='24'>Recording a hidden representative disrupts orbit coherence</text><text x='28' y='62'>Probability of returning to the gauge-invariant subspace after tracing out the pointer</text>\n");
    out("<text x='89' y='101' fill='#20536e'>Orbit label only</text><text x='295' y='101' fill='#ac4f21'>2 labels: (r,e)</text><text x='470' y='101' fill='#337958'>3 labels: (s,s)</text><text x='642' y='101' fill='#765899'>6 labels: (r,s)</text>\n");
    out("<path d='M86 128V355H794 M86 241H794' fill='none' stroke='#aab8bc'/><text x='51' y='134'>1.0</text><text x='51' y='248'>0.5</text><text x='65' y='359'>0</text>\n");
    const char *colors[]={"#20536e","#ac4f21","#337958","#765899"};
    for(int t=0;t<4;t++){
        out("<polyline fill='none' stroke-width='3' stroke='");out(colors[t]);out("' points='");
        for(int v=0;v<=20;v++){number(86+35*v);out(",");number(355-227L*p[t][v]/1000000);out(" ");}
        out("'/>\n");
    }
    out("<text x='83' y='380'>0</text><text x='425' y='380'>1/2</text><text x='778' y='380'>1</text><text x='243' y='411'>Hidden-label tagging strength (squared amplitude)</text><text x='28' y='443'>Input: equal coherent sum over each simultaneous-conjugacy orbit.</text></g></svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
