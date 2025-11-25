# Using Lagrange Interpolation,
# find f(3) x : 1, 2, 4 f(x): 1, 4, 16

import math as m

# Given data points
x = [1, 2, 4]
Y = [1, 4, 16]

xx = 3      
f_val = 0    
n = len(x)

# Lagrange interpolation
for i in range(n):
    term = Y[i]
    for j in range(n):
        if i != j:
            term *= (xx - x[j]) / (x[i] - x[j])
    f_val += term

print(f"Estimated value at x = {xx} is {f_val}")
