# Question:Use the False Position Method to find the root of
# the function f(x) = x^2 - 2 on the interval [1, 2]
# with a tolerance of 0.0001
def f(x):
    return x ** 2 - 2  # function


a = 1
b = 2
tolarance = 0.0001

for i in range(100):
    c = (a * f(b) - b * f(a)) / (f(b) - f(a))
    print(f"iter {i}: c = {c:.6f}, f(c) = {f(c):.6f}")

    if abs(f(c)) < tolarance :
        break

    if f(a) * f(c) < 0:
        b = c
    else:
        a = c
