# Field lines of a finite solenoid (sum of circular loops, exact loop field via
# complete elliptic integrals computed with the AGM), traced by RK4 on B/|B|.
import math
def KE(m):
    # complete elliptic integrals K(m), E(m), parameter m = k^2, by AGM
    a=1.0; b=math.sqrt(1-m); c=math.sqrt(m); s=0.5*c*c; p=1.0
    while abs(c)>1e-12:
        an=(a+b)/2; bn=math.sqrt(a*b); c=(a-b)/2; p*=2; s+=0.5*p*c*c/ 1.0 if False else 0; a,b=an,bn
    K=math.pi/(2*a)
    # E via series with AGM: redo properly
    a=1.0; b=math.sqrt(1-m); summ=m/2; pw=0.5
    while True:
        an=(a+b)/2; bn=math.sqrt(a*b); cn=(a-b)/2
        pw*=2; summ+=pw*cn*cn
        a,b=an,bn
        if abs(cn)<1e-14: break
    E=K*(1-summ)
    return K,E
def loopB(a,z0,rho,z):
    dz=z-z0
    if rho<1e-9:
        bz=a*a/(2*(a*a+dz*dz)**1.5); return 0.0,bz*2*math.pi  # scaled: we use mu0 I/(2 pi) units
    Q=(a+rho)**2+dz*dz; m=4*a*rho/Q
    K,E=KE(m)
    D=(a-rho)**2+dz*dz
    bz=(1/math.sqrt(Q))*(K+(a*a-rho*rho-dz*dz)/D*E)
    br=(dz/(rho*math.sqrt(Q)))*(-K+(a*a+rho*rho+dz*dz)/D*E)
    return br,bz
# check on axis vs formula and a known off-axis value via direct Biot-Savart
def bs(a,z0,rho,z,n=4000):
    bx=by=bzz=0
    for i in range(n):
        ph=2*math.pi*(i+0.5)/n
        px,py,pz=a*math.cos(ph),a*math.sin(ph),z0
        dlx,dly=-a*math.sin(ph)*2*math.pi/n, a*math.cos(ph)*2*math.pi/n
        rx,ry,rz=rho-px,0-py,z-pz; r3=(rx*rx+ry*ry+rz*rz)**1.5
        # dl x r
        cx=dly*rz-0*ry; cy=0*rx-dlx*rz; cz=dlx*ry-dly*rx
        bx+=cx/r3; by+=cy/r3; bzz+=cz/r3
    # mu0 I/(4pi) * sum ; convert to mu0 I/(2pi) units -> /2
    return bx/2,bzz/2
import sys
if __name__=='__main__' and 'test' in sys.argv:
    print(loopB(1,0,0.6,0.4), bs(1,0,0.6,0.4))
    print(loopB(1,0,1e-12,0.5), bs(1,0,1e-6,0.5), math.pi*1/(1.25)**1.5)
    sys.exit()
a=1.0; L=4.0; N=40
zs=[-L/2+L*(i+0.5)/N for i in range(N)]
def B(rho,z):
    s=abs(rho); br=bz=0
    for z0 in zs:
        r_,z_=loopB(a,z0,s,z); br+=r_; bz+=z_
    if rho<0: br=-br
    return br,bz
def trace(rho,z,dirn,h=0.04,maxs=900,box=(3.4,2.3)):
    pts=[(z,rho)]
    for i in range(maxs):
        def f(r,zz):
            br,bz=B(r,zz); n=math.hypot(br,bz); return dirn*br/n,dirn*bz/n
        k1=f(rho,z); k2=f(rho+h/2*k1[0],z+h/2*k1[1]); k3=f(rho+h/2*k2[0],z+h/2*k2[1]); k4=f(rho+h*k3[0],z+h*k3[1])
        rho+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); z+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        pts.append((z,rho))
        if abs(z)>box[0] or abs(rho)>box[1]: break
        if i>20 and abs(z-pts[0][0])<0.03 and abs(rho-pts[0][1])<0.03: break  # closed
    return pts
seeds=[a*math.sqrt((i-0.5)/5)*0.97 for i in range(1,6)]
out=[]
for s in seeds:
    for sgn in (1,-1):
        fw=trace(sgn*s,0.0,1); bw=trace(sgn*s,0.0,-1)
        line=list(reversed(bw))+fw[1:]
        out.append(line)
# print as TikZ: x = z, y = rho, scale given by caller
sc=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
for line in out:
    # thin points
    pts=line[::2]+[line[-1]]
    s=["(%.2f,%.2f)"%(z*sc,r*sc) for z,r in pts]
    d=[s[0]]
    for q in s[1:]:
        if q!=d[-1]: d.append(q)
    closed=abs(line[0][0]-line[-1][0])<0.05 and abs(line[0][1]-line[-1][1])<0.05
    k=out.index(line)
    pos=0.5 if closed else (0.3 if (k//2)%2==0 else 0.7)
    print(r"\draw[B line=%.2f] plot coordinates {"%pos+" ".join(d)+"};")
    continue
    print(r"\draw[B line=0.5] plot[smooth] coordinates {"+" ".join("(%.2f,%.2f)"%(z*sc,r*sc) for z,r in pts)+"};")
