import math,sys
sys.path.insert(0,'.')
from thin import thin
a=0.9; d=0.35; qx=d
qi=-a/d; xi=a*a/d
def E(x,y):
    ex=ey=0
    for X,s in ((qx,1.0),(xi,qi)):
        dx,dy=x-X,y; r3=(dx*dx+dy*dy)**1.5; ex+=s*dx/r3; ey+=s*dy/r3
    m=math.hypot(ex,ey); return ex/m,ey/m
def trace(t0):
    x,y=qx+0.17*math.cos(t0),0.17*math.sin(t0); pts=[(x,y)]; h=0.01
    for _ in range(3000):
        k1=E(x,y);k2=E(x+h/2*k1[0],y+h/2*k1[1]);k3=E(x+h/2*k2[0],y+h/2*k2[1]);k4=E(x+h*k3[0],y+h*k3[1])
        nx=x+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); ny=y+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        if math.hypot(nx,ny)>=a:
            lo,hi=0.0,1.0
            for _ in range(40):
                m=(lo+hi)/2; px,py=x+m*(nx-x),y+m*(ny-y)
                if math.hypot(px,py)<a: lo=m
                else: hi=m
            pts.append((x+lo*(nx-x),y+lo*(ny-y))); break
        x,y=nx,ny; pts.append((x,y))
    return pts
print(r"""% gauss_cavity: a charge inside a cavity in a neutral conductor (Vol IV Ch 3, fig:gauss-cavity)
% Spherical cavity (radius a = 0.9 cm) inside a conducting sphere (outer radius 1.75 cm), charge +q at
% d = 0.35 cm from the cavity centre.  Field lines in the cavity are computed (python3 script
% gen_cavity.py, RK4 on E/|E|): inside a spherical cavity the wall's induced charge acts like an image
% charge -q a/d at distance a^2/d from the centre on the same side, so the lines are those of q plus that
% image, traced until they reach the wall, which they meet at right angles.  The induced -q crowds on the
% near wall (one mark where each of 14 lines, leaving q at equal angles, lands).  The outer surface carries
% +q spread UNIFORMLY whatever the position of q (the metal screens the cavity), so outside the field is
% radial, as from q at the centre.  The dashed Gaussian surface lies inside the metal, where E = 0.
\begin{tikzpicture}""")
print(r"\fill[cMoon] (0,0) circle[radius=1.75];")
print(r"\fill[white] (0,0) circle[radius=0.9];")
print(r"\draw[conductor,fill=none] (0,0) circle[radius=1.75] (0,0) circle[radius=0.9];")
ends=[]
N=14
for k in range(N):
    t=2*math.pi*(k+0.5)/N
    p=trace(t); ends.append(p[-1])
    s=' '.join(f'({x:.3f},{y:.3f})' for x,y in p)
    print(r"\draw[E line=0.6,thin line] plot coordinates {%s};" % thin(s,0.06))
for x,y in ends:
    r=math.hypot(x,y); ux,uy=x/r,y/r; cx,cy=(a+0.08)*ux,(a+0.08)*uy
    print(r"\draw[cPrim,construction] (%.3f,%.3f) -- (%.3f,%.3f);" % (cx+0.06*uy,cy-0.06*ux,cx-0.06*uy,cy+0.06*ux))
for k in range(16):
    t=2*math.pi*(k+0.5)/16
    x,y=1.62*math.cos(t),1.62*math.sin(t)
    print(r"\draw[cCrim,construction] (%.3f,%.3f) -- ++(0.12,0) (%.3f,%.3f) -- ++(0,0.12);" % (x-0.06,y,x,y-0.06))
    if k%2==0:
        X,Y=1.75*math.cos(t),1.75*math.sin(t)
        print(r"\draw[cAcc,construction] (%.3f,%.3f) -- (%.3f,%.3f);\draw[cAcc,thin line,-bookhead] (%.3f,%.3f) -- (%.3f,%.3f);" % (X,Y,2.45*math.cos(t),2.45*math.sin(t),2.0*math.cos(t),2.0*math.sin(t),2.4*math.cos(t),2.4*math.sin(t)))
print(r"\draw[gaussian] (0,0) circle[radius=1.3];")
print(r"\pic[scale=0.8] at (%.2f,0) {pos charge};" % qx)
print(r"""\node[anchor=west,font=\footnotesize,align=left] at (2.7,1.35) {$+q$ spread uniformly\\ on the outer surface};
\draw[leader] (2.7,1.35) -- (40:1.75);
\node[anchor=west,font=\footnotesize,align=left] at (2.7,0.25) {Gaussian surface in\\ the metal: $\vE=0$, so\\ $q_{\text{enc}}=0$};
\draw[leader] (2.7,0.25) -- (12:1.3);
\node[anchor=west,font=\footnotesize,align=left] at (2.7,-1.05) {$-q$ on the cavity wall,\\ crowded near the charge};
\draw[leader] (2.7,-1.05) -- (-12:0.99);
\end{tikzpicture}""")
