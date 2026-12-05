"""Section 11 of supplement/cartan_mechanics.md: a variational integrator against RK4 (NUMERICAL).

Step h = 0.1, 10^4 steps (t = 1000), mass 1.
(1) Oscillator V = q^2/2: area of a loop of 2000 points (the flow is linear, so the polygon's
    area changes exactly by the determinant of the one-step matrix).
(2) Pendulum V = -cos q: energy of one trajectory, q(0) = 1.2, p(0) = 0.

Run:  PYTHONPATH=src python3 -u src/cartan_discrete_numerics.py      (about a second)
"""
import numpy as np

h, N = 0.1, 10_000


def rk4_step(y, f):
    k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def verlet_step(y, force):
    q, p = y
    q1 = q + h * p + h**2 / 2 * force(q)
    p1 = p + h / 2 * (force(q) + force(q1))
    return np.array([q1, p1])


def area(y):
    q, p = y
    return 0.5 * np.sum(q * np.roll(p, -1) - np.roll(q, -1) * p)


s = np.linspace(0, 2 * np.pi, 2001)[:-1]
loop = np.array([1.2 + 0.45 * np.cos(s), 0.45 * np.sin(s)])

osc_f = lambda y: np.array([y[1], -y[0]])
osc_force = lambda q: -q
yr, yv = loop.copy(), loop.copy()
for _ in range(N):
    yr = rk4_step(yr, osc_f)
    yv = verlet_step(yv, osc_force)
a0 = area(loop)
print("(1) oscillator, loop area after 10^4 steps, relative to the start")
print(f"    RK4    : {area(yr) / a0:.12f}   predicted (1 - h^6/72 + h^8/576)^N = "
      f"{(1 - h**6 / 72 + h**8 / 576)**N:.12f}")
print(f"    Verlet : {area(yv) / a0:.12f}")

pend_f = lambda y: np.array([y[1], -np.sin(y[0])])
pend_force = lambda q: -np.sin(q)
E = lambda y: 0.5 * y[1]**2 - np.cos(y[0])
yr, yv = np.array([1.2, 0.0]), np.array([1.2, 0.0])
E0 = E(yr)
er, ev = [], []
for _ in range(N):
    yr = rk4_step(yr, pend_f)
    yv = verlet_step(yv, pend_force)
    er.append(E(yr) - E0)
    ev.append(E(yv) - E0)
er, ev = np.array(er), np.array(ev)
print("(2) pendulum, energy error over t = 1000")
print(f"    RK4    : at the end {er[-1]:+.3e}, at t = 100 {er[999]:+.3e}  (drifts)")
print(f"    Verlet : at the end {ev[-1]:+.3e}, largest |error| {np.abs(ev).max():.3e}, "
      f"largest in the first 100 time units {np.abs(ev[:1000]).max():.3e}  (bounded)")
