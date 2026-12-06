import math,sys
sys.path.insert(0,'.')
from trace import *
BH=1/1.5**3
def B(x,y):
    r2=x*x+y*y; r=math.sqrt(r2); c=y/r
    f=1/r**3
    return (f*3*c*x/r, BH+f*(3*c*y/r-1))
box=(-2.8,2.8,-2.4,2.4)
R0=0.32
out=[]
stop=lambda p: math.hypot(*p)<R0
for x0 in [-2.75,-2.4,-2.0,-1.75,-1.0,-0.35,0.35,1.0,1.75,2.0,2.4,2.75]:
    if abs(x0)==1.5: x0=x0*1.0
    pts=trace(B,(x0,-2.4),box,h=0.01,maxlen=15,close=False,stop=stop)
    out.append(('in',x0,simp(pts,0.003)))
for ang in [50,57,68,82,98,112,123,130]:
    a=math.radians(ang); seed=(R0*1.05*math.cos(a),R0*1.05*math.sin(a))
    pts=trace(B,seed,box,h=0.01,maxlen=15,close=False,stop=stop)
    out.append(('out',ang,simp(pts,0.003)))
with open('neutral.out','w') as f:
    for kind,v,pts in out:
        f.write('%% %s %s end=(%.2f,%.2f)\n'%(kind,v,pts[-1][0],pts[-1][1]))
        f.write('\\draw[B line=0.5] plot coordinates {%s};\n'%coords(pts))
print(open('neutral.out').read().count('draw'))
