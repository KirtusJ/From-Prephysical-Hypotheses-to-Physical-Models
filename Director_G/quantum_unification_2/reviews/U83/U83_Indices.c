#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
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


/* U83. Gauge-index search designed and written by Claude Fable 5.2.
   Director Codex added the PCP-OS ABI and the row-label adapter.
   The four SU(5) comparisons are reference rows, modulo SM singlets.
   The loop itself does not prove that this list is exhaustive. */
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
static const char *heading;
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("U83 ");out(heading);out(line);used=0;
}




static I T3d[4]={1,3,6,8},T3t[4]={0,1,5,6},T3a[4]={0,1,7,0},T3r[4]={0,1,2,0};
static I T2t[5]={0,0,1,4,10};
#define MT 320
static I tc[MT],tn[MT],ty[MT],tw[MT],tz[MT],B1[MT],B2[MT],B3[MT],nt,nz;
static I b1,b2,b3,an[6],bad;
static void chk(I c){if(!c)bad++;}
static void clr(void){b1=b2=b3=0;for(I i=0;i<6;i++)an[i]=0;}
/* c: su3 index, cj: conjugate, n: su2 dim, y=6Y, kind 2=Weyl 1=complex scalar */
static void add(I c,I cj,I n,I y,I kind,I m){
  I d3=T3d[c],t3=T3t[c],a3=cj?-T3a[c]:T3a[c],t2=T2t[n];
  b1+=m*kind*y*y*d3*n;b2+=m*kind*30*t2*d3;b3+=m*kind*30*t3*n;
  if(kind==2){an[0]+=m*a3*n;an[1]+=m*t3*n*y;an[2]+=m*t2*d3*y;
    an[3]+=m*d3*n*y*y*y;an[4]+=m*d3*n*y;an[5]+=m*t2*d3;}
}
static void gen(I m,I k){add(1,0,2,1,k,m);add(1,1,1,-4,k,m);add(1,1,1,2,k,m);
  add(0,0,2,-3,k,m);add(0,0,1,6,k,m);}
static I acc(void){return b1==b2&&b2==b3&&!an[0]&&!an[1]&&!an[2]&&!an[3]&&!an[4]&&an[5]%2==0;}
static I idx(I c,I n,I y){for(I i=0;i<nt;i++)if(tc[i]==c&&tn[i]==n&&ty[i]==y)return i;bad++;return 0;}
static void show(I i){if(i<nt){put(T3d[tc[i]]);put(tn[i]);put(ty[i]);put(tw[i]);}}
static int experiment(void){
  I c,n,y,i,j,k;
  /* calibration */
  clr();gen(3,2);add(0,0,2,3,1,1);b2-=1320;b3-=1980;
  heading="cal";put(b1);put(b2);put(b3);chk(b1==738&&b2==-570&&b3==-1260);
  clr();gen(3,2);gen(3,1);add(0,0,2,3,2,1);add(0,0,2,-3,2,1);add(0,0,2,3,1,1);
  add(0,0,2,-3,1,1);add(3,0,1,0,2,1);add(0,0,3,0,2,1);b2-=1320;b3-=1980;
  put(b1);put(b2);put(b3);chk(b1==1188&&b2==180&&b3==-540);
  clr();add(1,1,1,2,2,1);add(1,0,1,-2,2,1);add(0,0,2,-3,2,1);add(0,0,2,3,2,1);
  put(b1);put(b2);put(b3);chk(b1==120&&acc());flush();
  clr();gen(1,2);heading="anom";for(i=0;i<6;i++)put(an[i]);chk(acc());flush();
  /* adverse controls */
  clr();add(1,0,2,1,2,1);add(1,1,2,-1,2,1);
  heading="ctl";put(b1);put(b2);put(b3);put(!acc());chk(b1==24&&b2==360&&b3==240&&!acc());
  clr();add(0,0,1,6,2,1);put(an[3]);put(!acc());chk(an[3]==216&&!acc());flush();
  /* unit types */
  nt=0;nz=0;
  for(c=0;c<4;c++)for(n=1;n<=4;n++)for(y=-12;y<=12;y++){
    I re=(c==0||c==3),w,d3=T3d[c];
    if(re&&y<0)continue;
    if(c==0&&n==1&&y==0)continue;
    w=(re&&y==0&&(n&1))?1:2;
    tc[nt]=c;tn[nt]=n;ty[nt]=y;tw[nt]=w;
    tz[nt]=((y-4*T3r[c]-3*(n%2==0))%6==0);nz+=tz[nt];
    B1[nt]=w*2*y*y*d3*n;B2[nt]=w*60*T2t[n]*d3;B3[nt]=w*60*T3t[c]*n;nt++;
  }
  tz[nt]=1;B1[nt]=B2[nt]=B3[nt]=0; /* null unit */
  heading="types";put(nt);put(nz);chk(nt==303);flush();
  {
    I N[4],Z[4],comp=0,shown=0;unsigned long long h=0;
    I f5a=idx(0,2,3),f5b=idx(1,1,-2);
    I ta=idx(0,1,6),tb=idx(1,1,4),tq=idx(1,2,1);
    I fa=idx(0,3,6),fb=idx(2,1,-4);
    I aa=idx(0,3,0),ab=idx(1,2,-5),ag=idx(3,1,0);
    for(i=0;i<4;i++){N[i]=0;Z[i]=0;}
    for(i=0;i<nt;i++)for(j=i;j<=nt;j++)for(k=j;k<=nt;k++){
      I s1=B1[i]+B1[j]+B1[k],s2=B2[i]+B2[j]+B2[k],s3=B3[i]+B3[j]+B3[k],sz,z,cm;
      if(s1!=s2||s2!=s3)continue;
      sz=1+(j<nt)+(k<nt);z=tz[i]&&tz[j]&&tz[k];
      N[sz]++;if(z)Z[sz]++;
      h=h*1000003ULL+(unsigned long long)((i*400+j)*400+k);
      cm=(i==f5a&&j==f5b&&k==nt)||(i==ta&&j==tb&&k==tq)||
         (i==fa&&j==tq&&k==fb)||(i==aa&&j==ab&&k==ag);
      comp+=cm;
      if(cm){heading="su5";put(s1);show(i);show(j);show(k);flush();}
      else if(z&&shown<24){shown++;heading="sol";put(s1);show(i);show(j);show(k);flush();}
    }
    heading="count";put(N[1]);put(N[2]);put(N[3]);put(Z[1]);put(Z[2]);put(Z[3]);
    put(comp);put((I)(h&0x3fffffffULL));chk(comp==4);flush();
  }
  if(bad){out("U83 fail 1\n");return 1;}
  out("U83 fail 0\n");return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
