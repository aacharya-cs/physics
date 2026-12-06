import math,sys
from fieldmap import Map,tikz
def dipole():
    m=Map([(-0.8,0,-1.0),(0.8,0,1.0)],(-3.0,-2.0,3.0,2.0))
    out=[]
    for lev in [2.4,1.2,0.6,0.25]:
        for sg in (1,-1):
            x=m.root_x(sg*lev,-0.79,0.79)
            curves,closed=m.equi(x,0.0)
            for c in curves: out.append(r"\draw[equipotential] plot coordinates {%s};"%tikz(c))
    out.append(r"\draw[equipotential] (0,-2.0) -- (0,2.0);")
    N=16
    for k in range(N):
        t=2*math.pi*(k+0.5)/N
        p=m.fline(0.8+0.16*math.cos(t),0.16*math.sin(t),1)
        out.append(r"\draw[E line=%s,thin line] plot coordinates {%s};"%(0.5 if m.near_any(*p[-1],0.2) else 0.35,tikz(p)))
    for k in range(N):
        t=2*math.pi*(k+0.5)/N
        p=m.fline(-0.8+0.16*math.cos(t),0.16*math.sin(t),-1)
        if not m.near_any(*p[-1],0.2):
            p=p[::-1]
            out.append(r"\draw[E line=0.65,thin line] plot coordinates {%s};"%tikz(p))
    return out
def like():
    m=Map([(-0.8,0,1.0),(0.8,0,1.0)],(-3.0,-2.0,3.0,2.0))
    out=[]
    # saddle at origin: V = 2/0.8 = 2.5
    for lev in [5.0,3.2]:
        for sg in (1,-1):
            x=m.root_x(lev,sg*0.79,sg*0.001)
            curves,closed=m.equi(x,0.0)
            for c in curves: out.append(r"\draw[equipotential] plot coordinates {%s};"%tikz(c))
    for lev in [2.2,1.6,1.15,0.85]:
        x=m.root_x(lev,0.81,3.0)
        curves,closed=m.equi(x,0.0)
        for c in curves: out.append(r"\draw[equipotential] plot coordinates {%s};"%tikz(c))
    N=16
    for X in (-0.8,0.8):
        for k in range(N):
            t=2*math.pi*(k+0.5)/N
            p=m.fline(X+0.16*math.cos(t),0.16*math.sin(t),1)
            out.append(r"\draw[E line=0.45,thin line] plot coordinates {%s};"%tikz(p))
    return out
which=sys.argv[1]
for l in (dipole() if which=='dipole' else like()): print(l)
