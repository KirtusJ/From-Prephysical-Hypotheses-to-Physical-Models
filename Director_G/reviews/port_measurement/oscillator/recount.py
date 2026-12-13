"""Portable, integer-only replay of the guest event loop from its archived tables."""
from pathlib import Path
from hashlib import sha256
from bisect import bisect_right
import re,json
mask=(1<<64)-1
seed=0xfedcba9876543210
def bits():
    global seed
    seed=(seed+0x9e3779b97f4a7c15)&mask
    x=((seed^(seed>>30))*0xbf58476d1ce4e5b9)&mask
    x=((x^(x>>27))*0x94d049bb133111eb)&mask
    return (x^(x>>31))>>32
def ticket(n):
    cap=(2**32//n)*n
    while True:
        x=bits()
        if x<cap:return x%n
def run():
    ref=json.loads(Path('guest_counts.json').read_bytes())
    c=Path('records.c').read_bytes().replace(b'\r\n',b'\n')
    if sha256(c).hexdigest()!=ref['records']:raise ValueError('C source differs from guest input')
    plus,m0,m1,n0,n1=[list(map(int,row.split(b','))) for row in re.findall(rb'\{([0-9,]+)\}',c.split(b'/* Standalone')[0])]
    for i,w in enumerate([m0,n0,m1,n1]):
        hist=[0]*4
        raw=[0]*4
        for _ in range(500000):
            spin,j=divmod(bisect_right(w,bits()),len(w)//2)
            if i%2:
                l,r=ticket(100)==0,ticket(100)==0
                for k in range(j):
                    v=ticket(5)
                    l|=v in (1,2)
                    r|=v in (3,4)
                raw[l+2*r]+=1
                b=l^r
            else:b=bits()>=plus[j]
            hist[2*spin+b]+=1
        if hist!=ref['outcomes'][i] or raw!=ref['raw_neither_left_right_both'][i]:
            raise ValueError((i,hist,raw))
        print(i,hist,raw,flush=True)
if __name__=='__main__':run()
