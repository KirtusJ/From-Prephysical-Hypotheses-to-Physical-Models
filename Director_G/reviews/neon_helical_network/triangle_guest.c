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
/* Integer propagation of a localized rail injection. Spinor coefficients at
   tick t have denominator 3^t. Fields 0 and pi require only Gaussian integers. */
typedef struct {int a,b;} Amp;
static Amp layers[2][15][15][3];
static void sample(int field,int result[3]){
    for(int l=0;l<2;l++)for(int x=0;x<15;x++)for(int y=0;y<15;y++)
        for(int j=0;j<3;j++) layers[l][x][y][j]=(Amp){0,0};
    layers[0][7][7][0].a=1;
    const int dx[]={1,0,-1},dy[]={0,1,-1};
    for(int t=1;t<=6;t++){
        int next=t%2,prev=1-next;
        for(int x=0;x<15;x++)for(int y=0;y<15;y++)for(int j=0;j<3;j++)
            layers[next][x][y][j]=(Amp){0,0};
        for(int x=8-t;x<=6+t;x++)for(int y=8-t;y<=6+t;y++)
            for(int j=0;j<3;j++){
                Amp z={0,0};
                for(int i=0;i<3;i++){
                    int coin=i==j?-1:2;
                    z.a+=coin*layers[prev][x][y][i].a;
                    z.b+=coin*layers[prev][x][y][i].b;
                }
                int q=(field*(2*(x-7)+dx[j])*dy[j])&3;
                for(int k=0;k<q;k++)z=(Amp){-z.b,z.a};
                layers[next][x+dx[j]][y+dy[j]][j]=z;
            }
        if(t==3||t==6){
            int sum=0;
            for(int j=0;j<3;j++){
                Amp z=layers[next][7][7][j];
                int p=z.a*z.a+z.b*z.b;
                if(t==3&&j==0)result[0]=p;
                sum+=p;
            }
            result[t==3?1:2]=sum;
        }
    }
}
void render(void){
    int zero[3],pi[3],den[]={729,729,531441};
    sample(0,zero);sample(1,pi);
    if(zero[0]!=256||pi[0]!=0||zero[1]!=288||pi[1]!=288||zero[2]!=85536||pi[2]!=495648)syscall3(60,1,0,0);
    const char *labels[]={"3 ticks, input rail","3 ticks, all rails","6 ticks, all rails"};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='670' height='325' viewBox='0 0 670 325'>\n");
    out("<rect width='670' height='325' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='24' y='30' font-size='22'>Flux response of a single injected network rail</text>\n");
    out("<text x='24' y='59'>Probability of return to the starting junction</text>\n");
    out("<text x='80' y='87' fill='#146b86'>Zero flux phase</text><text x='325' y='87' fill='#ad5324'>Pi per primitive cell</text>\n");
    out("<path d='M65 106V250H630' fill='none' stroke='#456'/><text x='44' y='111'>1</text><text x='44' y='254'>0</text>\n");
    for(int j=0;j<3;j++){
        for(int f=0;f<2;f++){
            int h=(144*(f?pi[j]:zero[j])+den[j]/2)/den[j];
            int x=125+174*j+38*f;
            out("<rect x='");number(x);out("' y='");number(250-h);out("' width='32' height='");number(h);out(f?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
            if(!h){out("<circle cy='250' r='3' cx='");number(x+16);out("' fill='#ad5324'/>\n");}
        }
        out("<text y='278' x='");number(99+174*j);out("'>");out(labels[j]);out("</text>\n");
    }
    out("</g>\n</svg>\n");syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
