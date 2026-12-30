import numpy as np,post
def nanquim(x,lo=.055,hi=.16,vig=.55,bloom=.5,exp=1.25):
    """esmaga os escuros até o preto, com borda quase dura entre luz e sombra"""
    x=x*exp; l=x.max(2,keepdims=True); t=np.clip((l-lo)/(hi-lo),0,1); x=x*(t*t*(3-2*t))
    return post.grade(x,bloom=bloom,vig=vig,sat=1.08)
