/* Directional Wick half-squares. Enumerate connected contraction
   cycles and paths on labelled sites, optionally doubling one site.
   Print twice every cumulant. All signed accumulators fit in 64 bits.
   n<=7, |C|<=3, |A|<=11, species<=3. Even the loose bound
   7! * (3*3^7 + 11*3^6) is below 10^8. */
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


typedef long long I;
static int C[6][6],A[6][6],species,labels[7],perm[7],size,fail;
static I total,leaves;
static char line[180];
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
    out("Q13");out(line);used=0;
}
static void setup(int mode){
    int edge[]={2,-1,3,1,-2};
    int diagonal[]={1,-1,1,1,-1,-1};
    species=mode>=8?2:mode>=6?1:mode>=4?3:mode>=2?2:1;
    for(int i=0;i<6;++i)for(int j=0;j<6;++j){
        int a=i<j?i:j,b=i<j?j:i;
        int link=b==a+1?edge[a]:0;
        int sign=1-2*(mode%2);
        int u=i==0?1:i==5?2*sign:0,v=j==0?1:j==5?2*sign:0;
        int gram=u*v;
        if(mode>=8){
            link=(a==0&&b==1)?(2-sign):0;
            gram=(i==0?1:i==1?2*sign:0)*(j==0?1:j==1?2*sign:0);
        } else if(mode>=6){
            if(a==2&&b==3)link=0;
        } else if(mode>=4){
            link=i==j?0:((i+1)*(j+1)+i+j)%7-3;
            gram=(i%3-1)*(j%3-1)+(i-3)*(j-3)+1;
            if(mode==5){
                link*=diagonal[i]*diagonal[j];
                gram*=diagonal[i]*diagonal[j];
            }
        } else if(mode>=2){
            if(a==0&&b==5)link=sign;
            gram=0;
        }
        C[i][j]=link;A[i][j]=gram;
    }
}
static void visit(int step,int mask,I x){
    if(step==size){
        int a=labels[perm[0]],b=labels[perm[step-1]];
        total+=x*A[a][b];
        if(perm[0]==0)total+=x*C[a][b]*species;
        ++leaves;
        return;
    }
    for(int j=0;j<size;++j)if(!(mask&(1<<j))){
        perm[step]=j;
        visit(step+1,mask|(1<<j),step?x*C[labels[perm[step-1]]][labels[j]]:x);
    }
}
static int experiment(void){
    int rows=0,values=0;
    for(int mode=0;mode<10;++mode){
        setup(mode);
        for(int bits=1;bits<64;++bits){
            int n=0;
            for(int i=0;i<6;++i)if(bits&(1<<i))labels[n++]=i;
            if(n<2)continue;
            put(mode);put(bits);
            for(int k=-1;k<n;++k){
                if(k>=0)labels[n]=labels[k];
                size=n+(k>=0);
                total=0;visit(0,0,1);
                if(total%2 && k>=0)++fail;
                if(bits==63 && k<0 && mode<4 && total!=48*(1-2*(mode%2)))++fail;
                if(bits==3 && k<0 && mode>=8 && total!=6)++fail;
                put(total);
                ++values;
            }
            flush();++rows;
        }
    }
    put(rows);put(values);put(leaves);flush();
    if(fail)out("Q13 fail 1\n");else out("Q13 fail 0\n");
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
