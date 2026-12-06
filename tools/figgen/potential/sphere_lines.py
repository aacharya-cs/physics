import math
R=0.9
def g(x,y):
    r=math.hypot(x,y); return y*y*(1+2*R**3/r**3)
def solve(x,c):
    lo=math.sqrt(max(0.0,R*R-x*x))+1e-9; hi=6.0
    if g(x,lo)>c: return None
    for _ in range(80):
        m=(lo+hi)/2
        if g(x,m)<c: lo=m
        else: hi=m
    return (lo+hi)/2
X0=3.0
out=[]
for yinf in [0.3,0.6,0.9,1.2,1.5,1.8,2.1]:
    c=yinf**2
    if c<3*R*R:
        yh=math.sqrt(c/3); xh=math.sqrt(R*R-yh*yh)
        segs=[(-X0,-xh,'L'),(xh,X0,'R')]
    else:
        segs=[(-X0,X0,'F')]
    for a,b,k in segs:
        n=60; pts=[]
        for i in range(n+1):
            # cluster near sphere
            t=i/n
            if k=='L': x=a+(b-a)*(1-(1-t)**2)
            elif k=='R': x=a+(b-a)*t**2
            else: x=a+(b-a)*t
            y=solve(x,c)
            if y is None:
                y=math.sqrt(max(0,R*R-x*x))
            pts.append((x,y))
        if k=='L': pts[-1]=(-xh,yh)
        if k=='R': pts[0]=(xh,yh)
        out.append((yinf,k,pts))
for yinf,k,pts in out:
    s=' '.join(f'({x:.3f},{y:.3f})' for x,y in pts[::2]+([pts[-1]] if len(pts)%2==0 else []))
    print(f'% y_inf={yinf} {k}')
    print(s)
