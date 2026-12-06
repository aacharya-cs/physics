import math
def rk4(f,p,h):
    def n(v):
        L=math.hypot(*v); return (v[0]/L,v[1]/L) if L>0 else (0,0)
    k1=n(f(*p)); k2=n(f(p[0]+h/2*k1[0],p[1]+h/2*k1[1]))
    k3=n(f(p[0]+h/2*k2[0],p[1]+h/2*k2[1])); k4=n(f(p[0]+h*k3[0],p[1]+h*k3[1]))
    return (p[0]+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]), p[1]+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]))
def trace(f,seed,box,h=0.01,maxlen=40,close=True,stop=None):
    xmin,xmax,ymin,ymax=box; pts=[seed]; p=seed; s=0
    while s<maxlen:
        p=rk4(f,p,h); s+=abs(h); pts.append(p)
        if not(xmin<=p[0]<=xmax and ymin<=p[1]<=ymax): break
        if close and s>0.5 and math.hypot(p[0]-seed[0],p[1]-seed[1])<abs(h)*1.5:
            pts.append(seed); break
        if stop and stop(p): break
    return pts
def simplify(pts,tol=0.012):
    # keep points so that chord deviation < tol (Douglas-Peucker)
    if len(pts)<3: return pts
    a,b=pts[0],pts[-1]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
    dmax,imax=0,0
    for i in range(1,len(pts)-1):
        p=pts[i]
        d=abs(dy*(p[0]-a[0])-dx*(p[1]-a[1]))/L if L>1e-12 else math.hypot(p[0]-a[0],p[1]-a[1])
        if d>dmax: dmax,imax=d,i
    if dmax>tol:
        l=simplify(pts[:imax+1],tol); r=simplify(pts[imax:],tol); return l[:-1]+r
    return [a,b]
def coords(pts,fmt='%.2f'):
    out=[]; last=None
    for p in pts:
        s='('+(fmt%p[0])+','+(fmt%p[1])+')'
        if s!=last: out.append(s); last=s
    lines=[]; 
    for i in range(0,len(out),8): lines.append(' '.join(out[i:i+8]))
    return '\n    '.join(lines)
def simp(pts,tol=0.006,minpts=6):
    s=simplify(pts,tol)
    if len(s)<minpts:
        k=max(1,len(pts)//minpts); s=pts[::k]
        if s[-1]!=pts[-1]: s.append(pts[-1])
    return s
