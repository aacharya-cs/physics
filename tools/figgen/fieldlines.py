#!/usr/bin/env python3
"""Trace electric field lines in the plane of point charges with RK4 on E/|E|,
and write TikZ figure files (figures/vol4/ef_lines_*.tex) with the coordinates."""
from math import *
OUT=__import__('os').path.join(__import__('os').path.dirname(__file__),'..','..','figures','vol4','')
UNIT=1.15   # cm per unit

def field(ch,x,y):
    ex=ey=0.0
    for (q,cx,cy) in ch:
        dx,dy=x-cx,y-cy; r2=dx*dx+dy*dy; r3=r2**1.5
        ex+=q*dx/r3; ey+=q*dy/r3
    return ex,ey

def dirn(ch,x,y,s):
    ex,ey=field(ch,x,y); m=hypot(ex,ey)
    return s*ex/m, s*ey/m

def trace(ch,x,y,sign,h,W,Hh,rstop=0.12,big=6.0,nmax=20000):
    pts=[(x,y)]
    for i in range(nmax):
        k1=dirn(ch,x,y,sign)
        k2=dirn(ch,x+h/2*k1[0],y+h/2*k1[1],sign)
        k3=dirn(ch,x+h/2*k2[0],y+h/2*k2[1],sign)
        k4=dirn(ch,x+h*k3[0],y+h*k3[1],sign)
        x+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        pts.append((x,y))
        hit=None
        for (q,cx,cy) in ch:
            if q*sign<0 and hypot(x-cx,y-cy)<rstop: hit=(cx,cy)
        if hit:
            # end on the charge's rim
            cx,cy=hit; d=hypot(x-cx,y-cy); pts[-1]=(cx+(x-cx)/d*rstop*0.999,cy+(y-cy)/d*rstop*0.999)
            break
        if abs(x)>big*W or abs(y)>big*Hh: break
    return pts

def clip_pieces(pts,W,Hh):
    pieces=[];cur=[]
    for (x,y) in pts:
        if abs(x)<=W and abs(y)<=Hh: cur.append((x,y))
        else:
            if len(cur)>2: pieces.append(cur)
            cur=[]
    if len(cur)>2: pieces.append(cur)
    return pieces

def thin(p,ds=0.06):
    out=[p[0]]
    for q in p[1:-1]:
        if hypot(q[0]-out[-1][0],q[1]-out[-1][1])>=ds: out.append(q)
    out.append(p[-1]); return out

def length(p): return sum(hypot(p[i+1][0]-p[i][0],p[i+1][1]-p[i][1]) for i in range(len(p)-1))

def write(name,header,ch,seeds,W,Hh,labels,extra='',h=0.01):
    lines=[]
    for (x,y) in seeds:
        pts=trace(ch,x,y,+1,h,W,Hh)
        for pc in clip_pieces(pts,W,Hh):
            if length(pc)<0.25: continue
            lines.append(thin(pc))
    with open(OUT+name+'.tex','w') as f:
        f.write(header)
        f.write('\\begin{tikzpicture}[x=%.2fcm,y=%.2fcm]\n'%(UNIT,UNIT))
        f.write('  \\draw[guide] (%.2f,%.2f) rectangle (%.2f,%.2f);\n'%(-W,-Hh,W,Hh) if False else '')
        for p in lines:
            pos=0.5
            f.write('  \\draw[E line=%.2f] '%pos+' -- '.join('(%.3f,%.3f)'%(x,y) for (x,y) in p)+';\n')
        for (q,cx,cy) in ch:
            pic='pos charge' if q>0 else 'neg charge'
            sc=1.0 if abs(q)<1.5 else 1.3
            f.write('  \\pic[scale=%.1f] at (%.2f,%.2f) {%s};\n'%(sc,cx,cy,pic))
        f.write(labels); f.write(extra)
        f.write('\\end{tikzpicture}\n')
    print(name,len(lines),'lines')

def seeds_around(cx,cy,n,r=0.13,off=0.0):
    return [(cx+r*cos(2*pi*(i+off)/n),cy+r*sin(2*pi*(i+off)/n)) for i in range(n)]

W,Hh=3.0,2.4
common='% Traced numerically (python3, RK4 on E/|E|, step 0.01) by tools/figgen/fieldlines.py; the coordinates below are its output, in units of the half-separation a.\n% Lines start at equal angles around each positive charge, in the plane of the charges.  In a\n% plane drawing of a 3D field the spacing shows the field strength only roughly.\n'
# dipole
ch=[(1,-1,0),(-1,1,0)]
write('ef_lines_dipole','% ef_lines_dipole: field lines of an electric dipole, +q at (-a,0) and -q at (+a,0) (Vol IV Ch 2, fig:ef-lines-dipole)\n'+common,
      ch,seeds_around(-1,0,16,off=0.5),W,Hh,
      '  \\node[knockout,anchor=north] at (-1,-0.17) {$+q$};\n  \\node[knockout,anchor=north] at (1,-0.17) {$-q$};\n')
# like charges
ch=[(1,-1,0),(1,1,0)]
def drop_axis(seeds,cx,toward,tol=0.25):
    # drop the seeds aimed (within tol rad) at the other charge: they run into the neutral point
    out=[]
    for (x,y) in seeds:
        a=atan2(y,x-cx)
        if abs(atan2(sin(a-toward),cos(a-toward)))>tol: out.append((x,y))
    return out
write('ef_lines_like','% ef_lines_like: field lines of two equal positive charges at (-a,0) and (+a,0) (Vol IV Ch 2, fig:ef-lines-like)\n% The field is zero at the midpoint (a neutral point), where no line passes.\n'+common,
      ch,drop_axis(seeds_around(-1,0,16,off=0.5),-1,0.0)+drop_axis(seeds_around(1,0,16,off=0.5),1,pi),W,Hh,
      '  \\node[knockout,anchor=north] at (-1,-0.17) {$+q$};\n  \\node[knockout,anchor=north] at (1,-0.17) {$+q$};\n  \\node[dot] at (0,0) {};\n  \\node[anchor=north,inner sep=3pt,font=\\footnotesize] at (0,-0.08) {$E=0$};\n')
# +2q and -q
ch=[(2,-1,0),(-1,1,0)]
# neutral point: for +2q at -1, -q at +1: on the axis beyond -q at x where 2/(x+1)^2 = 1/(x-1)^2 -> x = (sqrt2+1)/(sqrt2-1)=5.83 (outside the window)
write('ef_lines_2q','% ef_lines_2q: field lines of +2q at (-a,0) and -q at (+a,0) (Vol IV Ch 2, fig:ef-lines-2q)\n% 24 lines leave +2q (twice as many as would leave +q); about half end on -q, the rest\n% leave the drawing towards infinity.  The neutral point is on the axis at x = 5.83a, outside the window.\n'+common,
      ch,seeds_around(-1,0,24,off=0.5),W,Hh,
      '  \\node[knockout,anchor=north] at (-1,-0.22) {$+2q$};\n  \\node[knockout,anchor=north] at (1,-0.17) {$-q$};\n')
