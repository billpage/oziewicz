"""Figure for supplement/cartan_mechanics.md: the Poincare-Cartan integral invariant (NUMERICAL).

(a) Harmonic oscillator H = p^2/2 + q^2/2 in extended phase space (q, p, t): the
    trajectories are the lines of the kernel of d theta, theta = p dq - H dt; a loop at
    t = 0 is carried along them.
(b) Pendulum H = p^2/2 - cos q: a loop carried by the flow is sheared, but the area it
    encloses, -oint p dq, stays the same.

Run:  PYTHONPATH=src python3 -u src/cartan_integral_invariant.py      (a few seconds)
Prints the loop areas first; writes cartan_integral_invariant.png through
ozlib.utils.output_path, and docs_path when OZ_DOCS is set.
"""
import numpy as np

from ozlib.utils import docs_path, output_path

NAME = "cartan_integral_invariant.png"


def rk4(f, y, t1, n):
    h = t1 / n
    out = [y.copy()]
    for _ in range(n):
        k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(y.copy())
    return np.array(out)


def osc(y):
    q, p = y
    return np.array([p, -q])


def pend(y):
    q, p = y
    return np.array([p, -np.sin(q)])


def area(q, p):
    """Enclosed area of a closed polygon (shoelace); equals -oint p dq for an anticlockwise loop."""
    return 0.5 * np.sum(q * np.roll(p, -1) - np.roll(q, -1) * p)


s = np.linspace(0, 2 * np.pi, 4001)[:-1]
r = 0.45
loop0 = np.array([1.2 + r * np.cos(s), r * np.sin(s)])
exact = np.pi * r**2

T, n = 6.0, 6000
osc_path = rk4(osc, loop0, T, n)
pend_path = rk4(pend, loop0, T, n)
times = np.linspace(0, T, n + 1)
show = [0, 1500, 3000, 4500, 6000]  # t = 0, 1.5, 3, 4.5, 6

print(f"exact area pi r^2 = {exact:.10f}")
for i in show:
    print(f"t = {times[i]:4.1f}  oscillator area = {area(*osc_path[i]):.10f}"
          f"  pendulum area = {area(*pend_path[i]):.10f}")
print("max relative deviation, pendulum:",
      max(abs(area(*pend_path[i]) / exact - 1) for i in range(0, n + 1, 100)))
# energy along one pendulum point, as a check of the integrator
Hp = 0.5 * pend_path[:, 1, 0]**2 - np.cos(pend_path[:, 0, 0])
print("pendulum energy drift of one point:", Hp.max() - Hp.min())

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(11, 4.8))
ax = fig.add_subplot(1, 2, 1, projection="3d")
for th0 in np.linspace(0, 2 * np.pi, 7)[:-1]:
    tt = np.linspace(0, T, 400)
    R = 1.2
    ax.plot(R * np.cos(tt - th0), -R * np.sin(tt - th0), tt, color="0.75", lw=0.8)
tt = np.linspace(0, T, 400)
ax.plot(1.2 * np.cos(tt), -1.2 * np.sin(tt), tt, color="tab:blue", lw=1.6, label="one trajectory")
for i in show:
    ax.plot(osc_path[i, 0], osc_path[i, 1], times[i], color="tab:red", lw=1.4)
ax.set_xlabel("q"); ax.set_ylabel("p"); ax.set_zlabel("t")
ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1])
ax.set_title("(a) oscillator: kernel lines of $d\\theta$ in $(q, p, t)$\nand a loop carried along them")
ax.view_init(elev=18, azim=-60)

ax2 = fig.add_subplot(1, 2, 2)
qq, pp = np.meshgrid(np.linspace(-np.pi, np.pi, 300), np.linspace(-2.4, 2.4, 300))
ax2.contour(qq, pp, 0.5 * pp**2 - np.cos(qq), levels=14, colors="0.8", linewidths=0.6)
cols = plt.cm.viridis(np.linspace(0, 0.9, len(show)))
for col, i in zip(cols, show):
    ax2.fill(pend_path[i, 0], pend_path[i, 1], color=col, alpha=0.55,
             label=f"t = {times[i]:.1f}, area {area(*pend_path[i]):.4f}")
ax2.set_xlim(-np.pi, np.pi); ax2.set_ylim(-2.4, 2.4)
ax2.set_xlabel("q"); ax2.set_ylabel("p")
ax2.set_title("(b) pendulum: the loop is sheared,\nits area $-\\oint p\\,dq$ is not changed")
ax2.legend(fontsize=7, loc="upper left")
fig.tight_layout()
fig.savefig(output_path(NAME), dpi=150)
print("wrote", output_path(NAME))
dp = docs_path(NAME)
if dp:
    fig.savefig(dp, dpi=150)
    print("wrote", dp)
