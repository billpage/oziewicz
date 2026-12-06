"""Exact checks (SymPy) for analysis/mass_centre_dynamics.md (step 8, prefix MD).

Coordinates (t, x, y, z) of the rest frame of the mass centre Z, metric g = diag(-c^2, 1, 1, 1),
so det g = -c^2 and a body X with (gX)X = det g is X = gamma (1, u), as in step 1 (MC0).
Body i has mass m_i, momentum p_i = m_i X_i = (eps_i / c^2, k_i), eps_i = sqrt(m_i^2 c^4 + c^2 k_i^2).
The dynamics of MD1 is Hamilton's, in the time t of Z, with H = sum_i eps_i + V and M c^2 = H.

Part A (MD2): Oziewicz's balance (2.1.4) G + E_ZZ Z = sum E_ii X_i holds at each instant with
  G = -V Z; then E_ZG = -V, (2.1.5) holds as printed, and (2.1.6) gains the term (gG)G / det g.
Part B (MD3): forces f_i = dp_i/dt: g(p_i, f_i) = 0, spatial parts sum to zero, time parts sum to
  -(dV/dt)/c^2, for any translation-invariant two-body V (three dimensions).
Part C (MD4): harmonic two-body V = kappa r^2 / 2: circular orbits, omega^2 = kappa / mu_dyn with
  mu_dyn = eps_1 eps_2 / (c^2 (eps_1 + eps_2)); Oziewicz's mu_12 = gamma_12 m_1 m_2 / M (2.2.9)
  differs from mu_dyn at order v^2; the two-body (2.2.10) holds with sum eps_i = M c^2 - V in
  place of E_ZZ; the Newtonian limit and the first correction of H.
Part D (MD5): the energy centroid of the bodies, sum eps_i r_i, is not conserved; its rate; the
  position R_V that conservation assigns to the interaction energy, and its covariance under
  translation; energy-weighted places make the velocity of a body differ from c^2 k_i / eps_i.
Part E (MD2 for three bodies): G = -V Z and (M c^2 - V)^2 = c^4 sum m_i m_j gamma_ij.

Run:  PYTHONPATH=src python3 -u src/verify_mass_centre_dynamics.py      (under a minute)
"""
import sympy as sp

COUNT, FAILED = 0, []


def check(name, ok):
    global COUNT
    COUNT += 1
    print(("  ok    " if ok else "  FAIL  ") + name, flush=True)
    if not ok:
        FAILED.append(name)


zero = lambda e: sp.simplify(sp.expand(e)) == 0


def zero_at(e, trials=3):
    """Exact zero test at random rational points (all symbols positive), for expressions whose
    radicals SymPy does not simplify: each value is evaluated to 50 digits."""
    import random
    rnd = random.Random(1)
    for _ in range(trials):
        vals = {s: sp.Rational(rnd.randint(1, 9), rnd.randint(1, 9)) for s in e.free_symbols}
        if abs(sp.N(e.subs(vals), 50)) > sp.Float(10)**-40:
            return False
    return True
c = sp.Symbol("c", positive=True)
g = sp.diag(-c**2, 1, 1, 1)
detg = g.det()
dot = lambda a, b: (a.T * g * b)[0]
Z = sp.Matrix([1, 0, 0, 0])


def body(m, k):
    """Momentum p = m X of a body of mass m with spatial momentum k in the frame of Z."""
    eps = sp.sqrt(m**2 * c**4 + c**2 * (k.T * k)[0])
    return eps, sp.Matrix([eps / c**2, *k])


# --- A. Balance (2.1.4) at each instant, two bodies -------------------------------------------
print("A. Oziewicz's balance with G = -V Z (MD2)")
m1, m2, V = sp.symbols("m1 m2 V", positive=True)
k = sp.Matrix(sp.symbols("k_x k_y k_z", real=True))
e1, p1 = body(m1, k)
e2, p2 = body(m2, -k)
M = (e1 + e2 + V) / c**2                                   # M c^2 = H
X1, X2 = p1 / m1, p2 / m2
E11, E22, EZZ = m1 * c**2, m2 * c**2, M * c**2
G = E11 * X1 + E22 * X2 - EZZ * Z                           # defined by (2.1.4)
check("A1 (gX_i)X_i = det g for p_i = m_i X_i", zero(dot(X1, X1) - detg) and zero(dot(X2, X2) - detg))
check("A2 (gZ)Z = det g", zero(dot(Z, Z) - detg))
check("A3 (2.1.4) holds with G = -V Z", all(zero(x) for x in G + V * Z))
EZG = dot(Z, G) / detg
check("A4 E_ZG = (gZ)G / det g = -V", zero(EZG + V))
gam = lambda X, Y: dot(X, Y) / detg                         # Minkowski factor gamma_XY
EZi = [E11 * gam(Z, X1), E22 * gam(Z, X2)]
check("A5 (2.1.5) E_ZZ = sum E_Zi - E_ZG holds as printed", zero(EZZ - (sum(EZi) - EZG)))
EiG = [dot(X1, G) / detg, dot(X2, G) / detg]
oz216 = m1**2 + m2**2 + 2 * m1 * m2 * gam(X1, X2) + 2 * (m1 * EiG[0] + m2 * EiG[1]) / detg
EG2 = dot(G, G) / detg                                     # (gG)G = E_G^2 det g, as Oziewicz's 2.1.1
check("A6 (gG)G = E_G^2 det g with E_G = V: G is time-like, not null", zero(EG2 - V**2))
check("A7 (2.1.6) as printed misses exactly (E_G / c^2)^2, zero for null G",
      zero(M**2 - oz216 - EG2 / c**4))
check("A8 (M c^2 - V)^2 = c^4 sum_ij m_i m_j gamma_ij",
      zero((M * c**2 - V)**2 - c**4 * (m1**2 + m2**2 + 2 * m1 * m2 * gam(X1, X2))))

# --- B. Forces (MD3) ------------------------------------------------------------------------
print("B. Forces in the clock of Z (MD3)")
r1 = sp.Matrix(sp.symbols("x1 y1 z1", real=True))
r2 = sp.Matrix(sp.symbols("x2 y2 z2", real=True))
Vf = sp.Function("V")
Vr = Vf(*(r1 - r2))
grad = lambda f, r: sp.Matrix([sp.diff(f, s) for s in r])
F1, F2 = -grad(Vr, r1), -grad(Vr, r2)                      # dk_1/dt, dk_2/dt (k_2 = -k_1)
v1 = grad(e1, k)                                            # dr_1/dt = d eps_1 / d k_1
v2 = -grad(e2, k)                                           # dr_2/dt = d eps_2 / d k_2
de1 = (grad(e1, k).T * F1)[0]                               # d eps_1 / dt
de2 = (grad(e2, k).T * (-F2))[0]                            # eps_2 depends on k_2 = -k
f1 = sp.Matrix([de1 / c**2, *F1])
f2 = sp.Matrix([de2 / c**2, *F2])
dV = (grad(Vr, r1).T * v1)[0] + (grad(Vr, r2).T * v2)[0]   # dV/dt along the motion
check("B1 g(p_1, f_1) = 0: the mass of body 1 is constant", zero(dot(p1, f1)))
check("B2 g(p_2, f_2) = 0", zero(dot(p2, f2)))
check("B3 spatial parts of f_1 + f_2 vanish (third law in the rest space of Z)",
      all(zero(x) for x in F1 + F2))
check("B4 dH/dt = 0", zero(de1 + de2 + dV))
check("B5 f_1 + f_2 = -(dV/dt / c^2) Z", all(zero(x) for x in f1 + f2 + dV / c**2 * Z))
check("B6 v_i = c^2 k_i / eps_i: the velocity of body i relative to Z (split velocity)",
      all(zero(x) for x in v1 - c**2 * k / e1))

# --- C. Harmonic two-body problem (MD4) -----------------------------------------------------
print("C. Harmonic two-body problem (MD4)")
kap, R, q = sp.symbols("kappa R q", positive=True)         # q = |k| on a circular orbit
E1 = sp.sqrt(m1**2 * c**4 + c**2 * q**2)
E2 = sp.sqrt(m2**2 * c**4 + c**2 * q**2)
w = q * c**2 * (1 / E1 + 1 / E2) / R                        # angular velocity of r = r_1 - r_2
# circular orbit: |dk/dt| = kappa R must equal |k| omega
circ = sp.Eq(kap * R, q * w)
mu_dyn = E1 * E2 / (c**2 * (E1 + E2))
check("C1 on a circular orbit omega^2 = kappa / mu_dyn, mu_dyn = eps_1 eps_2 / (c^2 (eps_1 + eps_2))",
      zero(sp.solve(circ, kap)[0] / mu_dyn - w**2))
Mc = (E1 + E2 + kap * R**2 / 2) / c**2
gam12 = (E1 * E2 + c**2 * q**2) / (m1 * m2 * c**4)          # gamma_12 in the frame of Z
check("C2 gamma_12 = (eps_1 eps_2 + c^2 k^2) / (m_1 m_2 c^4) in the frame of Z",
      zero(gam12 - gam(X1, X2).subs({k[0]: q, k[1]: 0, k[2]: 0})))
mu_oz = gam12 * m1 * m2 / Mc                                # (2.2.9) in mass units
beta = sp.Symbol("beta", positive=True)                     # beta = q / (m c), equal masses
ratio = sp.simplify((mu_oz / mu_dyn).subs({m2: m1, q: beta * m1 * c, kap: 0}))
check("C3 equal masses, V -> 0: mu_12 / mu_dyn = (1 + 2 beta^2)/(1 + beta^2), beta = |k|/(m c)",
      zero(ratio - (1 + 2 * beta**2) / (1 + beta**2)))
print("      mu_12 / mu_dyn (equal masses, V -> 0) =", sp.factor(ratio))
# Oziewicz's two-body reduced momentum (2.2.10) with interaction: compare with p_Z1 = c^2 k_1
v12 = X2 / gam(X1, X2) - X1                                 # binary velocity v_XY = Y/gamma - X
v21 = X1 / gam(X1, X2) - X2
mu12 = gam(X1, X2) * E11 * E22 / EZZ                        # (2.2.9) in energy units
rhs = mu12 * (E22 * v21 - E11 * v12) / EZZ
pZ1 = E11 * (X1 - gam(X1, Z) * Z)                           # (2.2.4)
C0 = EZZ - V                                                # sum eps_i, the bodies' energy
check("C4 (2.2.10) holds when V = 0", all(zero_at(x) for x in pZ1 - rhs.subs(V, 0)))
check("C5 with interaction (2.2.10) holds with (M c^2 - V)^2 = (sum eps_i)^2 in place of E_ZZ^2",
      all(zero_at(x) for x in pZ1 - rhs * EZZ**2 / C0**2))
check("C6 rhs of (2.2.10) lies in the rest space of Z", zero_at(dot(Z, rhs)))
eps = sp.Symbol("epsilon", positive=True)                   # epsilon = 1/c
Hk = (E1 + E2).subs(c, 1 / eps)
ser = sp.series(Hk, eps, 0, 4).removeO()
newton = (m1 + m2) / eps**2 + q**2 / (2 * m1) + q**2 / (2 * m2) - eps**2 * q**4 / 8 * (1 / m1**3 + 1 / m2**3)
check("C7 H - (m1 + m2) c^2 = k^2 / 2 mu + V - (k^4 / 8 c^2)(1/m1^3 + 1/m2^3) + O(c^-4)",
      zero(ser - newton))

# --- D. Where is the interaction energy? (MD5) ----------------------------------------------
print("D. The energy centroid and the position of the interaction energy (MD5)")
Vh = kap / 2 * ((r1 - r2).T * (r1 - r2))[0]
F1h, F2h = -grad(Vh, r1), -grad(Vh, r2)
de1h = (grad(e1, k).T * F1h)[0]
de2h = (grad(e2, k).T * (-F2h))[0]
drift = de1h * r1 + de2h * r2 + e1 * v1 + e2 * v2           # d/dt sum eps_i r_i
rr = r1 - r2
alt = -kap * c**2 * (k.T * rr)[0] * (r1 / e1 + r2 / e2)
check("D1 d/dt sum eps_i r_i = -kappa c^2 (k . r)(r_1/eps_1 + r_2/eps_2), not zero",
      all(zero(x) for x in drift - alt) and not zero(alt[0]))
check("D2 for any V: d/dt sum eps_i r_i = sum (d eps_i/dt) r_i, since sum eps_i v_i = c^2 sum k_i = 0",
      all(zero(x) for x in e1 * v1 + e2 * v2))
Xc = sp.Matrix(sp.symbols("X_x X_y X_z", real=True))         # a centre, at rest in the frame of Z
RV = (EZZ * Xc - e1 * r1 - e2 * r2) / V                     # with V the interaction energy
a = sp.Matrix(sp.symbols("a_x a_y a_z", real=True))
RVa = RV.subs({**dict(zip(r1, r1 + a)), **dict(zip(r2, r2 + a)), **dict(zip(Xc, Xc + a))}, simultaneous=True)
check("D3 R_V = (M c^2 X_c - sum eps_i r_i)/V moves with a translation of everything",
      all(zero(x) for x in RVa - RV - a))
check("D4 with R_V, sum eps_i r_i + V R_V = M c^2 X_c (energy centroid at the centre)",
      all(zero(x) for x in e1 * r1 + e2 * r2 + V * RV - EZZ * Xc))

# energy-weighted places: r_1 = w r, r_2 = -(1 - w) r with w = eps_2/(eps_1 + eps_2) keep the
# bodies' energy centroid at the origin; then dr_1/dt - c^2 k/eps_1 = (dw/dt) r
w = e2 / (e1 + e2)
rdot = c**2 * k * (1 / e1 + 1 / e2)                        # dr/dt, r = r_1 - r_2
wdot = (grad(w, k).T * (-kap * rr))[0]                      # dk/dt = -kappa r
extra = w * rdot - c**2 * k / e1
check("D5 energy-weighted places: w dr/dt = c^2 k / eps_1, so dr_1/dt - c^2 k_1/eps_1 = (dw/dt) r",
      all(zero(sp.cancel(sp.together(x))) or zero_at(x) for x in extra))
check("D6 dw/dt = 0 for equal masses; dw/dt != 0 for unequal masses with k . r != 0",
      zero(wdot.subs(m2, m1)) and not zero_at(wdot))

# --- E. Three bodies -----------------------------------------------------------------------
print("E. Three bodies (MD2)")
m3 = sp.Symbol("m3", positive=True)
ka = sp.Matrix(sp.symbols("a1 a2 a3", real=True))
kb = sp.Matrix(sp.symbols("b1 b2 b3", real=True))
ea, pa = body(m1, ka)
eb, pb = body(m2, kb)
ec, pc = body(m3, -ka - kb)
M3 = (ea + eb + ec + V) / c**2
Xs, ms = [pa / m1, pb / m2, pc / m3], [m1, m2, m3]
G3 = sum((mi * c**2 * Xi for mi, Xi in zip(ms, Xs)), sp.zeros(4, 1)) - M3 * c**2 * Z
check("E1 three bodies: G = -V Z", all(zero(x) for x in G3 + V * Z))
S = sum(ms[i] * ms[j] * gam(Xs[i], Xs[j]) for i in range(3) for j in range(3))
check("E2 three bodies: (M c^2 - V)^2 = c^4 sum_ij m_i m_j gamma_ij", zero((M3 * c**2 - V)**2 - c**4 * S))

print("sympy", sp.__version__)
print("CHECKS", COUNT)
print("FAILURES", FAILED)
