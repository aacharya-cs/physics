import math,sys
sys.path.insert(0,'.')
from trace import *
def field(mur):
    beta=(mur-1)/(mur+2); kin=3*mur/(mur+2)
    def B(x,y):
        r2=x*x+y*y
        if r2<1: return (0.0,kin) if kin>0 else (0.0,1e-9)
        r=math.sqrt(r2); c=y/r; f=beta/r**3
        return (f*3*c*x/r, 1+f*(3*c*y/r-1))
    return B
out=[]
box=(-1.9,1.9,-2.0,2.0)
for mur,name in ((3.0,'para'),(0.4,'dia'),(0.0,'super')):
    B=field(mur); out.append('%% %s mu_r=%g'%(name,mur))
    for x0 in [-1.7,-1.3,-0.95,-0.6,-0.25,0.25,0.6,0.95,1.3,1.7]:
        if mur==3.0: pass
        pts=trace(B,(x0,-2.0),(-1.95,1.95,-2.01,2.01),h=0.01,maxlen=12,close=False)
        pts=simp(pts,0.003)
        out.append('\\draw[B line=0.2] plot coordinates {%s};'%coords(pts))
open('sphere.out','w').write('\n'.join(out))
# check inside line counts for para: flux through sphere
