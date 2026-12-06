"""2D Laplace solver (SOR) and RK4 field-line tracer, standard library only.
Conductors are fixed-potential cells; outer boundary V=0 (stands in for infinity)."""
import math

class Grid:
    def __init__(s, x0, x1, y0, y1, h):
        s.x0, s.y0, s.h = x0, y0, h
        s.nx = int(round((x1-x0)/h))+1; s.ny = int(round((y1-y0)/h))+1
        s.V = [[0.0]*s.nx for _ in range(s.ny)]
        s.fixed = [[False]*s.nx for _ in range(s.ny)]
        s.owner = [[0]*s.nx for _ in range(s.ny)]
        for j in range(s.ny):
            for i in range(s.nx):
                if i in (0, s.nx-1) or j in (0, s.ny-1): s.fixed[j][i] = True
    def xy(s, i, j): return s.x0+i*s.h, s.y0+j*s.h
    def set_region(s, inside, val, tag):
        for j in range(s.ny):
            for i in range(s.nx):
                x, y = s.xy(i, j)
                if inside(x, y):
                    s.V[j][i] = val; s.fixed[j][i] = True; s.owner[j][i] = tag
    def solve(s, iters=800, w=1.92, tol=1e-6):
        V, F = s.V, s.fixed
        for it in range(iters):
            md = 0.0
            for j in range(1, s.ny-1):
                Vj, Vu, Vd, Fj = V[j], V[j+1], V[j-1], F[j]
                for i in range(1, s.nx-1):
                    if Fj[i]: continue
                    new = 0.25*(Vj[i-1]+Vj[i+1]+Vu[i]+Vd[i])
                    d = new-Vj[i]; Vj[i] += w*d
                    if abs(d) > md: md = abs(d)
            if md < tol: break
        return it
    def Vat(s, x, y):
        fx = (x-s.x0)/s.h; fy = (y-s.y0)/s.h
        i = min(max(int(fx), 0), s.nx-2); j = min(max(int(fy), 0), s.ny-2)
        tx, ty = fx-i, fy-j; V = s.V
        return (V[j][i]*(1-tx)*(1-ty)+V[j][i+1]*tx*(1-ty)+V[j+1][i]*(1-tx)*ty+V[j+1][i+1]*tx*ty)
    def E(s, x, y):
        e = s.h*0.5
        return (-(s.Vat(x+e, y)-s.Vat(x-e, y))/(2*e), -(s.Vat(x, y+e)-s.Vat(x, y-e))/(2*e))
    def ownerat(s, x, y):
        i = int(round((x-s.x0)/s.h)); j = int(round((y-s.y0)/s.h))
        if i < 0 or j < 0 or i >= s.nx or j >= s.ny: return -1
        return s.owner[j][i]

def trace(g, x, y, ds, stop, maxn=4000, sign=1):
    pts = [(x, y)]
    def f(x, y):
        ex, ey = g.E(x, y); m = math.hypot(ex, ey) or 1e-12
        return sign*ex/m, sign*ey/m
    for n in range(maxn):
        k1 = f(x, y); k2 = f(x+0.5*ds*k1[0], y+0.5*ds*k1[1])
        k3 = f(x+0.5*ds*k2[0], y+0.5*ds*k2[1]); k4 = f(x+ds*k3[0], y+ds*k3[1])
        x += ds*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6; y += ds*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6
        pts.append((x, y))
        if stop(x, y): break
    return pts

def thin(pts, mind):
    out = [pts[0]]
    for p in pts[1:-1]:
        if math.hypot(p[0]-out[-1][0], p[1]-out[-1][1]) >= mind: out.append(p)
    out.append(pts[-1]); return out

def tikz(pts, style, nd=3):
    fmt = '(%.'+str(nd)+'f,%.'+str(nd)+'f)'
    s = ' -- '.join(fmt % p for p in pts)
    return '\\draw[%s] %s;' % (style, s)
