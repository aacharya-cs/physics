import pickle,sys
from laplace import *
g,eps=pickle.load(open('slab.pkl','rb'))
h=g.h; V=g.V
jp=[j for j in range(g.ny) if any(g.owner[j][i]==1 for i in range(g.nx))][0]
cols=[i for i in range(g.nx) if g.owner[jp][i]==1]; i1=cols[-1]
seg=[]
for i in cols: seg.append((eps[jp+1][i]*(1-V[jp+1][i]), g.xy(i,jp)[0], g.xy(i,jp)[1]+0.5*h))
seg.append((1-V[jp][i1+1], g.xy(i1,jp)[0]+0.5*h, g.xy(i1,jp)[1]))
for i in reversed(cols): seg.append((eps[jp-1][i]*(1-V[jp-1][i]), g.xy(i,jp)[0], g.xy(i,jp)[1]-0.5*h))
tot=sum(s[0] for s in seg); N=int(sys.argv[1])
targets=[(k+0.5)*tot/N for k in range(N)]; seeds=[]; c=0; k=0
for f,x,y in seg:
    while k<N and c+f>=targets[k]: seeds.append((x,y)); k+=1
    c+=f
seeds=[s for s in seeds if s[0]>-1.3]
print(len(seeds))
xa,xb,yv=-1.45,2.7,1.0; S=2.0
def stop(x,y): return g.ownerat(x,y)==2 or x<xa or x>xb or abs(y)>yv
out=[]
for x,y in seeds:
    p=thin(trace(g,x,y,0.005,stop,8000),0.02)
    inside=y<0.3
    out.append(tikz([(S*u,S*v) for u,v in p],'E line=%s'%('0.5' if inside else '0.3')))
    if g.ownerat(*p[-1])!=2:
        out.append(tikz([(S*u,-S*v) for u,v in reversed(p)],'E line=0.7'))
open('slabforce_lines.tex','w').write('\n'.join(out)+'\n')
