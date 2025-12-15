import matplotlib.pyplot as plt

m = 2.0
k = 3.0
C = 5.0      # change for each run

y0 = 2.0
V0 = 0.0

t_start = 0.0
t_end = 20.0
dt = 0.01    # step


tvals = []
t = t_start
while t <= t_end:
    tvals.append(t)
    t = t + dt


y = [y0]
V = [V0]

for i in range(len(tvals) - 1):         # Euler loop
    y_current = y[-1]
    V_current = V[-1]                   # Current values
    
    dydt = V_current
    dVdt = -C * V_current - (k / m) * y_current     # derivatives
    
    y_new = y_current + dydt * dt
    V_new = V_current + dVdt * dt       # Euler step: new = old + derivative * dt
    
    y.append(y_new)
    V.append(V_new)

plt.figure()
plt.plot(tvals, y, label='Position y(t)')
plt.xlabel('Time [s]')
plt.ylabel('Position [m]')
plt.title(f'Overdamped Harmonic Oscillator (C={C})')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig('harmonic4.png', dpi=150)
print('Saved plot: harmonic4.png')