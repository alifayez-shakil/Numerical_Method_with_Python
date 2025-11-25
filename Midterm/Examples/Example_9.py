# Solve this using Gauss-Jacobi Method:
#  10x - y + 2z = 6
#  ⁠-x + 11y - z = 25 
#  ⁠2x - y + 10z = -11
# Initial guess: x=y=z=0. Do 5 iterations.

x = 0
y = 0
z = 0

max_iter = 5

for i in range(max_iter):
    x0 = (6 + y - 2*z) / 10
    y0 = (25 + x + z) / 11
    z0 = (-11 - 2*x + y) / 10
    
    print(f"Iteration {i+1}: x = {x0:.6f}, y = {y0:.6f}, z = {z0:.6f}")
    

    x, y, z = x0, y0, z0
