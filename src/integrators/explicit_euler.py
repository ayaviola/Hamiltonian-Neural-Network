#y = [q, p] and f(t, y)
#dq/dt, dp/dt = p/m
#dp/dt = -k*q

import numpy as np

def explicitEuler(f, y0, t_span, dt, *args, **kwargs):

    t0, tf = t_span
    t = np.arange(t0, tf + dt, dt)
    
    y0 = np.asarray(y0, dtype=float)
    y = np.zeros((len(t), *y0.shape), dtype=float)
    y[0] = y0
    
    for i in range(len(t) - 1):
        y[i + 1] = y[i] + dt * np.asarray(f(t[i], y[i], *args, **kwargs))
        
    return t, y