#!/usr/bin/env python3
"""Capacitor-filtered full-wave rectifier output for figures/vol6/semi_filter.tex.

Units: V_m = 1, time in mains periods T.  The rectified input is |sin(2 pi t)|, with a
peak every T/2.  An ideal diode conducts only while the input exceeds the capacitor
voltage; then the capacitor follows the input up to the peak.  After the peak the
diodes are off and C discharges through R: v = v_peak exp(-(t - t_peak)/RC), until the
rising input catches up.  RC = 1.5 T (a deliberately small capacitor, so the ripple can
be seen; the estimate V_m T/(2 RC) gives 0.33, an overestimate here: the exact drop
is 0.225, because the discharge is exponential and ends before the next peak).
Run:  python3 semi_filter.py   (prints a TikZ coordinate list and the ripple)
"""
import math

RC = 1.5
dt = 0.0025
t, v = 0.0, 0.0
pts = []
vmin_after = []
while t <= 2.0 + 1e-9:
    vin = abs(math.sin(2 * math.pi * t))
    if vin >= v:            # diode conducts: capacitor follows the input
        v = vin
    else:                   # diodes off: exponential discharge
        v = v * math.exp(-dt / RC)
        if vin >= v:
            v = vin
    pts.append((t, v))
    t += dt
# ripple in the steady part
late = [p for p in pts if p[0] > 0.3]
print('% ripple: max', round(max(p[1] for p in late), 3), 'min', round(min(p[1] for p in late), 3))
print(' '.join(f'({a:.4f},{b:.4f})' for a, b in pts[::4]))
