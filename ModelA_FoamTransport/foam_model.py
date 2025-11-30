import numpy as np
import matplotlib.pyplot as plt

nx = 200
nt = 300
dx = 1.0
dt = 0.01

x = np.linspace(0, nx*dx, nx)

c_base = np.zeros(nx)
c_np = np.zeros(nx)

c_base[:20] = 1.0
c_np[:20] = 1.0

D = 0.2
v_base = 0.8
v_np = 0.25

def step(c, v):
    c_new = c.copy()
    for i in range(1, nx-1):
        diff = D*(c[i+1]-2*c[i]+c[i-1])/dx**2
        adv  = -v*(c[i]-c[i-1])/dx
        c_new[i] = c[i] + dt*(diff + adv)
    return c_new

front_base = []
front_np = []

for _ in range(nt):
    c_base = step(c_base, v_base)
    c_np   = step(c_np, v_np)

    front_base.append(np.argmax(c_base < 0.5))
    front_np.append(np.argmax(c_np < 0.5))

plt.plot(front_base, label='Base foam (fast)')
plt.plot(front_np, label='NP-stabilized foam (slow)')
plt.xlabel('Time')
plt.ylabel('Front Position')
plt.legend()
plt.grid()
plt.savefig('foam_plot.png', dpi=150)
plt.close()
