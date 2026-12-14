"""Independent calculations for the five article figures. No guest or network required."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':9.5,'axes.labelsize':10,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.edgecolor':'#697c86','pdf.fonttype':42,
                     'text.color':'#142e40','axes.labelcolor':'#142e40',
                     'xtick.color':'#435461','ytick.color':'#435461'})
navy='#183c55'
teal='#00776c'
orange='#b4481e'
def need(x,name):
    if not x:raise ArithmeticError(name)
def save(f,s):
    f.savefig(root/(s+'.pdf'),metadata={'Title':s,'CreationDate':None})
    plt.close(f)

def record():
    n=254
    t=np.arange(n+1)
    d=.004
    a=np.cos(np.minimum(t,n-t)*d)**2
    inversion=np.cos(np.pi*t/n)**2
    need(abs(a.min()-.763385)<5e-7,'floor')
    cp=np.eye(3)[[1,0,2]]
    cm=np.eye(3)[[2,1,0]]
    L=cp@cm
    u,v=np.eye(3)[1:]
    need(np.array_equal(cp@L@u,u) and np.array_equal(cm@L@v,u),'cyclic')
    z=np.pi/(2*n)
    A=(1+2*np.cos(z))/3
    B=(1-np.cos(z)+np.sqrt(3)*np.sin(z))/3
    C=(1-np.cos(z)-np.sqrt(3)*np.sin(z))/3
    W=np.array([[A,B,C],[C,A,B],[B,C,A]])
    R=np.linalg.matrix_power(W,n)
    need(np.linalg.norm(cp@R@u-cm@R@v)<1e-12 and np.allclose(np.diag(R)**2,1/9,atol=1e-12,rtol=0),'blank')
    # Noncommensurate endpoints. Check signs of the successive increments.
    for m,d0,last in [(11,.14,.33),(17,.24,.923),(8,.1,.8),(254,.004,0.)]:
        deg=[min(np.pi/2,j*d0,last+(m-j)*d0) for j in range(m+1)]
        need(abs(deg[-1]-last)<1e-12 and max(abs(np.diff(deg)))<=d0+1e-12,'path')
        P=np.eye(2)
        for j,phi in enumerate(np.diff(deg)):
            x,y=np.cos(phi),np.sin(phi)
            P=np.array([[x,-y],[y,x]])@P
            need(abs(P[0,0]**2-np.cos(deg[j+1])**2)<1e-12,'rotation')
    f,ax=plt.subplots(figsize=(6.48,2.58))
    f.subplots_adjust(left=.1,bottom=.21,top=.81,right=.97)
    ax.set(yticks=[0,.25,.5,.75,1],xticks=[0,64,127,190,254],xlim=(0,n),ylim=(-.04,1.06),
           ylabel='Correct label',xlabel='Storage step')
    ax.grid(axis='y',color='#e0e8e8')
    ax.plot(t,np.ones_like(t),color=navy,lw=1.8,label='Identity')
    ax.plot(t,inversion,color=orange,lw=2.1,label='Rotation π / 254')
    ax.plot(t,a,color=teal,linestyle='--',lw=2,label='Sharp floor at d = 0.004')
    for y,color in [(a.min(),teal),(0,orange)]: ax.scatter([127],[y],s=21,c=color,zorder=5)
    ax.annotate('0.7634',(127,a.min()),xytext=(0,-15),textcoords='offset points',ha='center',color=teal)
    ax.legend(loc='lower center',bbox_to_anchor=(.5,1.),ncol=3,frameon=False,fontsize=9)
    save(f,"storage")
    print('Storage',a.min(),float(np.max(abs(np.diag(R)**2-1/9))))

def film():
    # Literal site arrays, constructed directly from the four initial conditions.
    x=np.arange(-1200,1200)
    bg=np.stack([(a>>(x%6))&1 for a in (38,11)]).astype(np.uint8)
    def mark(z,i,a,b):
        z[:,1200+i:1208+i]^=((np.array([[a],[b]])>>np.arange(8))&1).astype(np.uint8)
    def advance(pair,n):
        a,b=pair
        xx=[a,b]
        for _ in range(n):
            a,b=b,a^b^(np.roll(b,-1)|np.roll(b,1))
            xx.append(b)
        return np.array(xx)
    need(np.array_equal(advance(bg,12)[12:],bg),'period')
    for w in (0,1):
        pair=[]
        for alt in (0,1):
            u=bg.copy()
            for i in [13,118]+([-32] if w else []):mark(u,i,1,1)
            for m in [(21,0,15),(182,15,0),(-324+6*alt,3,6),(-108+6*alt,3,6),
                      ([(2,15,0),(3,0,15)],[(-1,78,23),(1,3,61)])[alt][w]]:mark(u,*m)
            a=advance(u,684)
            v=u.copy()
            v[0,1202]^=1
            y=advance(v,29)[30,1209]
            need((a[0,1202],a[30,1209],a[240,1209],a[30,1209]^y)==(w*(1-alt),w,w,max(w,alt)),'contrasts')
            groups=[[(-284,1,1),(-182,1,1)]+([(-326,1,1)] if w else [])+([(-293,1,1)] if alt else []),
                    [[(2,15,0),(3,0,15)][w],(20,15,0),(177,0,15)],[(246-6*w,3,6),(462-6*w,3,6)]]
            all3=bg.copy()
            for marks,d in zip(groups,(-6,0,12)):
                unit=bg.copy()
                for m in marks:mark(unit,*m);mark(all3,*m)
                need(np.array_equal(advance(unit,12)[12:],np.roll(unit,d,axis=1)),'translation')
            need(np.array_equal(all3,a[600:602]),'decomposition')
            for t in (168,426,600):
                need(np.array_equal(a[t:t+2,1189:1230],all3[:,1189:1230]),'local restoration')
            pair.append(a)
        z=pair[0]^pair[1]
        need(not z[:30,1205:].any() and not z[30:,1187:].any(),'observations')
        print('Film',w,'rightmost disagreement',np.nonzero(z[:30])[1].max()-1200,np.nonzero(z[30:])[1].max()-1200)
        if not w: film0=z
    f,axes=plt.subplots(1,2,figsize=(6.5,2.84),gridspec_kw={'width_ratios':[1.1,1]})
    f.subplots_adjust(left=.106,right=.97,top=.845,bottom=.21,wspace=.35)
    for ax,lo,hi,nt,title in zip(axes,[-365,-38],[60,18],[600,55],['A   Full interval','B   Near the source']):
        t=[0,29.5,29.5,nt];cut=[5,5,-13,-13]
        ax.fill_betweenx(t,cut,hi,color='#daeee9',lw=0)
        ax.plot(cut,t,color=teal,lw=1.0)
        rows,cols=np.nonzero(film0[:nt+1,1200+lo:1201+hi])
        ax.scatter(cols+lo,rows,s=1.4 if nt>100 else 6,linewidths=0,marker='s',color=orange)
        ax.set(xlim=(lo,hi),ylim=(nt,0),xlabel='Site',ylabel='Row')
        ax.set_title(title,loc='left',fontsize=10,fontweight='bold')
    axes[1].scatter([9],[30],c=navy,marker='o',s=24)
    axes[1].annotate('Y',(9,30),xytext=(4,4),textcoords='offset points',color=navy)
    save(f,'film')

def capacity():
    H=np.array([[0,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2.]])
    Q=np.eye(4)[[1,0,3,2]]
    def prop(H):
        a,b=np.linalg.eigh(H)
        return (b*np.exp(-1j*a))@b.T
    def run(row,b):
        u=np.eye(4)
        first=0
        for c,p in zip(map(int,row[6:]),(1,1,-1,1,-1,1),strict=True):
            u=prop(.020*H+b*p*np.pi*Q/2)@prop(.001*(c-10-first)*H)@u
            first=c+10
        return prop(.001*(8000-first)*H)@u
    with (root/'evidence'/'cross_schedule.csv').open() as g: rows=list(csv.reader(g))[1:]
    x=np.array([r[2:6] for r in rows],int)
    m=x[:8]@x[8:].T
    ideal=m/np.linalg.norm(x[8:],axis=1)
    weight=m*np.where(np.arange(28)<12,6,1)
    ops=np.zeros((8,28,4,4),complex)
    for b in (1,-1):
        u=np.array([run(r,b) for r in rows])
        w=u[None,8:]@u[:8,None]
        ops+=w.conj().swapaxes(-1,-2)@Q@w/2
    Q0=np.eye(4)[:,::2]
    errs=[]
    for s in (-1,1):
        v=(Q0+s*Q@Q0)/np.sqrt(2)
        obs=s*v.T@ops@v
        errs.append(np.max(abs(np.linalg.eigvalsh(obs-ideal[...,None,None]*np.eye(2))),axis=-1))
        a,b=np.linalg.eigvalsh(np.einsum('ij,ijxy->xy',weight,obs)/384)
        need(.67322<a<=b<.67386,'score')
        print('Memory',s,a,b)
    error=np.maximum(*errs)
    need(error.max()<.011 and error.shape==(8,28),'residual')
    print('Maximum cell discrepancy',error.max())
    f,ax=plt.subplots(figsize=(6.48,2.6))
    f.subplots_adjust(left=.076,right=.98,bottom=.23,top=.86)
    im=ax.imshow(error*1000,cmap='viridis',vmin=0,vmax=11,interpolation='nearest',aspect='auto')
    ax.axvline(11.5,color='white',lw=1.5)
    ax.set(yticks=range(8),yticklabels=['1+','1−','2+','2−','3+','3−','4+','4−'],xticks=[0,3,7,11,12,15,19,23,27],
           xticklabels=[1,4,8,12,13,16,20,24,28],xlabel='Suffix column')
    ax.text(5.5,-1.05,'Pairs',ha='center');ax.text(19.5,-1.05,'Triples',ha='center')
    ax.tick_params(length=0,labelsize=8)
    bar=f.colorbar(im,ax=ax,pad=.03,fraction=.065)
    bar.set_label('Error × 1,000',size=9)
    save(f,'cell-errors')


def spaceTime():
    import sys
    sys.path.insert(0,str(root/'evidence'))
    from lattice import replay
    from matplotlib.patches import Rectangle
    a=replay()
    f,ax=plt.subplots(2,4,figsize=(7.04,3.85),sharey=True,sharex=True)
    f.subplots_adjust(left=.094,right=.988,bottom=.17,top=.87,hspace=.15,wspace=.19)
    for i in range(4):
        for j in range(2):
            p=ax[j,i]
            delta=a[i,0,:55]^(a[0,0,:55] if j==0 else a[i,1,:55])
            if j==0:
                cut=np.where(np.arange(55)<30,5,-13)
                visible=np.arange(-40,24)[None,:]>=cut[:,None]
                need(not (delta*visible).any(),'observation')
                delta=2*delta+visible.astype(int)
                cmap=ListedColormap(['#eff0ed','#c3e3db',orange])
            else:cmap=ListedColormap(['#eff0ed',navy])
            p.imshow(delta,cmap=cmap,extent=(-40.5,23.5,54.5,-.5),aspect='auto',interpolation='nearest',vmin=0,vmax=2-j)
            p.add_patch(Rectangle((6.6,27.6),4.8,4.8,fill=False,lw=.95,color=teal if j==0 else orange))
            p.set(xticks=[-35,-13,9,21],yticks=[0,15,30,45,54])
            p.tick_params(labelsize=8,length=2,pad=2)
            if i==0:p.set_ylabel(['Factual row','Flip test row'][j],size=9)
            if j==0:p.set_title('ABCD'[i]+'    S = '+str(i//2),loc='left',fontsize=10,color=navy,weight='bold')
            if j==1:p.set_xlabel('Site',size=9)
    save(f,'histories')

def intervalPlot():
    import re
    lines=(root/'evidence/area.log').read_text(encoding='utf8').splitlines()
    samples=[(int(s.split()[0])/10000,float(s.split('[')[1].split()[0]),float(s.split('[')[2].split()[0]))
             for s in lines if re.match(r'^-?\d+ \[',s)]
    need(len(samples)==65,'area nodes')
    x,y,z=np.array(samples).T
    f,ax=plt.subplots(1,2,figsize=(7.1,2.9))
    f.subplots_adjust(left=.097,right=.974,bottom=.22,top=.84,wspace=.30)
    for p in ax:
        p.axvline(0,color='#b8c9c6',lw=1)
        p.set(xlim=(-1.03,1.03),xticks=[-1,-.5,0,.5,1])
        p.tick_params(labelsize=8,length=2)
        p.set_xlabel('Area change (%)',size=9)
    ax[0].plot(x,y,color=teal,lw=1.4,marker='.',ms=3)
    ax[0].axhline(2/3,color=navy,lw=1.0,ls='--')
    ax[0].axhline(.670,color=orange,lw=1.0,ls='--')
    ax[0].set(ylim=(.6661,.6744),yticks=[.667,.669,.671,.673])
    ax[0].text(.95,.66692,'Trit ceiling',ha='right',color=navy,fontsize=8)
    ax[0].text(.95,.66925,'Decision threshold',ha='right',color=orange,fontsize=8)
    ax[1].plot(x,z*1000,color=navy,lw=1.4,marker='.',ms=3)
    ax[1].axhline(12.5,color=orange,lw=1,ls='--')
    ax[1].text(.05,13.35,'Pair repair limit',ha='center',color=orange,fontsize=8,
               bbox=dict(facecolor='white',edgecolor='none',pad=.3))
    ax[1].set(ylim=(7,35),yticks=[10,15,20,25,30,35])
    for p,label in zip(ax,['Minimum score','Largest cell error × 1,000']):
        p.set_title(label,loc='left',color=navy,fontsize=10,weight='bold')
    save(f,'intervals')

if __name__=='__main__':
    record()
    film()
    capacity()
    spaceTime()
    intervalPlot()
