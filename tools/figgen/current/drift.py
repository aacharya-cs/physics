import random, math
random.seed(7)
N=14
segs=[]
for i in range(N):
    th=random.uniform(0,2*math.pi)
    t=random.expovariate(1.0)
    segs.append((th,t))
# scale thermal speed so the path fits
v0=0.55
def path(a):
    x,y=0.0,0.0
    pts=[(x,y)]; cols=[(x,y)]
    for th,t in segs:
        vx,vy=v0*math.cos(th),v0*math.sin(th)
        for k in range(1,7):
            s=t*k/6
            pts.append((x+vx*s-0.5*a*s*s, y+vy*s))
        x,y=pts[-1]; cols.append((x,y))
    return pts,cols
for a in (0.0,0.28):
    pts,cols=path(a)
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    print('a=',a,'xrange',min(xs),max(xs),'yrange',min(ys),max(ys),'end',cols[-1])
    print(' '.join(f'({x:.2f},{y:.2f})' for x,y in pts))
    print('COLL',' '.join(f'({x:.2f},{y:.2f})' for x,y in cols[1:-1]))
print(sum(t for _,t in segs))
