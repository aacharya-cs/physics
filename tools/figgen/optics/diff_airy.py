#!/usr/bin/env python3
"""Coordinates for the Airy-pattern figures of Vol V Ch 5 (diff_airy, diff_rayleigh).

The intensity behind a circular aperture of diameter a is I/I0 = (2 J1(x)/x)^2 with
x = pi a sin(theta)/lambda; we plot against u = a sin(theta)/lambda, so x = pi u.
J1 is summed from its power series (standard library only).  The first zero is at
x = 3.8317, u = 1.2197: the 1.22 of the Rayleigh criterion.

    python3 tools/figgen/optics/diff_airy.py profile      # one Airy profile, u in [0, 3]
    python3 tools/figgen/optics/diff_airy.py rayleigh S   # two profiles at +-S/2 and their sum
"""
import math
import sys


def j1(x):
    return sum((-1) ** k * (x / 2) ** (2 * k + 1) / (math.factorial(k) * math.factorial(k + 1))
               for k in range(40))


def airy(u):
    x = math.pi * u
    if abs(x) < 1e-9:
        return 1.0
    return (2 * j1(x) / x) ** 2


def coords(pts):
    return ' '.join(f'({u:.3f},{v:.4f})' for u, v in pts)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'profile'
    if mode == 'profile':
        us = [i * 0.03 for i in range(-100, 101)]
        print(coords([(u, airy(u)) for u in us]))
    else:
        s = float(sys.argv[2])
        us = [i * 0.04 for i in range(-70, 71)]
        print('% first source')
        print(coords([(u, airy(u + s / 2)) for u in us]))
        print('% second source')
        print(coords([(u, airy(u - s / 2)) for u in us]))
        print('% sum')
        print(coords([(u, airy(u + s / 2) + airy(u - s / 2)) for u in us]))
        print('% sum at centre', airy(s / 2) * 2, 'peak', max(airy(u + s / 2) + airy(u - s / 2) for u in us))
