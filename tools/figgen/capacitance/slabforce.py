import math
from laplace import *
h=0.02
g=Grid(-3.6,4.4,-3.0,3.0,h)
L=1.2; yp=0.3; er=4.0; xs0,xs1,ys=0.3,2.4,0.26
g.set_region(lambda x,y: abs(x)<=L+1e-9 and abs(y-yp)<0.5*h, 1.0, 1)
g.set_region(lambda x,y: abs(x)<=L+1e-9 and abs(y+yp)<0.5*h, -1.0, 2)
eps=[[ (er if (xs0<=g.xy(i,j)[0]<=xs1 and abs(g.xy(i,j)[1])<=ys) else 1.0) for i in range(g.nx)] for j in range(g.ny)]
V,F=g.V,g.fixed
w=1.9
for it in range(3000):
    md=0
    for j in range(1,g.ny-1):
        for i in range(1,g.nx-1):
            if F[j][i]: continue
            e=eps[j][i]
            a=0.5*(e+eps[j][i-1]); b=0.5*(e+eps[j][i+1]); c=0.5*(e+eps[j-1][i]); d=0.5*(e+eps[j+1][i])
            new=(a*V[j][i-1]+b*V[j][i+1]+c*V[j-1][i]+d*V[j+1][i])/(a+b+c+d)
            dd=new-V[j][i]; V[j][i]+=w*dd
            if abs(dd)>md: md=abs(dd)
    if md<1e-7: break
print('it',it)
import pickle; pickle.dump((g,eps),open('slab.pkl','wb'))
# seeds: top plate, by flux of D (eps * normal E), parts with x > 0.0
jp=[j for j in range(g.ny) if any(g.owner[j][i]==1 for i in range(g.nx))][0]
cols=[i for i in range(g.nx) if g.owner[jp][i]==1]; i1=cols[-1]
seg=[]
for i in cols: seg.append((eps[jp+1][i]*(1-V[jp+1][i]), g.xy(i,jp)[0], g.xy(i,jp)[1]+0.5*h))
seg.append((1-V[jp][i1+1], g.xy(i1,jp)[0]+0.5*h, g.xy(i1,jp)[1]))
for i in reversed(cols): seg.append((eps[jp-1][i]*(1-V[jp-1][i]), g.xy(i,jp)[0], g.xy(i,jp)[1]-0.5*h))
tot=sum(s[0] for s in seg); N=90
targets=[(k+0.5)*tot/N for k in range(N)]; seeds=[]; c=0; k=0
for f,x,y in seg:
    while k<N and c+f>=targets[k]: seeds.append((x,y)); k+=1
    c+=f
seeds=[s for s in seeds if s[0]>0.0]
print(len(seeds))
xa,xb,yv=-0.1,2.7,1.0; S=2.0
def stop(x,y): return g.ownerat(x,y)==2 or x<xa or x>xb or abs(y)>yv
out=[]
for x,y in seeds:
    p=thin(trace(g,x,y,0.005,stop,8000),0.02)
    out.append(tikz([(S*u,S*v) for u,v in p],'E line=0.35'))
    if g.ownerat(*p[-1])!=2:
        out.append(tikz([(S*u,-S*v) for u,v in reversed(p)],'E line=0.65'))
open('slabforce_lines.tex','w').write('\n'.join(out)+'\n')
