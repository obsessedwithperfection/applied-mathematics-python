import matplotlib.pyplot as plt
import numpy as np

# Define domain across multiple periods (L = 2, so period p = 4)
x = np.linspace(-6, 6, 1000)

# Different amplitudes to visualize
amplitudes = [1.0, 2.0, 4.0]

plt.figure(figsize=(10, 6))


# Function to calculate the Fourier series expansion
def fourier_series_wave(x, k, num_terms=20):
  # Start with the DC component (a_0 / 2 = k / 2)
  val = k / 2.0
  sum_terms = 0.0

  for m in range(num_terms):
    n = 2 * m + 1  # Odd harmonics: 1, 3, 5, 7...
    sign = (-1) ** m
    coefficient = sign / n
    term = coefficient * np.cos((n * np.pi * x) / 2.0)
    sum_terms += term

  val += (2.0 * k / np.pi) * sum_terms
  return val


# Plot for each amplitude k
for k in amplitudes:
  y = fourier_series_wave(x, k, num_terms=30)
  plt.plot(x, y, label=f"Amplitude k = {k}", linewidth=2)

plt.title(
    "Fourier Series Reconstruction for Different Amplitudes ($k$)", fontsize=12
)
plt.xlabel("x", fontsize=10)
plt.ylabel("f(x)", fontsize=10)
plt.axhline(0, color="black", linewidth=0.8, linestyle="--")
plt.legend(frameon=True)
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.show()