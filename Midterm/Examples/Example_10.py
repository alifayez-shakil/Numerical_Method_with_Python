# Question: Solve the system of equations using Gauss-Jacobi Method with a tolerance:
# 10x - y + 2z = 6
# -x + 11y - z = 25
# 2x - y + 10z = -11
# Initial guess: x = y = z = 0 and with a tolerance


x = 0
y = 0
z = 0
tol = 0.0001
max_iter = 100  
iteration = 0

while iteration < max_iter:
    iteration += 1
    
    x0 = (6 + y - 2*z) / 10
    y0 = (25 + x + z) / 11
    z0 = (-11 - 2*x + y) / 10
    
    error = max(abs(x0 - x), abs(y0 - y), abs(z0 - z))
    
    print(f"Iteration {iteration}: x = {x0:.6f}, y = {y0:.6f}, z = {z0:.6f}, error = {error:.6f}")
    
    if error < tol:
        break
    
    x, y, z = x0, y0, z0

print(f"\nConverged solution: x = {x0:.6f}, y = {y0:.6f}, z = {z0:.6f}")


