/* Q17.D. Dirichlet hat-function minors in log radius.
 * Each digit is signed. The highest nonzero digit gives the sign since
 * all lower digits together have smaller absolute value. */
typedef long long I;
enum { BASE=1000000000, WORDS=32 };
typedef struct { I digit[WORDS]; } Integer;
static int fault;

static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[192];
static int used;
static void append(const char *s){
    while(*s)line[used++]=*s++;
}
static void number(I x){
    char buf[22]; int k=0;
    line[used++]=' ';
    if(x<0){line[used++]='-';x=-x;}
    do{buf[k++]=(char)('0'+x%10);x/=10;}while(x);
    while(k)line[used++]=buf[--k];
}
static void flush(void){
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=transfer(1,1,line+i,used-i);
        if(n<=0){fault=1;break;}
        i+=(int)n;
    }
    used=0;
}

/* In this grid |k| < 5*10^8. Each accumulator fits in signed 64 bits.
 * Aliasing dst and either operand is safe. */
static void scale_add(Integer *dst,I k,const Integer *a,const Integer *b){
    I carry=0;
    for(int j=0;j<WORDS;j++){
        I t=carry+k*a->digit[j]+(b ? b->digit[j] : 0);
        dst->digit[j]=t%BASE;
        carry=t/BASE;
    }
    if(carry)fault=1;
}
static int sign(const Integer *x){
    for(int j=WORDS-1;j>=0;j--){
        if(x->digit[j])return x->digit[j]<0 ? -1 : 1;
    }
    return 0;
}
static int inertia(I width,I cells,I z){
    /* Matrix scaled by 24*100^2*cells*width. Start with D_-1=0, D_0=1. */
    I a=24*(10000-z*z)*cells*cells, b=z*z*width*width;
    I diag=2*a-4*b, off=-a-b;
    Integer data[3], *prev=&data[0], *curr=&data[1], *next=&data[2];
    for(int j=0;j<WORDS;j++){
        prev->digit[j]=0;
        curr->digit[j]=(j==0);
    }
    int last=1,s=1,neg=0;
    for(int j=1;j<cells;j++){
        scale_add(next,off,prev,0);
        scale_add(next,-off,next,0);
        scale_add(next,diag,curr,next);
        s=sign(next);
        if(s){neg+=(s!=last);last=s;}
        Integer *tmp=prev;prev=curr;curr=next;next=tmp;
    }
    return neg+(s==0 ? 32 : 0);
}
static void witness(void){
    /* Boole's rule on the polynomial before mollification.
     * Fields scaled by 800. Keep P and q_r separate in the raw form. */
    const int weights[5]={7,32,12,32,7};
    I form=0,energy2=0,original=0;
    for(I k=0;k<=4;k++){
        I f=50*k*(4-k), df=80*(2-k), dq=df+f/2, p=-4*dq/5;
        form+=weights[k]*(p*p+dq*dq+8*p*dq/5-f*f/4);
        energy2+=weights[k]*(p*p+df*df);
        original+=weights[k]*(p*p+df*df+8*p*df/5);
    }
    if(form>=0 || energy2<=0 || original<=0)fault=1;
    append("Q17D witness");number(90*800*800/5);number(form);number(energy2);number(original);
    flush();
}
void check_all(void){
    const char symbols[]="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz+-";
    for(int w=1;w<=17;w++)for(int n=2;n<=32;n*=2){
        int width=(w==17 ? 24 : w);
        append("Q17D grid"); number(width);number(n);append(" ");
        for(int z=0;z<100;z++)line[used++]=symbols[inertia(width,n,z)];
        flush();
    }
    witness();
    append(fault ? "Q17D fail 1" : "Q17D fail 0");flush();
    transfer(60,fault,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
