from relative_replay import loss,state,readout,amp,np,Path
def make():
    r=loss(state()).reshape(2,76,2,76)
    f=readout()
    def bands(v):return np.array([2*np.diag(f*v.T,k).real.sum() for k in range(23)])
    x=bands(r[0,:,1,:]+r[1,:,0,:])
    y=bands(1j*(r[1,:,0,:]-r[0,:,1,:]))
    w=np.diag(r[0,:,0,:]-r[1,:,1,:]).real
    h=amp(23,.032)
    src=Path('screen.c').read_text().split('static I us(')[0]
    for name,v in zip(('sr','si','signal','Xk','Yk','weights'),(h.real,h.imag,amp(23,0,True).real,x,y,w)):
        src+='static const I '+name+'[]={'+','.join(map(str,np.rint(v*2**30).astype('int64')))+'};\n'
    src+=Path('arm.c').read_text()+'\n'+Path('screen.c').read_text().splitlines()[-1]+'\n'
    Path('arm_guest.c').write_text(src,newline='\n')
if __name__=='__main__':make()
