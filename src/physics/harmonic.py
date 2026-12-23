#f = ma & #f = -kx
#ma = -kx
#m d2x/dt^2 = -kx
#p = mv
#q = x
#kinetic term = p^2/(2*m)
#potential term = 0.5*k*q^2

import numpy as np

def idealSpring(t, y, k=20.0, m=70.0):
    q, p = y
    dqdt = p/m
    dpdt = -k*q
    return np.array([dqdt, dpdt])

def idealSpringEnergy(y, k=20.0, m=70.0):
    q, p = y
    return p**2/(2*m) + 0.5*k*q**2