"""BH4V portable archival checks. Standard library, no D drive or binary.
Full regeneration and independent constraints require the source replay."""
from pathlib import Path
import csv,hashlib,math,sys,copy
def require(ok,name):
    if not ok: raise ValueError(name)

def read(folder,name):
    return list(csv.DictReader((folder/(name+'.csv')).read_text(encoding='ascii').splitlines()))

def separate(rows,key):
    records={}
    for r in rows:
        k=key(r)
        records.setdefault(k,[]).append(r)
    return records

def geometry(rows,measures):
    """Independent area and expansion on sampled meridians."""
    groups=separate(rows,lambda r:(int(r['inv']),int(r['step512'])))
    require(set(groups)=={(k,i) for k in (64,128) for i in (0,288,384,512,1280)},'geometry keys')
    audit=[]
    for (k,i),data in groups.items():
        require([int(r['node']) for r in data]==list(range(32)),'quadrature order')
        require(abs(sum(float(r['w']) for r in data)-2)<1.e-13,'weights')
        area=err=rev=0.
        for r in data:
            w,s,c,R,p,b,chi,a,z,e,h,A,Z,E,J,K,fx,fz,ax,zx,ex,hx,az,zz,ez,hz=[
                float(r[q]) for q in 'w s c R p b chi gxx gzz gyy gxz Axx Azz Ayy Axz K fx fz xx_x zz_x yy_x xz_x xx_z zz_z yy_z xz_z'.split()]
            require(w>0 and s>0 and abs(s*s+c*c-1)<2.e-14 and R>0 and chi>0 and min(a,z,e)>0 and a*z>h*h,'metric')
            T,U=c+p*s,-s+p*c
            G=a*T*T+2*h*T*U+z*U*U
            m=math.sqrt((a*z-h*h)*G)
            # Unit spatial normal using the meridional adjugate.
            nx,nz=(-z*U-h*T)*math.sqrt(chi)/m,(a*T+h*U)*math.sqrt(chi)/m
            dg=.5*nx*ax*T*T+nx*az*T*U+nx*(hz-zx/2)*U*U
            dg+=nz*(hx-az/2)*T*T+nz*zx*T*U+.5*nz*zz*U*U
            H=(math.sqrt(chi*(a*z-h*h)/G)*(1+p*p-b)/R-dg)/G
            H+=nx/(R*s)+(nx*ex+nz*ez)/e/2
            H+=4*(nx*fx+nz*fz)
            P=(A*T*T+2*J*T*U+Z*U*U)/G+E/e+2*K/3
            area+=math.pi**2*w*R**2*s*math.sqrt(G*e)/chi
            err=max(err,abs(H-P))
            rev=max(rev,abs(H+P))
        mrow,=[r for r in measures if int(r['inv'])==k and int(r['step512'])==i and r['kind']==data[0]['kind']]
        audit.append((k,i,area,area-float(mrow['area']),err,rev))
    return audit

def select(rows,**query):
    return [r for r in rows if all(str(value)==r[key] for key,value in query.items())]

def one(rows,**query):
    data=select(rows,**query)
    require(len(data)==1,'keys '+str(query))
    return data[0]

def checkgeo(data,measure):
    for k,i,a,de,e,rev in geometry(data,measure):
        require(abs(de)<2.e-8 and e<(4.e-6 if k==64 else 8.e-7),'area/expansion replay')
        require((rev>.5) if i else rev<1.e-8,'normal sign control')

def checkquant(data):
    for field in ('H','M','Gamma','dE','dB'):
        for i in (280,512,768,1024,1280):
            a,b,c=[float(one(data,inv=k,zone='fixed',step512=i)[field]) for k in (32,64,128)]
            require(0<c<b/5<a/25,'ADM convergence '+field)
    target=one(data,inv=128,zone='fixed',step512=1280)
    require(float(target['H'])<.0001 and float(target['M'])<.0001,'ADM residual')
    require(float(one(data,inv=128,zone='inner',step512=1280)['H'])>1,'adverse inner')

def checkbranch(rows):
    for k in (32,64,128):
        q=select(rows,inv=k,angular=64)
        for i,sgn in [(276,1),(280,1),(284,-1)]:
            y=one(q,kind='minimum',step512=i)
            require(sgn*float(y['theta'])>1.e-5 and abs(float(y['lambda0']))<2.e-5,'branch minimum')
            require(float(y['minphi'])>.3 and float(y['minadj'])>.4 and float(y['gap'])>1.,'positive principal pair')
        for name,sign in [('inner',-1),('outer',1)]:
            r=one(q,kind=name,step512=284)
            require(sign*float(r['lambda0'])>.045 and max(abs(float(r[f])) for f in ('ylow','yhigh'))<1.e-5,'root signs')
            require(abs(float(r['gb']))<.001 and abs(float(r['projection']))<2.e-5,'vacuum checks')
    sep=[]
    for i in (281,282,284):
        r=select(rows,inv=128,angular=64,step512=i)
        mn=one(r,kind='minimum')
        a=one(r,kind='inner')
        b=one(r,kind='outer')
        require(float(a['lambda0'])<0<float(b['lambda0']),'sign split')
        sep.append((float(b['rmean'])-float(a['rmean']))**2/(-float(mn['theta'])))
    require(max(sep)/min(sep)<1.02,'local splitting')

def checkcenter(data):
    for col,target in zip('Kx Ky Kz trace lapse q gx gz'.split(),(.25,.25,-.5,.125,1/16,1/48,.25,-.5)):
        def spatial(t):
            r=[float(one(data,t=t,inv=k)[col]) for k in (64,128)]
            return (16*r[1]-r[0])/15
        a,b,c=[spatial(t) for t in (.03125,.0625,.125)]
        x=(64*a-20*b+c)/45
        require(abs(x-target)<3.e-7 and abs(a-target)<abs(b-target)<abs(c-target),'early center '+col)

def checkschw(data):
    r=select(data,inv=64)
    a,b=[float(one(r,t=t)['speed']) for t in (.015625,.03125)]
    require(abs(2*a-b-.25)<1.e-5,'isolated coordinate speed')
    def final(k,f): return float(one(data,inv=k,t='2.0')[f])
    require(abs(final(64,'mirr')-1)<3.e-8 and abs(final(32,'mirr')-1)<4.e-7,'isolated mass')
    require(final(64,'Erel')<1.e-5 and final(64,'B2')<3.e-10 and final(64,'Erel')*12<final(32,'Erel'),'isolated Weyl')

def checkfilm(movie,horizons,display,region):
    indices=sorted(set(range(0,1281,8))|set(range(276,285))|set(range(1180,1191)))
    require([int(r['step512']) for r in movie]==indices and len(indices)==179,'film times')
    require([int(r['step512']) for r in display]==indices,'display times')
    require(len(horizons)==318,'row count')
    for i,packet in zip(indices,movie):
        require(float(packet['t'])==i/512 and len(packet['fields'])==64,'field key')
        dat=select(horizons,step512=i)
        require([r['kind'] for r in dat]==(['upper'] if i<281 else ['upper','common']),'horizon key')
        stat=one(display,step512=i)
        require(float(stat['upperMin'])>float(stat['mask'])+.01,'mask')
        if i>=281: require(float(stat['commonGap'])>.049,'nesting')
        for r in dat:
            require(float(r['t'])==i/512 and float(r['center'])==(.5 if r['kind']=='upper' else 0.),'center')
            err=max(abs(float(r[f])) for f in ('theta_out_max','theta_out_min','audit_abs'))
            require(err<(1.5e-6 if r['kind']=='upper' else 6.e-7),'off-grid expansion')
            require(abs(float(r['area'])-16*math.pi*float(r['M_irr'])**2)<1.e-10,'area')
            a=[float(r['c%d'%j]) for j in range(64)]
            for name,theta,sgn in [('north',0,1),('south',math.pi,-1),('equatorial',math.pi/2,1)]:
                rad=math.exp(sum(v*math.cos(theta*j*(1 if r['kind']=='upper' else 2)) for j,v in enumerate(a)))
                trial=(0 if name=='equatorial' else float(r['center']))+sgn*rad
                require(abs(float(r[name])-trial)<2.e-12,'shape')
    def at(i,kind,key):return float(one(horizons,step512=i,kind=kind)[key])
    require(at(1185,'upper','south')>0>at(1186,'upper','south'),'pole crossing')
    require(at(352,'common','theta_in_max')>0>at(360,'common','theta_in_max'),'ingoing sign')
    for r in region:
        require(float(r['fineE'])*8<float(r['coarseE']),'electric differences')
        if int(r['step512'])>0:require(float(r['fineB'])*8<float(r['coarseB']),'magnetic differences')
        require(float(r['maxE'])<.04 and float(r['maxB'])<.0004 and float(r['Mmax'])<.003,'region')

def checkcritical(data):
    for a in (32,48,64):
        rows=[one(data,angular=a,inv=k,h=.005) for k in (32,64,128)]
        for f in ('gb','projection'):
            x,y,z=[abs(float(r[f])) for r in rows]
            require(z<y/6<x/36,'vacuum refinement '+f)
        r=rows[-1]
        for key in ('lambda0','y','outlo','outhi','res6'):
            require(abs(float(r[key]))<9.e-7,'critical '+key)
        term=float(r['time'])+float(r['source'])
        require(float(r['time'])<-.2 and abs(term)<3.e-8,'fixed coordinate')
        require(float(r['radialMin'])>.2 and 5.5<float(r['curvature'])<5.65,'nondegenerate')
        require(float(r['minphi'])>.3 and float(r['minadj'])>.4 and float(r['gap'])>1.,'principal')
        val=sum(float(r[j]) for j in ('I0','I1','I2'))-4*math.pi
        require(abs(val)<4.e-6 and abs(val-float(r['gb']))<1.e-11,'GB')

def checkothers(get):
    a=one(get('analytic'),n=64)
    require(abs(2*float(a['crit'])-1.532)<.001 and abs(float(a['area'])-19.63490756)<1.e-7,'BL benchmark')
    require(abs(float(a['scaled1532'])-196.417)<.002 and abs(float(a['scaledTurn'])-196.408)<.002,'two BL areas')
    j=get('mutation')[0]
    require(float(j['H64'])*20<float(j['H32']) and float(j['bad64'])>float(j['bad32'])>.06,'chain rule')
    require(float(j['badmass'])<.995 and float(j['badE'])>.03,'mutated single')
    s=get('sensitivity')
    require(float(one(s,test='near',step512=1280)['rms'])>.1,'boundary failure')
    require(float(one(s,test='mid',step512=1280)['maximum'])<1.e-8,'remote boundary')
    for a in ('half','damping'):
        require(abs(float(one(s,test=a,step512=1280)['area'])-49.918219)<.0001,'robust area')
        require(float(one(s,test=a,step512=280)['y'])>0,'robust minimum')
    for r in get('rejected'):
        require(float(r['solver'])<1.e-8 and float(r['offhi'])>.05,'false inner solution')
    for r in get('barriers'):
        if float(r['factor'])<1:
            require(float(r['deltaMax'])<0 and float(r['outhi'])<-.001 and float(r['inghi'])<-.01,'trapped')
        else:require(float(r['deltaMin'])>0 and float(r['outlo'])>.001,'outer barrier')

def reject(fn,label):
    try:fn()
    except ValueError:return
    raise ValueError('accepted mutation '+label)

def verify(d):
    def get(name):return read(d,name)
    raw=get('geometry')
    m=get('measures')
    checkgeo(raw,m)
    checkquant(get('checks'))
    checkbranch(get('branches'))
    checkcenter(get('center'))
    checkschw(get('single'))
    checkcritical(get('critical'))
    checkothers(get)
    data=get('movie'),get('horizons'),get('display'),get('region')
    checkfilm(*data)
    states=get('states')
    require(len(states)==77,'state count')
    require(len(set(r['sha256'] for r in states))==77 and all(len(r['sha256'])==64 for r in states),'state hashes')
    for r in data[0]:
        if r['state']:
            require(one(states,inv=128,step512=r['step512'])['sha256']==r['state'],'cross-reference')
    adv=copy.deepcopy(raw)
    adv[40]['K']=str(float(adv[40]['K'])+.01)
    reject(lambda: checkgeo(adv,m),'extrinsic curvature')
    adv=get('branches')
    one(adv,inv=128,angular=64,kind='inner',step512=284)['lambda0']='0.0638'
    reject(lambda:checkbranch(adv),'branch')
    adv=get('critical')
    one(adv,inv=128,angular=64,h=.005)['source']='-0.21'
    reject(lambda:checkcritical(adv),'normal')
    adv=copy.deepcopy(data[1])
    adv[44]['step512']='280'
    reject(lambda:checkfilm(data[0],adv,*data[2:]),'missing or duplicated geometry')
    print('PASS BH4V archival reductions and 4 adverse controls')

def receipt(folder):
    items=(folder/'sha256.txt').read_text('ascii').splitlines()
    require(len(items)>20,'receipt')
    for item in items:
        hexd,file=item.split('  ')
        require(Path(file).name==file,'receipt name')
        b=(folder/file).read_bytes().replace(b'\r\n',b'\n')
        require(hashlib.sha256(b).hexdigest()==hexd,'digest '+file)
    print('PASS BH4V normalized source and table receipt')

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else root)
    if len(sys.argv)==1:receipt(root)
