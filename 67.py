import matplotlib.pyplot as plt
import random
from mpl_toolkits.mplot3d import Axes3D
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
x = [random.randint(0, 100) for i in range(100)]
y = [random.randint(0, 100) for i in range(100)]
z = [random.randint(0, 100) for i in range(100)]
ax.bar(x, y, z)
ax.plot(x, y, z)
plt.show()