from pump import np,Path,obs
import math
def array(a):
    return str(a.tolist()).replace('[','{').replace(']','}')
def table(name,a,scale):
    return 'static const I '+name+''.join(f'[{i}]' for i in a.shape)+'='+array(np.rint(a*scale).astype('int64'))+';\n'
def make():
    d=np.zeros((76,38))
    for E in range(76):
        for k in range(E//2):
            i=2*k+E%2
            d[E,k]=.95/384*np.sqrt((i+1)*(i+2)*(E//2-k))
    a,b=obs(76)
    src=Path('screen.c').read_text().split('static I us(')[0]
    src+='static const I hr[5]={41,-20,19,-8,6},hi[5]={0,-1,0,0,-1};\n'
    src+=f'static const I factor={round(2**23/math.sqrt(2544))};\n'
    src+=table('psi',np.load('endpoint.npy').reshape(68,96),1)+table('mix',d,2**23)
    src+=table('signop',a.imag,2**18)+table('resp',b,2**18)
    src+=Path('mixer.c').read_text()+'\n'+Path('screen.c').read_text().splitlines()[-1]+'\n'
    Path('mixer_guest.c').write_text(src,newline='\n')
if __name__=='__main__':make()
