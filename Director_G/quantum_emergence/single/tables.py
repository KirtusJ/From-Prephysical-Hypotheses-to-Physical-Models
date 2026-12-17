"""Independent finite checker for the first set of C-PRE-04 trials."""
import hashlib
from math import comb, factorial
from pathlib import Path

def need(test, what):
    if not test:
        raise ValueError(what)

def size(p, q, a):
    return sum((a-1)**i*comb(p,i)*comb(q,i) for i in range(1,min(p,q)+1))

def prefix(n, q, cap):
    for b in range((n+1)//2, min(q,n)+1):
        if cap==2 and b != n:
            continue
        pairs = n-b
        yield b, factorial(n)//(2**pairs * factorial(pairs) * factorial(2*b-n))

def census(cap, q, n):
    # Each block can receive a previous label (2 if paired) or a fresh one if allowed.
    # For the binary case every nonempty feasible block is a singleton.
    total = sum((2*b + (0 if cap==2 else n-1-b) + int(b<q))*w
                for b,w in prefix(n-1,q,cap))
    ok = sum(w for _,w in prefix(n,q,cap))
    return [cap,q,n,ok,total-ok]

def check_table(data, p, q, a):
    n = size(p,q,a)
    model = data.pop(0).split()
    need(model[0]=="MODEL" and len(model)==6, "model record")
    m = int(model[3])
    need(list(map(int,model[1:]))==[a,n,m,p,q] and m>0,"shape")
    used = set()
    rows, cols = [], []
    for i in range(n):
        for letter,bound,out in (("a",p,rows),("b",q,cols)):
            fields = data.pop(0).split()
            k = int(fields[2])
            need(fields[:2]==[letter,str(i)] and 1<=k<=bound and len(fields)==3+2*k,"literal cost")
            rec = dict(zip(map(int,fields[3::2]),map(int,fields[4::2])))
            need(len(rec)==k and all(0<=s<m and 0<=v<a for s,v in rec.items()),"value")
            out.append(rec)
            used.update(rec)
    need(used==set(range(m)), "unused slot")
    def mistakes():
        for i,x in enumerate(rows):
            for j,y in enumerate(cols):
                # Construct the putative joint assignment in both orders.
                possible = (x|y)==(y|x)
                if possible != (i<j):
                    yield i,j,int(i>=j),int(not possible)
    need(next(mistakes(),None) is None, "table")
    pivot=size(p,q-1,a)
    need(rows[pivot].keys()==cols[pivot].keys() and len(rows[pivot])==1,"single name")
    rows[pivot]=cols[pivot]
    defect=next(mistakes(),None)
    need(defect is not None,"unseen damage")
    return [list(defect),[pivot,n*n]]

def verify(lines,serial,p,q):
    need(lines.pop(0)==f"SEQ {serial}", "sequence")
    stack=[]
    total=depth=0
    trace=[]
    for line in lines[:-1]:
        fields=line.split()
        if line.startswith("+"):
            total+=1
            need(len(fields)==6 and [int(fields[h]) for h in range(3)]==
                 [total,stack[-1][0] if stack else 0,len(stack)], "ancestry")
            need(len(fields[3])==1 and fields[3] in "DCBWVAXITJ", "frame type")
            stack.append([total,fields[3],1])
            depth=max(depth,len(stack))
        elif line.startswith("-"):
            i,role,outcome=stack.pop()
            need(line==f"-{i} {outcome}", "frame close")
        else:
            if fields[0]=="DEFECT":
                need(stack and stack[-1][1]=="X","unexpected fault")
                for frame in stack:
                    if frame[1]=="X":
                        frame[2]=0
            trace.append(line)
    r,t = [size(p,q,a) for a in (2,3)]
    need(not stack and lines[-1]==f"OK {total} {depth} {p} {q} {t-r} 0 0","result")
    for a,n in ((2,r),(3,t)):
        fault=trace.pop(0)
        repair=trace.pop(0)
        defect,restored=check_table(trace,p,q,a)
        for actual,tag,values in ((fault,"DEFECT",defect),(repair,"RESTORED",restored)):
            need(actual.split()==[tag]+list(map(str,values)),tag)
        if p==1 and q<=4:
            for k in range(1,n+2):
                need(trace.pop(0).split()==["EXHAUST"]+list(map(str,census(2 if a==2 else 0,q,k))),"partition census")
    need(trace==[f"FIND {p} {q} {r} {t} 0"], "verdict")
    return total, r*r+t*t, r, t

cases=[(1,i) for i in range(1,7)]+[(2,i) for i in range(2,6)]+[(3,3),(3,4)]

root=Path(__file__).resolve().parent

def test(data):
    parts=data.decode("ascii").split("SEQ ")
    need(not parts[0] and len(parts)==13,"case count")
    rr=[]
    for t,(pq,block) in enumerate(zip(cases,parts[1:],strict=True),1):
        rr.append(verify(("SEQ "+block).splitlines(),t,*pq))
    need(sum(r[0] for r in rr)==626,"total frames")
    need(sum(r[1] for r in rr)==28822,"total test cells")
    need(rr[-1][2:]==(34,128),"largest case")
    return rr

def patterns():
    # Every finite hereditary system on four named reports
    # is replayed using every four-bit input, including zeros.
    n=4
    size=1<<n
    seen=0
    for family in range(1,1<<size,2):
        def has(v):
            return (family>>v)&1
        if any(not has(x&~(1<<i)) for x in range(size) if has(x) for i in range(n)):
            continue
        seen+=1
        got=set()
        tables=[set() for _ in range(n)]
        for raw in range(size):
            out=0
            for i in range(n):
                if raw&(1<<i) and has(out|(1<<i)):
                    out|=1<<i
                    tables[i].add(raw%(2<<i))
            need(has(out) and (not has(raw) or out==raw),"retraction")
            got.add(out)
        need(got=={x for x in range(size) if has(x)},"finite range")
        tested={sum(1<<i for i in range(n) if x%(2<<i) in tables[i]) for x in range(size)}
        need(tested==got,"prefix lists")
    need(seen==167,"missing hereditary family")
    print(seen,"nonvoid hereditary systems on four labels, including labels never present")

def main():
    src=(root/"native.txt").read_bytes()
    rows=test(src)
    for pair,r in zip(cases,rows,strict=True):
        print(*pair,*r[2:])
    bad=[
        (b"a 0 1 0 1",b"a 0 1 0 0"),
        (b"b 0 1 0 0",b"b 0 1 0 2"),
        (b"EXHAUST 0 4 9 0 1260",b"EXHAUST 0 4 9 1 1259"),
        (b"DEFECT 0 0 1 0",b"DEFECT 0 1 1 0"),
        (b"RESTORED 0 1",b"RESTORED 1 1"),
        (b"-6 0",b"-6 1"),
        (b"+4 2 2 V",b"+4 3 2 V"),
        (b"FIND 3 4 34 128 0",b"FIND 3 4 34 127 0"),
        (b"SEQ 12",b"SEQ 13"),
        (b"OK 202 8 3 4 94 0 0",b"OK 202 8 3 4 94 0 1")]
    for old,new in bad:
        need(old in src,"missing target")
        try:
            test(src.replace(old,new,1))
        except ValueError:
            continue
        raise RuntimeError(f"unrejected change {old!r}")
    need(test(src)==rows,"restore")
    print(sum(t[1] for t in rows),"table cells, 24 injected guest defects,",
          len(bad),"host changes rejected")
    print(hashlib.sha256(src).hexdigest())
    patterns()

if __name__=="__main__":
    main()
