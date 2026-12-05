"""Exact checks for supplement/degroot_suttorp.md (prefix DS).

S. R. de Groot and L. G. Suttorp, *Foundations of Electrodynamics* (North-Holland,
Amsterdam 1972), chapter IV, section 3: the covariant centre of energy and the
equations of motion of a composite particle.  Equation numbers (61)-(124) are the
book's.  The book's conventions are used: metric diag(-1, 1, 1, 1) in coordinates
(ct, x, y, z), proper time s, u = dX/ds with u.u = -c^2, inner angular momentum
s^{ab} about the centre X, and (117) ds^{ab}/ds = p^a u^b - p^b u^a for a free body.

The algebraic core (DS2, DS3, DS7) is also proved in Lean, lean/Oziewicz/DeGroot.lean.

Parts (all exact, SymPy)
  A  DS2: a free body with a constant clock zeta has zeta(p) u = zeta(u) p;
     de Groot's (118), (119), (120) for zeta = g(p, .)
  B  DS4: (122) and (123) from (67), (96), (102); (124) solves (122) to first order
  C  DS3: the Mathisson-Pirani clock g(u, .): p = m u - c^-2 a.S, and the free helical
     solutions, whose radii fill Moller's disk
  D  DS5: L_u P = i_u dP + d(i_u P); with i_u P constant, L_u P = 0 does not give dP = 0
  E  DS7: det g is a density of weight 2; its sign is invariant, its value is not
  F  DS9: X(theta Z) = (L_Z theta)(X) + d theta(X, Z); (112) is i_u d theta = 0; the
     conservation laws of (I.15)-(I.16) from symmetries of theta; the balance law of dust
     contracted with a Killing field is the same law weighted by the density

Run:  PYTHONPATH=src python3 -u src/verify_degroot.py
"""

from __future__ import annotations

import itertools

import sympy as sp

FAILED: list[str] = []
COUNT = 0


def check(name: str, condition) -> None:
    global COUNT
    COUNT += 1
    good = bool(condition)
    print(("  ok    " if good else "  FAIL  ") + name, flush=True)
    if not good:
        FAILED.append(name)


def zero(expr) -> bool:
    if isinstance(expr, (list, tuple, sp.MatrixBase)):
        return all(zero(e) for e in expr)
    return sp.simplify(sp.expand(expr)) == 0


N = 4
c = sp.symbols("c", positive=True)
g = sp.diag(-1, 1, 1, 1)  # de Groot's metric in (ct, x, y, z)


def vec(name):
    return sp.Matrix(sp.symbols(f"{name}0:{N}"))


def bivec(name):
    """Generic antisymmetric S^{ab}."""
    S = sp.zeros(N, N)
    for a, b in itertools.combinations(range(N), 2):
        x = sp.Symbol(f"{name}{a}{b}")
        S[a, b], S[b, a] = x, -x
    return S


def wedge(p, u):
    """(p ^ u)^{ab} = p^a u^b - p^b u^a."""
    return p * u.T - u * p.T


def dot(x, y):
    return (x.T * g * y)[0, 0]


def low(x):
    return g * x


def ev(zeta, S):
    """(ev_zeta S)^b = zeta_a S^{ab}, zeta a covector (column of lower components)."""
    return (zeta.T * S).T


# ---------------------------------------------------------------------------
print("Part A: free body, constant clock (DS2; de Groot (117)-(120))")
p, u, zeta = vec("p"), vec("u"), vec("z")
S = bivec("S")
# d/ds (ev_zeta S) for constant zeta, with (117): ds/ds = p ^ u
d_ev = ev(zeta, wedge(p, u))
z = lambda x: (zeta.T * x)[0, 0]
check("A1 d/ds ev_zeta S = zeta(p) u - zeta(u) p", zero(d_ev - (z(p) * u - z(u) * p)))
# zeta = g(p, .): this is de Groot's (118), p_a p^a u^b - p_a u^a p^b = 0
d118 = ev(low(p), wedge(p, u))
check("A2 zeta = g(p,.) gives (118)", zero(d118 - (dot(p, p) * u - dot(p, u) * p)))
# (118) with p.p != 0 forces u = k p; then (120) m = -c^-2 p.u gives (119) p = m u
k = sp.Symbol("k", nonzero=True)
uk = k * p
check("A3 u = k p solves (118)", zero(dot(p, p) * uk - dot(p, uk) * p))
# normalisation u.u = -c^2 fixes k^2 p.p = -c^2; then m = 1/k
pp = sp.Symbol("pp", negative=True)  # p.p
ksol = sp.sqrt(-c**2 / pp)  # the future-pointing root, k > 0
m120 = -(ksol * pp) / c**2  # m = -c^-2 p.u with p.u = k p.p
check("A4 (120) gives m = 1/k, so p = m u is (119)", zero(m120 * ksol - 1))
check("A5 and p.p = -m^2 c^2", zero(pp + m120**2 * c**2))

# ---------------------------------------------------------------------------
print("Part B: with fields, (122)-(124) (DS4)")
f = vec("f")  # total force (96)
d = bivec("d")  # total torque (102)
s = bivec("s")
# d/ds (p_a s^{ab}) = f_a s^{ab} + p_a (d^{ab} - (u^a p^b - u^b p^a)) = 0
lhs67 = ev(low(f), s) + ev(low(p), d - wedge(u, p))
# (122) as printed: p^a u_b p^b = u^a p_b p^b - s^{ab} f_b - d^{ab} p_b
r122 = dot(u, p) * p - (dot(p, p) * u - s * low(f) - d * low(p))
check("B1 differentiating (67) with (96), (102) gives (122)", zero(lhs67 + r122))
# (123): multiply (122) by u_a, with u.u = -c^2
u_s = sp.Symbol("uu")  # stands for u.u, set to -c^2 below
lhs123 = (dot(u, p) ** 2 - dot(u, u) * dot(p, p) + (u.T * g * s * g * f)[0, 0]
          + (u.T * g * d * g * p)[0, 0])
check("B2 u_a (122) is an identity in u.u, p.p", zero(lhs123 - (u.T * g * r122)[0, 0]))
# so with u.u = -c^2: p.p = -c^-2 (u.p)^2 - c^-2 u.s.f - c^-2 u.d.p, which is (123)
# (124) to first order: fields of order eps, u.s = 0 at zeroth order
eps, m = sp.symbols("epsilon m", positive=True)
# a unit u with u.u = -c^2 and a spin s0 with u_a s0^{ab} = 0
v1, v2 = sp.Rational(1, 3), sp.Rational(1, 5)
gam = 1 / sp.sqrt(1 - v1**2 - v2**2)
uu = c * gam * sp.Matrix([1, v1, v2, 0])
Delta = sp.eye(N) + uu * (low(uu)).T / c**2  # projector Delta^a_b = delta + c^-2 u^a u_b
A = bivec("A")
s0 = Delta * A * Delta.T
check("B3 u_a s0^{ab} = 0", zero(ev(low(uu), s0)))
f1, d1 = vec("F"), bivec("D")
q = (s0 * low(f1)) / (m * c**2) + (d1 * low(uu)) / c**2
p124 = m * uu + eps * q
res = dot(uu, p124) * p124 - (dot(p124, p124) * uu - s0 * low(eps * f1) - eps * d1 * low(p124))
res1 = [sp.diff(e, eps).subs(eps, 0) for e in res]
res0 = [e.subs(eps, 0) for e in res]
check("B4 (124) solves (122) at order 0", zero(res0))
check("B5 (124) solves (122) at order 1", zero(res1))
check("B6 m = -c^-2 p.u holds to first order", zero(sp.diff(-dot(p124, uu) / c**2 - m, eps).subs(eps, 0)))

# ---------------------------------------------------------------------------
print("Part C: the Mathisson-Pirani clock g(u, .) (DS3)")
a = vec("a")  # a = du/ds
# d/ds (u_a S^{ab}) = a_a S^{ab} + u_a (p^a u^b - p^b u^a) = a.S + (u.p) u - (u.u) p
dMP = ev(low(a), S) + ev(low(u), wedge(p, u))
check("C1 d/ds ev_{g(u,.)} S = a.S + (u.p) u - (u.u) p",
      zero(dMP - (ev(low(a), S) + dot(u, p) * u - dot(u, u) * p)))
# so with u.u = -c^2 and m = -c^-2 u.p: p = m u - c^-2 a.S  (not parallel unless a.S ~ u)
mm = -dot(u, p) / c**2
pMP = mm * u - ev(low(a), S) / c**2
check("C2 p = m u - c^-2 a.S makes C1 vanish when u.u = -c^2",
      zero((ev(low(a), S) + dot(u, p) * u + c**2 * pMP)))
# free helices, c = 1: p = (M,0,0,0), J^{12} = j, X = (t, R cos wt, R sin wt, 0)
t, R, w, M, j = sp.symbols("t R omega M j", positive=True)
X = sp.Matrix([t, R * sp.cos(w * t), R * sp.sin(w * t), 0])
P = sp.Matrix([M, 0, 0, 0])
J = sp.zeros(N, N)
J[1, 2], J[2, 1] = j, -j
Sh = J - wedge(X, P)  # spin about X(t): S = J - X ^ p, so dS/dt = -dX/dt ^ p = p ^ dX/dt
Xdot = X.diff(t)
check("C3 dS/dt = p ^ dX/dt (free, (117))", zero(Sh.diff(t) - wedge(P, Xdot)))
wm = sp.Symbol("w")  # angular velocity of either sign
cond = sp.simplify(ev(low(Xdot.subs(w, wm)), Sh.subs(w, wm)))
wsol = sp.solve(sp.simplify(cond[1] / sp.cos(wm * t)), wm)
check("C4 u_a S^{ab} = 0 on the helix iff omega = -M/j, any R",
      wsol == [-M / j] and zero(cond.subs(wm, -M / j)))
# with omega = -M/j the speed is R M / j, so the helix is time-like iff R < j/M (Moller's radius)
speed = sp.sqrt(Xdot[1] ** 2 + Xdot[2] ** 2).subs(w, wm).subs(wm, -M / j)
check("C5 speed R M/j < 1 iff R < j/M: radii fill Moller's disk",
      zero(sp.simplify(speed**2) - (R * M / j) ** 2))
check("C6 u not parallel to p on the helix", not zero(wedge(P, Xdot.subs(w, wm)).subs(wm, -M / j)))

# ---------------------------------------------------------------------------
print("Part D: L_u P against dP (DS5)")
x = sp.symbols("x0:4")
Pf = sp.Matrix([sp.Function(f"P{i}")(*x) for i in range(N)])
uf = sp.Matrix([sp.Function(f"U{i}")(*x) for i in range(N)])


def dform(P_):
    return sp.Matrix(N, N, lambda i, k: sp.diff(P_[k], x[i]) - sp.diff(P_[i], x[k]))


def lie(u_, P_):
    return sp.Matrix([sum(u_[k] * sp.diff(P_[i], x[k]) + P_[k] * sp.diff(u_[k], x[i])
                          for k in range(N)) for i in range(N)])


def interior2(u_, F):
    return sp.Matrix([sum(u_[k] * F[k, i] for k in range(N)) for i in range(N)])


iuP = sum(uf[k] * Pf[k] for k in range(N))
grad = sp.Matrix([sp.diff(iuP, xi) for xi in x])
check("D1 Cartan: L_u P = i_u dP + d(i_u P), general fields",
      zero(lie(uf, Pf) - interior2(uf, dform(Pf)) - grad))
# counterexample: P = x1 dx2, u = d/dx3: i_u P = 0, L_u P = 0, dP = dx1 ^ dx2 != 0
Pc = sp.Matrix([0, 0, x[1], 0])
uc = sp.Matrix([0, 0, 0, 1])
check("D2 example: i_u P = 0", zero(sum(uc[k] * Pc[k] for k in range(N))))
check("D3 example: L_u P = 0", zero(lie(uc, Pc)))
check("D4 example: dP != 0", not zero(dform(Pc)))
check("D5 example: i_u dP = 0", zero(interior2(uc, dform(Pc))))

# ---------------------------------------------------------------------------
print("Part E: det g (DS7)")
g2 = sp.Matrix(2, 2, sp.symbols("g00 g01 g10 g11"))
J2 = sp.Matrix(2, 2, sp.symbols("J00 J01 J10 J11"))
check("E1 det(J^T g J) = det(J)^2 det g (2x2, symbolic)",
      zero((J2.T * g2 * J2).det() - J2.det() ** 2 * g2.det()))
# time in seconds: x0 = c t, so J = diag(c, 1, 1, 1) takes diag(-1,1,1,1) to diag(-c^2,1,1,1)
Jt = sp.diag(c, 1, 1, 1)
check("E2 (ct, x) to (t, x): det g goes from -1 to -c^2", zero((Jt.T * g * Jt).det() + c**2))
Js = sp.diag(1, 2, 2, 2)  # lengths in half-units
check("E3 rescaling space changes det g but not its sign",
      (Js.T * g * Js).det() == -64 and sp.sign((Js.T * g * Js).det()) == sp.sign(g.det()))

# ---------------------------------------------------------------------------
print("Part F: conservation laws from an action form and from the balance law (DS9)")
# Forms and vector fields on coordinates xs: a one-form and a vector field are coefficient lists.


def lie_form(Z, th, xs):
    """(L_Z theta)_i = Z^k d_k theta_i + theta_k d_i Z^k."""
    n = len(xs)
    return [sum(Z[k] * sp.diff(th[i], xs[k]) + th[k] * sp.diff(Z[k], xs[i]) for k in range(n))
            for i in range(n)]


def d_form(th, A, B, xs):
    """d theta (A, B) = A^i B^k (d_i theta_k - d_k theta_i)."""
    n = len(xs)
    return sum(A[i] * B[k] * (sp.diff(th[k], xs[i]) - sp.diff(th[i], xs[k]))
               for i in range(n) for k in range(n))


def along(X, f, xs):
    return sum(X[k] * sp.diff(f, xs[k]) for k in range(len(xs)))


def pair(th, Z):
    return sum(a * b for a, b in zip(th, Z))


# F1: the identity X(theta Z) = (L_Z theta)(X) + d theta(X, Z), general fields in four dimensions
thg = [sp.Function(f"T{i}")(*x) for i in range(N)]
Xg = [sp.Function(f"X{i}")(*x) for i in range(N)]
Zg = [sp.Function(f"Z{i}")(*x) for i in range(N)]
check("F1 X(theta Z) = (L_Z theta)(X) + d theta(X, Z), general fields",
      zero(along(Xg, pair(thg, Zg), x) - pair(lie_form(Zg, thg, x), Xg) - d_form(thg, Xg, Zg, x)))

# F2: de Groot's (112), m a^a = c^-1 e f^{ab} u_b with f^{ab} = d^a a^b - d^b a^a (III.10),
# is i_u d theta = 0 for theta = m g(u, .) + c^-1 e g(a, .), for a field u with u.u = -c^2
m_, e_ = sp.symbols("m e", positive=True)
w = [sp.Function(f"w{i}")(*x) for i in range(1, N)]
uF = sp.Matrix([sp.sqrt(c**2 + sum(wi**2 for wi in w))] + w)
aF = sp.Matrix([sp.Function(f"a{i}")(*x) for i in range(N)])
check("F2a u.u = -c^2", zero(dot(uF, uF) + c**2))
thF = list(m_ * low(uF) + e_ / c * low(aF))
acc = sp.Matrix([along(list(uF), uF[b], x) for b in range(N)])       # a^b = u^a d_a u^b = du^b/ds
f_low = sp.Matrix(N, N, lambda i, k: sp.diff(low(aF)[k], x[i]) - sp.diff(low(aF)[i], x[k]))
iudth = [sum(uF[i] * (sp.diff(thF[k], x[i]) - sp.diff(thF[i], x[k])) for i in range(N))
         for k in range(N)]
book112 = m_ * low(acc) - e_ / c * f_low * uF                          # m a_b - c^-1 e f_{ba} u^a
check("F2b i_u d theta = m a_b - c^-1 e f_{ba} u^a, so i_u d theta = 0 is (112)",
      zero(sp.Matrix(iudth) - book112))

# F3: de Groot's non-relativistic Hamiltonian (I.16) without external fields, N = 3 in three
# dimensions, on extended phase space (t, R_i, P_i) with theta = sum P_i.dR_i - H dt
Np, d3 = 3, 3
tt = sp.Symbol("t")
ms = sp.symbols("m1:4", positive=True)
es = sp.symbols("e1:4")
Rs = [[sp.Symbol(f"R{i}{k}") for k in range(d3)] for i in range(Np)]
Ps = [[sp.Symbol(f"P{i}{k}") for k in range(d3)] for i in range(Np)]
xs = [tt] + [q for r in Rs for q in r] + [q for r in Ps for q in r]
dist = lambda i, j: sp.sqrt(sum((Rs[i][k] - Rs[j][k])**2 for k in range(d3)))
H = (sum(sum(q**2 for q in Ps[i]) / (2 * ms[i]) for i in range(Np))
     + sum(es[i] * es[j] / (8 * sp.pi * dist(i, j)) for i in range(Np) for j in range(Np) if i != j))
th3 = [-H] + [q for r in Ps for q in r] + [0] * (Np * d3)
X3 = ([1] + [Ps[i][k] / ms[i] for i in range(Np) for k in range(d3)]
      + [-sp.diff(H, Rs[i][k]) for i in range(Np) for k in range(d3)])
dim = len(xs)
basis = [[1 if q == j else 0 for q in range(dim)] for j in range(dim)]
check("F3a (I.15) is i_X d theta = 0 (all 19 components)",
      all(zero(d_form(th3, X3, e, xs)) for e in basis))
Mt = sum(ms)
Zs = {
    "time d_t (charge -H)": ([1] + [0] * (2 * Np * d3), 0),
    "translation in x (charge P_x)":
        ([0] + [1 if k == 0 else 0 for i in range(Np) for k in range(d3)] + [0] * (Np * d3), 0),
    "rotation about z (charge L_z)":
        ([0] + [(-Rs[i][1] if k == 0 else Rs[i][0] if k == 1 else 0) for i in range(Np) for k in range(d3)]
         + [(-Ps[i][1] if k == 0 else Ps[i][0] if k == 1 else 0) for i in range(Np) for k in range(d3)], 0),
    "Galilean boost in x (charge t P_x - M R_x)":
        ([0] + [(tt if k == 0 else 0) for i in range(Np) for k in range(d3)]
         + [(ms[i] if k == 0 else 0) for i in range(Np) for k in range(d3)],
         sum(ms[i] * Rs[i][0] for i in range(Np))),
}
for name, (Z, f) in Zs.items():
    LZ = lie_form(Z, th3, xs)
    fl = [sp.diff(f, q) for q in xs]
    check(f"F3b {name}: L_Z theta = df", all(zero(a - b) for a, b in zip(LZ, fl)))
    check(f"F3c {name}: X(theta Z - f) = 0", zero(along(X3, pair(th3, Z) - f, xs)))

# F4: the balance law for dust, t^{ab} = rho m u^a u^b (the particle part of (159), smeared):
# for a Killing field K of g, d_b (t^{ab} K_a) = rho X(theta K) + (theta K) d_b(rho u^b), theta = m g(u, .),
# and (L_K theta)(u) = 0, so X(theta K) = d theta(u, K) = m a.K (F1): zero for free dust
rho = sp.Function("rho")(*x)
bK = sp.symbols("b0:4")
oK = sp.Matrix(N, N, lambda i, k: 0)
for i, k in itertools.combinations(range(N), 2):
    sym = sp.Symbol(f"o{i}{k}")
    oK[i, k], oK[k, i] = sym, -sym
K = sp.Matrix(bK) + g * oK * sp.Matrix(x)  # K^a = b^a + g^{aa} o_{ab} x^b, o antisymmetric: Killing
Klow = low(K)
check("F4a K is a Killing field of g", zero(sp.Matrix(N, N, lambda i, k: sp.diff(Klow[k], x[i]) + sp.diff(Klow[i], x[k]))))
thu = list(m_ * low(uF))
thK = pair(thu, list(K))
div_tK = sum(sp.diff(rho * m_ * uF[b] * dot(uF, K), x[b]) for b in range(N))
div_rho_u = sum(sp.diff(rho * uF[b], x[b]) for b in range(N))
check("F4b d_b(t^{ab} K_a) = rho X(theta K) + (theta K) d_b(rho u^b)",
      zero(div_tK - rho * along(list(uF), thK, x) - thK * div_rho_u))
check("F4c (L_K theta)(u) = 0 for u.u = -c^2 and K Killing",
      zero(pair(lie_form(list(K), thu, x), list(uF))))
check("F4d X(theta K) = m a.K", zero(along(list(uF), thK, x) - m_ * dot(acc, K)))

# ---------------------------------------------------------------------------
print(f"CHECKS {COUNT}")
print(f"FAILURES {FAILED}")
if FAILED:
    raise SystemExit(1)
print("ALL CHECKS PASSED")
