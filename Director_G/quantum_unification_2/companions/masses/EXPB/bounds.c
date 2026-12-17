/* EXPB. Enclose exp(2*pi*x) for 0<=x<=9, rational argument.
 * No floating point. Return [lo,hi]*2^(shift-57) as signed-safe integers.
 * Nonnegative interval endpoints below 2^63. Wide products use unsigned
 * 128-bit temporaries. No 128-bit division helper is needed. */
typedef unsigned long long U;
typedef __uint128_t W;
typedef struct {U lo,hi;} It;
#define D (((U)1)<<57)

static It times(It a,It b) {
    return (It){(U)(((W)a.lo*b.lo)>>57),
                (U)((((W)a.hi*b.hi)+(D-1))>>57)};
}
static It over(It a,U b){
    return (It){a.lo/b, (a.hi+b-1)/b};
}
static It times_exact(It a,U n){
    return (It){a.lo*n,a.hi*n};
}
static It plus(It a,It b){
    return (It){a.lo+b.lo,a.hi+b.hi};
}
static It minus(It a,It b){
    return (It){a.lo-b.hi,a.hi-b.lo};
}
static It ataninv(U a){
    /* floor(D/a^(2j+1)), then round through the second divisor.
       Alternating terms 0..19 give the lower bound. The 21st
       term is less than one unit at this scale, even for a=5. */
    U q=D/a;
    It sum={0,0};
    for(U j=0;j<20;j++){
        U h=q/(2*j+1);
        It term={h,h+1};
        sum=(j&1)?minus(sum,term):plus(sum,term);
        q/=a*a;
    }
    sum.hi++;
    return sum;
}
static It wholepi(void){
    return minus(times_exact(ataninv(5),16),times_exact(ataninv(239),4));
}
static It rational(U p,U q){
    /* Base 2 long division for the fractional part. q <= 2^31. */
    U lower=p/q,r=p%q;
    for(int i=0;i<57;i++){
        r*=2;
        lower=lower*2+(r>=q);
        if(r>=q) r-=q;
    }
    return (It){lower,lower+(r!=0)};
}
static int bounds(U p,U q,It *out,int *shift){
    if(q==0 || q>((U)1<<31) || p>9*q) return 1;
    It r=over(times(wholepi(),rational(p,q)),32);
    if(r.hi>D) return 2;
    It term={D,D},sum=term;
    for(U j=1;j<=22;j++){
        term=over(times(term,r),j);
        sum=plus(sum,term);
    }
    /* For 0<=r<=1, tail from 23 <= 2/23! < 2^-57. */
    sum.hi++;
    if(sum.lo<D || sum.hi>=3*D) return 3;
    int s=0;
    for(int i=0;i<6;i++){
        s*=2;
        sum=times(sum,sum);
        while(sum.hi>=2*D){sum=over(sum,2); s++;}
        if(sum.lo<D/2 || sum.hi-sum.lo>2000000) return 4;
    }
    *out=sum; *shift=s;
    return 0;
}
