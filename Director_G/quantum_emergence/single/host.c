/* Replay the scientific part of OriginA. The guest uses a packet transport.
 * This version supplies the same twelve cases explicitly without a guest.
 * See tables.py for the independent checker.
 */
typedef unsigned char u8;
enum { LIMIT=32768 };

static int error;
static void halt(int code){if(!error)error=code;}
enum {MAXN=40, MAXD=18, MAXJ=510, MAXOUT=31800};
static u8 output[LIMIT];
static int used, count, total, depth, tallest, nextRound;
static int topP,topQ,topGap,active[MAXD+1];
static void emit1(int c) {
    if(used>=MAXOUT){halt(62);return;}
    output[used++]=(u8)c;
}
static void msg(const char *s){while(*s)emit1(*s++);}
static void num(int n){if(n<0){halt(63);return;} if(n>=10)num(n/10); emit1('0'+n%10);}
static void col(int n){emit1(' ');num(n);}
static int start(char role,int lo,int hi){
    if(error)return 0;
    if(count>=MAXJ || depth>=MAXD){halt(64);return 0;}
    int id=++count;
    msg("+");num(id);col(active[depth]);col(depth);emit1(' ');emit1(role);
    col(lo);col(hi);emit1('\n');
    active[++depth]=id;if(tallest<depth)tallest=depth;
    return id;
}
static void finish(int id,int result){
    if(error)return;
    if(!depth || id!=active[depth]){halt(65);return;}
    depth--;emit1('-');num(id);col(result);emit1('\n');
}
/* Single-proposal module. Single clauses only in these finite experiments.
   Slots are names. Values on overlapping names must agree. An unrestricted
   source has no further restriction. Index order labels questions only. */
enum { MAXREPORT=132, MAXWIDTH=6 };
typedef struct { int len; int slot[MAXWIDTH],value[MAXWIDTH]; } Report;
static Report aa[MAXREPORT], bb[MAXREPORT];
static int size[7][7], slots, alphabet, widthA,widthB;
static void insert(Report *r,int s,int v,int bound){
    if(r->len>=bound||r->len>=MAXWIDTH||v<0||v>=alphabet){halt(11);return;}
    for(int h=0;h<r->len;h++)if(s==r->slot[h]){halt(12);return;}
    r->slot[r->len]=s;r->value[r->len++]=v;
}
static int clash(int a,int b){
    Report*x=&aa[a],*y=&bb[b];
    for(int i=0;i<x->len;i++)for(int j=0;j<y->len;j++)
        if(x->slot[i]==y->slot[j]&&x->value[i]!=y->value[j])return 1;
    return 0;
}
/* Three-value wildcard uses a middle run. Index intervals are disjoint.
   Removing its top slot reduces the row or column budget, or both. */
static void place(int startat,int a,int b){
    int n=size[a][b];if(error||!n)return;
    int id=start(alphabet==2?'B':'W',startat,startat+n-1);
    if(error)return;
    int u=slots++,k=startat+size[a][b-1],r=k;
    if(alphabet==3)r=k+1+size[a-1][b-1];
    if(startat+n>MAXREPORT||r+1+size[a-1][b]!=startat+n){halt(13);return;}
    for(int i=k;i<startat+n;i++)insert(aa+i,u,i<r?1:alphabet-1,widthA);
    for(int i=startat;i<=r;i++)insert(bb+i,u,i>k?1:0,widthB);
    place(startat,a,b-1);
    if(k!=r)place(k+1,a-1,b-1);
    place(r+1,a-1,b);
    finish(id,1);
}
static void report(char ch,int i,Report *a){
    emit1(ch);col(i);col(a->len);
    for(int j=0;j<a->len;j++){col(a->slot[j]);col(a->value[j]);}
    emit1('\n');
}
static int inspectrows(int left,int right,int n,int damaged){
    int id=start(damaged?'X':'V',left,right);
    if(error)return 0;
    int ok=1;
    if(right-left>14){
        int mid=(left+right)/2;
        ok=inspectrows(left,mid,n,damaged);
        if(ok)ok=inspectrows(mid+1,right,n,damaged);
    }else{
        for(int i=left;i<=right&&ok;i++)for(int j=0;j<n;j++){
            if(clash(i,j)!=(i>=j)){
                msg("DEFECT");col(i);col(j);col(i>=j);col(clash(i,j));emit1('\n');ok=0;break;
            }
        }
    }
    finish(id,ok);return ok;
}
static int construct(int a,int b,int alphabetSize){
    int id=start(alphabetSize==2?'C':'T',a,b);
    if(error)return 0;
    widthA=a;widthB=b;alphabet=alphabetSize;slots=0;
    for(int i=1;i<=a;i++)for(int j=1;j<=b;j++)
        size[i][j]=1+size[i-1][j]+size[i][j-1]+(alphabet==3?1+size[i-1][j-1]:0);
    int n=size[a][b];
    if(n<1||n>MAXREPORT){halt(14);return 0;}
    for(int i=0;i<n;i++){aa[i].len=0;bb[i].len=0;}
    place(0,a,b);
    if(error||!inspectrows(0,n-1,n,0)){halt(15);return 0;}
    /* Attack first-pivot match. Scratch change, failure, and retest. */
    int test=start('A',0,n-1);
    int p=size[a][b-1], old=aa[p].value[0];
    if(aa[p].len!=1||bb[p].len!=1||aa[p].slot[0]!=bb[p].slot[0]){halt(16);return 0;}
    aa[p].value[0]=bb[p].value[0];
    if(inspectrows(0,n-1,n,1)){halt(17);return 0;}
    aa[p].value[0]=old;
    if(!inspectrows(0,n-1,n,0)){halt(18);return 0;}
    msg("RESTORED");col(p);col(n*n);emit1('\n');
    finish(test,1);
    msg("MODEL");col(alphabet);col(n);col(slots);col(a);col(b);emit1('\n');
    for(int i=0;i<n;i++){report('a',i,&aa[i]);report('b',i,&bb[i]);}
    finish(id,1);
    return n;
}
/* Independent exact small case. Each row has a single literal. Every row
   must conflict with column zero, hence at most q different slots occur.
   Canonical order of first appearances of slots and of values per slot.
   An early agreement on a slot restricts all later choices of this column.
   No reference to the recursive construction. */
static int rowSlot[13],rowValue[13],distinct[7],counts[13],rejects[13],visits;
static int possible(int length,int m,int alphabetCap){
    for(int j=0;j<length;j++)for(int k=0;k<m;k++){
        int fixed=-1,needed=0,seen=0;
        for(int i=j;i<length;i++)if(rowSlot[i]==k){needed=1;seen|=1<<rowValue[i];}
        if(!needed)continue;
        for(int i=0;i<j;i++)if(rowSlot[i]==k){
            if(fixed>=0&&fixed!=rowValue[i])return 0;
            fixed=rowValue[i];
        }
        if(fixed>=0){ if((seen>>fixed)&1)return 0; }
        else if(alphabetCap==2&&seen==3)return 0;
    }
    return 1;
}
static void extend_row(int depth0,int m,int quota,int bound,int cap){
    if(error||depth0>=bound)return;
    for(int slot=0;slot<=m&&slot<quota;slot++){
        int sz=distinct[slot],m2=m+(slot==m);
        for(int v=0;v<=sz&&(!cap||v<cap);v++){
            if(++visits>6000000){halt(19);return;}
            rowSlot[depth0]=slot;rowValue[depth0]=v;
            if(possible(depth0+1,m2,cap)){
                counts[depth0+1]++;
                distinct[slot]=sz+(v==sz);
                extend_row(depth0+1,m2,quota,bound,cap);
                distinct[slot]=sz;
            }else rejects[depth0+1]++;
            if(error)return;
        }
    }
}
static int census(int b,int cap){
    int id=start('I',b,cap);
    if(error)return 0;
    for(int i=0;i<7;i++)distinct[i]=0;
    for(int i=0;i<13;i++)counts[i]=rejects[i]=0;
    visits=0;
    /* One side has width one. Try one more than the best construction.
       Zero names an unrestricted supply of values. */
    int last=size[1][b]+1;
    if(last>12){halt(20);return 0;}
    extend_row(0,0,b,last,cap);
    for(int i=1;i<=last&&!error;i++){
        msg("EXHAUST");col(cap);col(b);col(i);col(counts[i]);col(rejects[i]);emit1('\n');
    }
    if(!counts[last-1])halt(21);
    finish(id,1);
    return counts[last]>0;
}
static int survey(int a,int b){
    int r=start('D',a,b);
    if(error)return 0;
    int k=construct(a,b,2);
    int mystery=0;
    if(a==1&&b<=4 && !error)mystery=census(b,2);
    int l=construct(a,b,3);
    if(a==1&&b<=4 && !error)mystery+=census(b,0);
    if(error)return 0;
    int j=start('J',k,l);
    if(!(l>k))halt(22);
    msg("FIND");col(a);col(b);col(k);col(l);col(mystery);emit1('\n');
    finish(j,1);finish(r,1);
    return l-k;
}
#ifdef _WIN32
__declspec(dllexport)
#endif
int host(u8 *buf,int capacity){
    int cur=0;
    for(int a=1;a<=3;a++)for(int b=a;a+b<=7;b++){
        used=error=count=depth=tallest=0;
        msg("SEQ ");num(++nextRound);emit1('\n');
        int gap=survey(a,b);
        if(error||depth)return 1;
        if(gap>topGap){topP=a;topQ=b;topGap=gap;}
        msg("OK ");num(count);col(tallest);col(topP);col(topQ);col(topGap);col(0);col(0);emit1('\n');
        total+=count;
        if(error||used+cur>=capacity)return 2;
        for(int h=0;h<used;h++)buf[cur++]=output[h];
    }
    if(total!=626)return 3;
    buf[cur]=0;
    return 0;
}
