import matplotlib.pyplot as plt
import numpy as np

angle = np.linspace(0, 2 * np.pi, 361)
drawx = []
drawy = []

print("angle")
print(angle)


def processpath(coeffs):
    a, b, c, d = coeffs
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect("equal")

    Ncoeff = len(a) - 1

    # Calculate full reconstructed boundary to auto-fit plot limits
    X_full = np.zeros_like(angle)
    Y_full = np.zeros_like(angle)

    for i, t in enumerate(angle):
        xt, yt = 0, 0
        for k in range(1, Ncoeff + 1):
            xt += a[k] * np.cos(k * t) + b[k] * np.sin(k * t)
            yt += c[k] * np.cos(k * t) + d[k] * np.sin(k * t)
        X_full[i] = xt
        Y_full[i] = yt

    margin = 0.2 * max(np.ptp(X_full), np.ptp(Y_full))
    ax.set_xlim([np.min(X_full) - margin, np.max(X_full) + margin])
    ax.set_ylim([np.min(Y_full) - margin, np.max(Y_full) + margin])

    # Drawing objects
    (drawpt,) = ax.plot([], [], "g-", lw=2, label="Reconstructed Trace")
    (epicycle_lines,) = ax.plot(
        [], [], "r-o", lw=1, ms=3, label="Epicycle Arms"
    )

    # Pre-reate circle patches for every harmonic
    circle_patches = []
    for _ in range(Ncoeff):
        circle = plt.Circle(
            (0, 0), 0, fill=False, color="blue", alpha=0.3, ls="--"
        )
        ax.add_patch(circle)
        circle_patches.append(circle)

    # Matches main.py unpacking expectation:
    # fig, ax, epi, Pointlist, Circlelist, Thetalist
    return fig, ax, drawpt, epicycle_lines, circle_patches, coeffs


def update(i, ax, drawpt, Pointlist, Circlelist, Thetalist):
    epicycle_lines = Pointlist
    circle_patches = Circlelist
    coeffs = Thetalist

    a, b, c, d = coeffs
    Ncoeff = len(a) - 1
    t = angle[i]

    arm_x = [0.0]
    arm_y = [0.0]

    curr_x, curr_y = 0.0, 0.0

    for k in range(1, Ncoeff + 1):
        dx = a[k] * np.cos(k * t) + b[k] * np.sin(k * t)
        dy = c[k] * np.cos(k * t) + d[k] * np.sin(k * t)

        radius = np.hypot(dx, dy)

        circle_patches[k - 1].center = (curr_x, curr_y)
        circle_patches[k - 1].radius = radius

        curr_x += dx
        curr_y += dy

        arm_x.append(curr_x)
        arm_y.append(curr_y)

    epicycle_lines.set_data(arm_x, arm_y)

    drawx.append(curr_x)
    drawy.append(curr_y)
    drawpt.set_data(drawx, drawy)

    return [drawpt, epicycle_lines] + circle_patches


def hidefig(Pointlist, Circlelist):
    pass


def clearfig(Pointlist, Circlelist):
    drawx.clear()
    drawy.clear()