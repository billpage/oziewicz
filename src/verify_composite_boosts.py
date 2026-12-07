"""Checks for OI6 (analysis/observer_idempotents.md) and ladder step 9 (analysis/composite_boosts.md).

Setting of MC0 and OI0: g of signature (-, +, +, +), c = 1, a body is a future unit time-like
vector, gamma_XY = -g(X, Y). Endomorphisms are 4x4 matrices acting on column vectors.

  wedge(A, B)  the bivector A ^ B acting on vectors: v -> A g(B, v) - B g(A, v)
  boost(X, Y)  id + Xbar + Xbar^2/(1 + gamma_XY) with Xbar = wedge(X, Y): Cislo, Oziewicz and
               Page (2023), Observation 4.1, (41)
  par(u)       the space inversion of the observer along u (any time-like u, not normalised):
               v -> -v + 2 g(u, v) u / g(u, u); it fixes u and reverses its rest space

Parts
  A  OI6, symbolic: boost(X, Y) is MC1's boost, Xbar^3 = (gamma^2 - 1) Xbar, Xbar(X) = gamma v_XY,
     and step 8's reduced momentum k_i = m_i Xbar_{Z X_i}(Z)
  B  CB1 and CB2, exact rationals: boost(X, Y) = par(Y) par(X + Y) = par(X + Y) par(X),
     par(X + Y) X = Y, and boost(Y, Z) boost(X, Y) = par(Y + Z) par(X + Y)
  C  CB3, symbolic in the X frame: tr(L R) = (1 + cosh r)(1 + cos th), and the characteristic
     polynomial of a boost in the plane of a rotation always has the root 1 twice
  D  CB2 (2), (3) and CB3 on step 2's example S, B, C (TV7) and on two more triangles, exact
  E  CB4: C = L_(CW,U) L_(UW) with U = P_m W, the trade-off cosh(a/2) = cosh(r_W/2) cos(th_W/2)
     and the displacement cosh r_W = cosh a + |w_perp|^2 (cosh a - 1), exact for rational
     observers, and no rotation on the axis
  F  numerical (NumPy): 2000 random triples, speeds up to 0.95; 2000 random observers
  G  CB6, exact: three boosts X1 -> X2 -> X3 -> X4; trace and second coefficient of the
     characteristic polynomial from S4, det G4 and the gammas of the path; four cases; and
     CB6 (6), two arbitrary boosts, four cases
  H  CB6, numerical: 2000 random paths with a random observer each: eigenvalues, the observer's
     pair (r_W, th_W) and the axis term |n.k|, r_W >= a, th_W >= beta
  I  CB7, exact: unequal masses

Run:  PYTHONPATH=src python3 -u src/verify_composite_boosts.py      (about a minute)
"""
import numpy as np
import sympy as sp
from sympy import Rational as R

COUNT, FAILED = 0, []


def check(name, ok):
    global COUNT
    COUNT += 1
    print(("  ok    " if ok else "  FAIL  ") + name, flush=True)
    if not ok:
        FAILED.append(name)


g = sp.diag(-1, 1, 1, 1)


def ip(a, b):
    return (a.T * g * b)[0]


def wedge(A, B):
    return A * (g * B).T - B * (g * A).T


def boost(X, Y):
    Xb = wedge(X, Y)
    return sp.eye(4) + Xb + Xb**2 / (1 - ip(X, Y))


def par(u):
    return -sp.eye(4) + 2 * u * (g * u).T / ip(u, u)


def body(vx, vy, vz=0):
    """Exact body with rational velocity (vx, vy, vz) and rational gamma (|v| a Pythagorean ratio)."""
    v2 = vx**2 + vy**2 + vz**2
    gam = 1 / sp.sqrt(1 - v2)
    assert gam.is_rational, (vx, vy, vz)
    return gam * sp.Matrix([1, vx, vy, vz])


Z0 = sp.zeros(4)
x = sp.Symbol("x")

# ------------------------------------------------------------------------------------------ A
print("A. OI6: the boost of a pair is a polynomial in the pair's bivector")
a1, a2, a3, b1, b2, b3 = sp.symbols("a1 a2 a3 b1 b2 b3", real=True)
X = sp.Matrix([sp.sqrt(1 + a1**2 + a2**2 + a3**2), a1, a2, a3])
Y = sp.Matrix([sp.sqrt(1 + b1**2 + b2**2 + b3**2), b1, b2, b3])
gam = -ip(X, Y)
Xb = wedge(X, Y)
L = boost(X, Y)
S = lambda M: M.applyfunc(lambda e: sp.simplify(sp.radsimp(e)))
check("A1 L X = Y and L Y = 2 gamma Y - X (MC1's boost B)",
      S(L * X - Y) == sp.zeros(4, 1) and S(L * Y - 2 * gam * Y + X) == sp.zeros(4, 1))
check("A2 L is a g-isometry", S(L.T * g * L - g) == Z0)
check("A3 Xbar is g-antisymmetric and Xbar^3 = (gamma^2 - 1) Xbar ((39), sinh^2 r = gamma^2 - 1)",
      S(Xb.T * g + g * Xb) == Z0 and S(Xb**3 - (gam**2 - 1) * Xb) == Z0)
check("A4 Xbar(X) = gamma v_XY, v_XY = Y/gamma - X (MC0)", S(Xb * X - gam * (Y / gam - X)) == sp.zeros(4, 1))
e3 = sp.Matrix([0, 0, 0, 1])
check("A5 (planar X, Y) L e3 = e3: L is the identity on the complement of span(X, Y)",
      S((L * e3 - e3).subs({a3: 0, b3: 0})) == sp.zeros(4, 1))
# step 8: reduced momenta k_i = m_i (X_i - gamma_i Z) = m_i Xbar_{Z X_i}(Z)
m1, m2, m3 = R(2), R(3), R(5)
Xs = [body(R(3, 5), 0), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13))]
P = m1 * Xs[0] + m2 * Xs[1] + m3 * Xs[2]
Zc = P / sp.sqrt(-ip(P, P))
ks = [m * wedge(Zc, Xi) * Zc for m, Xi in zip((m1, m2, m3), Xs)]
check("A6 step 8 (MD1): k_i = m_i (X_i - gamma_i Z) = m_i Xbar_{Z X_i}(Z), and sum_i k_i = 0",
      all(S(k - m * (Xi + ip(Zc, Xi) * Zc)) == sp.zeros(4, 1) for k, m, Xi in zip(ks, (m1, m2, m3), Xs))
      and S(ks[0] + ks[1] + ks[2]) == sp.zeros(4, 1))

# ------------------------------------------------------------------------------------------ B
print("B. CB1, CB2: boosts as products of space inversions")
triangles = {
    "TV7 S,B,C": (body(R(3, 5), 0), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13))),
    "T2": (body(0, 0), body(R(3, 5), 0), body(0, R(12, 13))),
    "T3 (3+1)": (body(R(4, 7), R(4, 7), R(1, 7)), body(R(-2, 5), R(2, 5), R(1, 5)),
                 body(R(2, 7), R(-2, 7), R(-4, 7))),
}
for name, (A_, B_, C_) in list(triangles.items()):
    for W in (A_, B_, C_):
        assert ip(W, W) == -1
for name, (A_, B_, C_) in triangles.items():
    check(f"B1 {name}: L_BA = P_B P_(A+B) = P_(A+B) P_A (CB1)",
          S(boost(A_, B_) - par(B_) * par(A_ + B_)) == Z0 and S(boost(A_, B_) - par(A_ + B_) * par(A_)) == Z0)
    check(f"B2 {name}: P_u^2 = id and P_u fixes u, reverses its rest space",
          S(par(A_ + B_)**2 - sp.eye(4)) == Z0 and S(par(A_ + B_) * (A_ + B_) - (A_ + B_)) == sp.zeros(4, 1))
    check(f"B4 {name}: P_(A+B) A = B: the space inversion at the equal-mass centre exchanges the bodies",
          S(par(A_ + B_) * A_ - B_) == sp.zeros(4, 1))
    Cmp = boost(B_, C_) * boost(A_, B_)
    check(f"B3 {name}: L_CB L_BA = P_(B+C) P_(A+B) (CB2)", S(Cmp - par(B_ + C_) * par(A_ + B_)) == Z0)

# ------------------------------------------------------------------------------------------ C
print("C. CB3: the composite relative to X")
ch, sh, c, s = sp.symbols("ch sh c s", real=True)
Bx = sp.Matrix([[ch, sh, 0, 0], [sh, ch, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
Rz = sp.Matrix([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]])
cp = sp.expand((Bx * Rz).charpoly(x).as_expr())
redd = lambda e: sp.expand(e).subs(sh**2, ch**2 - 1).subs(s**2, 1 - c**2)
cha = (1 + c) * (1 + ch) / 2 - 1
check("C1 boost of rapidity r along a direction in the plane of a rotation by th: tr = (1 + cosh r)(1 + cos th)",
      sp.expand(redd((Bx * Rz).trace()) - (1 + c) * (1 + ch)) == 0)
check("C2 its characteristic polynomial is (x - 1)^2 (x^2 - 2 cosh(a) x + 1) with cosh a = (1+cos th)(1+cosh r)/2 - 1",
      sp.expand(redd(cp - (x - 1)**2 * (x**2 - 2 * cha * x + 1))) == 0)

# ------------------------------------------------------------------------------------------ D
print("D. CB3, CB4 on exact triangles")
for name, (A_, B_, C_) in triangles.items():
    gAB, gBC, gCA = -ip(A_, B_), -ip(B_, C_), -ip(C_, A_)
    Ssum = 1 + gAB + gBC + gCA
    cosha = Ssum**2 / (2 * (1 + gAB) * (1 + gBC)) - 1
    costh = Ssum**2 / ((1 + gAB) * (1 + gBC) * (1 + gCA)) - 1                 # OI3 (Macfarlane)
    Cmp = boost(B_, C_) * boost(A_, B_)
    check(f"D1 {name}: charpoly of L_CB L_BA = (x - 1)^2 (x^2 - 2 cosh(a) x + 1), cosh a = {cosha}",
          sp.expand(Cmp.charpoly(x).as_expr() - (x - 1)**2 * (x**2 - 2 * cosha * x + 1)) == 0)
    m, m2_ = A_ + B_, B_ + C_
    coshd = -ip(m, m2_) / sp.sqrt(ip(m, m) * ip(m2_, m2_))
    check(f"D2 {name}: a = 2 d(m_AB, m_BC): cosh a = 2 cosh^2 d - 1", sp.simplify(2 * coshd**2 - 1 - cosha) == 0)
    check(f"D3 {name}: cosh^2(a/2) = cosh^2(r_AC/2) cos^2(th/2), i.e. (1+cosh a) = (1+gamma_AC)(1+cos th)/2",
          sp.simplify((1 + cosha) - (1 + gCA) * (1 + costh) / 2) == 0)
    check(f"D4 {name}: a <= r_AC: cosh a <= gamma_AC  ({float(cosha):.6f} <= {float(gCA):.6f})", cosha <= gCA)
    XbC = (Cmp - Cmp.inv()) / 2
    k = Ssum / (2 * (1 + gAB) * (1 + gBC))
    check(f"D5 {name}: sinh of the generator, (C - C^-1)/2 = k (A^B + B^C + A^C), k = S/(2(1+g_AB)(1+g_BC))",
          S(XbC - k * (wedge(A_, B_) + wedge(B_, C_) + wedge(A_, C_))) == Z0)
    check(f"D6 {name}: ... = 2 cosh(d) m^m' for the unit midpoints (the plane of C is spanned by them)",
          S(XbC - 2 * coshd * wedge(m / sp.sqrt(-ip(m, m)), m2_ / sp.sqrt(-ip(m2_, m2_)))) == Z0)
    check(f"D7 {name}: C = id + Xbar_C + Xbar_C^2/(1 + cosh a) and Xbar_C^3 = sinh^2(a) Xbar_C (the paper's (41), (39))",
          S(Cmp - sp.eye(4) - XbC - XbC**2 / (1 + cosha)) == Z0 and S(XbC**3 - (cosha**2 - 1) * XbC) == Z0)
    mu, mu2 = m / sp.sqrt(-ip(m, m)), m2_ / sp.sqrt(-ip(m2_, m2_))
    check(f"D10 {name}: C = L_(m'm)^2, the square of the boost from m to m' (rotor m'm, Baylis-Sobczyk L^2 = u_B u_A)",
          S(Cmp - boost(mu, mu2)**2) == Z0)
    H = boost(C_, A_) * Cmp
    check(f"D8 {name}: C = L_CA H_A with H_A the Wigner rotation of OI3, cos th from tr H",
          H * A_ == A_ and sp.simplify((H.trace() - 2) / 2 - costh) == 0)
    mids = [mu, mu2, (C_ + A_) / sp.sqrt(-ip(C_ + A_, C_ + A_))]
    Gmid = sp.Matrix(3, 3, lambda i, j: -ip(mids[i], mids[j]))
    check(f"D11 {name}: sin^2(th/2) = det of the unit midpoints' gamma matrix (Tuynman 2013, eq. (0))",
          sp.simplify(Gmid.det() - (1 - costh) / 2) == 0)
    if name == "TV7 S,B,C":
        print(f"        TV7: cosh a = {cosha} = {float(cosha):.9f}, gamma_SC = {gCA}, cos th = {costh}")
        check("D9 TV7: cos th = 25109/29341 (OI3, TV7)", costh == R(25109, 29341))

# ------------------------------------------------------------------------------------------ E
print("E. CB5: what an observer sees")
A_, B_, C_ = triangles["TV7 S,B,C"]
Cmp = boost(B_, C_) * boost(A_, B_)
gAB, gBC = -ip(A_, B_), -ip(B_, C_)
cosha = (1 + gAB + gBC - ip(C_, A_))**2 / (2 * (1 + gAB) * (1 + gBC)) - 1
for wv in [(0, 0, 0), (R(3, 5), 0, 0), (0, R(4, 5), 0), (R(-5, 13), 0, 0), (0, 0, R(3, 5)),
           (R(2, 5), R(2, 5), R(1, 5)), (R(-2, 7), R(2, 7), R(-4, 7)), (R(20, 29), 0, 0)]:
    W = body(*wv)
    CW = Cmp * W
    gW = -ip(W, CW)
    HW = boost(CW, W) * Cmp
    costhW = (HW.trace() - 2) / 2
    U = par(A_ + B_) * W
    check(f"E3 W = {tuple(wv)}: with U = P_m W, C = L_(CW,U) L_(U,W): every observer sees C as a two-boost composite",
          S(Cmp - boost(U, CW) * boost(W, U)) == Z0)
    Pi = [A_ + B_, B_ + C_]                                     # the axis plane of C
    Gm = sp.Matrix(2, 2, lambda i, j: ip(Pi[i], Pi[j]))
    coef = Gm.inv() * sp.Matrix([ip(Pi[0], W), ip(Pi[1], W)])
    wperp = W - coef[0] * Pi[0] - coef[1] * Pi[1]
    check(f"E4 W = {tuple(wv)}: cosh r_W = cosh a + |w_perp|^2 (cosh a - 1), w_perp the part of W off the axis plane",
          sp.simplify(gW - cosha - ip(wperp, wperp) * (cosha - 1)) == 0)
    ok = (HW * W == W) and sp.simplify((1 + cosha) - (1 + gW) * (1 + costhW) / 2) == 0 and gW >= cosha
    check(f"E1 W = {tuple(wv)}: H_W fixes W, (1 + cosh a) = (1 + cosh r_W)(1 + cos th_W)/2, cosh r_W >= cosh a", ok)
m, m2_ = A_ + B_, B_ + C_
mu = m / sp.sqrt(-ip(m, m))
check("E2 W = m_AB on the axis: cosh r_W = cosh a and H_W = id (no rotation seen)",
      sp.simplify(-ip(mu, Cmp * mu) - cosha) == 0 and S(boost(Cmp * mu, mu) * Cmp - sp.eye(4)) == Z0)

# ------------------------------------------------------------------------------------------ F
print("F. numerical: random triples and observers")
rng = np.random.default_rng(20261207)
G = np.diag([-1.0, 1, 1, 1])


def nbody(v):
    return np.concatenate([[1.0], v]) / np.sqrt(1 - v @ v)


def nboost(X, Y):
    Xb = np.outer(X, G @ Y) - np.outer(Y, G @ X)
    return np.eye(4) + Xb + Xb @ Xb / (1 - X @ G @ Y)


def rv():
    d = rng.normal(size=3)
    return d / np.linalg.norm(d) * rng.uniform(0, 0.95)


worst = [0.0, 0.0, 0.0, 0.0]
nonneg = True
for _ in range(2000):
    A_, B_, C_ = nbody(rv()), nbody(rv()), nbody(rv())
    Cm = nboost(B_, C_) @ nboost(A_, B_)
    gAB, gBC, gCA = -A_ @ G @ B_, -B_ @ G @ C_, -C_ @ G @ A_
    Ssum = 1 + gAB + gBC + gCA
    cosha = Ssum**2 / (2 * (1 + gAB) * (1 + gBC)) - 1
    ev = np.linalg.eigvals(Cm)
    expect = np.array(sorted([1, 1, cosha + np.sqrt(cosha**2 - 1), cosha - np.sqrt(cosha**2 - 1)]))
    worst[0] = max(worst[0], np.max(np.abs(np.sort(ev.real) - expect)) / max(1, expect[-1]), np.max(np.abs(ev.imag)))
    nonneg = nonneg and cosha >= 1 - 1e-12
    W = nbody(rv())
    CW = Cm @ W
    HW = nboost(CW, W) @ Cm
    gW, cW = -W @ G @ CW, (np.trace(HW) - 2) / 2
    worst[1] = max(worst[1], abs((1 + cosha) - (1 + gW) * (1 + cW) / 2) / (1 + cosha))
    worst[2] = max(worst[2], max(0, cosha - gW) / cosha)
    worst[3] = max(worst[3], np.max(np.abs(HW @ W - W)))
print(f"        worst errors: eigenvalues {worst[0]:.1e}, trade-off {worst[1]:.1e}, "
      f"displacement below cosh a {worst[2]:.1e}, H_W W - W {worst[3]:.1e}")
check("F1 2000 random triples: eigenvalues 1, 1, e^a, e^-a (real, no rotation), cosh a >= 1", worst[0] < 1e-6 and nonneg)
check("F2 2000 random observers: (1+cosh a) = (1+cosh r_W)(1+cos th_W)/2 and cosh r_W >= cosh a",
      worst[1] < 1e-9 and worst[2] < 1e-12 and worst[3] < 1e-9)

# ------------------------------------------------------------------------------------------ G
print("G. CB6: three boosts")


def cb6_invariants(Xs):
    Gm = sp.Matrix(4, 4, lambda i, j: -ip(Xs[i], Xs[j]))
    S4 = (1 + sum(Gm[i, j] for i in range(4) for j in range(i + 1, 4))
          + Gm[0, 1] * Gm[2, 3] - Gm[0, 2] * Gm[1, 3] + Gm[0, 3] * Gm[1, 2])
    Pp = (1 + Gm[0, 1]) * (1 + Gm[1, 2]) * (1 + Gm[2, 3])
    return S4, Gm.det(), Pp


paths = {
    "general 3+1": [body(R(3, 5), 0), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13)), body(R(2, 7), R(-2, 7), R(4, 7))],
    "general 3+1 (2)": [body(0, 0), body(R(4, 7), R(4, 7), R(1, 7)), body(R(-2, 5), R(2, 5), R(1, 5)), body(0, 0, R(3, 5))],
    "coplanar": [body(R(3, 5), 0), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13)), body(R(5, 13), 0)],
    "closed (OI3)": [body(R(3, 5), 0), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13)), body(R(3, 5), 0)],
}
for name, Xs in paths.items():
    T = boost(Xs[2], Xs[3]) * boost(Xs[1], Xs[2]) * boost(Xs[0], Xs[1])
    S4v, dG, Pp = cb6_invariants(Xs)
    cp = sp.Poly(T.charpoly(x).as_expr(), x).all_coeffs()
    check(f"G1 {name}: tr T = (S4^2 - det G4)/(2P) and e2 = (S4^2 + det G4)/P - 2, det G4 = {dG}",
          sp.simplify(T.trace() - (S4v**2 - dG) / (2 * Pp)) == 0 and sp.simplify(cp[2] - ((S4v**2 + dG) / Pp - 2)) == 0
          and cp[1] == cp[3] and cp[0] == cp[4] == 1)
    if dG == 0:
        c = sp.simplify(S4v**2 / (4 * Pp) - 1)
        check(f"G2 {name}: dependent bodies: chi_T = (x - 1)^2 (x^2 - 2cx + 1), c = S4^2/(4P) - 1 = {c}"
              f" ({'pure rotation' if c < 1 else 'pure boost'})",
              sp.expand(T.charpoly(x).as_expr() - (x - 1)**2 * (x**2 - 2 * c * x + 1)) == 0)
        if c < 1:
            ns = (T - sp.eye(4)).nullspace()
            W0 = [w for w in ns if ip(w, w) != 0 and ip(w, w) < 0] or [ns[0] + ns[1], ns[0] - ns[1]]
            tl = [w for w in W0 if ip(w, w) < 0]
            check(f"G3 {name}: a pure rotation: T fixes a time-like vector (an observer who sees no boost)",
                  len(tl) > 0 and S(T * tl[0] - tl[0]) == sp.zeros(4, 1))
    else:
        disc = sp.Poly(T.charpoly(x).as_expr(), x)
        check(f"G2 {name}: independent bodies: no eigenvalue 1 (no fixed observer, no fixed plane)",
              disc.eval(1) != 0)

O_ = body(0, 0)
pairs = {
    "two boosts out of one observer (van Wyk 1999)": (O_, body(R(3, 5), 0), O_, body(R(2, 7), R(-2, 7), R(4, 7))),
    "skew axes": (body(R(3, 5), 0), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13)), body(R(2, 7), R(-2, 7), R(4, 7))),
    "axes in one hyperbolic plane": (body(R(3, 5), 0), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13)), body(R(5, 13), 0)),
    "shared body (CB2)": (body(R(3, 5), 0), body(0, R(4, 5)), body(0, R(4, 5)), body(R(-3, 13), R(-4, 13))),
}
for name, (A1, B1, A2, B2) in pairs.items():
    T = boost(A2, B2) * boost(A1, B1)
    V4 = [B2, A2, B1, A1]
    Gm = sp.Matrix(4, 4, lambda i, j: -ip(V4[i], V4[j]))
    Sv = 1 + Gm[0, 1] + Gm[2, 3] + Gm[0, 1] * Gm[2, 3] - Gm[0, 2] * Gm[1, 3] + Gm[0, 3] * Gm[1, 2]
    P2 = (1 + Gm[0, 1]) * (1 + Gm[2, 3])
    dG = Gm.det()
    chi = sp.Poly(T.charpoly(x).as_expr(), x)
    cp = chi.all_coeffs()
    check(f"G4 {name}: tr = (S^2 - det G)/P2, x^2 coefficient 2(S^2 + det G)/P2 - 2, det G = {dG}; "
          f"eigenvalue 1 exactly when det G = 0",
          sp.simplify(T.trace() - (Sv**2 - dG) / P2) == 0 and sp.simplify(cp[2] - (2 * (Sv**2 + dG) / P2 - 2)) == 0
          and ((chi.eval(1) == 0) == (dG == 0)))

# ------------------------------------------------------------------------------------------ H
print("H. CB6 numerical: three boosts and an observer")
worst = [0.0] * 5
for _ in range(2000):
    Xs = [nbody(rv()) for _ in range(4)]
    T = nboost(Xs[2], Xs[3]) @ nboost(Xs[1], Xs[2]) @ nboost(Xs[0], Xs[1])
    Gm = np.array([[-p @ G @ q for q in Xs] for p in Xs])
    S4v = (1 + sum(Gm[i, j] for i in range(4) for j in range(i + 1, 4))
           + Gm[0, 1] * Gm[2, 3] - Gm[0, 2] * Gm[1, 3] + Gm[0, 3] * Gm[1, 2])
    Pp = (1 + Gm[0, 1]) * (1 + Gm[1, 2]) * (1 + Gm[2, 3])
    c0, c4 = abs(S4v) / np.sqrt(8 * Pp), np.sqrt(max(0.0, -np.linalg.det(Gm))) / np.sqrt(8 * Pp)
    psi = 2 * np.arccosh(complex(c0, c4))
    a, beta = abs(psi.real), abs(psi.imag)
    ev = np.linalg.eigvals(T)
    expect = np.sort(np.concatenate([[np.exp(a), np.exp(-a)], [np.exp(1j * beta), np.exp(-1j * beta)]]))
    worst[0] = max(worst[0], np.max(np.abs(np.sort(ev) - expect)) / np.exp(a))
    W = nbody(rv())
    TW = T @ W
    HW = nboost(TW, W) @ T
    rW = np.arccosh(max(-W @ G @ TW, 1.0))
    thW = np.arccos(np.clip((np.trace(HW) - 2) / 2, -1, 1))
    Lw = nboost(W, np.array([1.0, 0, 0, 0]))
    Hr = (Lw @ HW @ np.linalg.inv(Lw))[1:, 1:]
    k = np.array([Hr[2, 1] - Hr[1, 2], Hr[0, 2] - Hr[2, 0], Hr[1, 0] - Hr[0, 1]])
    k = k / np.linalg.norm(k)
    n = (Lw @ TW)[1:]
    n = n / np.linalg.norm(n)
    worst[1] = max(worst[1], abs(np.cosh(rW / 2) * np.cos(thW / 2) - c0))
    worst[2] = max(worst[2], abs(np.sinh(rW / 2) * np.sin(thW / 2) * abs(n @ k) - c4))
    worst[3] = max(worst[3], a - rW)
    worst[4] = max(worst[4], beta - thW)
print(f"        worst: eigenvalues {worst[0]:.1e}, scalar part {worst[1]:.1e}, pseudoscalar part {worst[2]:.1e}, "
      f"a - r_W {worst[3]:.1e}, beta - th_W {worst[4]:.1e}")
check("H1 2000 random paths: eigenvalues e^(+-a), e^(+-i beta) from cosh(psi/2) = (|S4| + i sqrt(-det G4))/sqrt(8P)",
      worst[0] < 1e-8)
check("H2 every observer: cosh(r_W/2) cos(th_W/2) = |c0|, sinh(r_W/2) sin(th_W/2) |n.k| = c4",
      worst[1] < 1e-9 and worst[2] < 1e-9)
check("H3 every observer: r_W >= a and th_W >= beta", worst[3] < 1e-9 and worst[4] < 1e-9)

# ------------------------------------------------------------------------------------------ I
print("I. CB7: unequal masses")
for (mX, mY), (X, Y) in [((R(2), R(7)), (body(R(3, 5), 0), body(0, R(4, 5)))),
                         ((R(1), R(3)), (body(R(4, 7), R(4, 7), R(1, 7)), body(R(2, 7), R(-2, 7), R(-4, 7))))]:
    P = mX * X + mY * Y
    Zc = P / sp.sqrt(-ip(P, P))
    gXZ, gYZ, gXY = -ip(X, Zc), -ip(Y, Zc), -ip(X, Y)
    kX, kY = mX * (X - gXZ * Zc), mY * (Y - gYZ * Zc)
    eX, eY = mX * gXZ, mY * gYZ
    tag = f"masses {mX}, {mY}"
    check(f"I1 {tag}: P_Z exchanges the reduced momenta, P_Z k_X = k_Y", S(par(Zc) * kX - kY) == sp.zeros(4, 1))
    check(f"I2 {tag}: P_Z p_X = p_Y + (eps_X - eps_Y) Z, and no Lorentz map exchanges p_X, p_Y "
          f"(g(p_X,p_X) = {ip(mX * X, mX * X)} != {ip(mY * Y, mY * Y)})",
          S(par(Zc) * (mX * X) - mY * Y - (eX - eY) * Zc) == sp.zeros(4, 1) and ip(mX * X, mX * X) != ip(mY * Y, mY * Y))
    check(f"I3 {tag}: L_YX = L_YZ L_ZX = P_(Z+Y) P_(X+Z)",
          S(boost(X, Y) - boost(Zc, Y) * boost(X, Zc)) == Z0 and S(boost(X, Y) - par(Zc + Y) * par(X + Zc)) == Z0)
    rr = sp.sqrt(gXY**2 - 1)
    check(f"I4 {tag}: m_X sinh r_XZ = m_Y sinh r_ZY and tanh r_XZ = m_Y sinh r/(m_X + m_Y cosh r)",
          sp.simplify(mX * sp.sqrt(gXZ**2 - 1) - mY * sp.sqrt(gYZ**2 - 1)) == 0
          and sp.simplify(sp.sqrt(gXZ**2 - 1) / gXZ - mY * rr / (mX + mY * gXY)) == 0)

print("sympy", sp.__version__, "numpy", np.__version__)
print("CHECKS", COUNT)
print("FAILURES", FAILED)
