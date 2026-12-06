# fieldmap.py: field lines and equipotentials of point charges in a plane (RK4), for TikZ figures
import math
from thin import thin
class Map:
    def __init__(s,charges,box,h=0.01):
        s.q=charges; s.box=box; s.h=h
    def V(s,x,y): return sum(c/math.hypot(x-X,y-Y) for X,Y,c in s.q)
    def E(s,x,y):
        ex=ey=0.0
        for X,Y,c in s.q:
            dx,dy=x-X,y-Y; r3=(dx*dx+dy*dy)**1.5; ex+=c*dx/r3; ey+=c*dy/r3
        return ex,ey
    def inbox(s,x,y):
        x0,y0,x1,y1=s.box; return x0<=x<=x1 and y0<=y<=y1
    def near_neg(s,x,y,r=0.14):
        return any(c<0 and math.hypot(x-X,y-Y)<r for X,Y,c in s.q)
    def near_any(s,x,y,r):
        return any(math.hypot(x-X,y-Y)<r for X,Y,c in s.q)
    def step(s,f,x,y,h):
        k1=f(x,y);k2=f(x+h/2*k1[0],y+h/2*k1[1]);k3=f(x+h/2*k2[0],y+h/2*k2[1]);k4=f(x+h*k3[0],y+h*k3[1])
        return x+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]), y+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    def fline(s,x,y,sign=1,maxn=20000,stop_r=0.14):
        def f(x,y):
            ex,ey=s.E(x,y); m=math.hypot(ex,ey) or 1e-30; return sign*ex/m,sign*ey/m
        pts=[(x,y)]
        for _ in range(maxn):
            x,y=s.step(f,x,y,s.h); pts.append((x,y))
            if not s.inbox(x,y) or s.near_any(x,y,stop_r) and len(pts)>30: break
            ex,ey=s.E(x,y)
            if math.hypot(ex,ey)<1e-3: break
        return pts
    def equi(s,x,y,maxn=40000):
        def f(x,y):
            ex,ey=s.E(x,y); m=math.hypot(ex,ey) or 1e-30; return -ey/m,ex/m
        def g(x,y):
            a,b=f(x,y); return -a,-b
        x0,y0=x,y; V0=s.V(x,y)
        pts=[(x,y)]; closed=False
        for i in range(maxn):
            x,y=s.step(f,x,y,s.h)
            # correct back onto the level along E (one Newton step)
            ex,ey=s.E(x,y); e2=ex*ex+ey*ey
            dv=s.V(x,y)-V0; x+=dv*ex/e2; y+=dv*ey/e2
            pts.append((x,y))
            if i>50 and math.hypot(x-x0,y-y0)<1.5*s.h: closed=True; pts.append((x0,y0)); break
            if not s.inbox(x,y): break
        if closed: return [pts],True
        back=[(x0,y0)]; x,y=x0,y0
        for i in range(maxn):
            x,y=s.step(g,x,y,s.h)
            ex,ey=s.E(x,y); e2=ex*ex+ey*ey
            dv=s.V(x,y)-V0; x+=dv*ex/e2; y+=dv*ey/e2
            back.append((x,y))
            if not s.inbox(x,y): break
        return [back[::-1]+pts[1:]],False
    def root_x(s,level,a,b,y=0.0):
        fa=s.V(a,y)-level
        for _ in range(80):
            m=(a+b)/2; fm=s.V(m,y)-level
            if (fm>0)==(fa>0): a,fa=m,fm
            else: b=m
        return (a+b)/2
def tikz(pts,d=0.05):
    s=' '.join(f'({x:.3f},{y:.3f})' for x,y in pts)
    return thin(s,d)
