"""Q23.D. Analytic magnetic block and plane paired eigenvalues."""
from hashlib import sha256
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q23D_Dual'
tag='Q23D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


def samples():
    for m in range(1,6):
        for b in range(2*m+2):
            for a in range(-2,3):
                p=m+a*a
                z=b-a*a
                k=m-z
                e=m+z
                odd=m-b+3*a*a
                yield [m,b,a,a*k,p,0,0,a*a-z,m,z,0,m,0,p,e*e*k*odd]


def compare(line,fields):
    need(line.split()==[tag,*map(str,fields)],fields[:4])


def main():
    path = here / 'logs' / app
    row = json.loads(path.with_suffix('.json').read_bytes())
    serial = path.with_suffix('.serial').read_bytes()
    need(row['serial'] == sha256(serial).hexdigest(), 'serial digest')
    need(row['source'] == sha256((here/(app+'.c')).read_bytes()).hexdigest(), 'source')
    need(row['application'] == app and row['qemu_reaped'] is True, 'receipt')
    body = serial.decode('utf-8',errors='replace')
    need('Research ended DONE: exit 0 ' in body and 'ended FAULT' not in body, 'exit')
    need('SHA-256 '+row['elf']+')' in body and row['kernel']+' (measured; equal' in body, 'measurements')
    out = [s for s in body.splitlines() if s.startswith(tag+' ')]
    cs = list(samples())
    need(out == row['payload'] and out[-1] == tag+' fail 0', 'rows')
    changed=0
    for line,coord in zip(out[:-1],cs,strict=True):
        compare(line,coord)
        for j in range(1,len(coord)+1):
            fields=line.split()
            fields[j]=str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord)
            except RuntimeError:
                changed+=1
            else:
                raise RuntimeError(('accepted',coord,j))
    need(len(cs)==200 and changed==3000,'coverage')
    print('PASS Q23.D 200 magnetic jets, 3000 mutations rejected')


if __name__=='__main__':
    main()
