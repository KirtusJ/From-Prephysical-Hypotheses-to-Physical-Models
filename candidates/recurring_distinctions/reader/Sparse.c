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
typedef unsigned long long Word;
static const unsigned state[8]={0,1,2,5,3,7,6,4};
static const unsigned bit[8]={1,0,1,1,0,1,0,0};
static unsigned bad;
static unsigned step(unsigned m,unsigned q,unsigned u){
    return ((2*q+u)&7) ^ ((((m>>q)&1)*(u^bit[q]))<<2);
}

// Compute phase and error support without storing a full 512-bit word.
static Word sig[255];
static unsigned f[3];
static unsigned parityProbe(unsigned p){
    unsigned q=state[p],r=q,mask=(p&1)?1:128;
    for(unsigned j=0;j<72;j++){
        unsigned b=bit[state[(p+j)&7]]^(j%18==0);
        q=step(0,q,b);
        r=step(mask,r,b);
        if(q!=r)return 0;
    }
    return q==state[p];
}
static void field(unsigned x){out(" ");number(x);}
void test(void){
    unsigned last=0,pairs=0,exceptions=0;
    for(unsigned m=0;m<255;m++){
        Word expected=0;
        for(unsigned initial=0;initial<8;initial++){
            unsigned q=initial,first=512;
            Word observed=0;
            for(unsigned i=0;i<512;i++){
                unsigned flip=(i==14 || i==25 || i==36 || i==47 || i==58);
                q=step(m,q,bit[state[i&7]]^flip);
                if(i>=9 && i<14 && q!=state[(i+1)&7])bad++;
                if(i>=14 && (q>>2)!=(state[(i+1)&7]>>2)){
                    if(first==512)first=i;
                    if(i>67){bad++;break;}
                    observed|=1ULL<<(i-14);
                    if(last<i)last=i;
                }
            }
            if(first>16 || q!=0)bad++;
            else if(!initial){f[first-14]++;expected=observed;}
            if(observed!=expected)bad++;
        }
        for(unsigned j=0;j<m;j++){
            pairs++;
            if(sig[j]==expected)bad++;
        }
        sig[m]=expected;
    }
    for(unsigned i=0;i<8;i++)exceptions+=parityProbe(i);
    out("SPARSE");field(f[0]);field(f[1]);field(f[2]);field(last);
    field(pairs);field(exceptions);field(bad);out("\n");
    syscall3(60,bad!=0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
