import numpy as np

def f(x): return 1 / (1 + x**2)

a, b, n = 0, 1, 10
h = (b - a) / n
x = np.linspace(a, b, n + 1)
y = f(x)

res = (h / 3) * (y[0] + y[-1] + 4 * sum(y[1:-1:2]) + 2 * sum(y[2:-1:2]))
print(f"Simpson 1/3: {res}")