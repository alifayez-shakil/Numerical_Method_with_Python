# Question:Use the Fixed-Point Iteration method to
# find the root of the equation x = e^(-x) starting from an initial guess x0 = 0.
# Perform 20 iterations and plot the difference |x_{n+1} - x_n|
# at each iteration to observe convergence.
import math
import matplotlib.pyplot as plt

root = []
g = lambda x: math.exp(-x)
x0 = 0

for i in range(20):
    x1 = g(x0)
    dif = abs(x1-x0)
    root.append(dif)
    x0 = x1

plt.plot(root)
plt.show()