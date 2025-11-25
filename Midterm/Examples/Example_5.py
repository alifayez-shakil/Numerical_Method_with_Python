# Question: Use Newton–Raphson for f(x)= cos x - x e^x,
# starting at x_0=0.5, 5 iterations.
import math

def f(x):
    return math.cos(x) - x * math.exp(x)

def df(x):
    return -math.sin(x) - math.exp(x) * (1 + x)

x0 = 0.5          # initial guess
max_iter = 5      

for i in range(max_iter):
    x1 = x0 - f(x0) / df(x0)
    error = abs(x1 - x0)

    print(f"iter {i}: x = {x1:.6f}, error = {error:.6f}")

    x0 = x1       
