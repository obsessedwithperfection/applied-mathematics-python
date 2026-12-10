import matplotlib.pyplot as plt
import numpy as np

angle = np.linspace(0, 2*np.pi, 361)
print("angle")
print(angle)
drawx = []
drawy = []

def processpath(coeffs):
    a, b, c, d = coeffs
    fig, ax = plt.subplots()
    ax.set_aspect("equal")
    
    drawpt, = ax.plot([], [], 'g-', lw=2)
    
    Ncoeff = len(a)
    X = np.zeros_like(angle)
    Y = np.zeros_like(angle)
    
    for i, t in enumerate(angle):
        xt = 0
        yt = 0
        for k in range(1, Ncoeff + 1):
            xt += a[k] * np.cos(k * t) + b[k] * np.sin(k * t)
            yt += c[k] * np.cos(k * t) + d[k] * np.sin(k * t)
        X[i] = xt
        Y[i] = yt
        
    ax.set_xlim([np.min(X) * 1.1, np.max(X) * 1.1])
    ax.set_ylim([np.min(Y) * 1.1, np.max(Y) * 1.1])
    
    return fig, ax, drawpt, [], [], [X, Y]

def update(i, ax, drawpt, Pointlist, Circlelist, Thetalist):
    if len(Thetalist) == 2:
        X, Y = Thetalist
        if i < len(X):
            drawx.append(X[i])
            drawy.append(Y[i])
            drawpt.set_data(drawx, drawy)

def hidefig(Pointlist, Circlelist):
    pass

def clearfig(Pointlist, Circlelist):
    drawx.clear()
    drawy.clear()