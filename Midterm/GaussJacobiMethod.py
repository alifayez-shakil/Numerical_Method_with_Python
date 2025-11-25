# Question:Solve the following using the Gauss-Seidel method
# 4x1 - x2 + x3 = 7
# -2x1 + 6x2 + x3 = 9
# x1 + x2 + 5x3 = -2
# Use initial guesses x1 = x2 = x3 = 0 and perform 10 iterations
x1 = 0
x2 = 0
x3 = 0
for i in range(10):
    x = (7 + x2 - x3) / 4
    y = (9 - 2 * x1 - x3) / 6
    z = (-2 - x1 - x2) / 5
    x1 = x
    x2 = y
    x3 = z
print(x1, x2, x3)