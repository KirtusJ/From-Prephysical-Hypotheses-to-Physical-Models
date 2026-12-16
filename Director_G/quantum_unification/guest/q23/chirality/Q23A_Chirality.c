/* Q23.A. Fock-space Clifford monomials, D5 dimensions, central quotients. */
typedef long long I;
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;while(s[n])n++;
    while(n){
        long k=call(1,1,s,n);if(k<=0){bad=1;return;}
        s+=k;n-=k;
    }
}
static void put(I x){
    char b[24];int i=23;b[i]=0;int neg=x<0;
    if(neg)x=-x;
    do{b[--i]='0'+x%10;x/=10;}while(x);
    if(neg)b[--i]='-';
    b[--i]=' ';send(b+i);
}
#define FOR(i,n) for(int i=0;i<(n);i++)

/* Bits 0..4 of a basis state are occupations. Bits 5..6 encode the
   phase as an exponent of i. The 11 Hermitian gammas square to one. */
static int parity(int x){
    int p=0;
    while(x){p^=x&1;x>>=1;}
    return p;
}
static int apply(int axis,int state){
    if(axis==10)return state^(parity(state&31)<<6);
    int bit=1<<(axis/2),odd=axis%2;
    int sign=parity(state&(bit-1))^(odd&&((state&bit)!=0));
    int ph=((state>>5)+odd+2*sign)%4;
    return (ph<<5)|((state&31)^bit);
}
static int flip(int state){
    int y=apply(10,state);
    for(int a=9;a>=1;a-=2)y=apply(a,y);
    return y;
}
static int volume(int state){
    for(int a=9;a>=0;a--)state=apply(a,state);
    return state;
}
static int torus(int state){
    int mask=0;
    FOR(r,5){
        int z=apply(2*r,apply(2*r+1,state));
        if((z&31)!=(state&31)||((z^state)&32)==0)bad=1;
        if((((z>>5)+4-(state>>5))%4)==3)mask|=1<<r;
    }
    return mask;
}
static void spin(int x){
    FOR(a,11)FOR(b,11){
        int ab=apply(a,apply(b,x)),ba=apply(b,apply(a,x));
        if(a==b?(ab!=x):(ab!=(ba^64)))bad=1;
        if(a<10&&b<10&&a!=b){
            int y=apply(a,apply(10,apply(b,apply(10,x))));
            if(y!=(ab^64))bad=1;
        }
    }
    int y=flip(x),h=volume(x);
    if(flip(y)!=(x^64)||volume(h)!=(x^64))bad=1;
    FOR(a,11){
        int neg=(a%2||a==10)?64:0;
        if(flip(apply(a,x))!=(apply(a,y)^neg))bad=1;
    }
    send("Q23A");put(0);put(x);put(torus(x));put(y&31);put(y>>5);
    put(torus(y));put(h>>5);put(volume(y)>>5);send("\n");
}

/* Twice the coordinates in the orthonormal root space. */
static void dimension(int id,int x,int y,int z){
    int a[5];
    FOR(i,5)a[i]=(x==i)+(y==i)+z*(i==4);
    I q[5],rho[5],num=1,den=1;
    FOR(i,5){
        rho[i]=2*(4-i);
        q[i]=rho[i]+a[4]+(i==4?-a[3]:a[3]);
        for(int k=i;k<3;k++)q[i]+=2*a[k];
    }
    FOR(i,5)for(int j=i+1;j<5;j++){
        num*=q[i]*q[i]-q[j]*q[j];
        den*=rho[i]*rho[i]-rho[j]*rho[j];
    }
    if(num<=0||den<=0||num%den)bad=1;
    send("Q23A");put(1);put(id);
    FOR(i,5)put(a[i]);
    put(num/den);send("\n");
}
/* Centre elements (a,b) represented by a+2b, of orders 2 and 4. */
static int add(int i,int j){
    return ((i^j)&1)|(((i&6)+(j&6))&6);
}
static int subgroup(int mask){
    FOR(i,8)if(mask&(1<<i))FOR(j,8)if(mask&(1<<j))
        if(!(mask&(1<<add(i,j))))return 0;
    return 1;
}
static int descends(int mask,int r){
    FOR(i,8)if(mask&(1<<i)){
        int phase=2*(r-1)*(i&1)+r*(i>>1);
        if(phase%4)return 0;
    }
    return 1;
}
static void quotients(void){
    int count=0;
    for(int mask=1;mask<256;mask+=2)if(subgroup(mask)){
        int p=descends(mask,1),b=descends(mask,2),d=descends(mask,4);
        int spin=(mask&32)==0,size=0;
        FOR(i,8)size+=(mask>>i)&1;
        if((p||b||d)!=spin)bad=1;
        send("Q23A");put(2);put(count++);put(mask);put(size);
        put(spin);put(p);put(b);put(d);send("\n");
    }
    if(count!=8)bad=1;
}
void check_all(void){
    FOR(x,32)spin(x);
    int id=0;
    for(int i=-1;i<5;i++)for(int j=i;j<5;j++)dimension(id++,i,j,0);
    dimension(id,-1,-1,4);
    quotients();
    send(bad?"Q23A fail 1\n":"Q23A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
