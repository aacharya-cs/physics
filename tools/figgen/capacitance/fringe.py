import math, pickle, time
from laplace import *
h=0.03
g=Grid(-3.6,3.6,-3.3,3.3,h)
L=1.2; yp=0.3
g.set_region(lambda x,y: abs(x)<=L+1e-9 and abs(y-yp)<0.5*h, 1.0, 1)
g.set_region(lambda x,y: abs(x)<=L+1e-9 and abs(y+yp)<0.5*h, -1.0, 2)
t=time.time(); it=g.solve(1500,1.94,1e-7); print('iters',it,time.time()-t)
pickle.dump(g,open('fringe.pkl','wb'))
