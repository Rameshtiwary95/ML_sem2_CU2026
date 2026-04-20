import numpy as np

# Small dataset (arrays)
x = np.array([1, 2, 3, 4, 5])
y = np.array([1, 4, 9, 16, 25])   # roughly y = x^2

def model(x, a, b, c):
    return a*x**2 + b*x + c

from scipy.optimize import curve_fit

# Find best parameters a, b, c
params, _ = curve_fit(model, x, y)

a, b, c = params
print("a =", a, "b =", b, "c =", c)
y_pred = model(x, a, b, c)
print("Predicted values:", y_pred)
import matplotlib.pyplot as plt
plt.scatter(x, y, label="Actual data")
plt.plot(x, y_pred, label="Fitted curve", color='red')
plt.legend()
plt.show()