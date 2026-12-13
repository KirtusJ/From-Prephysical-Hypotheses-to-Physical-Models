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
// From a naturally locked start, record which off-cycle transitions occur.
static unsigned seen(Word pulses,unsigned phase,unsigned m,unsigned requireReturn){
    unsigned q=state[phase], rows=0;
    for(unsigned i=0;i<64;i++){
        unsigned u=bit[state[(phase+i)&7]]^((pulses>>i)&1);
        if(u!=bit[q]) rows|=1u<<q;
        q=step(m,q,u);
    }
    if(requireReturn && q!=state[phase])bad++;
    return rows;
}
static unsigned ambiguous(Word pulses,unsigned phase){
    for(unsigned m=0;m<255;m++){
        unsigned rows=seen(pulses,phase,m,1);
        for(unsigned j=0;j<8;j++)if(!(rows&(1u<<j)) && (m^(1u<<j))<255)return 1;
    }
    return 0;
}
static unsigned counts[5],ties[5];
static void probe(Word pulses,unsigned last,unsigned size){
    for(unsigned s=0;s<8;s++){
        counts[size]++;
        ties[size]+=ambiguous(pulses,s);
    }
    if(size<4)for(unsigned i=last+1;i<=53;i++)probe(pulses|(1ULL<<i),i,size+1);
}
static void field(unsigned x){out(" ");number(x);}
void test(void){
    unsigned lock[11]={0},balance[11]={0};
    for(unsigned m=0;m<256;m++){
        unsigned worst=0,targets=0;
        for(unsigned i=0;i<8;i++){
            targets|=1u<<step(m,i,1-bit[i]);
            for(unsigned j=0;j<8;j++){
                unsigned q=j,t=0;
                while(q!=state[(i+t)&7] && t<57){
                    q=step(m,q,bit[state[(i+t)&7]]);t++;
                }
                if(t>worst)worst=t;
            }
        }
        if(worst==57)worst=0;
        if(worst>10){bad++;continue;}
        lock[worst]++;balance[worst]+=(targets==255);
    }
    for(unsigned i=0;i<=10;i++){
        out("LOCK");field(i);field(lock[i]);field(balance[i]);out("\n");
    }
    probe(1,0,1);
    for(unsigned k=1;k<=4;k++){
        out("SHORT");field(k);field(counts[k]);field(ties[k]);out("\n");
        if(ties[k]!=counts[k])bad++;
    }
    Word w=0;
    for(unsigned t=14;t<64;t+=11)w|=1ULL<<t;
    unsigned hits=0;
    for(unsigned m=0;m<255;m++)hits+=seen(w,0,m,0)==255;
    if(hits!=255)bad++;
    out("FIVE");field(hits);field(bad);out("\n");
    syscall3(60,bad!=0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
