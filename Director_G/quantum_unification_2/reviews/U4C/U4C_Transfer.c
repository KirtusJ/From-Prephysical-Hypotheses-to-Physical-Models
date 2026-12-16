/* U4C. Work on split fibres over prime fields. Compute the trace from
 * the full four-coordinate Jacobian, then independently filter the spin channels. */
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
static const int source[8]={5,2,4,7,4,1,2,2};
static int prime;
static I mod(I x){x%=prime;return x<0?x+prime:x;}
static I inv(I x){
    for(int i=1;i<prime;i++)if(mod(i*x)==1)return i;
    fail=1;return 0;
}
static I det3(I a[3][3]){
    I r=0;
    for(int i=0;i<3;i++){
        int j=(i+1)%3,k=(i+2)%3;
        r+=a[0][i]*(a[1][j]*a[2][k]-a[1][k]*a[2][j]);
    }
    return mod(r);
}
static I det4(I a[4][4]){
    I r=0,b[3][3];
    for(int i=0;i<4;i++){
        for(int j=1;j<4;j++){
            int n=0;
            for(int k=0;k<4;k++)if(k!=i)b[j-1][n++]=a[j][k];
        }
        r+=(i%2?-1:1)*a[0][i]*det3(b);
    }
    return mod(r);
}
static int rank3(I a[3][3]){
    if(det3(a))return 3;
    int nz=0;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        nz|=a[i][j]!=0;
        for(int k=0;k<i;k++)for(int l=0;l<j;l++)
            if(mod(a[i][j]*a[k][l]-a[i][l]*a[k][j]))return 2;
    }
    return nz;
}
/* Coordinate order y,x,w,z. d=-1 evaluates P, otherwise a partial. */
static I poly(int z,int d){
    I v[4]={z,2,-2,z},sum=0;
    int bit[4]={4,8,1,2};
    for(int m=0;m<16;m++){
        if(d>=0&&!(m&bit[d]))continue;
        I t=source[m<8?m:15-m];
        for(int i=0;i<4;i++)if(m&bit[i])
            t=mod(t*(i==d?2*v[i]:v[i]*v[i]));
        sum+=t;
    }
    return mod(sum);
}
static const int cases[][3]={{1,0,0},{1,1,0},{3,1,0},{1,98,53},{1,98,-53},{1,392,53}};
static const int xicoeff[4]={4,-4,1,-1},ten[4]={4,0,5,-3};
static int parity(int mask){
    int c=0;
    while(mask){c+=mask&1;mask>>=1;}
    return c%2;
}
static I vals[4][4][3],tr[4],wrong[4],outer[4][3];
static void point(int c,int k,I z){
    I s=cases[c][0],u=cases[c][1],v=cases[c][2];
    I h=mod(1+u*z+v*inv(z)),ih=inv(h);
    I py=poly(z,0),b=mod(py*inv(2*z)),sb=mod(s*b);
    I jac[4][4]={{poly(z,0),poly(z,1),poly(z,2),poly(z,3)},
                 {0,ih,0,0},{0,0,ih,0},{-sb,0,0,sb}};
    I j=det4(jac),weight=inv(j);
    append("U4C root");put(prime);put(c);put(z);
    put(b);put(h);put(j);put(weight);flush();
    for(int i=0;i<4;i++){
        I xi=mod(xicoeff[i]*inv(2));
        vals[k][i][0]=ih;
        vals[k][i][1]=mod(z*ih);
        vals[k][i][2]=mod(ih*s*z*z*(z-xi));
    }
    I q=mod(sb*ih);
    tr[k]=mod(weight*q);
    wrong[k]=mod(weight*q*ih*ih);
    for(int i=0;i<3;i++)outer[k][i]=mod(weight*q*q*ih*(i==0?1:i==1?z:z*z));
}
static void trace_cases(int c){
    int roots=0;
    for(int z=0;z<prime;z++)if(!poly(z,-1)){
        if(roots>=4){fail=1;return;}
        point(c,roots++,z);
    }
    if(roots!=4){fail=1;return;}
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        I a[3][3],bad[3][3];
        append("U4C family");put(prime);put(c);put(i);put(j);
        for(int l=0;l<3;l++)for(int m=0;m<3;m++){
            I x=0,y=0;
            for(int k=0;k<4;k++){
                I r=vals[k][i][l]*vals[k][j][m];
                x+=tr[k]*r;y+=wrong[k]*r;
            }
            a[l][m]=mod(x);bad[l][m]=mod(y);
            put(a[l][m]);
        }
        put(rank3(a));put(det3(a));put(det3(bad));put(ten[i^j]?rank3(a):0);flush();
    }
    for(int delta=0;delta<4;delta++){
        append("U4C outer");put(prime);put(c);put(delta);
        for(int d=0;d<3;d++){
            I t=0;
            for(int k=0;k<4;k++)t+=outer[k][d];
            t=mod(t);put(t);
            int mask=0;I checksum=0;
            for(int i=0;i<4;i++)for(int j=0;j<4;j++){
                I sum=0;
                for(int g=0;g<4;g++)sum+=parity(g&(i^j^delta))?-1:1;
                I e=mod(t*ten[i^delta]*ten[j^delta]*sum*inv(4));
                if(e)mask|=1<<(4*i+j);
                checksum+=e*(4*i+j+1);
            }
            put(mask);put(mod(checksum));
        }
        flush();
    }
}
/* Exponents in eighth roots for lifted quarter turns and half turns.
 * Characters use sign bit 2, swap bit 1. Delta(g)=1, delta(h)=0. */
static int identify(int delta,int a,int b){
    int g=delta==1?1:2,h=delta==1?2:delta==2?1:3;
    for(int k=0;k<4;k++)if((a+4*parity(k&g))%8==0&&(b+4*parity(k&h))%8==0)return k;
    fail=1;return 0;
}
static int sign_at(int m,int d){return (m>>d)&1?-1:1;}
static int family(int delta,int m){
    int phi=-1;
    for(int d=0;d<5;d++)phi+=sign_at(m,d);
    return identify(delta,phi,2*(sign_at(m,3)+sign_at(m,4)));
}
static void spin(int delta){
    int totals=0;
    for(int channel=0;channel<4;channel++){
        int pairs=0,vals=0,mask=0;
        for(int d=0;d<5;d++)for(int sg=-1;sg<=1;sg+=2){
            int eta=identify(delta,2*sg-2,d<3?0:4*sg);
            if(eta!=channel)continue;
            vals++;
            for(int m=0;m<32;m++)if(!parity(m))
            for(int n=0;n<32;n++)if(!parity(n)){
                int ok=1;
                for(int j=0;j<5;j++)if(sign_at(m,j)+sign_at(n,j)+(j==d?2*sg:0))ok=0;
                if(!ok)continue;
                int i=family(delta,m),k=family(delta,n);
                if((i^k^eta)!=delta)fail=1;
                mask|=1<<(4*i+k);pairs++;
            }
        }
        append("U4C spin");put(delta);put(channel);put(vals);put(pairs);
        put(mask);put(ten[delta^channel]);flush();totals+=pairs;
    }
    if(totals!=80)fail=1;
}
void check_all(void){
    for(int p=0;p<2;p++){
        prime=p?181:139;
        for(int c=0;c<6;c++)trace_cases(c);
    }
    for(int delta=1;delta<=3;delta++)spin(delta);
    append(fail?"U4C fail 1":"U4C fail 0");flush();
    transfer(60,fail,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
