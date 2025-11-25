# Question: use the false position method to find root of the function f(x)= x^2-2. 
# on the interval [1,2], with tolerance 10^-4.

def f(x): return x**2 - 2

a, b = 1.0, 2.0
tol = 1e-4

for i in range(100):
    c = (a * f(b) - b * f(a)) / (f(b) - f(a))
    print(f"iter {i}: a={a:.12f}, b={b:.12f}, c={c:.12f}, f(c)={f(c):.12f}")
    if abs(f(c)) < tol:
        break
    if f(a) * f(c) < 0:
        b = c
    else:
        a = c
