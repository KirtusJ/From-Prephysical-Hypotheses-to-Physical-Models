"""Rederive the Q15.E rows by quadrature with tail bounds and check the printed table."""
from pathlib import Path
from functools import lru_cache
from copy import deepcopy
import json
from flint import acb, arb, ctx

def integral(n,j,k):
    """Direct integral times (11/8)^n. The integrand is entire."""
    h=arb(11)/8
    end=4
    while True:
        bound=h**n/(arb(end)**(n-j-1)*(n-j-1))
        if bound<arb(2)**-68:
            break
        end*=2
    def integrand(z,analytic):
        # sinc(z)=sin(z)/z with the removable singularity filled in.
        w=z**j*(h*z*z.sinc()**2)**n
        return w*(acb(0,k)*z).exp() if k else w
    value=acb.integral(integrand,0,end,rel_tol=arb(2)**-82,abs_tol=arb(2)**-80)
    err=arb(0,bound)
    return value+acb(err,err if k else 0)

here=Path(__file__).resolve().parent
sizes=(12,16,20,24,32,48,64,96,128,192,256,384,512)
printed=(12,16,32,64,128,256,512)


def require(ok,msg):
    if not ok:
        raise RuntimeError(msg)


def fixed(x,d):
    y=(x*10**d).floor().unique_fmpz()
    require(y is not None,'rounding cell')
    m=int(y)
    z=x*10**d-m
    require(z<arb('0.5') or z>arb('0.5'),'rounding ambiguity')
    return m+int(z>arb('0.5'))


@lru_cache(None)
def direct(n):
    ctx.prec=136
    base=integral(n,3,0).real
    require(base>0,'base')
    mean=integral(n,4,0).real/base
    rho=integral(n,3,1)/base
    # The modulus and phase use a positive real part for the denominator.
    re=1+(1-rho.real**2+rho.imag**2)/(n**3*mean)
    im=-2*rho.imag*rho.real/(n**3*mean)
    require(re>0,'phase')
    a=(re**2+im**2)**(-n*n//4)
    cost=2-2*a*((n*n//2)*(im/re).atan()).cos()
    u=(mean,rho.real,rho.imag,cost,n*cost)
    row=[n]+[fixed(z,12) for z in u]+[fixed(z,6) for z in u[:3]]
    line='&'.join([str(n)]+['{}.{:08d}'.format(*divmod(fixed(z,8),10**8)) for z in u])
    return row,line+r'\\'


def check(data,src):
    ctx.prec=136
    lo=arb('2.33112237041442261')
    hi=arb('2.33112237041442262')
    for t,s in ((lo,-1),(hi,1)):
        require(s*((t/2).sin()-t*(t/2).cos())>0,'crossing')
    t=lo.union(hi)
    slope=4*t/(1+t*t)
    values=[fixed(x,14) for x in (t,slope,arb.pi()**2/4)]
    require(data['constants']==values,'constants')
    require('approximately ${}.{:08d}$.'.format(*divmod(fixed(slope,8),10**8)) in src,'slope')
    require(data['columns']==['n','mean_over_n','rho_re','rho_im','squared',
                              'n_times_squared_response','guest_mean','guest_re','guest_im'],'schema')
    require([direct(n)[0] for n in sizes]==data['rows'],'direct integral')
    require(all(type(z) is int for r in [data['constants'],*data['rows']] for z in r),'types')
    lines=src.splitlines()
    require(lines.count(r'\midrule')==lines.count(r'\bottomrule')==1,'rule count')
    table=lines[lines.index(r'\midrule')+1:lines.index(r'\bottomrule')]
    require(table==[direct(n)[1] for n in printed],'printed table')


def main():
    data=json.loads((here/'response.json').read_bytes())
    src=(here.parent/'math'/'flxcalibration.tex').read_text(encoding='utf-8')
    check(data,src)
    def reject(d,t):
        try:
            check(d,t)
        except RuntimeError:
            return 1
        raise RuntimeError('accepted changed cell')
    count=0
    for j in range(3):
        d=deepcopy(data)
        d['constants'][j]+=1
        count+=reject(d,src)
    for i,row in enumerate(data['rows']):
        for j in range(len(row)):
            d=deepcopy(data)
            d['rows'][i][j]+=1
            count+=reject(d,src)
    for n in printed:
        line=direct(n)[1]
        cells=line[:-2].split('&')
        for j,cell in enumerate(cells):
            bad=list(cells)
            bad[j]=cell[:-1]+str((int(cell[-1])+1)%10)
            count+=reject(data,src.replace(line,'&'.join(bad)+r'\\'))
    require(count==162,'alteration count')
    print('PASS Q15.E direct quadrature',len(sizes),'printed',len(printed),'rejected',count)


if __name__=='__main__':
    main()
