/* Freestanding target for the Python plot compiler. The framebuffer API is
   the native PCP OS fb0 ABI used by Heliograph. Integer arithmetic only. */
typedef unsigned int Pixel;
typedef long I;
static I sc(I n,I a,I b,I c,I d,I e,I f) {
  register I r10 __asm__("r10")=d,r8 __asm__("r8")=e,r9 __asm__("r9")=f;
  I result;
  __asm__ volatile("syscall":"=a"(result):"a"(n),"D"(a),"S"(b),"d"(c),
    "r"(r10),"r"(r8),"r"(r9):"rcx","r11","memory");return result;
}
static void emit(const char *s) {
  I n=0;while(s[n])n++;
  while(n){I k=sc(1,1,(I)s,n,0,0,0);if(k<=0)return;n-=k;s+=k;}
}
static void num(I n) {
  char b[24];int i=23;b[i]=0;
  if(n<0){emit("-");n=-n;}
  do{b[--i]=48+n%10;n/=10;}while(n);
  emit(b+i);
}
static void stop(I code){sc(60,code,0,0,0,0,0);for(;;){}}
static const I sr[]={40458233,80183144,118374693,154267677,187149589,216377151,241391134,261729059,277035497,287069683,291710289,290957223,284930432,273865749,258107904,238100887,214375935,187537451,158247229,127207415,95142624,62781716,30839661};
static const I si[]={0,-2566737,-7586341,-14855361,-24086837,-34918828,-46925136,-59627959,-72512103,-85040370,-96669699,-106867612,-115128503,-120989333,-124044273,-123957904,-120476580,-113437650,-102776255,-88529496,-70837853,-49943777,-26187477};
static const I signal[]={56925672,93878092,129349997,162781976,193646786,221457670,245776035,266218364,282462271,294251580,301400365,303795886,301400365,294251580,282462271,266218364,245776035,221457670,193646786,162781976,129349997,93878092,56925672};
static const I Xk[]={0,868601330,0,130582701,0,19996885,0,1721699,0,-226461,0,-156853,0,-84166,0,-49672,0,-24590,0,-9419,0,-2460,0};
static const I Yk[]={0,27477038,0,5094627,0,406167,0,-422340,0,-315550,0,-131083,0,-37462,0,-5620,0,1406,0,1746,0,1051,0};
static const I weights[]={136325849,-203934593,144417832,7061921,14339303,-8112603,183251,-867127,665227,43500,119941,6510,52824,45750,50130,36243,26987,16344,10416,6171,4341,3117,2506,1943,1533,1132,802,518,307,158,70,24,5,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0};
/* Native fixed-point replay of the reference autocorrelation and the
   forward occupancy law. Dark flags are added last. Scale 2^30. */
static I mag(I x){return x<0?-x:x;}
static I prod(I x,I y){return (x*y+(1L<<29))>>30;}
void draw(void){
    I a=0,b=0,rx=0,ry=0;
    for(int j=0;j<22;j++){
        rx+=prod(sr[j+1],sr[j])+prod(si[j+1],si[j]);
        ry+=prod(sr[j+1],si[j])-prod(si[j+1],sr[j]);
    }
    for(int k=1;k<23;k+=2){
        I c=0;
        for(int j=k;j<23;j++)c+=prod(signal[j],signal[j-k]);
        a+=prod(c,Xk[k]);b+=prod(c,Yk[k]);
    }
    I C=prod(rx,a)+prod(ry,b);
    emit("QUAD ");num(C);emit("\n");
    for(int M=1;M<48;M++){
        I p[48],w[48];
        for(int j=0;j<48;j++)p[j]=w[j]=0;
        p[0]=1L<<30;
        for(int n=0;n<76;n++){
            for(int j=0;j<=M;j++)w[j]+=prod(p[j],weights[n]);
            for(int j=M;j>0;j--)p[j]=(j*p[j]+(M-j+1)*p[j-1]+M/2)/M;
            p[0]=0;
        }
        /* Each occupied count j leaves M-j opportunities for a dark click.
           Process j in descending order, so new outcomes are not processed twice. */
        for(int j=M-1;j>=0;j--){
            I v[48];for(int i=0;i<=M;i++)v[i]=0;v[j]=w[j];
            for(int h=j;h<M;h++){
                for(int i=h+1;i>j;i--)v[i]=(99*v[i]+v[i-1])/100;
                v[j]=99*v[j]/100;
            }
            w[j]=v[j];for(int i=j+1;i<=M;i++)w[i]+=v[i];
        }
        I T=0;for(int j=0;j<=M;j++)T+=mag(w[j]);
        emit("BANK ");num(M);emit(" ");num(T);
        if(M==7)for(int j=0;j<=M;j++){emit(" ");num(w[j]);}
        emit("\n");
    }
    stop(0);
}

__asm__(".global _start\n_start:\n andq $-16,%rsp\n call draw\n ud2\n");
