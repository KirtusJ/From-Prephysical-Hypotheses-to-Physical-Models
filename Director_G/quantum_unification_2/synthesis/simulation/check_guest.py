"""Offline check of the archived PCP-OS replay against the source and host.

The receipt is an integrity and consistency check. The parent supplied the
virtual machine and compiler. This is not remote attestation.
"""
from pathlib import Path
from hashlib import sha256
import argparse, csv, json, re, sys

here=Path(__file__).resolve().parent
data=here.parent/"data"
sys.path.insert(0,str(here))
from laboratory import bin_grid, exact, require, FREQS, evaluate

# kernel SHA covers code and read-only bytes, not the complete disk
kernel0="52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550"
disk0="3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65"


def traces(z, raw):
    for t,s in (("source","guest.c"),("solver","pulse.c"),("loader","guest.py")):
        require(z[t]==sha256((here/s).read_bytes()).hexdigest(),t+" file")
    require(z["qemu_reaped"] is True and z["application"]=="PULSE","guest status")
    require(z["serial"]==sha256(raw).hexdigest(),"serial identity")
    require(z["kernel"]==kernel0 and z["disk"]==disk0,"kernel or disk")
    s=raw.decode("utf8",errors="replace")
    require(s.count("running image (code and read-only data), SHA-256: "+kernel0+
                    " (measured; equal to the value the loader named)")==1,"kernel measurement")
    require(s.count("starting Research (")==1 and re.fullmatch("[a-f0-9]{64}",z["elf"])
            and re.search(r"starting Research \([0-9]+ bytes, SHA-256 "+z["elf"]+r"\)",s),
            "application identity")
    require(s.count("Research ended ")==1 and not any(v in s for v in ("KERNEL STOPPED:", "ended FAULT"))
            and re.search(r"Research ended DONE: exit 0 after [0-9]+ s;",s),"termination")
    out=[p for p in s.splitlines() if p.startswith("PULSE ")]
    require(len(out)==31 and out[-1]=="PULSE fail 0" and out==z["payload"],"payload")
    return [list(map(int,row.split()[1:])) for row in out[:-1]]


def validate(rows):
    with (data/"charges.csv").open(encoding="utf8",newline="") as f:
        table=list(csv.DictReader(f))
    cnt=0
    host=0.
    formula=0.
    total=0
    for n in (8,12,16):
        grid=bin_grid(n)
        values=[]
        for q in FREQS:
            st,u,ch,val,gram,spin=rows[cnt]
            cnt+=1
            require((st,u,ch)==(1,n,q) and 0<=gram<100000 and 0<=spin<100000,"diagnostic or index")
            mu=val/1.e14
            values.append(mu)
            matched=[r for r in table if r["steps"]=="4096" and r["T"]=="16"
                     and int(r["order"])==n and int(r["q"])==q]
            require(len(matched)==1 and 0<=float(matched[0]["evolved"])<=1 and 0<=mu<=1,"host row")
            y=sum(w*exact(q,s,z) for s,z,w in grid)
            host=max(host,abs(mu-float(matched[0]["evolved"])))
            formula=max(formula,abs(mu-y))
            total+=len(grid)
        st,u,N,C,I,D=rows[cnt]
        cnt+=1
        c,i,cs,ii=evaluate(values)
        require((st,u,N)==(2,n,9*n*n) and c==cs==ii and i>c+1,"mean")
        for a,b in zip((C,I,D),(c,i,i-c),strict=True):
            require(abs(a/1.e14-b)<1.e-12,"aggregated values")
    require(cnt==len(rows) and total==4176 and host<2.e-12 and formula<1.e-9,"agreement")
    return dict(modes=total,host_mean_gap=host,formula_mean_gap=formula)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder",nargs="?",type=Path,default=data)
    args=ap.parse_args()
    z=json.loads((args.folder/"pulse.json").read_bytes())
    serial=(args.folder/"pulse.serial").read_bytes()
    print(validate(traces(z,serial)))


if __name__=="__main__":
    main()
