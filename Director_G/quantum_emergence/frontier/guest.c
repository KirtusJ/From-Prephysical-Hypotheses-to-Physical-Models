/* x86_64 native application entry point on the PCP-OS research disk. */
#include "depth.c"
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void emit(const char *s,int n){
    while(n>0){
        long r=transfer(1,1,s,n);
        if(r<=0 || r>n){halt(91);return;}
        n-=(int)r;s+=r;
    }
}
void check_all(void) {
    int e=run();
    transfer(60,e,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
