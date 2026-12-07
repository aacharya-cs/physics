#!/usr/bin/env python3
"""Wavefronts of a plane wave through a prism and through a lens (fig:intf-prism-lens).

    python3 tools/figgen/optics/intf_prism_lens.py

Rays are traced exactly with Snell's law in vector form (n = 1.5 for the glass).
A wavefront is the locus of points reached with the same optical path length
(sum of n times geometric length) from a common incident plane wavefront, which
is Huygens' construction expressed as equal travel time.  The script prints TikZ
coordinates (cm) that are pasted into figures/vol5/intf_prism_lens.tex.
Standard library only.
"""
import math

N = 1.5


def refract(d, nrm, n1, n2):
    """Refract unit direction d at a surface with unit normal nrm (pointing against d)."""
    c = -(d[0] * nrm[0] + d[1] * nrm[1])
    if c < 0:
        nrm = (-nrm[0], -nrm[1])
        c = -c
    eta = n1 / n2
    k = 1 - eta * eta * (1 - c * c)
    t = eta * c - math.sqrt(k)
    return (eta * d[0] + t * nrm[0], eta * d[1] + t * nrm[1])


def hit_line(p, d, a, b):
    """Parameter s where p + s d meets the line through a and b."""
    ex, ey = b[0] - a[0], b[1] - a[1]
    den = d[0] * ey - d[1] * ex
    s = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den
    return s


def point_at(path, opl):
    """Point on a polyline path [(pt, n), ...] at optical path length opl."""
    acc = 0.0
    for (p, q, n) in path:
        L = math.dist(p, q)
        if acc + n * L >= opl:
            f = (opl - acc) / (n * L)
            return (p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1]))
        acc += n * L
    return None


def prism():
    # equilateral prism, side 3.0 cm, base on y = 0, apex at the top
    Lv, Rv, Tv = (-1.5, 0.0), (1.5, 0.0), (0.0, 1.5 * math.sqrt(3))
    # incidence for minimum deviation: i = (A + dm)/2 with dm = 2 asin(n sin 30) - 60
    dm = 2 * math.degrees(math.asin(N * 0.5)) - 60
    ang = math.radians(-30 + (60 + dm) / 2)       # incident direction above horizontal
    d0 = (math.cos(ang), math.sin(ang))
    paths = []
    for h in [0.35 + 0.1 * k for k in range(15)]:  # entry heights on the left face
        # entry point on left face at height h
        P1 = (Lv[0] + h / math.sqrt(3), h)
        # every ray starts on one incident wavefront: the line through Q perpendicular to d0
        Q = (-3.6, 0.0)
        s0 = (P1[0] - Q[0]) * d0[0] + (P1[1] - Q[1]) * d0[1]
        start = (P1[0] - s0 * d0[0], P1[1] - s0 * d0[1])
        nl = (-math.sqrt(3) / 2, 0.5)               # outward normal of the left face
        d1 = refract(d0, nl, 1.0, N)
        s = hit_line(P1, d1, Rv, Tv)
        P2 = (P1[0] + s * d1[0], P1[1] + s * d1[1])
        nr = (math.sqrt(3) / 2, 0.5)
        d2 = refract(d1, (-nr[0], -nr[1]), N, 1.0)
        end = (P2[0] + 3.0 * d2[0], P2[1] + 3.0 * d2[1])
        paths.append(([(start, P1, 1.0), (P1, P2, N), (P2, end, 1.0)], start, P1, P2, end))
    print('%% prism: dm = %.2f deg' % dm)
    for k in (2, 7, 12):
        _, a, b, c, e = paths[k]
        print('ray: (%.3f,%.3f) (%.3f,%.3f) (%.3f,%.3f) (%.3f,%.3f)' % (*a, *b, *c, *e))
    for opl in [0.4, 1.2, 2.0, 2.8, 3.6, 4.4, 5.2, 6.0, 6.8]:
        pts = [point_at(p[0], opl) for p in paths]
        print('wf %.1f: ' % opl + ' '.join('(%.3f,%.3f)' % q for q in pts if q))


def lens():
    # biconvex lens, both radii 3.0 cm, centre thickness 0.8 cm, centred on the origin
    R, t = 3.0, 0.8
    c1, c2 = (-t / 2 + R, 0.0), (t / 2 - R, 0.0)      # centres of the two faces
    paths = []
    for k in range(-7, 8):
        y = 0.11 * k
        start = (-2.6, y)
        # first surface: circle centre c1 radius R, left part
        x1 = c1[0] - math.sqrt(R * R - y * y)
        P1 = (x1, y)
        n1 = ((P1[0] - c1[0]) / R, (P1[1] - c1[1]) / R)
        d1 = refract((1.0, 0.0), n1, 1.0, N)
        # second surface: circle centre c2 radius R, right part
        px, py = P1[0] - c2[0], P1[1] - c2[1]
        b = px * d1[0] + py * d1[1]
        cc = px * px + py * py - R * R
        s = -b + math.sqrt(b * b - cc)
        P2 = (P1[0] + s * d1[0], P1[1] + s * d1[1])
        n2 = ((P2[0] - c2[0]) / R, (P2[1] - c2[1]) / R)
        d2 = refract(d1, n2, N, 1.0)
        end = (P2[0] + 4.2 * d2[0], P2[1] + 4.2 * d2[1])
        paths.append(([(start, P1, 1.0), (P1, P2, N), (P2, end, 1.0)], start, P1, P2, end))
    # paraxial focus
    f = 1 / ((N - 1) * (2 / R - (N - 1) * t / (N * R * R)))
    print('%% lens: paraxial f from centre = %.3f; face vertices at x = +-0.4' % f)
    for k in (0, 2, 7, 12, 14):
        _, a, b, c, e = paths[k]
        print('ray: (%.3f,%.3f) (%.3f,%.3f) (%.3f,%.3f) (%.3f,%.3f)' % (*a, *b, *c, *e))
    for opl in [0.5, 1.4, 2.3, 3.2, 4.1, 5.0, 5.9]:
        pts = [point_at(p[0], opl) for p in paths]
        print('wf %.1f: ' % opl + ' '.join('(%.3f,%.3f)' % q for q in pts if q))


if __name__ == '__main__':
    prism()
    lens()
