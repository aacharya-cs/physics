import random, math, sys
N=18; v0=0.5
def make(seed):
    random.seed(seed)
    return [(random.uniform(0,2*math.pi), random.expovariate(1.0)) for _ in range(N)]
def path(segs,a):
    x,y=0.0,0.0; pts=[(x,y)]; cols=[]
    for th,t in segs:
        vx,vy=v0*math.cos(th),v0*math.sin(th)
        n=max(2,int(t*4)+1)
        for k in range(1,n+1):
            s=t*k/n; pts.append((x+vx*s-0.5*a*s*s, y+vy*s))
        x,y=pts[-1]; cols.append((x,y))
    return pts,cols
best=None
for seed in range(1,400):
    segs=make(seed); p,c=path(segs,0)
    ex,ey=c[-1]; xs=[q[0] for q in p]; ys=[q[1] for q in p]
    span=max(xs)-min(xs); spy=max(ys)-min(ys)
    T=sum(t for _,t in segs)
    if abs(ex)<0.15 and abs(ey)<0.6 and 1.2<span<2.2 and spy<1.6 and 15<T<22:
        best=seed; break
print('seed',best)
segs=make(best)
for a in (0.0,0.035):
    p,c=path(segs,a)
    xs=[q[0] for q in p]; ys=[q[1] for q in p]
    print('a',a,'x',round(min(xs),2),round(max(xs),2),'y',round(min(ys),2),round(max(ys),2),'end',[round(v,2) for v in c[-1]], 'T',sum(t for _,t in segs))
    print(' '.join(f'({x:.2f},{y:.2f})' for x,y in p))
    print('COLL',' '.join(f'({x:.2f},{y:.2f})' for x,y in c[:-1]))

segs=make(120)
out=[]
def emit(a,dx):
    p,c=path(segs,a)
    s=' '.join(f'({x+dx:.2f},{y:.2f})' for x,y in p)
    out.append(f'  \\draw[thin line,cPrim] plot[smooth,tension=0.2] coordinates {{{s}}};')
    out.append('  \\foreach \\p in {'+','.join(f'({x+dx:.2f},{y:.2f})' for x,y in c[:-1])+'} \\fill[cInk] \\p circle[radius=0.025];')
    out.append(f'  \\node[dot,cCrim] at ({dx:.2f},0) {{}};')
    ex,ey=c[-1]
    out.append(f'  \\node[dot,cPrim] at ({ex+dx:.2f},{ey:.2f}) {{}};')
    return ex,ey
e0=emit(0.0,0.0); e1=emit(0.07,3.0)
print('\n'.join(out)); print(e0,e1)
