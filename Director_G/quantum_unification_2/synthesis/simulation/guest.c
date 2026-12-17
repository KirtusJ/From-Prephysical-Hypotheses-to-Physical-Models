/* Offline PCP-OS application. Serial rows are scaled integers.
   The integration coefficients below are independently tabulated with
   numpy.polynomial.legendre.leggauss, with all weights divided by two.
   Signed channels are never folded or inferred in this replay. */
#include "pulse.c"

static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void serial(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}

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
    serial("PULSE");serial(line);used=0;
}

static const double p8[8] = {
    -0.96028985649753618, -0.79666647741362673, -0.52553240991632899,
    -0.18343464249564978, 0.18343464249564978, 0.52553240991632899,
    0.79666647741362673, 0.96028985649753618
};
static const double w8[8] = {
    0.050614268145188532, 0.11119051722668721, 0.15685332293894344,
    0.18134189168918083, 0.18134189168918083, 0.15685332293894344,
    0.11119051722668721, 0.050614268145188532
};
static const double p12[12] = {
    -0.98156063424671924, -0.9041172563704748, -0.76990267419430469,
    -0.58731795428661748, -0.36783149899818018, -0.12523340851146891,
    0.12523340851146891, 0.36783149899818018, 0.58731795428661748,
    0.76990267419430469, 0.9041172563704748, 0.98156063424671924
};
static const double w12[12] = {
    0.023587668193255706, 0.053469662997659533, 0.080039164271673208,
    0.10158371336153287, 0.11674626826917731, 0.12457352290670134,
    0.12457352290670134, 0.11674626826917731, 0.10158371336153287,
    0.080039164271673208, 0.053469662997659533, 0.023587668193255706
};
static const double p16[16] = {
    -0.98940093499164994, -0.9445750230732326, -0.86563120238783176,
    -0.755404408355003, -0.61787624440264377, -0.45801677765722737,
    -0.28160355077925892, -0.095012509837637441, 0.095012509837637441,
    0.28160355077925892, 0.45801677765722737, 0.61787624440264377,
    0.755404408355003, 0.86563120238783176, 0.9445750230732326,
    0.98940093499164994
};
static const double w16[16] = {
    0.013576229705877088, 0.031126761969323728, 0.047579255841246303,
    0.062314485627767036, 0.074797994408288354, 0.084578259697501323,
    0.09130170752246182, 0.09472530522753432, 0.09472530522753432,
    0.09130170752246182, 0.084578259697501323, 0.074797994408288354,
    0.062314485627767036, 0.047579255841246303, 0.031126761969323728,
    0.013576229705877088
};

static int verify_nodes(int n, const double *p, const double *w) {
    for (int k=0;k<2*n;k++) {
        double v=0., t=(k%2 ? 0. : 1./(1.+k));
        for (int j=0;j<n;j++) {
            double b=w[j];
            if (!(b>0 && mag(p[j])<1.)) return 1;
            for (int h=0;h<k;h++) b*=p[j];
            v+=b;
        }
        if (!(mag(v-t)<3e-14)) return 2;
    }
    return 0;
}

static I scaled(double v) {return (I)(1.e14*v+.5);}

static int run(int n, const double *p, const double *w) {
    if (verify_nodes(n,p,w)) return 1;
    if (schedule(.5,16.,4096)) return 2;
    double *v=parameters(), *y=result();
    v[0]=1.; v[1]=.2; v[5]=0.; v[6]=0.; v[7]=0.;
    static const int a[5]={22,12,12,4,6};
    static const int b[5]={2,27,6,5,6};
    double C=0.,Ival=0.;
    int modes=0;
    for (int q=-4;q<=4;q++) {
        double value=0.,gram=0.,spin=0.;
        v[2]=q;
        for (int i=0;i<n;i++) for(int j=0;j<n;j++) {
            v[3]=.1+.05*p[i];
            v[4]=.1*p[j];
            if (solve()) return 3;
            modes++;
            value+=w[i]*w[j]*y[0];
            gram=largest(gram,y[3]);
            spin=largest(spin,mag(y[1]-y[2]));
        }
        if (!(gram<1.e-9 && spin<1.e-9)) return 4;
        C+=a[q<0?-q:q]*value;
        Ival+=b[q<0?-q:q]*value;
        put(1);put(n);put(q);put(scaled(value));put(scaled(gram));put(scaled(spin));flush();
    }
    if (!(Ival-C>1. && C>0. && Ival<90.)) return 5;
    put(2);put(n);put(modes);put(scaled(C));put(scaled(Ival));put(scaled(Ival-C));flush();
    return 0;
}

static int experiment(void) {
    int e=run(8,p8,w8);
    if(!e)e=run(12,p12,w12);
    if(!e)e=run(16,p16,w16);
    serial(e?"PULSE fail 1\n":"PULSE fail 0\n");
    return e;
}

void check_all(void) {int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
