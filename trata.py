"""EXR -> quadro final em JPEG (t/), com a sombra dura aplicada"""
import glob,os,cv2,numpy as np; from mosaico import carrega; from nanquim import nanquim
os.makedirs('t',exist_ok=True)
P=dict(F=(.045,.14,1.25),H=(.045,.14,1.25),K=(.03,.12,1.4))
for p in sorted(glob.glob('q/[A-Z][0-9]*.exr')):
    n=os.path.basename(p)[:-4]; lo,hi,e=P.get(n[0],(.055,.16,1.25)); cv2.imwrite(f't/{n}.jpg',(nanquim(carrega(p),lo,hi,exp=e)[:,:,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97])
