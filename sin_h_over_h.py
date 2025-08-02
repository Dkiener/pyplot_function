"""
Sin(h) / h

David Kiener
08-02-2025

Calculates the values of the function f(h) = sin(h) / h and stores them within two lists
"""

from math import sin

class SinHOverH:
    def __init__(self, num_points) -> None:
        # Number of points to calculate
        self.num_points = num_points

        # Start with h = 0 using the limit value sin(0)/0 = 1
        self.x_values = [0]
        self.y_values = [1]  # lim x→0 sin(x)/x = 1

    def fill_graph(self):
        # Fill x and y values from h = 0.1 up to the number of desired points
        h_val = 0.1
        while len(self.x_values) < self.num_points:
            x = h_val
            y = sin(x) / x

            self.x_values.append(x)
            self.y_values.append(y)

            h_val += 0.1
