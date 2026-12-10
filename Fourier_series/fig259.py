import matplotlib.pyplot as plt
import numpy as np

# Parameters from the image
L = 2.0
p = 4.0  # p = 2L = 4
k = 4.0  # Height of the pulse

# Generate x values across multiple periods to show repetition
x = np.linspace(-2 * p, 2 * p, 1000)


def piecewise_wave(x_val, L, k):
  # Map x into the fundamental period interval [-L, L] using modulo arithmetic
  x_mod = (x_val + L) % (2 * L) - L

  y = np.zeros_like(x_mod)

  # f(x) = k when -1 < x < 1, otherwise 0
  mask = (x_mod > -1) & (x_mod < 1)
  y[mask] = k

  return y


y = piecewise_wave(x, L, k)

# Plotting the periodic pulse wave
plt.figure(figsize=(10, 4))
plt.plot(
    x,
    y,
    label="Periodic Pulse Wave ($p = 4, L = 2$)",
    color="#1f77b4",
    linewidth=2.5,
)

# Highlight period boundaries and inner transition points for the central cycle
plt.axvline(
    -L, color="red", linestyle=":", alpha=0.8, label="Period Bounds ($\\pm L$)"
)
plt.axvline(L, color="red", linestyle=":", alpha=0.8)
plt.axvline(
    -1,
    color="orange",
    linestyle="--",
    alpha=0.7,
    label="Inner Transitions ($\\pm 1$)",
)
plt.axvline(1, color="orange", linestyle="--", alpha=0.7)

plt.title(
    "Visualizing the Piecewise Periodic Function Across Multiple Periods",
    fontsize=12,
)
plt.xlabel("x", fontsize=10)
plt.ylabel("f(x)", fontsize=10)
plt.ylim(-1, k + 1.5)
plt.legend(frameon=True, loc="upper right")
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.show()