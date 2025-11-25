# Question: use the Newton-Raphson method to find root of 
# the function f(x)= x^2-2. on the interval [1,2].

def f(x):
    return x**2 - 2      

def df(x):
    return 2*x          

x0 = 1.5                  # initial guess inside [1,2]
tolerance = 0.0001 
max_iter = 100

for i in range(max_iter):
    x1 = x0 - f(x0) / df(x0)    
    error = abs(x1 - x0)

    print(f"iter {i}: x = {x1:.6f}, error = {error:.6f}")

    if error < tolerance:
        break

    x0 = x1
