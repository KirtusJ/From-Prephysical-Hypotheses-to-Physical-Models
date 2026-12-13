"""Fixed-horizon, memory-allowing score check; uses the program's Delft decoder."""
from argparse import ArgumentParser
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path


def stop_loss_tail(n, k, p, threshold):
    """E[(Bin(n,p)-threshold)_+]/(k-threshold), by integer arithmetic."""
    a,b = p.as_integer_ratio()
    weighted = sum((j-threshold)*comb(n,j)*a**j*(b-a)**(n-j)
                   for j in range(threshold+1,n+1))
    return Fraction(weighted,(k-threshold)*b**n)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('first_zip',type=Path)
    parser.add_argument('second_zip',type=Path)
    args=parser.parse_args()
    path=Path(__file__).resolve().parents[3]/'check_delft_heralds.py'
    spec=spec_from_file_location('delft_heralds',path)
    decoder=module_from_spec(spec)
    spec.loader.exec_module(decoder)
    n=k=0
    for j,archive in enumerate((args.first_zip,args.second_zip),1):
        run=decoder.decode(archive,j)
        count,wins=run['filters']['bell_trials'],run['wins']
        n+=count
        k+=wins
        print(j,wins,count,'game plug-in',Fraction(4*wins,count)-3,
              'equal-setting estimate',(Fraction(run['state_weighted_S'])-2)/2)
    assert (n,k)==(545,433)
    for slack in (Fraction(0), Fraction(1,10000)):
        q=Fraction(3,4)+Fraction(1,50)/4+slack
        bound=stop_loss_tail(n,k,q,429)
        assert bound < Fraction(1,20)
        print('Trial input-TV allowance',slack,'false-coverage upper',float(bound))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    main()
