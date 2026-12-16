/* Q29.A. Spin(10) character restriction by positive root subtraction. */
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

/* D5 fundamentals e1, e12, e123, spin-, spin+. */
static void dimension(int i,int j,int k){
    int a[5],w[5];I num=1,den=1;
    FOR(p,5)a[p]=(p==i)+(p==j)+(p==k);
    FOR(p,5){
        w[p]=2*(4-p)+a[4]+(p==4?-a[3]:a[3]);
        for(int u=p;u<3;u++)w[p]+=2*a[u];
    }
    FOR(p,5)for(int q=p+1;q<5;q++){
        num*=(w[p]*w[p]-w[q]*w[q])/4;
        den*=(4-p)*(4-p)-(4-q)*(4-q);
    }
    send("Q29A 0");FOR(p,5)put(a[p]);put(num/den);send("\n");
    if(num%den||num<den)bad=1;
}
/* Constant-term coefficient of the SU(3) and SU(2) Weyl denominators. */
static int highest(int p,int q,int l){
    if(l!=0&&l!=2)return 0;
    int ok=(p==0&&q==0)-(p==2&&q==-1)-(p==-1&&q==2)
        +(p==3&&q==0)+(p==0&&q==3)-(p==2&&q==2);
    return l==2?-ok:ok;
}
static int stats[9];
static void weight(int w[5],int a,int b,int diag,int mult){
    int p=(w[0]-w[1])/2,q=(w[1]-w[2])/2;
    int l=(w[3]-w[4])/2,r=(w[3]+w[4])/2;
    int c=w[0]+w[1]+w[2],y=a*c+b*r;
    if(diag)l+=r;
    int z=mult*highest(p,q,l);
    int Q=mult*highest(p-1,q,l-1),Qc=mult*highest(p,q-1,l-1);
    stats[0]+=mult;stats[1]+=z;stats[2]+=c*z;stats[3]+=c*c*z;
    if(y==0){stats[4]+=z;stats[5]+=c*z;stats[6]+=c*c*z;}
    stats[7]+=Q-Qc;
    stats[8]+=(y==1?Q:0)-(y==-1?Qc:0);
}
static void branch(int rep,int a,int b,int diag){
    int w[5];FOR(i,9)stats[i]=0;
    if(rep==16||rep==-16){
        FOR(m,32){
            int parity=1;
            FOR(i,5){w[i]=(m>>i&1)?1:-1;parity*=w[i];}
            if(rep*parity<0)weight(w,a,b,diag,1);
        }
    }else{
        FOR(i,10){
            FOR(n,5)w[n]=0;
            int si=i%2?2:-2;w[i/2]=si;
            if(rep==10)weight(w,a,b,diag,1);
            else for(int j=i+(rep==45);j<10;j++){
                int sj=j%2?2:-2;
                w[j/2]+=sj;weight(w,a,b,diag,1);w[j/2]-=sj;
            }
        }
        if(rep==54){FOR(n,5)w[n]=0;weight(w,a,b,diag,-1);}
    }
    send("Q29A 1");put(rep);put(diag);put(a);put(b);
    FOR(j,9)put(stats[j]);
    send("\n");
    if(stats[0]!=(rep<0?-rep:rep)||stats[4]<0||stats[4]>stats[1])bad=1;
}
/* Root pairs killing a unit spinor, commuting with the adjoint, or both. */
static void compact(int flip,int slope){
    int t[5]={-2,-2,-2,slope,slope},s[5]={-1,-1,-1,-flip,-flip};
    int ds=4,dt=5,both=4,dot=0;
    FOR(i,5){
        dot+=s[i]*t[i];
        for(int j=i+1;j<5;j++)for(int k=-1;k<=1;k+=2){
            int spin=s[i]+k*s[j]==0,adj=t[i]+k*t[j]==0;
            ds+=2*spin;dt+=2*adj;both+=2*spin*adj;
        }
    }
    send("Q29A 2");put(flip);put(slope);put(dot/2);
    put(ds);put(dt);put(both);send("\n");
    if(ds!=24||dot%2||both>ds||both>dt)bad=1;
}
void check_all(void){
    FOR(i,5){
        dimension(i,-1,-1);
        for(int j=i;j<5;j++)dimension(i,j,-1);
    }
    dimension(0,0,0);
    static const int reps[5]={10,16,-16,45,54};
    FOR(i,5){
        int r=reps[i];
        branch(r,-1,3,0);branch(r,-1,-3,0);
        branch(r,-1,2,0);branch(r,-1,0,0);
        branch(r,0,1,0);branch(r,-1,0,1);
    }
    for(int f=-1;f<=1;f+=2)for(int b=-3;b<=3;b++)compact(f,b);
    send(bad?"Q29A fail 1\n":"Q29A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
