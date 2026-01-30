import numpy as np

def f(x): return 1 / (1 + x**2)

a, b, n = 0, 1, 10
h = (b - a) / n
x = np.linspace(a, b, n + 1)
y = f(x)

res = (h / 2) * (y[0] + 2 * sum(y[1:-1]) + y[-1])
print(f"Trapezoidal: {res}")