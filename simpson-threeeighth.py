import numpy as np

def f(x): return 1 / (1 + x**2)

a, b, n = 0, 1, 12
h = (b - a) / n
x = np.linspace(a, b, n + 1)
y = f(x)

res = y[0] + y[-1]
for i in range(1, n):
    res += 2 * y[i] if i % 3 == 0 else 3 * y[i]

res *= (3 * h / 8)
print(f"Simpson 3/8: {res}")