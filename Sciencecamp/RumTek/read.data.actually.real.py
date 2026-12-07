import matplotlib.pyplot as plt
import numpy as np

steps = 30

with open(r"c:\Users\thorv\Documents\Python\serialdump.txt","r+") as file: 
    a = np.array([line.strip() for line in file])

newA = a[::2]                   # Fjerner tomme pladser i orginale liste

t   = newA[::2]                 # hvert andet index, start 0 
t   = [float(i) for i in t]
alt = newA[1::2]                # hvert andet index, start 1
alt = [float(i) for i in alt]

acc = []

def get_velocity(t, alt):
    vs  = []
    tvs = []
    s   = alt[0]
    
    
    for i in range(steps, len(t), steps):
        sOld = s
        s = 0

        
        for j in range(steps): 
            s += alt[i-j]
        
        s  = s / steps 
        ds = s - sOld  # ændringen i strækning
        dt = (t[i] - t[i-steps]) / 1000

        v  = ds / dt
        tv = t[i] / 1000

        vs.append(v)
        tvs.append(tv)
    
    return(vs, tvs)

vs, tvs = get_velocity(t, alt)

plt.figure(1)

plt.plot(t, alt)
plt.xlabel("t / [ms]")
plt.ylabel("h / [m]")
plt.grid(True)

plt.figure(2)

plt.plot(tvs, vs)
plt.xlabel("t / [s]")
plt.ylabel("v / [m/s]")
plt.grid(True)

plt.show()