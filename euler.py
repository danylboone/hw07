import numpy as np
from matplotlib import pyplot as pp

y_int = 1
h = 0.01
# for 0.1 it's wrong, 0.21 is an usntable solution

def myode(y):
    return -10 * y

def eulerstep(y):
    # for another ODE just change the next line
    return y + myode(y) * h

def rk2step(y):
    k1 = h * myode(y)
    k2 = h * myode(y + k1/2)
    return y + k2

x = np.arange(0, 1 + h, h)
print(x)

y = [y_int]
yrk2 = [y_int]
for i in range(len(x) - 1):
    y.append(eulerstep(y[-1]))
    print(y)

for i in range(len(x) - 1):
    yrk2.append(rk2step(yrk2[-1]))


pp.plot(x, y, label = 'Euler')
pp.plot(x, yrk2, label = 'RK2')
#pp.plot(x, np.exp(-10*np.asarray(x)), '.')
pp.xlabel('x')
pp.ylabel('y')
pp.legend(loc="upper right", frameon=False)
pp.savefig('plot.png')