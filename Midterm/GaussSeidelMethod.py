# Question: Solve the equations using
# the Gauss-Seidel method and plot
# the convergence of variables x1, x2, x3 over iterations:
# 4x1 - x2 + x3 = 7
# -2x1 + 6x2 + x3 = 9
# x1 + x2 + 5x3 = -2
# Use initial guesses x1 = x2 = x3 = 0 and perform 5 iterations
import matplotlib.pyplot as plt
x1 = 0
x2 = 0
x3 = 0
x = [x1]
y = [x2]
z = [x3]
for i in range(5):
    x1 = (7 + x2 - x3) / 4
    x2 = (9 - 2 * x1 - x3) / 6
    x3 = (-2 - x1 - x2) / 5
    x.append(x1)
    y.append(x2)
    z.append(x3)
print(x1, x2, x3)
plt.plot(x, label='x')
plt.plot(y, label='y')
plt.plot(z, label='z')
plt.legend()
plt.grid(True)
plt.show()