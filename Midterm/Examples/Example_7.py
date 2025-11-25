# Question: Interpolate using newton divided difference:
# x: 0, 1, 2 f(x): 1, 2, 5

x = [0, 1, 2]
y = [1, 2, 5]

n = len(x)
table = [[0]*n for _ in range(n)]


for i in range(n):
    table[i][0] = y[i]


for j in range(1, n):
    for i in range(n - j):
        table[i][j] = (table[i+1][j-1] - table[i][j-1]) / (x[i+j] - x[i])


print("\n---Divided Difference Table---\n")
for row in table:
    print(row)


xx = 1.5
ans = 0
for i in range(n):
    term = table[0][i]
    for j in range(i):
        term *= (xx - x[j])
    ans += term

print(f"\nEstimated value at x = {xx}: {ans}")
