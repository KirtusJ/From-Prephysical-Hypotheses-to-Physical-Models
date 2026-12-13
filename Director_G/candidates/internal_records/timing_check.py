"""Independent P71 election and group checks against every timing fixture."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import atlas_check as a

def audit(log):
    rows = Path(log).read_text().splitlines()
    words = iter(''.join(line[6:] for line in rows if line.startswith('WORDS ')))
    results = iter(line for line in rows if line.startswith(('ATLAS ','EXTRA ','CENSUS ')))
    nwords = nc = ne = 0
    for m in range(1,17):
        for t,g in enumerate(a.geometry()):
            tb = a.table(a.lift(g,m),m)
            if t == 0 and m <= 4:
                mix, peak, unique = 1,0,0
                for q in range(1 << (4*m)):
                    bits = [0]*(16*m)
                    for j,x in enumerate(tb[0]):
                        bits[x] = (q >> j)&1
                    last, mask, size = a.observe(m,tb,bits)
                    expected = f'{last:04x}{mask:04x}'
                    actual = ''.join(next(words) for _ in range(8))
                    a.need(actual == expected, ('word',m,q,actual,expected))
                    nwords += 1
                    unique += size == 1
                    peak = max(peak,last)
                    mix = (131*mix+17*last+mask)%65521
                a.need(unique == a.rigid(m,2), ('inversion',m))
                text = f'CENSUS {m} {1 << (4*m)} {unique} {peak} {mix}'
                a.need(next(results) == text, text)
                nc += 1
                print(text, flush=True)
            for sample in range(7):
                bits = a.testword(m,t,tb)
                if sample:
                    seed = 1234+2654435761*sample+17*m+t
                    for j in range(16*m):
                        seed = (1664525*seed+1013904223) % (1<<32)
                        bits[j] = seed >> 31
                last,mask,size = a.observe(m,tb,bits)
                tag = 'EXTRA' if sample else 'ATLAS'
                text = tag + ' ' + ' '.join(map(str,[m,t,last]+[(mask>>(16*i))&65535 for i in range(4)]))
                a.need(next(results) == text,(sample,text))
                ne += 1
    a.need(next(words,None) is None and next(results,None) is None, 'trailing data')
    a.need((nwords,nc,ne)==(69904,4,1792),'scope')
    print('PASS', nwords+ne, 'individual inputs including', nwords, 'exhaustive words')
if __name__ == '__main__':
    audit(sys.argv[1])
