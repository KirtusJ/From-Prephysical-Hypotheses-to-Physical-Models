/* Q26.B: tensor Cech contraction in every Laurent chamber. Then count
 * invariant central monomials, including the swap orientation. */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[960];
static int used;
static void append(const char *s){while(*s)line[used++]=*s++;}
static void put(I x){
    char buf[24];int i=0;
    line[used++]=' ';
    if(x<0){line[used++]='-';x=-x;}
    do{buf[i++]=(char)('0'+x%10);x/=10;}while(x);
    while(i)line[used++]=buf[--i];
}
static void flush(void){
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=transfer(1,1,line+i,used-i);
        if(n<=0){fail=1;break;}
        i+=(int)n;
    }
    used=0;
}
static const int pow3[4]={1,3,9,27};
static int allowed[4];
typedef int Vec[81];
static void clear(Vec x){for(int i=0;i<81;i++)x[i]=0;}
static int state(int n,int i){return (n/pow3[i])%3;}
static int valid(int n){
    for(int i=0;i<4;i++){
        int k=state(n,i);
        if(k!=2&&!(allowed[i]&(1<<k)))return 0;
    }
    return 1;
}
static void differential(int n,int coeff,Vec out,int graded){
    for(int i=0;i<4;i++){
        int k=state(n,i);
        if(k==2){if(graded)coeff=-coeff;}
        else out[n+(2-k)*pow3[i]]+=(k==1?coeff:-coeff);
    }
}
/* Sum of p_1 ... p_(i-1) h_i with Koszul signs. Local h(omega)
 * chooses y if allowed, otherwise -x. Projection p=1-dh-hd. */
static void contraction(int i,int n,int coeff,int sign,Vec h,Vec p){
    if(i==4){p[n]+=coeff;return;}
    int d=pow3[i],k=state(n,i),s=allowed[i];
    if(k==2){
        if(s&2)h[n-d]+=sign*coeff;
        else if(s&1)h[n-2*d]-=sign*coeff;
        else contraction(i+1,n,coeff,-sign,h,p);
    }else if(s==3&&k==0){
        contraction(i+1,n,coeff,sign,h,p);
        contraction(i+1,n+d,coeff,sign,h,p);
    }
}
static void cells(int lo){
    int size=0,nd=0,nh=0,np=0,bad=0,tr[5]={0};
    for(int hi=0;hi<16;hi++){
        int flags=lo+16*hi;
        for(int i=0;i<4;i++)allowed[i]=(flags>>(2*i))&3;
        for(int n=0;n<81;n++)if(valid(n)){
            Vec d,h,p,dd,hh,pp,dh,hd,unused,wrong,twice;
            clear(d);clear(h);clear(p);clear(dd);clear(hh);clear(pp);
            clear(dh);clear(hd);clear(unused);clear(wrong);clear(twice);
            size++;
            differential(n,1,d,1);differential(n,1,wrong,0);
            contraction(0,n,1,1,h,p);
            int degree=0;
            for(int i=0;i<4;i++)degree+=(state(n,i)==2);
            tr[degree]+=p[n];
            for(int j=0;j<81;j++){
                if(d[j]){
                    nd++;
                    differential(j,d[j],dd,1);
                    contraction(0,j,d[j],1,hd,unused);
                }
                if(h[j]){
                    nh++;
                    differential(j,h[j],dh,1);
                    contraction(0,j,h[j],1,hh,unused);
                }
                if(p[j]){
                    np++;
                    contraction(0,j,p[j],1,unused,pp);
                }
                if(wrong[j])differential(j,wrong[j],twice,0);
            }
            for(int j=0;j<81;j++){
                if(dd[j]||hh[j]||pp[j]!=p[j]||dh[j]+hd[j]+p[j]!=(j==n))fail=1;
                if(twice[j])bad++;
            }
        }
    }
    append("Q26B cells");put(lo);put(size);put(nd);put(nh);put(np);put(bad);
    for(int i=0;i<5;i++)put(tr[i]);
    flush();
}
static const int V[5][4]={
    {0,0,0,0},{-2,0,1,1},{0,-1,0,1},{1,0,1,-2},{1,1,-2,0}
};
static void weights(int type,int i,int j,int twist){
    int k[4],len[4],dim=1,q=0;
    append("Q26B coefficients");put(type);put(i);put(j);put(twist);
    for(int a=0;a<4;a++){
        int z=(type==5? (a==0?-2:a==1?-3:a==2?2:3):
               V[i][a]+(type==3?1:-1)*V[j][a]);
        k[a]=z-2*twist;
        put(k[a]);
        len[a]=k[a]>=0?k[a]+1:-1-k[a];
        dim*=len[a];q+=(k[a]<-1);
    }
    int invariant=0,even=0,fixed=0;
    for(int m=0;m<dim;m++){
        int x=m,t=0;
        for(int a=0;a<4;a++){
            int u=x%len[a];x/=len[a];
            t+=k[a]>=0?u:-1-u;
        }
        if(t%2)continue;
        even++;
        int w=dim-1-m;
        if(w==m)fixed++;
        if(m<w||(m==w&&!(q&1)))invariant++;
    }
    put(dim?q:-1);put(dim);put(even);put(fixed);put(invariant);flush();
}
void check_all(void){
    for(int a=0;a<16;a++)cells(a);
    for(int s=0;s<2;s++){
        weights(0,0,0,s);
        for(int i=1;i<=4;i++){
            weights(1,i,0,s);weights(2,0,i,s);
            for(int j=1;j<=4;j++){
                if(i<j)weights(3,i,j,s);
                weights(4,i,j,s);
            }
        }
        weights(5,0,0,s);
    }
    append(fail ? "Q26B fail 1":"Q26B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
