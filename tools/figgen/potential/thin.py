import re,sys
def thin(s,d=0.05):
    pts=[tuple(map(float,p)) for p in re.findall(r'\(([-\d.]+),([-\d.]+)\)',s)]
    out=[pts[0]]
    for p in pts[1:-1]:
        if (p[0]-out[-1][0])**2+(p[1]-out[-1][1])**2>=d*d: out.append(p)
    if (pts[-1][0]-out[-1][0])**2+(pts[-1][1]-out[-1][1])**2<(d/2)**2: out.pop()
    out.append(pts[-1])
    return ' '.join(f'({x:.3f},{y:.3f})' for x,y in out)
