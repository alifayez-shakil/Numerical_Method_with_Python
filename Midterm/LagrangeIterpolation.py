# Question:Use the Lagrange Interpolation Method to estimate the
# value of a function at x = 1.5 given the following data points:
# x: 0, 1, 2, 3
# f(x): 1, 2, 4, 8
import math as m

# Given data points
x = [0, 1, 2, 3]
Y = [1, 2, 4, 8]

xx = 1.5      
f = 0          
n = len(x)

# Lagrange interpolation
for i in range(n):
    term = Y[i]
    for j in range(n):
        if i != j:
            term *= (xx - x[j]) / (x[i] - x[j])
    f += term

print(f"Estimated value at x = {xx} is {f}")
