import numpy as np
import matplotlib.pyplot as plt

#Define a function f(x)

def function(x):
    return np.sin(x)

#Take the first derivative of f(x)

def derivative(x):
    return np.cos(x)

#Setup for the gradient descent

x_data = np.linspace(-9, 9, 1000)

x_start = 7
y_current = (x_start, function(x_start))

learning_rate = 0.01
n_computations = 500

#Matplotlib animation

for i in range(n_computations):

    x_new = y_current[0] - learning_rate * derivative(y_current[0])
    y_current = (x_new, function(x_new))

    plt.plot(x_data, function(x_data), color = "blue", label = "f(x)")
    plt.scatter(y_current[0], y_current[1], color = "orange", label = f"{y_current[1]:.3g}")
    plt.legend()
    plt.grid()
    plt.pause(0.0005)
    plt.clf()

print(f"""Result:
     x = {y_current[0]} 
     y = {y_current[1]}
     """)
