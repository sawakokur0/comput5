import numpy as np

def f(x): return 1 / (1 + x**2)

a, b, n = 0, 1, 12
h = (b - a) / n
x = np.linspace(a, b, n + 1)
y = f(x)

res = 7 * (y[0] + y[-1])
for i in range(1, n):
    if i % 4 == 0: res += 14 * y[i]
    elif i % 2 == 0: res += 12 * y[i]
    else: res += 32 * y[i]

res *= (2 * h / 45)
print(f"Boole: {res}")