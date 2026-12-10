## Author: PCov3r
#!/usr/bin/env python

import sys
from matplotlib.animation import FuncAnimation
from getsvg import *
from fourierseries import *
# from draw import *
# from draw_periodic import *
from draw_epicycles import *


def main(path, order, show=True):
    pts = fromsvg(path)
    
    # print("points")
    # print(pts)
    coeff = computeCoeff(pts, order)
    fig, ax, epi, Pointlist, Circlelist, Thetalist = processpath(coeff)
    if(show == False):
        hidefig(Pointlist, Circlelist)
    ani = FuncAnimation(fig, update, interval=1, blit=False, repeat=False, frames=361, fargs=[ax, epi, Pointlist, Circlelist, Thetalist])
    # Uncomment the following if you want to save the result as a gif
    #ani.save('./animation.gif', writer='pillow', fps=30)

    plt.show()

    
if __name__ == "__main__":
    path = "elephant.svg"
    order = int(50)
    showWindow = True
    if (showWindow):
            main(path, order, True)
    else :
            main(path, order, False)
