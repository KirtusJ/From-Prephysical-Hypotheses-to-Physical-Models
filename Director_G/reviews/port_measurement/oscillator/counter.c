/* Standalone when compiled after the generated tables. */
typedef unsigned long long U64;
static U64 seed=0xfedcba9876543210ULL;
static U64 bits(void){
    U64 z=(seed+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return (z^(z>>31))>>32;
}
static int ticket(int n){
    U64 x,cap=(4294967296ULL/n)*n;
    do{x=bits();}while(x>=cap);
    return x%n;
}
static int which(const U64 *a,int n){
    U64 x=bits();
    int i=0;
    while(i<n){int j=(i+n)/2;if(x<a[j])n=j;else i=j+1;}
    return i;
}
#ifdef HOST
#include <stdio.h>
static void emit(const char *s){fputs(s,stdout);}
static void num(int x){printf("%d",x);}
int main(void){
#else
void draw(void){
#endif
    for(int a=0;a<2;a++)for(int b=0;b<2;b++){
        int hist[4]={0,0,0,0},raw[4]={0,0,0,0};
        for(int i=0;i<500000;i++){
            int n=b?NCOUNT:NGRID;
            int z=which(b?cnt[a]:mom[a],2*n),spin=z/n,j=z%n,k;
            if(b){
                int left=ticket(100)==0,right=ticket(100)==0;
                for(int h=0;h<j;h++){
                    int u=ticket(5);
                    if(u==0)continue;
                    if(u<=2)left=1;else right=1;
                }
                raw[left+2*right]++;
                k=left^right;
            }else{
                k=bits()>=plus[j];
            }
            hist[2*spin+k]++;
        }
        emit("OUT ");num(a);emit(" ");num(b);
        for(int j=0;j<4;j++){emit(" ");num(hist[j]);}
        for(int j=0;j<4;j++){emit(" ");num(raw[j]);}
        emit("\n");
    }
#ifdef HOST
    return 0;
#else
    stop(0);
#endif
}
