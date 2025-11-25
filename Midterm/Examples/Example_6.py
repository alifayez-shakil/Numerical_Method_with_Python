# Question: Use Secant Method to find a root of:f(x) = x^3 - 2x - 5
# with initial guesses x0 = 2, x1 = 3, do 5 iterations
def f(x):
    return x**3 - 2*x - 5

x0 = 2.0          
x1 = 3.0           
max_iter = 5       

for i in range(max_iter):
    x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
    error = abs(x2 - x1)

    print(f"iter {i}: x = {x2:.6f}, error = {error:.6f}")

    x0 = x1
    x1 = x2
