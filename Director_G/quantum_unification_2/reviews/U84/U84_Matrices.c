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


/* U84. Two-loop gauge comparison by Claude Fable 5.2.
   Director Codex added the PCP-OS ABI and row-label adapter.
   The complete comparison cone here uses just four generators. */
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
    out("U84 ");out(heading);out(line);used=0;
}




static I T3d[4]={1,3,6,8},T3t[4]={0,1,5,6},T3r[4]={0,1,2,0},K3[4]={0,80,200,180};
static I T2t[5]={0,0,1,4,10};
#define MT 320
static I tc[MT],tn[MT],ty[MT],tw[MT],tz[MT],B1[MT],B2[MT],B3[MT],TM[MT+1][9],nt;
static I CM[4][9],CB[4],bad;
static I gm[9],sm[9],cmb[9],GX[9]={2280,1080,5280,360,29400,7200,660,2700,45600};
static I ncmb,nstr,nweak,best;
static void chk(I c){if(!c)bad++;}
static I ab(I x){return x<0?-x:x;}
/* add w Weyl copies of (c,n,y=6Y) to the 1800-scaled two-loop matrix m */
static void um(I c,I n,I y,I w,I*m){
  I d3=T3d[c],A1=y*y*d3*n,A2=30*T2t[n]*d3,A3=30*T3t[c]*n;
  I k1=y*y,k2=15*(n*n-1),k3=K3[c];
  m[0]+=w*A1*k1;m[1]+=w*A1*k2;m[2]+=w*A1*k3;
  m[3]+=w*A2*k1;m[4]+=w*(A2*k2+200*A2);m[5]+=w*A2*k3;
  m[6]+=w*A3*k1;m[7]+=w*A3*k2;m[8]+=w*(A3*k3+300*A3);
}
static I wv(I*m,I j){return 115*m[j]-333*m[3+j]+218*m[6+j];}
static I idx(I c,I n,I y){for(I i=0;i<nt;i++)if(tc[i]==c&&tn[i]==n&&ty[i]==y)return i;bad++;return 0;}
/* compare set (B,m) against all complete combinations with the same B */
static void match(I B,I*m){
  I a,b,c,d,r,q,e,s,w;
  ncmb=nstr=nweak=0;best=-1;
  for(d=0;600*d<=B;d++)for(c=0;600*d+840*c<=B;c++)for(b=0;600*d+840*c+360*b<=B;b++){
    r=B-600*d-840*c-360*b;if(r%120)continue;a=r/120;ncmb++;
    for(q=0;q<9;q++)cmb[q]=a*CM[0][q]+b*CM[1][q]+c*CM[2][q]+d*CM[3][q];
    s=1;for(q=0;q<9;q++)if(cmb[q]!=m[q])s=0;
    e=0;for(q=0;q<3;q++)e+=ab(wv(m,q)-wv(cmb,q));
    w=(e==0);nstr+=s;nweak+=w;
    if(best<0||e<best)best=e;
  }
}
static int experiment(void){
  I c,n,y,i,j,k,q;
  /* calibration: one SM generation */
  for(q=0;q<9;q++)gm[q]=0;
  um(1,2,1,1,gm);um(1,1,-4,1,gm);um(1,1,2,1,gm);um(0,2,-3,1,gm);um(0,1,6,1,gm);
  heading="gen";for(q=0;q<9;q++){put(gm[q]);chk(gm[q]==GX[q]);}flush();
  /* unit types, identical to U83 */
  nt=0;
  for(c=0;c<4;c++)for(n=1;n<=4;n++)for(y=-12;y<=12;y++){
    I re=(c==0||c==3),w,d3=T3d[c];
    if(re&&y<0)continue;
    if(c==0&&n==1&&y==0)continue;
    w=(re&&y==0&&(n&1))?1:2;
    tc[nt]=c;tn[nt]=n;ty[nt]=y;tw[nt]=w;
    tz[nt]=((y-4*T3r[c]-3*(n%2==0))%6==0);
    B1[nt]=w*2*y*y*d3*n;B2[nt]=w*60*T2t[n]*d3;B3[nt]=w*60*T3t[c]*n;
    for(q=0;q<9;q++)TM[nt][q]=0;
    um(c,n,y,w,TM[nt]);nt++;
  }
  tz[nt]=1;B1[nt]=B2[nt]=B3[nt]=0;for(q=0;q<9;q++)TM[nt][q]=0;
  chk(nt==303);
  {
    I f5a=idx(0,2,3),f5b=idx(1,1,-2);
    I ta=idx(0,1,6),tb=idx(1,1,4),tq=idx(1,2,1);
    I fa=idx(0,3,6),fb=idx(2,1,-4);
    I aa=idx(0,3,0),ag=idx(3,1,0),a5=idx(1,2,-5);
    I nsol=0,nzs=0,zw=0,zs=0,aw=0,as=0,cs=0;unsigned long long h=0;
    for(q=0;q<9;q++){
      CM[0][q]=TM[f5a][q]+TM[f5b][q];
      CM[1][q]=TM[ta][q]+TM[tb][q]+TM[tq][q];
      CM[2][q]=TM[fa][q]+TM[tq][q]+TM[fb][q];
      CM[3][q]=TM[aa][q]+TM[a5][q]+TM[ag][q];
    }
    CB[0]=B1[f5a]+B1[f5b];CB[1]=B1[ta]+B1[tb]+B1[tq];
    CB[2]=B1[fa]+B1[tq]+B1[fb];CB[3]=B1[aa]+B1[a5]+B1[ag];
    chk(CB[0]==120&&CB[1]==360&&CB[2]==840&&CB[3]==600);
    for(i=0;i<4;i++){heading="mat";put(CB[i]);for(q=0;q<9;q++)put(CM[i][q]);
      for(q=0;q<3;q++)put(wv(CM[i],q));flush();}
    for(i=0;i<nt;i++)for(j=i;j<=nt;j++)for(k=j;k<=nt;k++){
      I s1=B1[i]+B1[j]+B1[k],s2=B2[i]+B2[j]+B2[k],s3=B3[i]+B3[j]+B3[k],z,cm;
      if(s1!=s2||s2!=s3)continue;
      z=tz[i]&&tz[j]&&tz[k];nsol++;nzs+=z;
      h=h*1000003ULL+(unsigned long long)((i*400+j)*400+k);
      cm=(i==f5a&&j==f5b&&k==nt)||(i==ta&&j==tb&&k==tq)||
         (i==fa&&j==tq&&k==fb)||(i==aa&&j==a5&&k==ag);
      for(q=0;q<9;q++)sm[q]=TM[i][q]+TM[j][q]+TM[k][q];
      match(s1,sm);
      if(cm){cs+=(nstr>0);}
      else{aw+=(nweak>0);as+=(nstr>0);if(z){zw+=(nweak>0);zs+=(nstr>0);}}
      if(z){heading="z";put(s1);put(cm);for(q=0;q<3;q++)put(wv(sm,q));
        put(ncmb);put(nstr);put(nweak);put(best);flush();}
    }
    heading="count";put(nsol);put(nzs);put(zw);put(zs);put(aw);put(as);put(cs);
    put((I)(h&0x3fffffffULL));flush();
    chk(nsol==197&&nzs==13&&cs==4&&(I)(h&0x3fffffffULL)==28659911);
  }
  if(bad){out("U84 fail 1\n");return 1;}
  out("U84 fail 0\n");return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
