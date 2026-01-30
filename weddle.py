import numpy as np

def f(x): return 1 / (1 + x**2)

a, b, n = 0, 1, 12
h = (b - a) / n
x = np.linspace(a, b, n + 1)
y = f(x)

res = 0
coeffs = [1, 5, 1, 6, 1, 5, 2]
for i in range(n + 1):
    if i == 0 or i == n: res += y[i]
    else: res += coeffs[i % 6] * y[i]

res *= (3 * h / 10)
print(f"Weddle: {res}")