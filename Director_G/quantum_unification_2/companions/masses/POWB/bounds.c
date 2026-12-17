/* Exact comparison for rational powers. Enclose (p/q)^(k/r) on [0,4].
   Each side of the comparison uses at most 50 factors below 2^42
   and 50 below 2^31. The 4096-bit arrays suffice. */
typedef unsigned long long U;
typedef __uint128_t W;
typedef unsigned int L;
_Static_assert(sizeof(L)==4 && sizeof(U)==8, "limbs");
enum { CAP = 128 };
typedef struct { L a[CAP]; unsigned n; } Big;
typedef struct { U lo,hi; } It;
#define S 1000000000000ULL

static void power(Big *v,U x,U n){
    while(n--){
        U c=0;
        for(unsigned j=0;j<v->n;j++){
            W z=(W)x*v->a[j]+c;
            v->a[j]=(L)z;
            c=(U)(z>>32);
        }
        while(c){
            v->a[v->n++]=(L)c;
            c>>=32;
        }
        while(v->n>1 && v->a[v->n-1]==0) v->n--;
    }
}

static int cmp(U t,U r,U q,U k,const Big *b){
    Big a;
    a.a[0]=1; a.n=1;
    power(&a,t,r); power(&a,q,k);
    if(a.n!=b->n) return a.n>b->n?1:-1;
    for(unsigned j=a.n;j-->0;){
        if(a.a[j]!=b->a[j])return a.a[j]>b->a[j]?1:-1;
    }
    return 0;
}

static int enclose(U p,U q,U k,U r,It *out){
    if(p>=2147483648ULL || q==0 || q>=2147483648ULL ||
       !k || !r || k>50 || r>50) return 1;
    U l=0,h=4*S;
    Big b;
    b.a[0]=1; b.n=1;
    power(&b,S,r);power(&b,p,k);
    if(!p){*out=(It){0,0}; return 0;}
    int v=cmp(h,r,q,k,&b);
    if(v<0)return 2;
    if(!v){*out=(It){h,h};return 0;}
    while(h-l>1){
        U m=l+(h-l)/2;
        v=cmp(m,r,q,k,&b);
        if(!v){*out=(It){m,m};return 0;}
        if(v>0)h=m;else l=m;
    }
    *out=(It){l,h};return 0;
}
