#!/usr/bin/env python3
"""Ray diagrams for Volume V, Chapter 1 (Reflection and Mirrors), computed, not sketched.

Run from this folder:  python3 refl_raydiagrams.py
Writes ../../../figures/vol5/refl_{concave_real,concave_near,convex,ray_rules,aberration,inclined}.tex

Conventions (Cartesian, as in the chapter): the pole P is the origin, incident light travels
in +x, a concave mirror has f < 0 and R = 2f, a convex mirror f > 0.  The image of an object
at (u, h) is at v = 1/(1/f - 1/u), height m h with m = -v/u (the mirror formula).  Each ray is
drawn from the object tip to the true spherical surface at the height where the paraxial ray
meets the plane x = 0, then on through (or back from) the image tip given by the formula, so
the rays of a diagram really do meet at the computed image.  aberration and inclined use
exact geometry (law of reflection on a sphere and a paraboloid; repeated reflection).
"""
import math, os

OUT = os.path.join('..', '..', '..', 'figures', 'vol5')

def f3(x):
    s = f'{x:.3f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s

def P(x, y):
    return f'({f3(x)},{f3(y)})'

def arc_x(y, R):
    """x of the spherical surface (pole at origin, centre at (R,0)) at height y."""
    return R - math.copysign(1, R) * math.sqrt(R * R - y * y)

def mirror(R, A, back=0.13):
    ys = [-A + 2 * A * k / 24 for k in range(25)]
    front = [(arc_x(y, R), y) for y in ys]
    out = []
    poly = front + [(x + back, y) for x, y in reversed(front)]
    out.append(r'\fill[mirror back] ' + ' -- '.join(P(*p) for p in poly) + ' -- cycle;')
    out.append(r'\draw[mirror] plot[smooth] coordinates {' + ' '.join(P(*p) for p in front) + '};')
    return out

def extend(H, d, xmin, xmax, ymax):
    """end point of the ray from H along d, stopped at the panel edges."""
    ts = []
    if d[0] < 0: ts.append((xmin - H[0]) / d[0])
    if d[0] > 0: ts.append((xmax - H[0]) / d[0])
    if d[1] > 0: ts.append((ymax - H[1]) / d[1])
    if d[1] < 0: ts.append((-ymax - H[1]) / d[1])
    t = min(ts)
    return (H[0] + t * d[0], H[1] + t * d[1])

def axis_marks(f, R, xmin, xmax, above=()):
    o = [rf'\draw[optic axis] {P(xmin, 0)} -- {P(xmax, 0)};']
    for name, x in (('F', f), ('C', R)):
        if xmin < x < xmax:
            o.append(rf'\fill {P(x, 0)} circle[radius=0.035];')
            anc = 'south west' if name in above else ('north east' if name + '-left' in above else 'north west')
            o.append(rf'\node[anchor={anc},knockout,inner sep=1pt] at {P(x, 0)} {{${name}$}};')
    o.append(rf'\node[anchor=north west,knockout,inner sep=1pt] at {P(0.03, 0)} {{$P$}};')
    return o

def panel(f, u, h, xmin, xmax, ymax, A, title, rays=('par', 'pole', 'foc'), above=()):
    R = 2 * f
    o = [rf'\node[note,anchor=north west] at {P(xmin, ymax + 0.55)} {{{title}}};']
    o += axis_marks(f, R, xmin, xmax, above)
    o += mirror(R, A)
    tip = (u, h)
    if abs(u - f) < 1e-9:                # object at F: image at infinity
        v = None
    else:
        v = 1 / (1 / f - 1 / u)
        hi = -v / u * h
    o.append(rf'\draw[object] {P(u, 0)} -- {P(u, h)};')
    for r in rays:
        if r == 'par':
            y = h
        elif r == 'pole':
            y = 0.0
        elif r == 'foc':
            y = -h * f / (u - f)
        H = (arc_x(y, R), y)
        o.append(rf'\draw[ray] {P(*tip)} -- {P(*H)};')
        if r == 'foc' and u > f:          # object between F and P: ray comes as if from F
            o.append(rf'\draw[guide] {P(f, 0)} -- {P(*tip)};')
        if v is None:
            # all reflected rays parallel, with slope -h/u
            d = (-1.0, h / u)
            if r == 'par':
                d = (f - H[0], -H[1])
            E = extend(H, d, xmin, xmax, ymax)
            o.append(rf'\draw[ray=0.4] {P(*H)} -- {P(*E)};')
            continue
        I = (v, hi)
        if r == 'pole':
            d = (-1.0, h / u)             # equal angles about the axis
        elif v < 0:
            d = (I[0] - H[0], I[1] - H[1])
        else:
            d = (H[0] - I[0], H[1] - I[1])
        E = extend(H, d, max(xmin, v - 0.9) if v < 0 else xmin, xmax, ymax)
        o.append(rf'\draw[ray=0.4] {P(*H)} -- {P(*E)};')
        if v > 0:
            o.append(rf'\draw[virtual ray] {P(*H)} -- {P(*I)};')
    if v is not None:
        sty = 'real image' if v < 0 else 'virtual image'
        o.append(rf'\draw[{sty}] {P(v, 0)} -- {P(v, hi)};')
    return o, v

def write(name, header, body):
    with open(os.path.join(OUT, name + '.tex'), 'w') as fh:
        fh.write(header.rstrip() + '\n\\begin{tikzpicture}\n' + '\n'.join(body) + '\n\\end{tikzpicture}\n')

def scoped(o, dx, dy):
    o = [l for l in o if 'knockout' not in l] + [l for l in o if 'knockout' in l]
    return [rf'\begin{{scope}}[shift={{{P(dx, dy)}}}]'] + o + [r'\end{scope}']

def concave_real():
    f, h = -1.6, 0.6
    xmin, xmax, ymax, A = -5.4, 0.6, 1.4, 1.5
    body, notes = [], []
    # (a) object at infinity: parallel rays inclined at slope s
    R = 2 * f
    s = 0.1
    o = [rf'\node[note,anchor=north west] at {P(xmin, ymax + 0.55)} {{(a) object very far away}};']
    o += axis_marks(f, R, xmin, xmax) + mirror(R, A)
    yt = s * f                          # the image point in the focal plane (below the axis)
    for c in (0.95, 0.25, -0.45):        # heights where the rays meet x = 0
        H = (arc_x(c, R), c)
        S = (xmin, c + s * (H[0] - xmin))
        o.append(rf'\draw[ray] {P(*S)} -- {P(*H)};')
        d = (f - H[0], yt - H[1])
        E = extend(H, d, f - 0.9, xmax, ymax)
        o.append(rf'\draw[ray=0.4] {P(*H)} -- {P(*E)};')
    o.append(rf'\fill[cPrim] {P(f, yt)} circle[radius=0.045];')
    body += scoped(o, 0, 0)
    notes.append(f'(a) parallel rays of slope {s} meet in the focal plane at y = s f = {yt:.3f}')
    for k, (mult, title, ab) in enumerate([(3.0, '(b) beyond $C$', ()), (2.0, '(c) at $C$', ('C-left',)),
                                           (1.5, '(d) between $C$ and $F$', ())]):
        u = mult * f
        o, v = panel(f, u, h, xmin, xmax, ymax, A, title, above=ab)
        col, row = (k + 1) % 2, (k + 1) // 2
        body += scoped(o, col * 8.3, -row * 3.75)
        notes.append(f'{title}: u = {u:.3f}, v = {v:.3f}, m = {-v/u:.3f}')
    hdr = ('% refl_concave_real: concave mirror, the four object positions that give a real image\n'
           '% (Vol V Ch 1, fig:refl-concave-real).  Generated by tools/figgen/optics/refl_raydiagrams.py.\n'
           f'% f = {f}, R = {2*f} (1 unit = 1 cm), object height {h}.  Mirror formula 1/v + 1/u = 1/f:\n'
           + ''.join(f'%   {n}\n' for n in notes))
    write('refl_concave_real', hdr, body)

def concave_near():
    f, h = -2.0, 0.4
    ymax, A = 1.4, 1.6
    body, notes = [], []
    o, v = panel(f, f, 0.5, -4.6, 0.55, ymax, A, '(e) at $F$', rays=('par', 'pole'))
    body += scoped(o, 0, 0)
    notes.append('(e) u = f, h = 0.5: reflected rays parallel (image at infinity)')
    u = 0.6 * f
    o, v = panel(f, u, h, -4.4, 3.4, ymax, A, '(f) between $F$ and $P$', above=('F', 'C'))
    body += scoped(o, 5.6, 0)
    notes.append(f'(f) u = {u:.3f}, v = {v:.3f}, m = {-v/u:.3f}')
    hdr = ('% refl_concave_near: concave mirror, object at F and between F and P\n'
           '% (Vol V Ch 1, fig:refl-concave-near).  Generated by tools/figgen/optics/refl_raydiagrams.py.\n'
           f'% f = {f}, object height {h}.\n' + ''.join(f'%   {n}\n' for n in notes))
    write('refl_concave_near', hdr, body)

def convex():
    f, h = 1.6, 0.8
    u = -3.2
    o, v = panel(f, u, h, -4.0, 3.8, 1.5, 1.45, '', rays=('par', 'pole', 'foc'))
    o = o[1:]
    o = [l for l in o if 'knockout' not in l] + [l for l in o if 'knockout' in l]
    hdr = ('% refl_convex: convex mirror, virtual, erect, diminished image between P and F\n'
           '% (Vol V Ch 1, fig:refl-convex).  Generated by tools/figgen/optics/refl_raydiagrams.py.\n'
           f'% f = +{f}, R = +{2*f}, u = {u}: v = {v:.3f}, m = {-v/u:.3f}.  The parallel ray leaves as if\n'
           '% from F behind the mirror; the ray aimed at F leaves parallel; the ray to P reflects symmetrically.\n')
    write('refl_convex', hdr, o)

def ray_rules():
    f = -1.6
    R = 2 * f
    xmin, xmax, ymax, A = -4.2, 0.55, 1.25, 1.35
    body = []
    S = (-3.7, 0.75)
    # (a) parallel -> through F
    o = [r'\node[note,anchor=north west] at ' + P(xmin, ymax + 0.55) + r' {(a) parallel to the axis};']
    o += axis_marks(f, R, xmin, xmax) + mirror(R, A)
    H = (arc_x(0.75, R), 0.75)
    o.append(rf'\draw[ray] {P(xmin + 0.2, 0.75)} -- {P(*H)};')
    o.append(rf'\draw[ray=0.45] {P(*H)} -- {P(*extend(H, (f - H[0], -H[1]), xmin, xmax, ymax))};')
    body += scoped(o, 0, 0)
    # (b) through F -> parallel
    o = [r'\node[note,anchor=north west] at ' + P(xmin, ymax + 0.55) + r' {(b) through $F$};']
    o += axis_marks(f, R, xmin, xmax) + mirror(R, A)
    y = -0.75
    H = (arc_x(y, R), y)
    d = (H[0] - f, H[1])
    S2 = extend((f, 0), (-d[0], -d[1]), xmin + 0.2, xmax, ymax)
    o.append(rf'\draw[ray] {P(*S2)} -- {P(*H)};')
    o.append(rf'\draw[ray=0.45] {P(*H)} -- {P(xmin + 0.2, y)};')
    body += scoped(o, 7.0, 0)
    # (c) through C -> back on itself (exact: along a radius)
    o = [r'\node[note,anchor=north west] at ' + P(xmin, ymax + 0.55) + r' {(c) through $C$};']
    o += axis_marks(f, R, xmin, xmax) + mirror(R, A)
    ang = math.radians(16)
    H = (R + abs(R) * math.cos(ang), abs(R) * math.sin(ang))
    Sx = xmin + 0.2
    Sy = (Sx - R) * math.tan(ang)
    o.append(rf'\draw[ray=0.3] {P(Sx, Sy)} -- {P(*H)};')
    o.append(rf'\draw[ray=0.3] {P(*H)} -- {P(Sx, Sy)};')
    body += scoped(o, 0, -3.1)
    # (d) to P -> equal angles
    o = [r'\node[note,anchor=north west] at ' + P(xmin, ymax + 0.55) + r' {(d) to the pole $P$};']
    o += axis_marks(f, R, xmin, xmax) + mirror(R, A)
    o.append(rf'\draw[ray] {P(xmin + 0.2, 1.0)} -- (0,0);')
    o.append(rf'\draw[ray=0.55] (0,0) -- {P(xmin + 0.2, -1.0)};')
    o.append(r'\draw[angle arc] (-0.9,0) arc[start angle=180,end angle=' + f3(180 - math.degrees(math.atan(1.0 / 3.9))) + r',radius=0.9];')
    o.append(r'\draw[angle arc] (-0.9,0) arc[start angle=180,end angle=' + f3(180 + math.degrees(math.atan(1.0 / 3.9))) + r',radius=0.9];')
    body += scoped(o, 7.0, -3.1)
    hdr = ('% refl_ray_rules: the four rays whose paths through a concave mirror are known in advance\n'
           '% (Vol V Ch 1, fig:refl-ray-rules).  Generated by tools/figgen/optics/refl_raydiagrams.py.\n'
           f'% f = {f}, R = {R}.  (c) is exact: a ray along a radius meets the sphere normally.\n'
           '% (d): incident and reflected rays make equal angles with the axis, which is the normal at P.\n')
    write('refl_ray_rules', hdr, body)

def aberration():
    Rab = 4.0
    fpar = Rab / 2
    xmin, ylow = -4.4, -1.3
    heights = (0.5, 1.0, 1.5, 2.0, 2.5, 2.9)
    def finish(H, r):
        t = (ylow - H[1]) / r[1]
        if H[0] + t * r[0] < xmin:
            t = (xmin - H[0]) / r[0]
        return (H[0] + t * r[0], H[1] + t * r[1])
    body, notes = [], []
    o = [r'\node[note,anchor=north west] at (-4.4,3.75) {(a) spherical mirror};']
    o.append(rf'\draw[optic axis] {P(xmin, 0)} -- (0.4,0);')
    ys = [-1.3 + 4.3 * k / 30 for k in range(31)]
    front = [(arc_x(y, -Rab), y) for y in ys]
    poly = front + [(x + 0.13, y) for x, y in reversed(front)]
    o.append(r'\fill[mirror back] ' + ' -- '.join(P(*p) for p in poly) + ' -- cycle;')
    o.append(r'\draw[mirror] plot[smooth] coordinates {' + ' '.join(P(*p) for p in front) + '};')
    for h in heights:
        H = (-Rab + math.sqrt(Rab * Rab - h * h), h)
        n = ((-Rab - H[0]) / Rab, (0 - H[1]) / Rab)   # unit normal towards the centre
        dn = n[0]
        r = (1 - 2 * dn * n[0], -2 * dn * n[1])
        o.append(rf'\draw[ray=0.4] {P(xmin, h)} -- {P(*H)};')
        o.append(rf'\draw[construction,cAcc] {P(*H)} -- {P(*finish(H, r))};')
        xc = H[0] - H[1] * r[0] / r[1]
        notes.append(f'h = {h}: crosses the axis at x = {xc:.3f} (paraxial focus {-fpar})')
    for lab, x in (('F', -fpar), ('C', -Rab)):
        o.append(rf'\fill {P(x, 0)} circle[radius=0.04];')
        o.append(rf'\node[anchor=south,knockout,inner sep=1pt] at {P(x, 0.08)} {{${lab}$}};')
    body += scoped(o, 0, 0)
    o = [r'\node[note,anchor=north west] at (-4.4,3.75) {(b) paraboloidal mirror};']
    o.append(rf'\draw[optic axis] {P(xmin, 0)} -- (0.4,0);')
    front = [(-y * y / (4 * fpar), y) for y in ys]
    poly = front + [(x + 0.13, y) for x, y in reversed(front)]
    o.append(r'\fill[mirror back] ' + ' -- '.join(P(*p) for p in poly) + ' -- cycle;')
    o.append(r'\draw[mirror] plot[smooth] coordinates {' + ' '.join(P(*p) for p in front) + '};')
    for h in heights:
        H = (-h * h / (4 * fpar), h)
        nx, ny = 1.0, h / (2 * fpar)          # normal of x + y^2/(4f) = 0
        L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        r = (1 - 2 * nx * nx, -2 * nx * ny)
        o.append(rf'\draw[ray=0.4] {P(xmin, h)} -- {P(*H)};')
        o.append(rf'\draw[construction,cAcc] {P(*H)} -- {P(*finish(H, r))};')
    o.append(rf'\fill {P(-fpar, 0)} circle[radius=0.04];')
    o.append(rf'\node[anchor=south,knockout,inner sep=1pt] at {P(-fpar - 0.25, 0.08)} {{$F$}};')
    body += scoped(o, 5.6, 0)
    hdr = ('% refl_aberration: parallel rays on a spherical and on a paraboloidal mirror of the same focal length\n'
           '% (Vol V Ch 1, fig:refl-aberration).  Generated by tools/figgen/optics/refl_raydiagrams.py.\n'
           f'% Exact law of reflection, r = d - 2(d.n)n.  Sphere: R = {Rab}, centre (-{Rab},0); the aperture is\n'
           '% deliberately wide (rays up to 0.725 R) so that the spread is visible.  Paraboloid:\n'
           f'% x = -y^2/(4f), f = {fpar}, whose reflected rays all pass through (-{fpar},0).\n'
           + ''.join(f'%   {n}\n' for n in notes))
    write('refl_aberration', hdr, body)

def inclined():
    """two mirrors through the origin: M1 along 0 deg, M2 along theta; object at angle alpha."""
    def norm(b):
        b %= 360
        return b - 360 if b > 180 else b
    def images(t, a):
        res = []
        for first in (1, 2):
            b, m, chain = a, first, []
            while True:
                if m == 1:
                    if not (0 < norm(b) < 180): break
                    b, m = norm(-b), 2
                else:
                    if not (-180 < norm(b - t) < 0): break
                    b, m = norm(2 * t - b), 1
                chain.append(b)
            res.append(chain)
        return res
    body, notes = [], []
    rad = 1.25
    for k, (t, a) in enumerate([(90, 30), (60, 22)]):
        cx = k * 6.6
        o = []
        title = rf'(a) $\theta=90^\circ$: 3 images' if k == 0 else rf'(b) $\theta=60^\circ$: 5 images'
        o.append(rf'\node[note,anchor=north west] at (-2.3,2.75) {{{title}}};')
        o.append(rf'\draw[guide] (0,0) circle[radius={rad}];')
        L = 2.0
        # mirror lines (reflecting faces into the wedge), dashed extensions of their planes
        for ang, side in ((0, -1), (t, 1)):
            ex, ey = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            nx, ny = -ey * side * -1, ex * side * -1
            # hatch on the back (outside the wedge)
            bx, by = (0, -0.12) if ang == 0 else (0.12 * math.cos(math.radians(t - 90)) * -1 * -1, 0)
            if ang == 0:
                back = [(0, 0), (L, 0), (L, -0.13), (0, -0.13)]
            else:
                ux, uy = math.cos(math.radians(t + 90)), math.sin(math.radians(t + 90))
                back = [(0, 0), (L * ex, L * ey), (L * ex + 0.13 * ux, L * ey + 0.13 * uy), (0.13 * ux, 0.13 * uy)]
            o.append(r'\fill[mirror back] ' + ' -- '.join(P(*p) for p in back) + ' -- cycle;')
            o.append(rf'\draw[mirror] (0,0) -- {P(L * ex, L * ey)};')
        o.append(r'\draw[angle arc] (0.45,0) arc[start angle=0,end angle=' + str(t) + r',radius=0.45];')
        o.append(rf'\node at ({t/2}:0.68) {{$\theta$}};')
        O = (rad * math.cos(math.radians(a)), rad * math.sin(math.radians(a)))
        o.append(rf'\node[dot,cFor,minimum size=4.5pt] at {P(*O)} {{}};')
        o.append(rf'\node[anchor=west,text=cFor] at {P(*O)} {{$O$}};')
        chains = images(t, a)
        seen = {}
        for ci, chain in enumerate(chains):
            for j, b in enumerate(chain):
                key = round(b, 4)
                seq = ''.join(str((ci + k) % 2 + 1) for k in range(j + 1))
                lab = f'I_{{{seq}}}'
                seen.setdefault(key, []).append(lab)
        for key, labs in seen.items():
            Q = (rad * math.cos(math.radians(key)), rad * math.sin(math.radians(key)))
            o.append(rf'\node[circle,draw=cPrim,fill=white,thin line,inner sep=0pt,minimum size=4.5pt] at {P(*Q)} {{}};')
            ang = math.degrees(math.atan2(Q[1], Q[0]))
            o.append(rf'\node[text=cPrim,anchor={f3(ang + 180)},inner sep=2pt] at ({f3(ang)}:{rad + 0.1}) {{${"=".join(labs)}$}};')
        notes.append(f'theta = {t}, alpha = {a}: chains ' + '; '.join(', '.join(f3(b) for b in c) for c in chains))
        body += scoped(o, cx, 0)
    hdr = ('% refl_inclined: images in two plane mirrors at angle theta (Vol V Ch 1, fig:refl-inclined).\n'
           '% Generated by tools/figgen/optics/refl_raydiagrams.py.  Mirror M1 along 0 deg, M2 along theta,\n'
           '% object O at angle alpha on a circle about the hinge.  Each chain starts with one mirror and\n'
           '% alternates; a mirror forms an image of a point only if the point lies in front of its plane.\n'
           '% I_1j: chain starting with M1 (horizontal); I_2j: chain starting with M2.  Angular positions:\n'
           + ''.join(f'%   {n}\n' for n in notes))
    write('refl_inclined', hdr, body)

if __name__ == '__main__':
    concave_real(); concave_near(); convex(); ray_rules(); aberration(); inclined()
