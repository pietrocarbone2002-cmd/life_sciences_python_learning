import numpy as np
import matplotlib.pyplot as plt

#Define a function f(x,y)

def z_function(x,y):
    return np.sin(5 * x) * np.cos(5 * y) / 5 

#Define derivative

def calculate_gradient(x,y):
    der_x = np.cos(5 * x) * np.cos(5 * y)
    der_y = -np.sin(5 * x) * np.sin(5 * y)
    return der_x, der_y


x = np.arange(-1, 1, 0.05)
y = np.arange(-1, 1, 0.05)

X, Y = np.meshgrid(x, y)
Z = z_function(X, Y)

x_start = 0.7
y_start = 0.4
current_position = (x_start, y_start, z_function(x_start, y_start))

learning_rate = 0.01
n_computations = 500

ax = plt.subplot(projection = "3d", computed_zorder = False)

for i in range(n_computations):

    X_der, Y_der = calculate_gradient(current_position[0], current_position[1])
    X_new = current_position[0] - learning_rate * X_der
    Y_new = current_position[1] - learning_rate * Y_der

    current_position = (X_new, Y_new, z_function(X_new, Y_new))

    ax.plot_surface(X, Y, Z, cmap = "viridis", label = "f(x,y)", zorder = 0)
    ax.scatter(current_position[0],current_position[1],current_position[2], 
               color = "magenta", 
               label = f"x:{current_position[0]:.3g}, y:{current_position[1]:.3g}",
               zorder = 1
               )
    ax.legend()
    plt.pause(0.001)
    ax.clear()

print(f"""Result:
    x = {current_position[0]:.3g} 
    y = {current_position[1]:.3g}
    z = {current_position[2]:.3g}
""")