"""Decode every video frame with FFmpeg. Compare selected presentation frames to their independent source redraws."""
from pathlib import Path
import imageio_ffmpeg as ff,sys,numpy as np
from PIL import Image
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
from film_render import frame,need
for w,h in ((1280,720),(1920,1080)):
    path=Path(sys.argv[1])/f'Four-histories-{h}p.mp4'
    stream=ff.read_frames(str(path),pix_fmt='rgb24',output_params=['-threads','2'])
    meta=next(stream)
    need(meta['size']==(w,h) and abs(meta['fps']-24)<1e-5 and meta['codec']=='h264',meta)
    checkpoints={0:0,220:30,340:31,490:32,670:54,770:110,1005:240}
    count=0;errs=[]
    for i,raw in enumerate(stream):
        need(len(raw)==w*h*3,'length')
        if i in checkpoints:
            expected=frame(checkpoints[i]).resize((w,h),Image.Resampling.LANCZOS)
            actual=np.frombuffer(raw,dtype=np.uint8).reshape(h,w,3)
            err=np.mean(abs(actual.astype(float)-np.asarray(expected)))
            need(err<3.8,(i,err))
            errs.append(round(float(err),3))
            if h==1080 and '--preview' in sys.argv:
                Image.fromarray(actual).resize((960,540),Image.Resampling.LANCZOS).save('decoded'+str(i)+'.png')
        count+=1
    need(count==1006,(h,count))
    print('PASS',w,h,'24 fps, frames',count,'mean absolute channel errors',errs)
