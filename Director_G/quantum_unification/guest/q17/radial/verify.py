"""Q17.E. Compare two ray integrals and two lattice sums with closed forms."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from math import pi
import json
here=Path(__file__).resolve().parent
app='Q17E_Radial'
logs=here/'logs'
def need(v,name):
    if not v:raise RuntimeError(name)
def check(lines):
    need(len(lines)==21 and lines[-1]=='Q17E fail 0','completion')
    ia=((1-F(2,5))*2+(F(4,7)-F(2,5))*4)/24
    ib=((F(4,5)-F(1,2))*4+(F(4,5)-F(4,11))*2)/24
    worst=F(0)
    for i,line in enumerate(lines[:-1]):
        tag,t,a,x,y=line.split()
        t,a,x,y=map(int,(t,a,x,y))
        need(tag=='Q17E' and (t,a)==((1,8<<i) if i<11 else (2,8<<(i-11))),'grid')
        if t==1:
            # Composite midpoint absolute error on each leg, plus rounding.
            def bound(l,r,w):
                return F(w,24)*(r-l)**3*6/l**4/(24*a*a)
            ba=bound(1,F(5,2),2)+bound(F(7,4),F(5,2),4)
            bb=bound(F(5,4),2,4)+bound(F(5,4),F(11,4),2)
            ea,eb=abs(F(x,2**46)-ia),abs(F(y,2**46)-ib)
            need(ea<=ba+F(a,2**46) and eb<=bb+F(a,2**46),'ray enclosure')
        else:
            h=sum(F(1,k) for k in range(1,a+1))
            g=sum(F((-1)**k,k) for k in range(1,a+1))
            def defect(bit):
                return sum(F(min(s-1,2*a+1-s),s*s) for s in range(2+bit,2*a+1,2))
            for got,target in ((x,(h*h+g*g)/4-defect(0)),(y,(h*h-g*g)/4-defect(1))):
                err=abs(F(got,2**49)-target)
                need(err<=F(a*a,2**50),'parity enclosure')
                worst=max(worst,err)
    return float(max(ea,eb)),float(worst),float(F(9,16)*(ia**2+ib**2))/(8*pi**4)
def main():
    serial=(logs/(app+'.serial')).read_bytes()
    rec=json.loads((logs/(app+'.json')).read_bytes())
    data=serial.decode(errors='replace').splitlines()
    need(sha256(serial).hexdigest()==rec['serial'],'serial')
    need(sha256((here/(app+'.c')).read_bytes()).hexdigest()==rec['source'],'source')
    lines=[s for s in data if s.startswith('Q17E ')]
    need(rec['application']==app and rec['qemu_reaped'] is True and lines==rec['payload'],'identity')
    values=check(lines)
    for i in range(len(lines)):
        altered=lines.copy()
        altered[i]=lines[i].rsplit(' ',1)[0]+' 0' if i<20 else 'Q17E fail 1'
        try:check(altered)
        except RuntimeError:continue
        raise RuntimeError(('mutation accepted',i))
    print('PASS Q17E',len(lines)-1,'rows',len(lines),'mutations, ray error, parity error, coefficient',values)
if __name__=='__main__':main()
