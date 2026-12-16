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
    out("U2");out(line);used=0;
}




/* Projections are exact in units of 5X, Y, Z.  The small integral grid
   deliberately includes zero and negative projected scales. */
static int linear_grid(void){
    I n=0,k=0,k0=0,n0=0,sum=0;
    for(I F=-1;F<=1;++F)for(I A=-1;A<=1;++A)for(I B=-1;B<=1;++B)
    for(I H=-1;H<=1;++H)for(I M=-1;M<=1;++M)for(I L=-1;L<=1;++L)
    for(I d=-1;d<=1;++d){
        I X=5*F-50*M+50*(A-B)+2*H-5*d+3*L;
        I Y=F-6*M+6*A-4*B-3*d+L,Z=F-4*M+4*A-B+H+2*d;
        I m3=2*(A-M)-3*B,U=F+6*(A-M)-4*B+H;
        I S=X-3*Y-2*Z,R=X-3*Y+10*Z;
        if(S!=12*m3 || R!=12*(U+2*d) || 3*(Y-Z)!=3*L+3*m3-3*H-15*d) return 1;
        ++n;k+=(m3>0);k0+=(R==0);n0+=(R==0 && d!=0 && m3>0);
        sum+=R*R;
    }
    put(1);put(n);put(k);put(k0);put(n0);put(sum);flush();
    return n0>0?0:2;
}
/* sign of the descending-crossing test, u=110/73.
   Use 10^-6 here. The finer 10^-7 bracket is in Lean. */
static int critical(void){
    const I s=1000000;
    for(I i=105259;i<=105260;++i){
        I neg=479610*i*i-2972086*i*s+307527*s*s;
        if(i==105259?neg<=0:neg>=0) return 3;
        put(2);put(i);put(neg);flush();
    }
    return 0;
}
/* r=(8,2,3). With z=i/1000, W=n/d. */
static int annulus(I a,I b){
    const I s=1000;
    I cnt=0,f=-1,l=-1,t=0;
    for(I i=-s;i<=s;++i){
        I h=9*(30*s+4*i),g=9*s-6*i;
        if(h<34*g || h>46*g)continue;
        I n=((9750*i-30695*s)*i+15108*s*s)*i-963*s*s*s;
        I d=27*(15*s+2*i)*s*s;
        if(n<d || d<=0)return 4;
        if(n*b*b>d*a*a){if(f<0)f=i;l=i;++t;}
        ++cnt;
    }
    if(cnt!=312 || l-f+1!=t || f<=150 || l>=461) return 5;
    put(3);put(a);put(b);put(cnt);put(f);put(l);put(t);flush();
    return 0;
}
/* t=1/9, x=i/20, h=j/9. The first two equations are
   22*r-10*v/3=U, 2*r-6*v=V for the unscaled real products. */
static int radial(void){
    const I c=719100;
    const I js[3]={1,16,36};
    for(I i=-1;i<=1;++i)for(int k=0;k<3;++k){
        I j=js[k],U=-1762*i*(c/300)-j*(c/9),V=294*i*(c/1700)-j*(c/9);
        I r=(9*U-5*V)/188,v=(2*r-V)/6;
        if(66*r-10*v!=3*U || 2*r-6*v!=V) return 6;
        I a=20*v-i*r;
        I f=(400-9*i*i)*(j*(c*c/9)-r*r)-9*a*a;
        if(i!=0 && (k==0?f>=0:(k==1 && f<=0))) return 7;
        if(i==0 && f<=0)return 8;
        put(4);put(i);put(j);put(r);put(v);put(f);flush();
    }
    return 0;
}
/* x=1/3, y^2=11/468, Re w=-2/27, Im w=(-65/9)y.
   Common squared denominator 27^2*468. */
static I square(I a,I b){return a*a*468+b*b*11;}
static int experiment(void){
    int e=linear_grid();if(e)return e;
    e=critical();if(e)return e;
    e=annulus(4,3);if(e)return e;
    e=annulus(110,73);if(e)return e;
    e=radial();if(e)return e;
    I c=square(27,0),j=square(9,27),k=square(-2,-195);
    I f=square(280,-240),g=square(-2,-276),h=square(63,-54);
    if(52*j!=7*c || 108*k!=133*c || 81*f!=1600*h || 9*g!=4*h) return 9;
    put(5);put(c);put(j);put(k);put(f);put(g);put(h);flush();
    out("U2 fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
