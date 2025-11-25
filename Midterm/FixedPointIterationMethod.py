# Question: Use the Fixed-Point Iteration method to
# find the root of the equation x = e^(-x)
# starting from an initial guess x0 = 0, with a tolerance of 0.0001
import math


def g(x):
    return math.exp(-x)  # g(x) = e^(-x)

x0 = 0
tol = 0.0001
max_iter = 100

for i in range(max_iter):
    x1 = g(x0)
    print(f"iter {i}: x = {x1:.6f}, error = {abs(x1 - x0):.6f}")

    if abs(x1 - x0) < tol:
        break
    x0 = x1
