"""Exact checks for supplement/lie_acceleration.md (prefix LA).

Coordinate checks of Oziewicz's relative acceleration L_X v_XY (long version of
*Many-body mass-centre*, revised 11 April 2017, §1.8) against Matolcsi's relative
acceleration (Matolcsi and Matolcsi 2005, eq. (8); *Spacetime Without Reference
Frames*, 2nd ed., II.4.5) and the material derivative.  The algebraic identities
(LA1, LA2, LA5, LA6, LA7, LA10) are proved in Lean, lean/Oziewicz/Acceleration.lean; the parts
here are the coordinate statements and cross-checks of those identities.

Vector fields are component lists in Cartesian coordinates of Minkowski space (or
Galilean spacetime), so the flat covariant derivative is (nabla_A B)^i = A^j d_j B^i
and the bracket is [A, B]^i = A^j d_j B^i - B^j d_j A^i.

Parts (all exact, SymPy)
  A  LA2, LA3: inertial reference in 3+1 dimensions, general velocity field
  B  LA2 with a non-inertial (Rindler) reference; the time-like part (LA5)
  C  LA4: one circular world line, two congruences
  D  LA4 in 1+1: Bill Page's December 2020 worksheet (ship and projectile)
  E  LA6: mutual accelerations, general fields in 1+1
  F  LA7: Newtonian composition
  G  LA8: the covector route, L_Y(gY) and L_U(g v)
  H  LA3: the upper convected derivative of Matolcsi and Van (2006)
  I  LA7: no composition law on accelerations alone; the three-step law
  J  LA10: the projector acceleration of Cruz Guzman and Oziewicz (2003)

Run:  PYTHONPATH=src python3 -u src/verify_lie_acceleration.py
"""

from __future__ import annotations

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


def vf(*comps):
    return sp.Matrix(comps)


def apply(A, f, xs):
    return sum(A[j] * sp.diff(f, xs[j]) for j in range(len(xs)))


def nabla(A, B, xs):
    """Flat covariant derivative in Cartesian coordinates."""
    return sp.Matrix([apply(A, B[i], xs) for i in range(len(xs))])


def bracket(A, B, xs):
    return nabla(A, B, xs) - nabla(B, A, xs)


def pair(alpha, A):
    return sum(alpha[i] * A[i] for i in range(len(A)))


def lie_form(X, alpha, xs):
    """(L_X alpha)_i = X^j d_j alpha_i + alpha_j d_i X^j."""
    n = len(xs)
    return sp.Matrix([apply(X, alpha[i], xs) + sum(alpha[j] * sp.diff(X[j], xs[i]) for j in range(n))
                      for i in range(n)])


def lower(G, A):
    return G * A


# ---------------------------------------------------------------------------
print("Part A: inertial reference X = d_t in 3+1 dimensions (LA2, LA3)")
t, x, y, z, c = sp.symbols("t x y z c", positive=True)
xs = [t, x, y, z]
v1, v2, v3 = (sp.Function(n)(t, x, y, z) for n in ("v1", "v2", "v3"))
G = sp.diag(-c**2, 1, 1, 1)            # Oziewicz's g, det g = -c^2 on the time axis
X = vf(1, 0, 0, 0)
gam = 1 / sp.sqrt(1 - (v1**2 + v2**2 + v3**2) / c**2)
Y = gam * vf(1, v1, v2, v3)            # unit body: g(Y, Y) = -c^2
check("A1 g(X, X) = g(Y, Y) = -c^2", zero((X.T * G * X)[0] + c**2) and zero((Y.T * G * Y)[0] + c**2))
clockX = lower(G, X) / (X.T * G * X)[0]
check("A2 gamma = clock_X(Y) = clock_Y(X) (1.4.13)",
      zero(pair(clockX, Y) - gam) and zero(pair(lower(G, Y) / (Y.T * G * Y)[0], X) - gam))
vXY = Y / gam - X
check("A3 v_XY = (0, v)", zero(vXY - vf(0, v1, v2, v3)))
accel = bracket(X, vXY, xs)
check("A4 LA3: L_X v_XY = (0, d_t v), the local (Eulerian) derivative", zero(accel - vf(0, *[sp.diff(w, t) for w in (v1, v2, v3)])))
check("A5 (1.8.9): L_X v_XY = (1/gamma)[X, Y] + X(1/gamma) Y",
      zero(accel - (bracket(X, Y, xs) / gam + apply(X, 1 / gam, xs) * Y)))
check("A6 (1.8.18): X(1/gamma) = -(1/2) gamma X(v^2/c^2)",
      zero(apply(X, 1 / gam, xs) + gam / 2 * apply(X, (v1**2 + v2**2 + v3**2) / c**2, xs)))
U = Y / gam
material = nabla(U, vXY, xs)           # (1/gamma) nabla_Y v_XY
check("A7 material: (1/gamma) nabla_Y v_XY = (0, d_t v + (v . grad) v)",
      zero(material - vf(0, *[sp.diff(w, t) + v1 * sp.diff(w, x) + v2 * sp.diff(w, y) + v3 * sp.diff(w, z)
                              for w in (v1, v2, v3)])))
check("A8 LA2: material - Lie = nabla_v U = nabla_v v (convective term)",
      zero(material - accel - nabla(vXY, U, xs)) and zero(nabla(vXY, U, xs) - nabla(vXY, vXY, xs)))
# Matolcsi and Matolcsi (2005) eq. (8), units c = 1, u = X, rdot = Y, rddot = nabla_Y Y
sub1 = {c: 1}
Y1, U1, v1XY = Y.subs(sub1), U.subs(sub1), vXY.subs(sub1)
G1 = G.subs(sub1)
dot = lambda a, b: (a.T * G1 * b)[0]
rdd = nabla(Y1, Y1, xs)
g1 = -dot(X, Y1)
matolcsi = (rdd + Y1 * dot(X, rdd) / g1) / g1**2
check("A9 Matolcsi (8) = (1/gamma) nabla_Y v_XY (c = 1)", zero(matolcsi - nabla(U1, v1XY, xs)))
check("A10 L_X v_XY = L_U v_XY (Lie derivative along the body, LA1)", zero(accel - bracket(U, vXY, xs)))

# ---------------------------------------------------------------------------
print("Part B: Rindler reference, inertial body (LA2, LA5)")
xs2 = [t, x]
G2 = sp.diag(-1, 1)                    # c = 1 in 1+1
rho = sp.sqrt(x**2 - t**2)
XR = vf(x, t) / rho                    # uniformly accelerated observers, unit
w = sp.symbols("w", real=True)
YB = vf(1, w) / sp.sqrt(1 - w**2)      # inertial body, unit
clockR = lower(G2, XR) / (XR.T * G2 * XR)[0]
gR = pair(clockR, YB)
UB = YB / gR
vB = UB - XR
check("B1 clock_X(v_XY) = 0", zero(pair(clockR, vB)))
aOz = bracket(XR, vB, xs2)
mat = nabla(UB, vB, xs2)
check("B2 LA2: nabla_U v = L_X v + nabla_v U (non-inertial X)", zero(mat - aOz - nabla(vB, UB, xs2)))
check("B3 LA5 (MF10.4): clock_X(L_X v) = -(L_X clock_X)(v)", zero(pair(clockR, aOz) + pair(lie_form(XR, clockR, xs2), vB)))
check("B4 the time-like part is not zero for an accelerated reference", not zero(pair(clockR, aOz)))
check("B5 L_X clock_X = -g(nabla_X X): the reference's own acceleration (clock_X = -gX here)",
      zero(lie_form(XR, clockR, xs2) + lower(G2, nabla(XR, XR, xs2))))

# ---------------------------------------------------------------------------
print("Part C: one circular world line, two congruences (LA4)")
om, Rr = sp.symbols("omega R", positive=True)
xs3 = [t, x, y]
Xc = vf(1, 0, 0)
Urot = vf(1, -om * y, om * x)                    # rigid rotation, U = Y/gamma
Utr = vf(1, -om * Rr * sp.sin(om * t), om * Rr * sp.cos(om * t))   # uniform translation
on_orbit = {x: Rr * sp.cos(om * t), y: Rr * sp.sin(om * t)}
check("C1 both congruences contain the orbit x = R cos(wt), y = R sin(wt)",
      zero((Urot - Utr).subs(on_orbit)))
for name, Uc in (("rotation", Urot), ("translation", Utr)):
    vc = Uc - Xc
    lie = bracket(Xc, vc, xs3).subs(on_orbit)
    matc = nabla(Uc, vc, xs3).subs(on_orbit)
    print(f"        {name}: L_X v = {list(sp.simplify(lie))}, material = {list(sp.simplify(matc))}")
    if name == "rotation":
        check("C2 rotation: L_X v_XY = 0 on the orbit", zero(lie))
    else:
        check("C3 translation: L_X v_XY = material on the orbit", zero(lie - matc))
    check(f"C4 {name}: material = centripetal -w^2 (x, y) on the orbit",
          zero(matc - vf(0, -om**2 * Rr * sp.cos(om * t), -om**2 * Rr * sp.sin(om * t))))

# ---------------------------------------------------------------------------
print("Part D: Bill Page's worksheet of 6 December 2020 (1+1, ship and projectile)")
vs, cc = sp.symbols("v c", positive=True)
u = sp.Function("u")(t)                           # projectile velocity field, uniform in the base frame
GD = sp.diag(-cc**2, 1)
gv = 1 / sp.sqrt(1 - vs**2 / cc**2)
XS = gv * vf(1, vs)                               # ship, g(X, X) = -c^2: X = d/dt'
clockS = lower(GD, XS) / (XS.T * GD * XS)[0]
YP = vf(1, u)
UP = YP / pair(clockS, YP)
vP = UP - XS
eS = gv * vf(vs / cc**2, 1)                       # d/dx' of the ship frame
check("D1 X = d/dt', e = d/dx': clock_X(X) = 1, clock_X(e) = 0, g(e, e) = 1",
      zero(pair(clockS, XS) - 1) and zero(pair(clockS, eS)) and zero((eS.T * GD * eS)[0] - 1))
aD = bracket(XS, vP, xs2)
lam = sp.simplify((aD.T * GD * eS)[0])
check("D2 L_X v_XY = lambda e, no time-like part (inertial ship)", zero(aD - lam * eS))
local = sp.diff(u, t) * sp.sqrt(1 - vs**2 / cc**2) / (1 - u * vs / cc**2)**2
check("D3 lambda = u'(t) sqrt(1 - v^2/c^2)/(1 - uv/c^2)^2 = worksheet (7.6) = d_t' u'", zero(lam - local))
mD = nabla(UP, vP, xs2)
mu = sp.simplify((mD.T * GD * eS)[0])
cyg = sp.diff(u, t) * (1 - vs**2 / cc**2)**sp.Rational(3, 2) / (1 - u * vs / cc**2)**3
check("D4 material = Cyganski a1fromvu = u'(t)(1 - v^2/c^2)^(3/2)/(1 - uv/c^2)^3", zero(mu - cyg) and zero(mD - mu * eS))
check("D5 ratio material/Lie = (c^2 - v^2)/(c^2 - u v), the factor of the worksheet", zero(mu / lam - (cc**2 - vs**2) / (cc**2 - u * vs)))
check("D6 the difference is the convective term nabla_v U", zero(mD - aD - nabla(vP, UP, xs2)))
# the same field seen from the ship: u' depends on x' through t = gamma (t' + v x'/c^2)
tp, xp = sp.symbols("tp xp")
uprime = ((u - vs) / (1 - u * vs / cc**2)).subs(t, gv * (tp + vs * xp / cc**2))
check("D7 in the ship's coordinates the field is not uniform: d u'/d x' != 0", not zero(sp.diff(uprime, xp)))
check("D8 d u'/d t' (x' fixed) = lambda", zero((sp.diff(uprime, tp) - local.subs(t, gv * (tp + vs * xp / cc**2)))))

# ---------------------------------------------------------------------------
print("Part E: mutual accelerations, general fields in 1+1 (LA6)")
a = sp.Function("a")(t, x)
b = sp.Function("b")(t, x)
XE = vf(sp.cosh(a), cc * sp.sinh(a))              # g(X, X) = -c^2 for every rapidity a
YE = vf(sp.cosh(b), cc * sp.sinh(b))
gXY = pair(lower(GD, XE) / (-cc**2), YE)
gYX = pair(lower(GD, YE) / (-cc**2), XE)
check("E1 gamma_XY = gamma_YX = cosh(a - b)", zero(gXY - sp.cosh(a - b)) and zero(gYX - gXY))
vXYe = YE / gXY - XE
vYXe = XE / gXY - YE
lhs = bracket(XE, vXYe, xs2) + bracket(YE, vYXe, xs2)
rhs = apply(XE, 1 / gXY, xs2) * YE + apply(YE, 1 / gXY, xs2) * XE
check("E2 L_X v_XY + L_Y v_YX = X(1/gamma) Y + Y(1/gamma) X", zero(lhs - rhs))
check("E3 strange (1.8.20): L_Y v_XY = Y(1/gamma) Y + [X, Y]",
      zero(bracket(YE, vXYe, xs2) - apply(YE, 1 / gXY, xs2) * YE - bracket(XE, YE, xs2)))

# ---------------------------------------------------------------------------
print("Part F: Newtonian composition (LA7)")
p, q, s = (sp.Function(n)(t, x) for n in ("p", "q", "s"))
P, Q, S = vf(1, p), vf(1, q), vf(1, s)
lieF = lambda A, B: bracket(A, B, xs2)
check("F1 a_PS = a_PQ + a_QS - [v_PQ, v_QS]", zero(lieF(P, S - P) - lieF(P, Q - P) - lieF(Q, S - Q) + lieF(Q - P, S - Q)))
check("F2 the defect is not zero in general", not zero(lieF(Q - P, S - Q)))
matF = lambda A, B: nabla(B, B - A, xs2)          # material acceleration of B relative to A
check("F3 material: a_PS = a_PQ + a_QS + nabla_{v_QS} v_PQ",
      zero(matF(P, S) - matF(P, Q) - matF(Q, S) - nabla(S - Q, Q - P, xs2)))

# ---------------------------------------------------------------------------
print("Part G: the covector route (LA8)")
def lie_form_of(A, beta, xs_):
    return lie_form(A, beta, xs_)
gY = lower(GD, YE)
check("G1 L_Y(gY) = g(nabla_Y Y) for g(Y, Y) constant (Einstein's acceleration, no connection)",
      zero(lie_form_of(YE, gY, xs2) - lower(GD, nabla(YE, YE, xs2))))
# relative: inertial X = d_t in 3+1, U = X + v
gv_ = lower(G, vXY)
check("G2 L_U(g v) = g(nabla_U v) + (1/2) d(g(v, v)) for inertial X",
      zero(lie_form_of(U, gv_, xs) - lower(G, nabla(U, vXY, xs)) - sp.Matrix([sp.diff((vXY.T * G * vXY)[0], xi) for xi in xs]) / 2))

# ---------------------------------------------------------------------------
print("Part H: Matolcsi and Van (2006), upper convected derivative (LA3)")
xsg = [t, x, y]
vx, vy, wx, wy = (sp.Function(n)(t, x, y) for n in ("vx", "vy", "wx", "wy"))
Ug = vf(1, vx, vy)
W = vf(0, wx, wy)
upper = sp.Matrix([0] + [sp.diff(W[i], t) + vx * sp.diff(W[i], x) + vy * sp.diff(W[i], y)
                         - (W[1] * sp.diff(Ug[i], x) + W[2] * sp.diff(Ug[i], y)) for i in (1, 2)])
check("H1 L_U w = d_t w + (v . grad) w - (w . grad) v (their eq. (30))", zero(bracket(Ug, W, xsg) - upper))
check("H2 with w = v: the upper convected derivative of v is d_t v = L_X v_XY",
      zero(upper.subs({wx: vx, wy: vy}) - vf(0, sp.diff(vx, t), sp.diff(vy, t))))

# ---------------------------------------------------------------------------
print("Part I: accelerations alone do not compose (LA7)")
yy = sp.Symbol("y")
xs3 = [t, x, yy]
P3 = vf(1, 0, 0)
v1 = vf(0, 1, 0)                                  # v_PQ = d_x: a_PQ = 0
Q3 = P3 + v1
br3 = lambda A, B: bracket(A, B, xs3)
wA, wB = vf(0, 0, x - t), vf(0, 0, 0)             # two choices of v_QS, both with a_QS = 0
check("I1 a_PQ = 0 and, for both choices of v_QS, a_QS = 0",
      zero(br3(P3, v1)) and zero(br3(Q3, wA)) and zero(br3(Q3, wB)))
check("I2 the same (a_PQ, a_QS) give different a_PS (-d_y and 0): no law on accelerations alone",
      zero(br3(P3, v1 + wA) - vf(0, 0, -1)) and zero(br3(P3, v1 + wB)))
f9 = [sp.Function(n)(t, x, yy) for n in "abcdefghk"]
u1, u2, u3 = vf(*f9[0:3]), vf(*f9[3:6]), vf(*f9[6:9])
check("I3 three steps: a_PS = a_1 + a_2 + a_3 - [v1, v2] - [v1, v3] - [v2, v3] (associative)",
      zero(br3(P3, u1 + u2 + u3) - br3(P3, u1) - br3(P3 + u1, u2) - br3(P3 + u1 + u2, u3)
           + br3(u1, u2) + br3(u1, u3) + br3(u2, u3)))

# ---------------------------------------------------------------------------
print("Part J: the projector acceleration of Cruz Guzman and Oziewicz (2003) (LA10)")
tauY = lower(GD, YE) / (YE.T * GD * YE)[0]       # clock of Y, tau(Y) = 1
pY = YE * tauY.T                                  # p = Y (x) tau, a (1,1) tensor
jac = lambda A: sp.Matrix(2, 2, lambda i, j: sp.diff(A[i], xs2[j]))
# (L_X p)^i_j = X(p^i_j) - (dX)^i_k p^k_j + p^i_k (dX)^k_j
LXp = sp.Matrix(2, 2, lambda i, j: apply(XE, pY[i, j], xs2)) - jac(XE) * pY + pY * jac(XE)
idm = sp.eye(2)
check("J1 tau(Y) = 1 and p is idempotent", zero(pair(tauY, YE) - 1) and zero(pY * pY - pY))
check("J2 (L_X p) Y = (id - p)[X, Y]", zero(LXp * YE - (idm - pY) * bracket(XE, YE, xs2)))
gXE = sp.simplify(pair(lower(GD, XE) / (XE.T * GD * XE)[0], YE))
aXY = bracket(XE, YE / gXE - XE, xs2)
check("J3 (L_X p) Y = gamma (id - p)(L_X v_XY)", zero(LXp * YE - gXE * (idm - pY) * aXY))

# ---------------------------------------------------------------------------
print()
print(f"CHECKS {COUNT}")
print(f"FAILURES {FAILED}")
if FAILED:
    raise SystemExit(1)
print("ALL CHECKS PASSED")
