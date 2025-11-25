# Question: Use the Bisection Method to find the root of f(x) = x^2 - 2
# in the interval [1, 2] with tolerance 0.0001

import math

f = lambda x: x**2 - 2  # function definition
a = 1
b = 2
tol = 0.0001
max_iter = 100

for i in range(1, max_iter+1):
    c = (a + b) / 2  # midpoint
    if abs(f(c)) < tol:
        break  # root found
    if f(a) * f(c) < 0:
        b = c
    else:
        a = c
    print(f"iter {i}: c = {c:.6f}, f(c) = {f(c):.6f}")

print(f"Approximate root: {c:.6f}")
