import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def create_heart_path(num_points=400):
    t = np.linspace(0, 2 * np.pi, num_points)
    x = 16 * np.sin(t)**3
    y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)
    # Scale and combine into complex coordinates z(t) = x(t) + i*y(t)
    z = (x + 1j * y) / 16.0
    return z

def compute_fourier_descriptors(z, num_circles=50):
    N = len(z)
    t = np.arange(N)
    c_list = []
    
    # Generate frequencies centered around 0: 0, 1, -1, 2, -2, etc.
    k_indices = []
    for i in range(num_circles):
        if i == 0:
            k = 0
        elif i % 2 == 1:
            k = (i + 1) // 2
        else:
            k = -(i // 2)
        k_indices.append(k)
        
    for k in k_indices:
        # Discrete Fourier Transform coefficient formula
        c = np.sum(z * np.exp(-1j * 2 * np.pi * k * t / N)) / N
        radius = np.abs(c)
        freq = k
        phase = np.angle(c)
        c_list.append({'radius': radius, 'freq': freq, 'phase': phase, 'c': c})
        
    # Sort by radius descending so largest circles are drawn first
    c_list.sort(key=lambda x: x['radius'], reverse=True)
    return c_list

# Setup figure and animation parameters
num_circles = 60
z_path = create_heart_path(500)
circles = compute_fourier_descriptors(z_path, num_circles)

fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect('equal')
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.axis('off')

# Plot elements
path_line, = ax.plot([], [], 'r-', lw=2, label='Drawn Path')
vector_lines = [ax.plot([], [], 'o-', lw=1, color='blue', alpha=0.5)[0] for _ in range(num_circles)]
circle_patches = [ax.plot([], [], ':', lw=0.5, color='gray')[0] for _ in range(num_circles)]

# Track drawn trace points
drawn_x, drawn_y = [], []

def init():
    path_line.set_data([], [])
    for line in vector_lines:
        line.set_data([], [])
    for patch in circle_patches:
        patch.set_data([], [])
    return [path_line] + vector_lines + circle_patches

def update(frame):
    global drawn_x, drawn_y
    time_val = frame / 500.0 * 2 * np.pi
    current_x = 0.0
    current_y = 0.0
    # Pre-calculate theta points for drawing circle outlines
    theta = np.linspace(0, 2 * np.pi, 100)
    for i, item in enumerate(circles):
        radius = item['radius']
        freq = item['freq']
        phase = item['phase']
        prev_x, prev_y = current_x, current_y
        
        # Calculate tip of the current epicycle vector
        angle = freq * time_val + phase
        current_x += radius * np.cos(angle)
        current_y += radius * np.sin(angle)
        
        # Update vector line segment
        vector_lines[i].set_data([prev_x, current_x], [prev_y, current_y])
        
        # Update circle outline
        cx = prev_x + radius * np.cos(theta)
        cy = prev_y + radius * np.sin(theta)
        circle_patches[i].set_data(cx, cy)
        
    # Append tip to the historical trace path
    drawn_x.append(current_x)
    drawn_y.append(current_y)
    
    # Keep path length bounded to form a continuous loop
    if len(drawn_x) > 500:
        drawn_x.pop(0)
        drawn_y.pop(0)
        
    path_line.set_data(drawn_x, drawn_y)
    return [path_line] + vector_lines + circle_patches

anim = FuncAnimation(fig, update, frames=500, init_func=init, interval=20, blit=True)
plt.show()