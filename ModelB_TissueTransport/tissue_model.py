import numpy as np
import matplotlib.pyplot as plt

nx = 200
nt = 300
dx = 1.0
dt = 0.01

x = np.linspace(0, nx*dx, nx)

c_low  = np.zeros(nx)
c_high = np.zeros(nx)
c_low[90:110]  = 1.0
c_high[90:110] = 1.0

rho_low  = 0.2*np.ones(nx)
rho_high = 0.8*np.ones(nx)

D0 = 0.5
alpha = 2.5

def step_tissue(c, rho):
    c_new = c.copy()
    for i in range(1, nx-1):
        D_eff = D0/(1 + alpha*rho[i])
        diff  = D_eff*(c[i+1]-2*c[i]+c[i-1])/dx**2
        c_new[i] = c[i] + dt*diff
    return c_new

spread_low  = []
spread_high = []

for _ in range(nt):
    c_low  = step_tissue(c_low,  rho_low)
    c_high = step_tissue(c_high, rho_high)

    spread_low.append(np.sum(c_low  > 0.1))
    spread_high.append(np.sum(c_high > 0.1))

plt.plot(spread_low, label='Low-density tissue (fast)')
plt.plot(spread_high, label='High-density tissue (slow)')
plt.xlabel('Time')
plt.ylabel('Spread Width')
plt.legend()
plt.grid()
plt.savefig('tissue_plot.png', dpi=150)
plt.close()
