#ifndef PCP_PREFIX_IMAGE_H
#define PCP_PREFIX_IMAGE_H
/* Prefix-image audit for a fixed deterministic two-input automaton.
   Edges are supplied as successor(state, symbol, context).
   Caller gives three non-overlapping buffers: two of length n, and
   one of length 2^depth. On success bins[w] counts DISTINCT states
   reachable after the MSB-first word w, from arbitrary initial memory.
   The sum is the union size. Unreachable states need not be removed.
   Time O(depth*n + 2^depth), no allocation or host dependencies. */

typedef int (*PcpEdge)(int,int,const void *);
enum { PCP_IMAGE_OK=0, PCP_IMAGE_INVALID=1, PCP_IMAGE_EDGE=2,
       PCP_IMAGE_COLLISION=3, PCP_IMAGE_COVERAGE=4 };
static int pcp_prefix_image(int n,int depth,PcpEdge edge,const void *ctx,
                            int *old,int *next,int *bins){
    if(n<=0 || depth<0 || depth>29 || !edge || !old || !next || !bins ||
       old==next || old==bins || next==bins)return PCP_IMAGE_INVALID;
    for(int i=0;i<n;i++)old[i]=0;
    for(int k=0;k<depth;k++){
        for(int i=0;i<n;i++)next[i]=-1;
        for(int i=0;i<n;i++)if(old[i]>=0){
            for(int b=0;b<2;b++){
                int j=edge(i,b,ctx);
                if(j<0||j>=n)return PCP_IMAGE_EDGE;
                int label=2*old[i]+b;
                if(next[j]>=0 && next[j]!=label)return PCP_IMAGE_COLLISION;
                next[j]=label;
            }
        }
        int *tmp=old;old=next;next=tmp;
    }
    for(int i=0;i<(1<<depth);i++)bins[i]=0;
    for(int i=0;i<n;i++)if(old[i]>=0)bins[old[i]]++;
    for(int i=0;i<(1<<depth);i++)if(!bins[i])return PCP_IMAGE_COVERAGE;
    return PCP_IMAGE_OK;
}
#endif
