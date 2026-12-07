#!/usr/bin/env python3
"""Exact ray trace for figures/vol5/refr_aberration.tex (spherical aberration).

Plano-convex lens, n = 1.5, curved face first (radius 2.4, vertex at x = 0, centre at
x = 2.4), plane back face at x = 0.75.  Rays parallel to the axis at heights h are refracted
exactly (vector form of Snell's law) at both faces; the script prints, for each h, the entry
point, the exit point, the point where the ray crosses the axis and an end point, rounded to
3 decimals, ready to paste into the figure.  Standard library only.
"""
import math

N, RC, T, XEND = 1.5, 2.4, 0.75, 6.6


def refract(d, nrm, n1, n2):
    """Unit direction d refracted at a surface with unit normal nrm (pointing against d)."""
    cosi = -(d[0] * nrm[0] + d[1] * nrm[1])
    eta = n1 / n2
    k = 1 - eta * eta * (1 - cosi * cosi)
    c = eta * cosi - math.sqrt(k)
    return (eta * d[0] + c * nrm[0], eta * d[1] + c * nrm[1])


def trace(h):
    x1 = RC - math.sqrt(RC * RC - h * h)          # entry on the sphere
    nrm = ((x1 - RC) / RC, h / RC)                # outward normal (towards the incoming light)
    d = refract((1.0, 0.0), nrm, 1.0, N)
    s = (T - x1) / d[0]
    p2 = (T, h + s * d[1])                        # exit on the plane face
    d2 = refract(d, (-1.0, 0.0), N, 1.0)
    xf = p2[0] - p2[1] * d2[0] / d2[1]            # axis crossing
    yend = p2[1] + (XEND - p2[0]) * d2[1] / d2[0]
    return (x1, h), p2, xf, (XEND, yend)


if __name__ == '__main__':
    print('paraxial focus x =', round(trace(1e-4)[2], 3))
    for h in (0.4, 0.8, 1.2, 1.6):
        a, b, xf, e = trace(h)
        print(f'h={h}: entry ({a[0]:.3f},{a[1]:.3f}) exit ({b[0]:.3f},{b[1]:.3f}) '
              f'axis {xf:.3f} end ({e[0]:.3f},{e[1]:.3f})')
