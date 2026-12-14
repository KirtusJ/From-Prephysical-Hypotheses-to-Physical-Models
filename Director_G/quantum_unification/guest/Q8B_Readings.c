/* Q8.B. Finite integer controls downstream of the wave calculation.
   No field equation is evolved here. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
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

typedef unsigned long long U;
static int fail;
static void value(const char *key,U x){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+x%10);x/=10;}while(x);
    out("Q8B ");out(key);out(" ");out(buf+n);out("\n");
}
typedef long long I;

static U update(U code,I x) {return (code*257+(U)x)%1000000007;}
/* Compare uncentered jets at s=16 after division by the common weight at each j.
   h=r/100 and v=V/25600. Normalize the j-th moment by D^j. Both
   transverse readings vanish. Absolute entries stay below 2*10^14. */
static I jets[250][3];
static void fold(void){
    U count=0,cross=0,flat=0,code=0,left=0,saved=0;
    for(int j=21;j<=30;j++){
        for(int r=52;r<=76;r++){
            I v=1600*j-5*r;
            I *m=jets[count++];
            m[0]=v+5*r;
            m[1]=v*v+10*r*v+3200*r;
            m[2]=v*v*v+15*r*v*v+9600*r*v+15360000LL*r;
            for(int p=0;p<3;p++)code=update(code,m[p]);
            I sign=64-r;
            if(!sign)flat++;
            if(sign>0)left++;
        }
    }
    for(int i=0;i<250;i++)for(int j=0;j<i;j++){
        int hit=jets[i][0]==jets[j][0]&&jets[i][1]==jets[j][1];
        if(hit!=(i/25==j/25 && i%25+j%25==24))fail++;
        if(hit){
            cross++;
            if(jets[i][2]!=jets[j][2])saved++;
        }
    }
    if(count!=250||flat!=10||left!=120||cross!=120||saved!=cross)fail++;
    value("rows",count);value("singular",flat);value("left",left);
    value("pairs",cross);value("separated",saved);value("jet",code);
}
/* Distinct, sorted c=n/8 with n in 11..20. Scale moment d by 8^d.
   2k moments, k<=4. Maximum row entry <=8*20^7.
   The binomial control below uses the nodes 11..18 and total mass <=128. */
static I table[3360][8];
static int nodes[4],rows;
static U code;
static void build(int k,int at,int start){
    if(at<k){
        for(int i=start;i<=21-k+at;++i){
            nodes[at]=i;
            build(k,at+1,i+1);
        }
        return;
    }
    for(int mask=0;mask<(1<<k);mask++){
        if(rows>=3360){fail++;return;}
        I *m=table[rows++];
        for(int d=0;d<2*k;d++)m[d]=0;
        for(int j=0;j<k;j++){
            I w=1+((mask>>j)&1);
            for(int d=0;d<2*k;d++){m[d]+=w;w*=nodes[j];}
        }
        for(int d=0;d<2*k;d++)code=update(code,m[d]);
    }
}
static void timing(int k){
    rows=0;code=0;build(k,0,11);
    U duplicates=0,short_pairs=0;
    for(int i=0;i<rows;i++)for(int j=0;j<i;j++){
        int d=0;
        while(d<2*k&&table[i][d]==table[j][d])d++;
        if(d==2*k)duplicates++;
        if(d>=2*k-1)short_pairs++;
    }
    if(duplicates)fail++;
    I q[8];
    int n=2*k-1;
    for(int d=0;d<=n;d++)q[d]=0;
    I binomial=1,fact=1;
    for(int p=0;p<=n;p++){
        I w=p%2?binomial:-binomial;
        for(int d=0;d<=n;d++){q[d]+=w;w*=11+p;}
        binomial=binomial*(n-p)/(p+1);
        if(p)fact*=p;
    }
    for(int d=0;d<n;d++)if(q[d])fail++;
    if(q[n]!=fact)fail++;
    value("k",k);value("trains",rows);value("duplicates",duplicates);
    value("short",short_pairs);value("last",q[n]);value("moments",code);
}
static int experiment(void){
    fold();
    for(int k=1;k<=4;k++)timing(k);
    value("fail",(U)fail);return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
