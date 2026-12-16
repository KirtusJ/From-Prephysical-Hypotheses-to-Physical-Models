"""Collect portable trajectory references from the three solver runs."""
from pathlib import Path
import csv,hashlib,sys

def roll(data,out):
    dst=out/'states.csv'
    with dst.open('x',newline='',encoding='ascii') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(('inv','step512','sha256'))
        for k in (32,64,128):
            d=data/('r%d'%k)
            rows=list(csv.DictReader((d/'manifest.csv').read_text('ascii').splitlines()))
            for row in rows:
                if row['state']:
                    i=int(row['step512'])
                    state=d/'states'/('%04d.npy'%i)
                    digest=hashlib.sha256(state.read_bytes()).hexdigest()
                    if digest!=row['state']:raise ValueError('state hash')
                    w.writerow((k,i,digest))

if __name__=='__main__':
    roll(Path(sys.argv[1]),Path(sys.argv[2]))
