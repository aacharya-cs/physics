import math
def agm_KE(m):
    a,b=1.0,math.sqrt(1-m); c=math.sqrt(m); s=0.5*c*c; p=0.5
    for _ in range(40):
        a1=(a+b)/2; b=math.sqrt(a*b); c=(a-b)/2 if False else (a-b)/2; a=a1
        p*=2; s+=p*c*c/2*1  # 2^(n-1) c_n^2
        if abs(c)<1e-15: break
    K=math.pi/(2*a)
    return K, K*(1-s)
# check E(m) at m=0.5: K=1.854075, E=1.350644
print(agm_KE(0.5))
