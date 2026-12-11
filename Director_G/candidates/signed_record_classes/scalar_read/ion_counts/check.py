"""Replay six ETH trapped-ion bright-preparation cells and their ideal pulse profiles."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

ARCHIVE_SHA = '5e10a3e6085cce998a2659e001597db46667afc0c2b0b947e7b310f1a23fc8b3'
CSV_SHA = '5410775c307edea9f68e95133cf0a733b6cd34e7d9d774b6509472face74d55d'
KEYS = ((11, 10), (12, 10), (13, 10), (10, 7), (10, 8), (10, 9))
CONTROLS = ((10, 10), (1, 10))
CHECKED = ((35356, 104807), (35409, 104984), (35578, 105184),
           (12501, 105061), (12209, 104718), (12398, 105397))
# Table I of the paper, using a positive representative for initial z and h0.
INPUT = {11:(1,0,0), 12:(0,1,0), 13:(0,0,1), 10:(1,1,1)}
H_SIGNS = {7:(-1,1,1), 8:(1,-1,1), 9:(1,1,-1), 10:(1,1,1)}

def nominal(key):
    src, dest = key
    vector = INPUT[src]
    c,s,d = H_SIGNS[dest]
    # R^(2) R^(1) has these row numerators divided by sqrt(3), sqrt(2),
    # sqrt(6), respectively. All denominators below are squared exactly.
    rows = ((c,s,d), (-s,c,0), (-d*c,-d*s,2))
    norm = sum(a*a for a in vector)
    mass = tuple(Fraction(sum(a*b for a,b in zip(vector,r))**2, norm*n)
                 for r,n in zip(rows,(3,2,6)))
    assert sum(mass) == 1
    fourth = mass[0]**2 / sum(p*p for p in mass)
    return mass, fourth

def hash_file(path):
    digest = sha256()
    with path.open('rb') as inp:
        for block in iter(lambda:inp.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()

def replay(path):
    assert hash_file(path) == ARCHIVE_SHA
    digest = sha256()
    # Counts for positions 2..1000 of the subsequence and its remainder, separately.
    counts = Counter()
    sizes = Counter()
    chosen = set(KEYS+CONTROLS)
    with ZipFile(path) as archive, archive.open('ExpDataYuOh.csv') as data:
        for raw in data:
            digest.update(raw)
            flagged = raw.startswith(b'o')
            text = raw.removeprefix(b'o').strip().strip(b',')
            numbers = list(map(int,text.split(b',')))
            assert len(numbers)%2==0
            rays = numbers[::2]
            photons = numbers[1::2]
            assert min(rays)>=1 and max(rays)<=13 and min(photons)>=0
            sizes[flagged,'rows'] += 1
            sizes[flagged,'events'] += len(rays)
            for k,(prev,now) in enumerate(zip(rays,rays[1:]),1):
                if photons[k-1] < 6 or (prev,now) not in chosen:
                    continue
                counts[flagged, k>=1000, prev, now, photons[k]>=6] += 1
    assert digest.hexdigest()==CSV_SHA
    assert (sizes[False,'rows'], sizes[False,'events'])==(53301,53459987)
    assert (sizes[True,'rows'], sizes[True,'events'])==(1062,1065140)
    def cell(src,dest,flagged=False,full=False):
        bins = [sum(counts[flagged,tail,src,dest,event]
                    for tail in ((False,True) if full else (False,)))
                for event in (False,True)]
        return bins[1],sum(bins)
    assert tuple(cell(*k) for k in KEYS)==CHECKED
    assert tuple(nominal(k)[1] for k in KEYS)==tuple(map(Fraction,('2/7','2/7','1/5','1/41','1/41','1/65')))
    print('Accepted/flagged subsequences and observations:',
          sizes[False,'rows'],sizes[False,'events'],sizes[True,'rows'],sizes[True,'events'])
    print('Input -> analyzer | ideal level masses | ordinary | fourth power | capped bright/eligible | full bright/eligible')
    for key in KEYS:
        p,fourth=nominal(key)
        b,n=cell(*key)
        print(key,','.join(map(str,p)),p[0],fourth,f'{b}/{n}',f'{b/n:.8f}',cell(*key,full=True))
    print('Repeated h0, and orthogonal y1- to h0 controls:',[cell(*k) for k in CONTROLS])
    print('Flagged-row capped counts (sensitivity only):',[cell(*k,flagged=True) for k in KEYS])

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('eth_zip',type=Path)
    replay(parser.parse_args().eth_zip)
