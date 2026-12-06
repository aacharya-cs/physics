import math
def KE(m):
    a,b=1.0,math.sqrt(1-m); s=0.5*m; p=0.5
    for _ in range(40):
        c=(a-b)/2; a,b=(a+b)/2,math.sqrt(a*b); p*=2; s+=p*c*c
        if abs(c)<1e-15: break
    K=math.pi/(2*a); return K,K*(1-s)
def loopB(a,z,rho):
    """field of unit loop radius a at origin, axis z; returns (Bz,Brho) in units mu0 I/(2 pi)"""
    r=abs(rho); sg=1 if rho>=0 else -1
    d=(a+r)**2+z*z; m=4*a*r/d
    if m>0.999999: m=0.999999
    K,E=KE(m); q=(a-r)**2+z*z
    Bz=(K+(a*a-r*r-z*z)/q*E)/math.sqrt(d)
    Br=0.0 if r<1e-9 else z/(r*math.sqrt(d))*(-K+(a*a+r*r+z*z)/q*E)
    return Bz, sg*Br
if __name__=='__main__':
    print(KE(0.5))
    # check centre of loop: B=mu0 I/(2a) -> in units mu0I/2pi : pi/a
    print(loopB(1,0,0), math.pi)
    # check on axis z=2: mu0 I a^2/(2(a^2+z^2)^1.5) -> pi a^2/(a^2+z^2)^1.5
    print(loopB(1,2,0), math.pi/5**1.5)
    # off-axis check by direct Biot-Savart
    def bs(a,z,x,N=4000):
        Bx=Bz=0
        for i in range(N):
            t=2*math.pi*(i+.5)/N; dl=(-math.sin(t),math.cos(t),0)
            R=(x-a*math.cos(t),-a*math.sin(t),z); r3=(R[0]**2+R[1]**2+R[2]**2)**1.5
            c=(dl[1]*R[2]-dl[2]*R[1], dl[2]*R[0]-dl[0]*R[2], dl[0]*R[1]-dl[1]*R[0])
            Bx+=c[0]/r3; Bz+=c[2]/r3
        f=a*2*math.pi/N/2  # mu0 I/(4pi) = (mu0I/2pi)/2
        return Bz*f, Bx*f
    print(loopB(1,0.7,0.5), bs(1,0.7,0.5))
