import math
from laplace import *
h=0.025
g=Grid(-4,4,-3.5,3.5,h)
cx,cy,a,b,th=-1.05,0.0,0.32,0.62,math.radians(18)
def ell(x,y,cx,th):
    dx,dy=x-cx,y-cy; c,s=math.cos(th),math.sin(th)
    u=c*dx+s*dy; v=-s*dx+c*dy
    # a slightly egg-shaped body: wider at the bottom
    bb=a*(1+0.25*(v<0))
    return (u/bb)**2+(v/b)**2<=1
g.set_region(lambda x,y: ell(x,y,cx,th),1.0,1)
g.set_region(lambda x,y: ell(-x,y,cx,th),-1.0,2)
print(g.solve(2000,1.93,1e-7))
V=g.V; bnd=[]
for j in range(1,g.ny-1):
    for i in range(1,g.nx-1):
        if g.owner[j][i]!=1: continue
        for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
            if not g.fixed[j+dj][i+di]:
                x,y=g.xy(i+0.5*di,j+0.5*dj)
                bnd.append((math.atan2(y-cy,x-cx),1-V[j+dj][i+di],x,y))
bnd.sort(); tot=sum(f for _,f,_,_ in bnd)
N=18; targets=[(k+0.5)*tot/N for k in range(N)]; seeds=[]; c=0; k=0
for an,f,x,y in bnd:
    while k<N and c+f>=targets[k]: seeds.append((x,y)); k+=1
    c+=f
xv,yv=2.6,1.75; S=1.0
def stop(x,y): return g.ownerat(x,y)==2 or abs(x)>xv or abs(y)>yv
out=[]
for x,y in seeds:
    p=thin(trace(g,x,y,0.01,stop,8000),0.03)
    out.append(tikz([(S*u,S*v) for u,v in p],'E line'))
    if g.ownerat(*p[-1])!=2:
        out.append(tikz([(-S*u,S*v) for u,v in reversed(p)],'E line=0.7'))
# outline of conductors as polygons
def outline(sign):
    pts=[]
    for k in range(73):
        t=2*math.pi*k/72; c,s=math.cos(th),math.sin(th)
        v=b*math.sin(t); bb=a*(1+0.25*(v<0)); u=bb*math.cos(t)
        x=cx+c*u-s*v; y=cy+s*u+c*v
        pts.append((sign*x,y))
    return pts
out.append(tikz(outline(1),'conductor')+'% +Q')
out.append(tikz(outline(-1),'conductor')+'% -Q')
open('pair_lines.tex','w').write('\n'.join(out)+'\n')
