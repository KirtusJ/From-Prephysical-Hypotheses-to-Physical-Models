/* PCP-OS x86-64. A one-peer ARP + IPv4 + UDP application over /dev/ethernet.
   No API key, DNS, gateway, command parser, or code loading. The outer QEMU
   stream is reliable. One request, sequential acknowledgements, no retries. */
typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;
#include "task.h"
enum { MTU=1514, PART=1024, LIMIT=32768, GPORT=49166, PPORT=49167 };
static const u8 local[6]={2,0,0,0,0,1}, peer[6]={2,0,0,0,0,2};
static const u8 myip[4]={10,72,0,2}, server[4]={10,72,0,1};
static const u8 ident[4]={'P','G','M','1'};
static u8 tx[MTU], rx[MTU], answer[LIMIT];
static int net;
static u16 sequence;
static long call(long n,long a,const void *b,long c) {
    long result;
    __asm__ volatile("syscall":"=a"(result):"a"(n),"D"(a),"S"(b),"d"(c):"rcx","r11","memory");
    return result;
}
static void say(const char *s) {
    int n=0;
    while(s[n]) n++;
    while(n) {
        long k=call(1,1,s,n);
        if(k<=0 || k>n) return;
        s+=k; n-=k;
    }
}
static __attribute__((noreturn)) void exit_app(int status) {
    call(60,status,0,0);
    for(;;) __asm__ volatile("pause");
}
static void check(int ok,const char *message) {
    if(!ok) {say(message);exit_app(1);}
}
static void put16(u8 *p,u16 n) {p[0]=n>>8;p[1]=n;}
static void put32(u8 *p,u32 n) {put16(p,n>>16);put16(p+2,n);}
static u32 get16(const u8 *p) {return ((u32)p[0]<<8)|p[1];}
static u32 get32(const u8 *p) {return (get16(p)<<16)|get16(p+2);}
static int eq(const u8 *a,const u8 *b,u32 n) {while(n--) if(*a++!=*b++) return 0;return 1;}
static void copy(u8 *d,const u8 *s,u32 n) {while(n--) *d++=*s++;}
static void fill(u8 *p,u8 v,u32 n) {while(n--) *p++=v;}
static u32 sum(const u8 *p,u32 len) {
    u32 z=0;
    while(len>=2){z+=get16(p);len-=2;p+=2;}
    return z+(len? (u32)p[0]<<8:0);
}
static u16 fold(u32 z) {
    while(z>>16) z=(z&65535)+(z>>16);
    return (u16)~z;
}
static u16 udp_check(const u8 *p,u32 length) {
    return fold(sum(p+12,8)+17+length+sum(p+20,length));
}
static u32 crc(const u8 *p,u32 n) {
    u32 c=~0u;
    while(n--){
        c^=*p++;
        for(int j=0;j<8;j++) c=(c>>1)^(0xedb88320u & (0u-(c&1)));
    }
    return ~c;
}
static void send(u32 n) {
    check(n<=MTU && call(1,net,tx,n)==(long)n,"GUEST TX FAILED\n");
}
static int receive(void) {
    const long pause_time[2]={0,2000000};
    for(u32 i=0;i<270000;i++) {
        long n=call(0,net,rx,MTU);
        if(n==-11){call(35,(long)pause_time,0,0);continue;}
        check(n>=14 && n<=MTU,"GUEST RX FAILED\n");
        return (int)n;
    }
    say("GUEST TIMEOUT\n");
    exit_app(1);
}
static void arp(void) {
    fill(tx,0,60);fill(tx,255,6);copy(tx+6,local,6);
    put16(tx+12,0x806); put16(tx+14,1); put16(tx+16,0x800);
    tx[18]=6; tx[19]=4; put16(tx+20,1); copy(tx+22,local,6);
    copy(tx+28,myip,4); copy(tx+38,server,4);
    send(60);
    int size=receive();
    check(size>=42 && eq(rx,local,6) && eq(rx+6,peer,6) && eq(rx+12,tx+12,8) &&
          get16(rx+20)==2 && eq(rx+22,peer,6) && eq(rx+28,server,4) && eq(rx+32,local,6) &&
          eq(rx+38,myip,4),"GUEST ARP REJECTED\n");
    say("GUEST ARP OK\n");
}
static void packet(u8 op,u16 pos,u16 total,u32 checksum,const u8 *data,u16 size) {
    check(size<=PART,"GUEST EXCESS\n");
    u8 *ip=tx+14,*u=ip+20,*b=u+8;
    copy(tx,peer,6);copy(tx+6,local,6);put16(tx+12,0x800);
    ip[0]=0x45;ip[1]=0;put16(ip+2,60+size);put16(ip+4,++sequence);
    put16(ip+6,0x4000);ip[8]=64;ip[9]=17;put16(ip+10,0);
    copy(ip+12,myip,4);copy(ip+16,server,4);
    put16(ip+10,fold(sum(ip,20)));
    put16(u,GPORT);put16(u+2,PPORT);put16(u+4,40+size);put16(u+6,0);
    copy(b,ident,4);copy(b+4,nonce,16);b[20]=op;b[21]=0;
    put16(b+22,pos);put16(b+24,total);put16(b+26,size);put32(b+28,checksum);
    if(size) copy(b+32,data,size);
    u16 c=udp_check(ip,40+size);
    put16(u+6,c?c:65535);
    send(74+size);
}
static const u8 *expect(u8 op,u32 pos) {
    u32 n=receive();
    const u8 *ip=rx+14,*u=ip+20,*b=u+8;
    check(n>=74 && n<=74+PART && eq(rx,local,6) && eq(rx+6,peer,6) && get16(rx+12)==0x800 &&
          ip[0]==0x45 && get16(ip+2)==n-14 && (get16(ip+6)&0xbfff)==0 && ip[8] && ip[9]==17 &&
          eq(ip+12,server,4) && eq(ip+16,myip,4) && fold(sum(ip,20))==0 &&
          get16(u)==PPORT && get16(u+2)==GPORT && get16(u+4)==n-34 && get16(u+6) &&
          udp_check(ip,n-34)==0,"GUEST UDP REJECTED\n");
    check(eq(b,ident,4) && eq(b+4,nonce,16) && b[20]==op && !b[21] &&
          get16(b+22)==pos && get16(b+26)==n-74,"GUEST SESSION REJECTED\n");
    return b;
}
static void push(u8 op,const u8 *s,u32 n) {
    u32 c=crc(s,n);
    for(u32 off=0;off<n;) {
        u16 m=n-off>PART?PART:(u16)(n-off);
        packet(op,off,n,c,s+off,m);
        off+=m;
        const u8 *ack=expect(op+1,off);
        check(get16(ack+24)==n && get16(ack+26)==0 && get32(ack+28)==c,"GUEST ACK REJECTED\n");
    }
}
static u32 pull(void) {
    u32 n=0,c=0,off=0;
    do {
        const u8 *b=expect(3,off);
        if(!off){n=get16(b+24);c=get32(b+28);}
        u32 m=get16(b+26);
        check(n && n<=LIMIT && n==get16(b+24) && get32(b+28)==c &&
              m && m<=n-off && (m==PART || m==n-off),"GUEST LENGTH REJECTED\n");
        copy(answer+off,b+32,m);off+=m;
        if(off==n) check(crc(answer,n)==c,"GUEST CRC REJECTED\n");
        packet(4,off,n,c,0,0);
    } while(off<n);
    return n;
}
void run(void) {
    net=call(2,(long)"/dev/ethernet",(const void *)2,0);
    if(net<0){say("GUEST NO ETHERNET GRANT\n");exit_app(3);}
    say("GUEST ETHERNET OPEN\n");
    arp();
    push(1,question,sizeof question);
    say("GUEST REQUEST ACKNOWLEDGED\n");
    u32 n=pull();
    say("GUEST RESPONSE VALIDATED\n");
    /* Readback proves the response actually traversed the guest's receive path. */
    push(5,answer,n);
    say("GUEST VERIFIED ETHERNET ROUND TRIP\n");
    exit_app(0);
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call run\n ud2\n");
