# Question:Use the Newton-Raphson method to
# find the root of the equation f(x) = e^(-x) - x
# starting from an initial guess x0 = 0 with a tolerance of 0.0001
import math


def f(x):
    return math.exp(-x) - x  


def df(x):
    return -math.exp(-x) - 1


x0 = 0
tolerance = 0.0001  
max_iter = 100

for i in range(max_iter):
    x1 = x0 - f(x0) / df(x0)  # Newton-Raphson formula
    error = abs(x1 - x0)

    print(f"iter {i}: x = {x1:.6f}, error = {error:.6f}")

    if error < tolerance:
        break

    x0 = x1
