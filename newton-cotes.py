import numpy as np
from scipy.integrate import newton_cotes

def f(x): 
    return 1 / (1 + x**2)

a, b = 0, 1
n = 4 

x = np.linspace(a, b, n + 1)
y = f(x)

weights, error = newton_cotes(n, equal=1)
result = (b - a) * np.sum(weights * y) / n

print(f"Newton-Cotes result: {result}")