"""Lossless viewport assembly and movie encoding. No interpolation of time or space."""
from pathlib import Path as P
from PIL import Image
import imageio_ffmpeg as ff
import numpy as np,hashlib,json,time,sys

def check(ok):
    if not ok:raise ArithmeticError('format, count or field check')

def frame(k):
    d=P(['even','odd'][k%2])/'frames'
    pic=Image.new('RGB',(3840,2160))
    for j in range(4):
        f=d/f'{4*k+j:03}.png'
        deadline=time.monotonic()+240
        while True:
            try:
                with Image.open(f) as tile:
                    check(tile.size==(1920,1080) and tile.mode=='RGB')
                    pic.paste(tile,(1920*(j%2),1080*(j//2)))
                break
            except OSError:
                if time.monotonic()>deadline:raise
                time.sleep(1)
    return pic
if __name__=='__main__':
    dest=P(sys.argv[1]);dest.mkdir(parents=True,exist_ok=True)
    movie=dest/'Spin-motion-4K.mp4'
    writer=None if '--check' in sys.argv else ff.write_frames(str(movie),(3840,2160),fps=24,codec='libx264',quality=None,
        macro_block_size=1,output_params=['-preset','veryfast','-crf','14','-threads','2','-movflags','+faststart'])
    if writer:writer.send(None)
    frames=[];fingerprints=[]
    for i in range(193):
        pic=frame(i);a=pic.tobytes()
        if i in (0,48,96,144,192):pic.save(dest/f'Frame-{i:03}.png')
        frames.append(hashlib.sha256(a).hexdigest())
        small=np.asarray(pic.resize((240,135),Image.Resampling.BOX))
        # Total of 240 playback frames including stationary bookends.
        for _ in range(12 if i==0 else 37 if i==192 else 1):
            if writer:writer.send(a)
            fingerprints.append(small)
        if i%24==0:print('encoded',i,flush=True)
    if writer:writer.close()
    check(len(set(frames))==193 and len(fingerprints)==240)
    stream=ff.read_frames(str(movie),output_params=['-vf','scale=240:135:flags=area'])
    meta=next(stream)
    check(meta['source_size']==(3840,2160) and meta['fps']==24)
    err=[]
    for i,raw in enumerate(stream):
        arr=np.frombuffer(raw,dtype='uint8').reshape(135,240,3)
        err.append(float(abs(arr.astype(int)-fingerprints[i]).mean()))
    print('decoded',len(err),max(err),flush=True)
    check(len(err)==240 and max(err)<4)
    rec=dict(total_frames=len(err),seconds=10,computed=len(frames),mean_thumbnail_error_max=max(err),
             movie_sha256=hashlib.sha256(movie.read_bytes()).hexdigest(),rgb_sha256=frames)
    P('movie.json').write_text(json.dumps(rec,indent=2)+'\n')
