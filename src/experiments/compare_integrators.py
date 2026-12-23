import numpy as np
import matplotlib.pyplot as plt

from src.integrators.explicit_euler import explicitEuler
from src.physics.harmonic import idealSpring, idealSpringEnergy

dt = 0.05
N = 1000
t_span = (0.0, N * dt)
y0 = np.array([1.0, 0.0])

t, trajectory = explicitEuler(idealSpring, y0, t_span, dt)

plt.plot(trajectory[:, 0], trajectory[:, 1])
plt.xlabel("Position q")
plt.ylabel("Momentum p")
plt.title("Phase space trajectory")
plt.show()

##dang not working
