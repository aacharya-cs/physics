import math, pickle, sys
from laplace import *
g=pickle.load(open('fringe.pkl','rb'))
h=g.h; S=2.0  # drawing scale: 1 unit -> 2 cm
jp=[j for j in range(g.ny) if any(g.owner[j][i]==1 for i in range(g.nx))][0]
cols=[i for i in range(g.nx) if g.owner[jp][i]==1]; i0,i1=cols[0],cols[-1]
V=g.V
seg=[]  # (flux, seed x, seed y)
x,_=g.xy(i0-1,jp); seg.append((1-V[jp][i0-1], g.xy(i0,jp)[0]-0.5*h, g.xy(i0,jp)[1]))
for i in cols: seg.append((1-V[jp+1][i], g.xy(i,jp)[0], g.xy(i,jp)[1]+0.5*h))
seg.append((1-V[jp][i1+1], g.xy(i1,jp)[0]+0.5*h, g.xy(i1,jp)[1]))
for i in reversed(cols): seg.append((1-V[jp-1][i], g.xy(i,jp)[0], g.xy(i,jp)[1]-0.5*h))
tot=sum(s[0] for s in seg)
inner=sum(1-V[jp-1][i] for i in cols); print('inner fraction',inner/tot)
N=int(sys.argv[1]) if len(sys.argv)>1 else 30
targets=[(k+0.5)*tot/N for k in range(N)]
seeds=[]; c=0; k=0
for f,x,y in seg:
    while k<N and c+f>=targets[k]:
        seeds.append((x,y)); k+=1
    c+=f
xv,yv=2.25,1.25
def stop(x,y): return g.ownerat(x,y)==2 or abs(x)>xv or abs(y)>yv
out=[]
for (x,y) in seeds:
    p=trace(g,x,y,0.01,stop,6000)
    p=thin(p,0.03)
    st='E line=%.2f'%(0.5 if abs(x)<1.1 and y<0.3 else 0.3)
    out.append(tikz([(S*a,S*b) for a,b in p],st))
    if g.ownerat(*p[-1])!=2:   # left the view: add its mirror image, which arrives at the bottom plate
        q=[(S*a,-S*b) for a,b in reversed(p)]
        out.append(tikz(q,'E line=0.7'))
open('fringe_lines.tex','w').write('\n'.join(out)+'\n')
print(len(seeds))
