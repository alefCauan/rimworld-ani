import numpy as np
A_N,A_STOP,B_N,C_N=150,128,62,150
TB=A_N/24+1.0; TC=TB+B_N/24; DUR=TC+C_N/24+2.4
def fase(t): return (38*t+(96-38)*t*t/(2*5.4))/60
