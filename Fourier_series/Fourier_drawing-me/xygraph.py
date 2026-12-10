import matplotlib.pyplot as plt
from getsvg import *


path = "elephant.svg"
z = fromsvg(path)

x = [pt.real for pt in z]
y = [pt.imag for pt in z]

# 1. Define your x and y data
# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]

# 2. Create the line plot
plt.plot(x, y, marker='o', linestyle='-', color='blue', label='y = 2x')

# 3. Add labels, title, and styling
plt.title('Simple X and Y Plot', fontsize=14)
plt.xlabel('X Values', fontsize=12)
plt.ylabel('Y Values', fontsize=12)

# Add a grid and a legend for better readability
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

# 4. Display the plot window
plt.show()