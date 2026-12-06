"""Numerical orbits for analysis/mass_centre_dynamics.md (step 8, MD4). Numerical, not exact.

Two bodies with a harmonic interaction, in the clock of their mass centre Z (MD1):
    H(r, k) = sqrt(m1^2 c^4 + c^2 k^2) + sqrt(m2^2 c^4 + c^2 k^2) + kappa |r|^2 / 2,
r = r_1 - r_2 and k = k_1 = -k_2 in the rest space of Z (two dimensions), integrated with
scipy's DOP853 (rtol = atol = 1e-12). Units c = kappa = 1.

Printed: the energy drift; the precession of the ellipse per period (from successive maxima of
|r|); the first-order estimate dpsi = 2 pi lambda mu^2 omega ell per period, with
lambda = (1/m1^3 + 1/m2^3) / (8 c^2), from averaging the k^4 term of C7 over the Newtonian
ellipse (a proposal, checked here only numerically). Figure: the relative orbit at the largest
speed, written through ozlib.utils.output_path, and docs_path when OZ_DOCS is set.

Run:  PYTHONPATH=src python3 -u src/mass_centre_orbit.py      (a few seconds)
"""
import numpy as np
from scipy.integrate import solve_ivp

from ozlib.utils import docs_path, output_path

NAME = "mass_centre_orbit.png"
c, kap, m1, m2 = 1.0, 1.0, 1.0, 3.0
mu = m1 * m2 / (m1 + m2)
omega = np.sqrt(kap / mu)                                  # Newtonian angular frequency
lam = (1 / m1**3 + 1 / m2**3) / (8 * c**2)


def rhs(t, s):
    r, k = s[:2], s[2:]
    kk = k @ k
    e1, e2 = np.sqrt(m1**2 * c**4 + c**2 * kk), np.sqrt(m2**2 * c**4 + c**2 * kk)
    return np.concatenate([c**2 * k * (1 / e1 + 1 / e2), -kap * r])


def H(s):
    r, k = s[:2], s[2:]
    kk = k @ k
    return np.sqrt(m1**2 * c**4 + c**2 * kk) + np.sqrt(m2**2 * c**4 + c**2 * kk) + kap * (r @ r) / 2


def run(a, b, periods=40):
    """Start at r = (a, 0), k = (0, mu omega b): the Newtonian ellipse with semi-axes a, b."""
    s0 = np.array([a, 0.0, 0.0, mu * omega * b])
    T = 2 * np.pi / omega
    t = np.linspace(0, periods * T, periods * 400 + 1)
    sol = solve_ivp(rhs, (0, t[-1]), s0, t_eval=t, method="DOP853", rtol=1e-12, atol=1e-12,
                    dense_output=True)
    r = sol.y[:2]
    rad = np.hypot(*r)
    i = np.where((rad[1:-1] > rad[:-2]) & (rad[1:-1] > rad[2:]))[0] + 1   # maxima of |r|
    # refine each maximum by a parabola through three samples
    ang = []
    for j in i:
        y0, y1, y2 = rad[j - 1], rad[j], rad[j + 1]
        d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
        tj = t[j] + d * (t[1] - t[0])
        sj = sol.sol(tj)[:2]
        ang.append(np.arctan2(sj[1], sj[0]))
    ang = np.unwrap(2 * np.array(ang)) / 2                   # the axis is defined modulo pi
    dpsi_half = np.mean(np.diff(ang))                        # per half period (two maxima per period)
    drift = max(abs(H(sol.y[:, n]) - H(s0)) for n in range(0, len(t), 50)) / H(s0)
    beta = mu * omega * max(a, b) / (m1 * c)                 # largest |k| / (m1 c)
    ell = mu * omega * a * b
    est = 2 * np.pi * lam * mu**2 * omega * ell
    return sol, beta, drift, 2 * dpsi_half, est


print(f"m1 = {m1}, m2 = {m2}, kappa = {kap}, c = {c}; Newtonian omega = {omega:.6f}")
print(f"{'a':>6} {'b':>6} {'beta1':>8} {'|dH|/H':>9} {'dpsi/period':>13} {'1st order':>13} {'ratio':>8}")
for a, b in [(0.02, 0.01), (0.05, 0.025), (0.1, 0.05), (0.3, 0.15), (0.6, 0.3)]:
    sol, beta, drift, dpsi, est = run(a, b)
    print(f"{a:6.2f} {b:6.3f} {beta:8.4f} {drift:9.1e} {dpsi:13.6e} {est:13.6e} {dpsi / est:8.4f}")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sol, beta, *_ = run(0.6, 0.3, periods=12)
fig, ax = plt.subplots(figsize=(5, 5))
ax.plot(sol.y[0], sol.y[1], lw=0.6)
ax.plot([0], [0], "k+")
ax.set_aspect("equal")
ax.set_xlabel("x (units c = kappa = 1)")
ax.set_ylabel("y")
ax.set_title(f"r = r1 - r2, harmonic, m2/m1 = 3, |k|/(m1 c) up to {beta:.2f}\n12 periods (numerical)", fontsize=9)
fig.tight_layout()
fig.savefig(output_path(NAME), dpi=150)
print("wrote", output_path(NAME))
dp = docs_path(NAME)
if dp:
    fig.savefig(dp, dpi=150)
    print("wrote", dp)
