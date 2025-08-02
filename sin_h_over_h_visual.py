"""
Sin(h) / h Visual

David Kiener
08-02-2025

Visualizes f(h) = sin(h) / h function using a pyplot graph
"""

import matplotlib.pyplot as plt
from sin_h_over_h import SinHOverH

# Define the number of data points for the graph
number_of_points = 5000

# Generate sin(h)/h values
diminish = SinHOverH(number_of_points)
diminish.fill_graph()

# Set visual style and figure size
plt.style.use('classic')
figure, graph = plt.subplots(figsize=(15, 9))

# Plot the function using a green line
graph.plot(diminish.x_values, diminish.y_values, color='green')

# Add title and axis labels
graph.set_title("sin(h) / h", fontsize=24)
graph.set_xlabel("h")
graph.set_ylabel("f(h)")

# Display the graph
plt.show()
