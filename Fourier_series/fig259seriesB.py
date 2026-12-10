import matplotlib.pyplot as plt
import numpy as np

# Parameters from Fig. 259
k = 2.0  # Height of the pulse
L = 2.0  # Half-period (total period p = 4)

# Domain spanning multiple periods
x = np.linspace(-6, 6, 1000)


# Ground truth function for Fig. 259 (repeating every p = 4)
def fig259_wave(x_val, k, L):
  x_mod = (x_val + L) % (2 * L) - L
  y = np.zeros_like(x_mod)
  mask = (x_mod > -1) & (x_mod < 1)
  y[mask] = k
  return y


original_wave = fig259_wave(x, k, L)


# Partial sum using the exact series from the image equation
def partial_sum(x_val, k, N):
  # DC component (a_0 / 2 = k / 2)
  val = k / 2.0
  sum_terms = np.zeros_like(x_val)
  print("sum_terms")
  print(sum_terms)

  for m in range(N):
    n = 2 * m + 1  # Odd harmonics: 1, 3, 5...
    sign = (-1.0) ** m
    sum_terms += (sign / n) * np.cos((n * np.pi * x_val) / L)

  return val + (2.0 * k / np.pi) * sum_terms


# Selected partial sums to plot matching the stacking behavior
terms_list = [1, 2, 3, 10]

fig, axes = plt.subplots(
    len(terms_list), 1, figsize=(12, 10), sharex=True, sharey=True
)

for i, N in enumerate(terms_list):
  ax = axes[i]
  y_partial = partial_sum(x, k, N)

  # Plot original Fig. 259 waveform outline
  ax.step(
      x,
      original_wave,
      where="mid",
      color="gray",
      linestyle="--",
      alpha=0.7,
      linewidth=1.5,
      label="Original Wave f(x) (Fig. 259)",
  )
  # Plot the partial sum stacking up
  ax.plot(
      x,
      y_partial,
      color="#1f77b4",
      linewidth=2,
      label=f"Partial Sum ($S_{{{N}}}$)",
  )

  ax.set_ylabel(f"$S_{{{N}}}$", fontsize=11)
  ax.legend(loc="upper right", frameon=True)
  ax.grid(True, linestyle=":", alpha=0.6)
  ax.set_ylim(-0.5, k + 1.0)

axes[-1].set_xlabel("x", fontsize=11)
fig.suptitle(
    "Convergence of the Fourier Series for Fig. 259 (Example 1)",
    fontsize=14,
    y=0.93,
)
plt.tight_layout()
plt.show()