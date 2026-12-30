import os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np
def load(p): return np.load(p.replace('.exr','.npy'))
def grade(x,bloom=.55,vig=.45,exp=1.0,sat=1.12):
    h,w=x.shape[:2]; x=np.nan_to_num(x)*exp
    b=np.clip(x-.85,0,12); acc=0
    for s,k in ((h/180,.5),(h/60,.32),(h/22,.2),(h/9,.10)): acc=acc+k*cv2.GaussianBlur(b,(0,0),s)
    x=x+bloom*acc
    x=1-np.exp(-x*1.25) ; x=np.power(np.clip(x,0,1),1/2.0)
    g=x.mean(2,keepdims=True); x=g+(x-g)*sat
    Y,X=np.mgrid[0:h,0:w]; r=((X/w-.5)**2*1.0+(Y/h-.5)**2*1.15); x=x*(1-vig*np.clip(r*2.2,0,1))[:,:,None]
    return np.clip(x,0,1)
def save(p,x): cv2.imwrite(p,(np.clip(x,0,1)[:,:,::-1]*255+.5).astype(np.uint8))
if __name__=='__main__':
    import sys; save(sys.argv[2],grade(load(sys.argv[1]),vig=.2))
