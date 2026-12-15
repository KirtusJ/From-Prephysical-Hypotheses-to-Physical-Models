/* Three spatial discretizations for the small-mass variational limit.
   The first two are samples. The last one solves a discrete variational
   problem. Use integers and sum all forward bonds including the exterior. */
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
static char line[2600];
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
    out("Q14B");out(line);used=0;
}


static I bump(int n,int x,int y,int z) {
    I v=n*n-x*x-y*y-z*z;
    return v>0?v:0;
}
static I beam(int n,I i) {
    if(i<1 || i>n)return 0;
    return i*(i+1)*(n+1-i)*(n+2-i);
}
static I second(int n,int i) {
    return beam(n,i-1)+beam(n,i+1)-2*beam(n,i);
}
static int experiment(void) {
    int bad=0;
    for(int n=1;n<=128;++n){
        if(n>32 && n%16)continue;
        I count=0,mass=0,energy=0;
        for(int x=-n;x<=n;++x)for(int y=-n;y<=n;++y){
            if(bump(n,x,y,0)>0)++count;
            for(int z=-n;z<=n;++z) {
                I a=bump(n,x,y,z);
                I u=bump(n,x+1,y,z)-a;
                I v=bump(n,x,y+1,z)-a;
                I w=bump(n,x,y,z+1)-a;
                energy+=u*u+v*v+w*w;
                mass+=a;
            }
        }
        I sum=0,norm=0;
        for(int j=0;j<=n+1;++j){
            I d=second(n,j);
            norm+=d*d;
            sum+=beam(n,j);
            if(j>0 && j<=n && second(n,j-1)+second(n,j+1)-2*d!=24)++bad;
        }
        if(energy<=0 || count<=0 || mass<=0 || sum<=0 || norm!=24*sum)++bad;
        put(n);put(count);put(mass);put(energy);put(sum);put(norm);
        flush();
    }
    if(bad){out("Q14B fail 1\n");return 1;}
    out("Q14B fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
