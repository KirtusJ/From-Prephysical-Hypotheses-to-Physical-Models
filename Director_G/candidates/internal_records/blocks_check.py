"""Exact ring arithmetic. The direction test receives bit masks only."""
from functools import cache
from itertools import product
from pathlib import Path
import sys


def need(test,msg):
    if not test:
        raise ValueError(msg)


def shift(v,j,n):
    j%=n
    return ((v>>j)|(v<<(n-j)))&((1<<n)-1)


def run(n,a,D):
    x=[0,a]
    while len(x)<=D:
        b=x[-1]
        x.append(x[-2]^b^(shift(b,1,n)|shift(b,-1,n)))
    return x


def match(v,word,n):
    # For all candidate centers simultaneously, match each offset.
    mask=(1<<n)-1
    for j,symbol in enumerate(word,-1):
        u=shift(v,j,n)
        mask&=u if symbol=='1' else ~u
    return mask


def read(n,x,t):
    mid=x[t]
    for side in (-1,1):
        orient=match(x[t+side],'101',n)&match(x[t-side],'111',n)
        if not orient:
            continue
        for step,form in ((1,'001'),(-1,'100')):
            mask=orient&match(mid,form,n)
            if mask:
                yield (side,step,mask,shift(mid,3*step,n)&mask,
                       shift(x[t-side],3*step,n)&mask)


def assemble(sequence):
    n=a=0
    labels={1:0,-1:0}
    high=0
    for b in sequence:
        w=11+2*b
        a|=21<<n
        left,right=1<<(n+5),1<<(n+w-1)
        labels[1]|=left
        labels[-1]|=right
        if b:
            high|=left|right
        n+=w
    return n,a,labels,high


def census(k):
    sites=calls=ones=near=far=0
    for word in product(range(2),repeat=k):
        n,a,labels,high=assemble(word)
        x=run(n,a,32)
        need(x[0:17]==x[16:33] and x[:17]==x[16::-1],'period and reflection')
        need(not x[8] and all(x[t] for t in range(1,8)), 'first blank')
        sites+=15*n
        for t in range(1,32):
            seen=set()
            for p,s,mask,current,later in read(n,x,t):
                need(p==(-1 if t%16==4 else 1) and mask==labels[s],'centers')
                need(t%8==4 and s not in seen,'support')
                seen.add(s)
                need(current==mask&~high and later==mask&high,'label')
                count=mask.bit_count()
                if t<16:
                    calls+=count
                    ones+=later.bit_count()
                if (t<16)==(p<0):
                    near+=count
                else:
                    far+=count
            need(len(seen)==(2 if t%8==4 else 0),'complete support')
    need(calls==4*k*(1<<k) and 2*ones==calls and near==far==calls,'counts')
    return [k,1<<k,sites,calls,ones,near,far]


@cache
def raw():
    rows=[census(k) for k in range(1,11)]
    x=run(8,5,14)
    need(not x[14] and not x[13]&shift(x[13],1,8),'adverse rims')
    need(any(p==-1 and s==1 and a&b&8 for p,s,_,a,b in read(8,x,4)),'11')
    rows.append([0,8,14,-1,1,1,1])
    # The swap preserves all other marked source bits, at fixed positions.
    for left,right in product(range(2),repeat=2):
        short=assemble((left,0,1,right))
        long=assemble((left,1,0,right))
        offset=11+2*left
        need(short[0]==long[0] and short[1]^long[1]==((1<<11)|(1<<17))<<offset,'swap')
        for expected,(n,v,*_) in enumerate((short,long)):
            seq=run(n,v,16)
            bit=lambda t,i:seq[t]>>(offset+i)&1
            need((bit(3,9),bit(4,8),bit(5,8))==(1-expected,1-expected,expected),'use')
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('TILES ')]
    need(rows==list(raw()) and len(rows)==11,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['TILES '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 11 exact rows')


if __name__=='__main__':
    replay()
    print('PASS',sum(r[3] for r in raw()[:-1]),'marked readings, four mutations rejected')
