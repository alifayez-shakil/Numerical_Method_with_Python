# Question:Use the Bisection Method to find the root of
# the function f(x) = x^2 - 2
# on the interval [1, 2] with a tolerance of 0.0001
import math

def f(x):
    return x**2 - 2

a = 1
b = 2
r = math.sqrt(2)
tol = 0.0001

for i in range(100):
    c = (a + b) / 2
    err = abs(r - c)
    print(f"iter {i}: app_root: {c:.8f} error: {err:.8f}")
    if err < tol:
        break
    if f(c) > 0:
        b = c
    else:
        a = c

