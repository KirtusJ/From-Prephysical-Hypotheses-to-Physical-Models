#include "depth.c"
static char *outptr;
static int room;
static void emit(const char *s,int n){
    if(n>room){halt(90);return;}
    room-=n;
    for(int i=0;i<n;i++)*outptr++=s[i];
}
__declspec(dllexport) int host(char *output,int len){
    error=0;room=len;outptr=output;
    return run();
}
