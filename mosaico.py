import sys,glob,os; import bpy,numpy as np,cv2; from ficha import _npy; import nanquim
def carrega(p):
    i=bpy.data.images.load(os.path.abspath(p)); i.colorspace_settings.name='Non-Color'; w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); return a.reshape(h,w,4)[::-1,:,:3].copy()
if __name__=='__main__':
    fs=sys.argv[2:]; T=[cv2.resize((nanquim.nanquim(carrega(f))[:,:,::-1]*255).astype(np.uint8),(480,270)) for f in fs]
    while len(T)%4: T.append(np.zeros_like(T[0]))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[k:k+4]) for k in range(0,len(T),4)]))
