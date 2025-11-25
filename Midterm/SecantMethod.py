# Question:Use the Secant Method to find the
# root of the equation f(x) = e^(-x) - x
# starting from initial guesses x0 = 0 and x1 = 1, with a tolerance of 0.0001
import math

def f(x):
    return math.exp(-x) - x  # function


x0 = 0
x1 = 1
tol = 0.0001

for i in range(100):
    x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
    print(f"iter {i}: x = {x2:.6f}, error = {abs(x2 - x1):.6f}")

    if abs(x2 - x1) < tol:  
        break

    x0, x1 = x1, x2
