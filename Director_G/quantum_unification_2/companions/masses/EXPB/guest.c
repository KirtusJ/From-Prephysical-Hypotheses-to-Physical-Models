static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void serial(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}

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
    serial("EXPB");serial(line);used=0;
}


#include "bounds.c"
#include "cases.h"
static int experiment(void){
    It pi=wholepi();
    put(0);put(pi.lo);put(pi.hi);flush();
    for(unsigned i=0;i<sizeof cases/sizeof cases[0];i++){
        U p=cases[i][0],q=cases[i][1];
        int n=0;
        It out={0,0};
        int status=bounds(p,q,&out,&n);
        if((U)status!=cases[i][2]) return 9;
        put(i+1);put(p);put(q);put(status);put(out.lo);put(out.hi);put(n);flush();
    }
    return 0;
}
void check_all(void) {
    int e=experiment();
    serial(e?"EXPB fail 1\n":"EXPB fail 0\n");
    transfer(60,e,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
