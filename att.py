import matplotlib
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1,2,3,4,5])
y = np.array([1,4,8,12,16])

m, c = np.polyfit(x,y,1)

plt.plot(x,y, marker='v', linestyle='-', color='g',label = 'Data points')
plt.plot(x,m*x + c, 'r-',label= f"Best line of fit = {m:.2f}x +{c:.2f}")
plt.legend()
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Graph of x against y")

plt.grid(True)
plt.show()
print("Slope =",m)