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
    out("U4D");out(line);used=0;
}




/* U4D. Projection and simultaneous integer checks.
 * First nine cases represent the high Gram tail, up to swapping tied P,Q.
 * Last case has even sum of columns in the lattice and four tight caps.
 */
static const I cases[][7]={
  {2,2,50,-1,-5,-5,2238},
  {2,2,52,-1,-6,-4,2399},
  {2,2,62,-1,-6,-5,2882},
  {2,4,42,-2,-1,-8,2764},
  {2,4,52,-2,-1,-9,2218},
  {2,6,32,-3,4,-12,2200},
  {4,4,42,-3,-6,-3,2184},
  {4,6,26,-4,-2,-5,2524},
  {6,6,26,-5,-6,-1,2238},
  {2,6,42,-3,4,-13,2070}
};

static I determinant(I p,I q,I r,I a,I b,I c){
  return p*q*r+2*a*b*c-p*c*c-q*b*b-r*a*a;
}

static int possible(I p,I q,I r,I a,I b,I c){
  return p>=0 && q>=0 && r>=0 && p*q>=a*a && p*r>=b*b && q*r>=c*c &&
    determinant(p,q,r,a,b,c)>=0;
}

static I roots[40][3];

static int scan(int index){
  const I *G=cases[index];
  I p=G[0],q=G[1],r=G[2],a=G[3],b=G[4],c=G[5],U=G[6];
  I delta=determinant(p,q,r,a,b,c),m=p*q-a*a,A=q*b-a*c,B=p*c-a*b;
  int end=(index==9);
  if(m<=0 || a+b+c < -12 || (delta!=4 && delta!=6 && !(delta==0 && m==3))) return 1;
  if(!delta && (A%m || B%m)) return 1;
  I ct=0;
  /* 2G - z z^t positive semidefinite is necessary and sufficient
     for a projection of real norm <= sqrt(2). */
  for(I x=-3;x<=3;++x) for(I y=-3;y<=3;++y) for(I z=-11;z<=11;++z){
    if(!possible(2*p-x*x,2*q-y*y,2*r-z*z,2*a-x*y,2*b-x*z,2*c-y*z)) continue;
    if(ct>=40) return 1;
    roots[ct][0]=x;roots[ct][1]=y;roots[ct][2]=z;
    ++ct;
  }
  I count=0,even=0,equal=0,high=0,top=0,ptop=0,dtotal=0;
  /* Enumerate integral pairings with the first two columns, then solve
     for their coefficients with the last coefficient held fixed. */
  for(I k=delta?1:0;delta?delta*k*k<=m*U:k==0;++k)
  for(I s=-132;s<=132;++s) for(I t=-132;t<=132;++t){
    if(s+t>12+a || q*s*s-2*a*s*t+p*t*t+delta*k*k > m*U) continue;
    I i=q*s-a*t-A*k,j=p*t-a*s-B*k;
    if(i%m || j%m) continue;
    i/=m;j/=m;
    if(delta && (i<1 || j<1 || i>j+k || j>i+k || k>i+j)) continue;
    I u=b*i+c*j+r*k,d=s*i+t*j+u*k;
    if(d < (end?1922:2178) || d>U || s+u>12+b || t+u>12+c) continue;
    int par=delta?(i%2 && j%2 && k%2):!((i-1-A/m)%2 || (j-1-B/m)%2);
    int tight=(a+b+c==-12 && s+t==12+a && s+u==12+b && t+u==12+c);
    if(end && !(par && tight)) continue;
    if(p*i+a*j+b*k!=s || a*i+q*j+c*k!=t || d%2) return 1;
    ++count;even+=par;equal+=tight;dtotal+=d;
    for(I z=0;z<ct;++z){
      I v=roots[z][0]*i+roots[z][1]*j+roots[z][2]*k;
      if(v>top)top=v;
      if(par && v>ptop)ptop=v;
      if(v>=66){
        if(par || v>68 || (v==68 && tight)) return 1;
        ++high;
        put(2);put(index);put(v);put(i);put(j);put(k);put(d);
        put(roots[z][0]);put(roots[z][1]);put(roots[z][2]);flush();
      }
    }
  }
  put(1);put(index);
  for(int i=0;i<7;++i)put(G[i]);
  put(ct);put(count);put(even);put(equal);put(high);put(top);put(ptop);put(dtotal);flush();
  return 0;
}
static int experiment(void){
  for(int i=0;i<10;++i) if(scan(i)) {out("U4D fail 1\n");return 1;}
  out("U4D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
