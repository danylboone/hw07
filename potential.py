import math
import matplotlib.pyplot as plt
from creategrid import qgrid

e_0 = 8.854187817e-12
k = 1.0 / (4.0 * math.pi * e_0)

data = qgrid(50)
charges = data['charges']           # list of charge values
coordinates = data['coordinates']   # list of [x,y] coordinate pairs

xmin = -10.0
xmax = 10.0
ymin = -20.0
ymax = 20.0
step = 0.5                          # larger step since grid is bigger
rmin = 0.01                         # avoid V -> infinity at r = 0

xvals = []
x = xmin
while x < xmax - 1e-12:
    xvals.append(x)
    x = x + step
xvals.append(xmax)

yvals = []
y = ymin
while y < ymax - 1e-12:
    yvals.append(y)
    y = y + step
yvals.append(ymax)

X = []       # list of x-coordinates
Y = []       # list of y-coordinates
V = []       # list of potentials

for j in range(len(yvals)):             # loop over rows (y)
    y = yvals[j]
    rowX = []
    rowY = []
    rowV = []
    for i in range(len(xvals)):         # loop over columns (x)
        x = xvals[i]
        
        V_tot = 0.0  # Start with zero potential

        for n in range(len(charges)):
            xp = coordinates[n][0]  # x position of charge n
            yp = coordinates[n][1]  # y position of charge n
            q = charges[n]          # charge value
            
            r = math.sqrt((x - xp)**2 + (y - yp)**2)
            
            if r < rmin:
                r = rmin
            
            V_tot = V_tot + k * q / r

        rowX.append(x)
        rowY.append(y)
        rowV.append(V_tot)

    X.append(rowX)
    Y.append(rowY)
    V.append(rowV)

plt.figure()
plt.contourf(X, Y, V, levels=50, cmap='coolwarm')
plt.colorbar(label="Potential V [V]")
plt.xlabel("x [m]")
plt.ylabel("y [m]")
plt.title("Electric Potential")
plt.gca().set_aspect("equal", adjustable="box")
plt.tight_layout()
plt.savefig("potential.png", dpi=150)
print("Saved plot: potential.png")

Ex = []   # E_x at each (y-row, x-col)
Ey = []   # E_y at each (y-row, x-col)

Ny = len(yvals)    # number of rows (y points)
Nx = len(xvals)    # number of columns (x points)

for j in range(Ny):
    rowEx, rowEy = [], []
    for i in range(Nx):
        if i == 0:  # left edge: forward diff
            dVdx = (V[j][i+1] - V[j][i]) / (xvals[i+1] - xvals[i])
        elif i == Nx - 1:  # right edge: backward diff
            dVdx = (V[j][i] - V[j][i-1]) / (xvals[i] - xvals[i-1])
        else:  # interior: central diff
            dVdx = (V[j][i+1] - V[j][i-1]) / (xvals[i+1] - xvals[i-1])

        if j == 0:  # bottom edge: forward diff
            dVdy = (V[j+1][i] - V[j][i]) / (yvals[j+1] - yvals[j])
        elif j == Ny - 1:  # top edge: backward diff
            dVdy = (V[j][i] - V[j-1][i]) / (yvals[j] - yvals[j-1])
        else:  # interior: central diff
            dVdy = (V[j+1][i] - V[j-1][i]) / (yvals[j+1] - yvals[j-1])

        rowEx.append(-dVdx)
        rowEy.append(-dVdy)
    Ex.append(rowEx)
    Ey.append(rowEy)

plt.figure(figsize=(8, 10))
plt.contourf(X, Y, V, levels=100, cmap='coolwarm', vmin=-5e11, vmax=5e11)
plt.colorbar(label="Potential V [V]")

qx = []
qy = [] 
qEx = [] 
qEy = []
skip = 15           # increased due to too many arrows
for j in range(0, Ny, skip):
    for i in range(0, Nx, skip):
        qx.append(X[j][i])
        qy.append(Y[j][i])
        qEx.append(Ex[j][i])
        qEy.append(Ey[j][i])

q = plt.quiver(qx, qy, qEx, qEy, pivot="mid", scale=1e11)

rep = 0.0
for jj in range(len(qEx)):
    mag = math.hypot(qEx[jj], qEy[jj])
    if mag > rep:
        rep = mag
rep = 0.5 * rep
plt.quiverkey(q, X=0.50, Y=0.95, U=rep, label=f"{rep:.2e} V/m", labelpos="E")

plt.xlabel("x [m]")
plt.ylabel("y [m]")
plt.title("Electric Field and Potential")
plt.gca().set_aspect("equal", adjustable="box")
plt.tight_layout(pad=2.5)
plt.savefig("efield.png", dpi=150)
print("Saved plot: efield.png")