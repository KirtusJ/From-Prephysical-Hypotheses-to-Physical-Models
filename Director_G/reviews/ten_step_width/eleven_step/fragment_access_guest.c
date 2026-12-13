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
static int amplitudes[2][256];

static void make_site(int endpoint, int encoded) {
    for (int i=0; i<2; i++)
        for (int r=0; r<256; r++) amplitudes[i][r]=0;
    for (int path=0; path<2048; path++) {
        int x=0, rail=1, tag=0, sign=1;
        for (int t=1; t<=11; t++) {
            int out_rail=(path>>(t-1))&1;
            if (!rail && !out_rail) sign=-sign;
            rail=out_rail;
            x+=rail?1:-1;
            int j=(x+t)/2, write=0;
            if (t<=2) write=t*(j&1);
            else if (t==3) write=(j==1 || j==2);
            else if (t<=9) write=(1<<(t-2))*(j&1);
            tag^=write;
        }
        if (encoded) tag^=((tag>>7)&1)<<2;
        if (x==endpoint) amplitudes[rail][tag]+=sign;
    }
}

static long determinant(long m[4][4], int rows, int cols) {
    if (!rows) return 1;
    int i=0;
    while (!(rows & (1<<i))) i++;
    long value=0, sign=1;
    for (int j=0; j<4; j++) if (cols & (1<<j)) {
        value+=sign*m[i][j]*determinant(m,rows^(1<<i),cols^(1<<j));
        sign=-sign;
    }
    return value;
}

static int negative_partial_transpose(int bit) {
    long pt[4][4];
    for (int i=0; i<4; i++) for (int j=0; j<4; j++) {
        long value=0;
        for (int r=0; r<256; r++) if (!(r & (1<<bit))) {
            value+=amplitudes[i/2][r|((j&1)<<bit)]*amplitudes[j/2][r|((i&1)<<bit)];
        }
        pt[i][j]=value;
    }
    int negative=0;
    for (int subset=1; subset<16; subset++)
        if (determinant(pt,subset,subset)<0) negative=1;
    return negative;
}

void render(void) {
    int original=0, encoded_count=0;
    for (int encoded=0; encoded<=1; encoded++) {
        for (int x=-11; x<=11; x+=2) {
            make_site(x,encoded);
            for (int b=0; b<8; b++) {
                int negative=negative_partial_transpose(b);
                if (encoded) encoded_count+=negative;
                else {
                    original+=negative;
                    if (negative != (b==7 && (x==-9 || x==-7 || x==-5 || x==5 || x==7 || x==9)))
                        syscall3(60,2,0,0);
                }
            }
        }
    }
    if (original!=6 || encoded_count!=0) syscall3(60,3,0,0);
    out("RECORD original 6 encoded 0 minors 1440 per encoding\n");
    syscall3(60,0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");