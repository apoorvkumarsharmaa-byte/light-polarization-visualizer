import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def intensity_after_polarization(I0, angles):
    intensities = [I0]
    for i in range(1, len(angles)):
        angle_diff = np.radians(angles[i] - angles[i - 1])
        next_intensity = intensities[-1] * (np.cos(angle_diff) ** 2)
        intensities.append(next_intensity)
    return intensities

def simulate_polarization():
    I0 = 1.0
    num_polaroids = int(input("Enter the number of polaroids: "))
    angles = []
    for i in range(num_polaroids):
        angle = float(input(f"Enter the angle for polaroid {i+1} (in degrees): "))
        angles.append(angle)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-1.5, 1.5)
    ax.set_title("Wave Propagation in Polarization")
    ax.set_xlabel("Wave Phase (Position)")
    ax.set_ylabel("Amplitude")
    ax.grid(True)

    colors = plt.cm.viridis(np.linspace(0, 1, num_polaroids + 1))
    lines = []
    for i in range(num_polaroids + 1):
        label = "Unpolarized Light" if i == 0 else f"After Polaroid {i}"
        line, = ax.plot([], [], label=label, color=colors[i])
        lines.append(line)
    ax.legend()

    x = np.linspace(0, 2 * np.pi, 1000)

    def init():
        for line in lines:
            line.set_data([], [])
        return lines

    def update(frame):
        phase_shift = frame * 0.1
        intensities = intensity_after_polarization(I0, [0] + angles)
        for i, intensity in enumerate(intensities):
            wave = np.sqrt(intensity) * np.sin(x - phase_shift)
            lines[i].set_data(x, wave)
        return lines

    anim = FuncAnimation(
        fig, update, frames=np.arange(0, 200),
        init_func=init, blit=True, interval=20
    )

    plt.show()

simulate_polarization()
