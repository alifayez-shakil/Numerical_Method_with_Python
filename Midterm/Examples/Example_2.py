# Question: Use the Secant Method to find the root of f(x) = e^-x - x
# starting with x0=0 and x1=1, tolerance 0.0001
import math
f = lambda x: math.exp(-x) - x

x0 = 0
x1 = 1
tol = 0.0001
max_iter = 100

for i in range(1, max_iter+1):
    x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
    if abs(x2 - x1) < tol:
        break
    print(f"iter {i}: x2 = {x2:.6f}, f(x2) = {f(x2):.6f}")
    x0, x1 = x1, x2

print(f"Approx root: {x2:.6f}")
