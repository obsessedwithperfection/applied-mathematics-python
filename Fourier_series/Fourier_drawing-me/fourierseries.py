import numpy as np

def computeCoeff(z, Ncoeff, Tau=2*np.pi):
    N = len(z)
    print("N")
    print(N)
    x = [pt.real for pt in z]
    y = [pt.imag for pt in z]
    
    a, b, c, d = {}, {}, {}, {}
    
    for k in range(1, Ncoeff + 1):
        ak, bk, ck, dk = 0, 0, 0, 0
        for t in range(N):
            angle = k * (t / N) * Tau
            ak += x[t] * np.cos(angle)
            bk += x[t] * np.sin(angle)
            ck += y[t] * np.cos(angle)
            dk += y[t] * np.sin(angle)
            
        a[k] = (2 / N) * ak
        b[k] = (2 / N) * bk
        c[k] = (2 / N) * ck
        d[k] = (2 / N) * dk
        
    return a, b, c, d