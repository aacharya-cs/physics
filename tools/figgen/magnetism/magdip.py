import math,sys
sys.path.insert(0,'.')
from ell import loopB
from trace import *
a=0.34; NL=80; xs=[-1+2*(i+.5)/NL for i in range(NL)]
def Bmag(x,y):
    bx=by=0
    for x0 in xs:
        bz,br=loopB(a,x-x0,y); bx+=bz; by+=br
    return bx,by
def Edip(x,y):
    ex=ey=0
    for q,x0 in ((1,1.0),(-1,-1.0)):
        dx,dy=x-x0,y; r3=(dx*dx+dy*dy)**1.5; ex+=q*dx/r3; ey+=q*dy/r3
    return ex,ey
box=(-2.45,2.45,-1.75,1.75)
out=[]
out.append('% BAR MAGNET')
n=5
for i in range(n):
    rho=a*(i+0.5)/n
    for sg in (1,-1):
        seed=(0.0,sg*rho)
        f=lambda x,y:Bmag(x,y)
        fw=trace(f,seed,box,h=0.015,maxlen=30)
        closed = fw[-1]==seed
        if not closed:
            bw=trace(lambda x,y:tuple(-c for c in Bmag(x,y)),seed,box,h=0.015,maxlen=30,close=False)
            pts=bw[::-1]+fw[1:]
        else: pts=fw
        pts=simp(pts,0.003)
        pos='0.5' if closed else ['0.47','0.53','0.44','0.56','0.5'][i]
        out.append('\\draw[B line=%s] plot coordinates {%s};'%(pos, coords(pts)))
        print('mag',i,sg,closed,len(pts),file=sys.stderr)
out.append('% ELECTRIC DIPOLE')
m=14
for j in range(m):
    th=2*math.pi*(j+0.5)/m
    seed=(1.0+0.17*math.cos(th),0.17*math.sin(th))
    pts=trace(Edip,seed,box,h=0.01,maxlen=30,close=False,stop=lambda p:math.hypot(p[0]+1,p[1])<0.17)
    pts=simp(pts,0.003)
    out.append('\\draw[E line=%s] plot coordinates {%s};'%('0.5',coords(pts)))
open('magdip.out','w').write('\n'.join(out))
