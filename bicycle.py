import matplotlib.pyplot as plt

v0 = 4.0      # initial velocity [m/s]
m = 70.0      # mass [kg]
P = 400.0     # power [W]
dt = 0.1      # time step [s]

t_start = 0.0
t_end = 200.0


tvals = []      # Create time array
t = t_start
while t <= t_end:
    tvals.append(t)
    t = t + dt


v = [v0]        # velocity list

for i in range(len(tvals) - 1):     # Euler loop
    v_current = v[-1]
    dvdt = P / (m * v_current)
    v_new = v_current + dvdt * dt
    v.append(v_new)


plt.figure()
plt.plot(tvals, v, label='Velocity v(t)')
plt.xlabel('Time [s]')
plt.ylabel('Velocity [m/s]')
plt.title('Cyclist Velocity (No Drag)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig('bicycle.png', dpi=150)
print('Saved plot: bicycle.png')