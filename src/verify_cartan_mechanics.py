"""Exact checks (SymPy) for supplement/cartan_mechanics.md, "Cartan's form of mechanics".

Coordinates xs; a one-form is a list of coefficients theta_i, a vector field a list X^i.
d theta has components W_ij = d_i theta_j - d_j theta_i, so
    d theta(A, B) = A^i B^j W_ij,   (iota_X d theta)_j = X^i W_ij,
    (L_Z theta)_i = Z^k d_k theta_i + theta_k d_i Z^k.

Parts 1-7 check the examples of sections 3-9; Part 8 checks the two formulas taken from
Scotti (arXiv:1607.06437) in section 10; Part 9 the exact statements of section 11 on discrete
exterior calculus and a variational integrator.

Run:  PYTHONPATH=src python3 -u src/verify_cartan_mechanics.py      (about 30 s)
"""
import sympy as sp

COUNT, FAILED = 0, []


def check(name, cond):
    global COUNT
    COUNT += 1
    ok = bool(cond)
    print(("  ok    " if ok else "  FAIL  ") + name, flush=True)
    if not ok:
        FAILED.append(name)


def zero(e):
    if isinstance(e, (list, tuple)):
        return all(zero(x) for x in e)
    return sp.simplify(sp.expand(e)) == 0


def W(th, xs):
    n = len(xs)
    return sp.Matrix(n, n, lambda i, j: sp.diff(th[j], xs[i]) - sp.diff(th[i], xs[j]))


def iota_d(X, th, xs):
    Wm = W(th, xs)
    return [sum(X[i] * Wm[i, j] for i in range(len(xs))) for j in range(len(xs))]


def lie(Z, th, xs):
    n = len(xs)
    return [sum(Z[k] * sp.diff(th[i], xs[k]) + th[k] * sp.diff(Z[k], xs[i]) for k in range(n))
            for i in range(n)]


def along(X, f, xs):
    return sum(X[k] * sp.diff(f, xs[k]) for k in range(len(xs)))


def pair(th, X):
    return sum(a * b for a, b in zip(th, X))


# ---------------------------------------------------------------------------
print("Part 1: the variation of the action (section 3)")
# A one-parameter family of curves gamma(tau, eps) in three dimensions and a general one-form.
tau, eps = sp.symbols("tau epsilon")
y = sp.symbols("y0:3")
th = [sp.Function(f"th{i}")(*y) for i in range(3)]
gam = [sp.Function(f"g{i}")(tau, eps) for i in range(3)]
sub = dict(zip(y, gam))
th_on = [t.subs(sub) for t in th]
Wm_on = W(th, y).subs(sub)
gdot = [sp.diff(g, tau) for g in gam]      # tangent of the curve
V = [sp.diff(g, eps) for g in gam]         # variation field
lhs = sp.diff(pair(th_on, gdot), eps)      # d/d eps of the integrand theta(gamma')
rhs = sum(V[i] * gdot[j] * Wm_on[i, j] for i in range(3) for j in range(3)) \
    + sp.diff(pair(th_on, V), tau)         # d theta(V, gamma') + d/d tau [theta(V)]
check("1a d/d eps theta(gamma') = d theta(V, gamma') + d/d tau theta(V)", zero(lhs - rhs))
# reparametrisation: theta(gamma') d tau is unchanged by tau -> s(tau)
s = sp.Function("s")
c1 = [sp.Function(f"c{i}") for i in range(3)]
x_of_s = [ci(s(tau)) for ci in c1]
lhs = pair([t.subs(dict(zip(y, x_of_s))) for t in th], [sp.diff(xi, tau) for xi in x_of_s])
sig = sp.Symbol("sigma")
rhs = (pair([t.subs(dict(zip(y, [ci(sig) for ci in c1]))) for t in th],
            [sp.diff(ci(sig), sig) for ci in c1])).subs(sig, s(tau)) * sp.diff(s(tau), tau)
check("1b theta(gamma') dtau is invariant under reparametrisation", zero(lhs - rhs))

# ---------------------------------------------------------------------------
print("Part 2: Hamilton's equations from the kernel of d theta (sections 3-4)")
t, q, p = sp.symbols("t q p")
H = sp.Function("H")(t, q, p)
xs = [t, q, p]
thH = [-H, p, 0]                           # theta = p dq - H dt
check("2a d theta has rank 2 in three dimensions (kernel of dimension 1)",
      W(thH, xs).rank(simplify=True) == 2)
a1, b1, c1s = sp.symbols("a b c")
Xg = [a1, b1, c1s]
sol = sp.solve(iota_d(Xg, thH, xs) + [a1 - 1], [a1, b1, c1s], dict=True)
check("2b iota_X d theta = 0 and dt(X) = 1 give X = d_t + H_p d_q - H_q d_p",
      len(sol) == 1 and zero(sol[0][b1] - sp.diff(H, p)) and zero(sol[0][c1s] + sp.diff(H, q)))
Xh = [1, sp.diff(H, p), -sp.diff(H, q)]
check("2c theta(X) = p H_p - H, the Lagrangian on the solution", zero(pair(thH, Xh) - (p * sp.diff(H, p) - H)))
check("2d L_X theta = d(theta X)", zero([u - sp.diff(pair(thH, Xh), xi) for u, xi in zip(lie(Xh, thH, xs), xs)]))
# two degrees of freedom: dimension 5, rank 4
q1, q2, p1, p2 = sp.symbols("q1 q2 p1 p2")
H2 = sp.Function("H")(t, q1, q2, p1, p2)
xs2 = [t, q1, q2, p1, p2]
th2 = [-H2, p1, p2, 0, 0]
check("2e two degrees of freedom: d theta has rank 4 in five dimensions", W(th2, xs2).rank(simplify=True) == 4)
X2 = [1, sp.diff(H2, p1), sp.diff(H2, p2), -sp.diff(H2, q1), -sp.diff(H2, q2)]
check("2f Hamilton's field is in the kernel", zero(iota_d(X2, th2, xs2)))

# ---------------------------------------------------------------------------
print("Part 3: the Lagrangian form (section 5)")
v = sp.Symbol("v")
L = sp.Function("L")(t, q, v)
Lv = sp.diff(L, v)
thL = [-(v * Lv - L), Lv, 0]               # theta_L = L_v dq - (v L_v - L) dt on (t, q, v)
xsL = [t, q, v]
acc = sp.Symbol("A")
XL = [1, v, acc]
check("3a theta_L(X) = L for X = d_t + v d_q + A d_v", zero(pair(thL, XL) - L))
eqs = iota_d(XL, thL, xsL)
EL = sp.diff(Lv, t) + v * sp.diff(Lv, q) + acc * sp.diff(Lv, v) - sp.diff(L, q)   # d/dt L_v - L_q
check("3b the dq component of iota_X d theta_L is the Euler-Lagrange expression",
      zero(eqs[1] - EL))
wq = sp.Symbol("w")
XLw = [1, wq, acc]                          # a general X with dt(X) = 1
check("3c for X = d_t + w d_q + A d_v the dv component is (v - w) L_vv: with L_vv != 0, w = v",
      zero(iota_d(XLw, thL, xsL)[2] - (v - wq) * sp.diff(L, v, 2)))
check("3d the dt component is -v times the dq component", zero(eqs[0] + v * eqs[1]))

# ---------------------------------------------------------------------------
print("Part 4: the oscillator and the integral invariant (section 6)")
m, k = sp.symbols("m k", positive=True)
Ho = p**2 / (2 * m) + k * q**2 / 2
tho = [-Ho, p, 0]
Xo = [1, p / m, -k * q]
check("4a oscillator: iota_X d theta = 0", zero(iota_d(Xo, tho, xs)))
# flow map at time T: linear in (q, p) with determinant 1, so loop areas (oint p dq) are kept
w = sp.sqrt(k / m)
T = sp.Symbol("T")
Phi = sp.Matrix([[sp.cos(w * T), sp.sin(w * T) / (m * w)], [-m * w * sp.sin(w * T), sp.cos(w * T)]])
q0, p0 = sp.symbols("q0 p0")
qt, pt = Phi * sp.Matrix([q0, p0])
check("4b the flow solves Hamilton's equations", zero(sp.diff(qt, T) - pt / m) and zero(sp.diff(pt, T) + k * qt))
check("4c det of the flow map = 1, so oint p dq is invariant", zero(Phi.det() - 1))
# L_X d theta = d(iota_X d theta) = 0: d theta is carried by the flow (absolute invariant)
Wo = W(tho, xs)
LXW = sp.Matrix(3, 3, lambda i, j: sum(Xo[l] * sp.diff(Wo[i, j], xs[l]) + Wo[l, j] * sp.diff(Xo[l], xs[i])
                                       + Wo[i, l] * sp.diff(Xo[l], xs[j]) for l in range(3)))
check("4d L_X d theta = 0 (Lie derivative of the 2-form)", zero(list(LXW)))

# ---------------------------------------------------------------------------
print("Part 5: symmetries and constants of motion (section 7)")
Zt = [1, 0, 0]
check("5a static oscillator: L_{d_t} theta = 0", zero(lie(Zt, tho, xs)))
check("5b so theta(d_t) = -H is constant along X", zero(along(Xo, pair(tho, Zt), xs)))
kt = sp.Function("k")(t)
Hk = p**2 / (2 * m) + kt * q**2 / 2
thk = [-Hk, p, 0]
Xk = [1, p / m, -kt * q]
check("5c time-varying k(t): L_{d_t} theta = -k'(t) q^2/2 dt",
      zero([u - w_ for u, w_ in zip(lie(Zt, thk, xs), [-sp.diff(kt, t) * q**2 / 2, 0, 0])]))
check("5d and X(H) = k'(t) q^2/2: energy changes at the rate of the explicit time dependence",
      zero(along(Xk, Hk, xs) - sp.diff(kt, t) * q**2 / 2))
check("5e identity X(theta Z) = (L_Z theta)(X) + d theta(X, Z), time-varying case",
      zero(along(Xk, pair(thk, Zt), xs) - pair(lie(Zt, thk, xs), Xk)
           - sum(Xk[i] * Zt[j] * W(thk, xs)[i, j] for i in range(3) for j in range(3))))

# ---------------------------------------------------------------------------
print("Part 6: the free relativistic body; the clock is the action form (section 8)")
c = sp.Symbol("c", positive=True)
X4 = sp.symbols("x0:4")             # x0 = c t
g = sp.diag(-1, 1, 1, 1)
wv = [sp.Function(f"w{i}")(*X4) for i in range(1, 4)]
u = sp.Matrix([sp.sqrt(c**2 + sum(wi**2 for wi in wv))] + wv)   # u.u = -c^2
check("6a u.u = -c^2", zero((u.T * g * u)[0, 0] + c**2))
alpha = list(g * u / (-c**2))      # metric clock alpha = g(u, .)/(u.u)
check("6b alpha(u) = 1", zero(pair(alpha, list(u)) - 1))
acc4 = [along(list(u), ui, X4) for ui in u]                      # a = du/ds
a_low = list(g * sp.Matrix(acc4))
ia = iota_d(list(u), alpha, X4)
check("6c iota_u d alpha = -g(a, .)/c^2: the GB4 acceleration form", zero([x + y / c**2 for x, y in zip(ia, a_low)]))
check("6d so iota_u d(-m c^2 alpha) = m g(a, .): free motion is a = 0",
      zero([-m * c**2 * x - m * y for x, y in zip(ia, a_low)]))
check("6e iota_u of the acceleration form is 0", zero(pair(ia, list(u))))

# ---------------------------------------------------------------------------
print("Part 7: a body as a field: dust, Euler and Kelvin (sections 8-9)")
xx, yy = sp.symbols("x y")
E3 = [t, xx, yy]
vv = [sp.Function(n)(t, xx, yy) for n in ("u1", "u2")]
Vp = sp.Function("V")(xx, yy)
thd = [-(m * (vv[0]**2 + vv[1]**2) / 2 + Vp), m * vv[0], m * vv[1]]
Xd = [1, vv[0], vv[1]]
idd = iota_d(Xd, thd, E3)
for i in range(2):
    check(f"7a component {i}: iota_X d theta = m (d_t + v.grad) v + grad V",
          zero(idd[i + 1] - (m * along(Xd, vv[i], E3) + sp.diff(Vp, E3[i + 1]))))
check("7b theta(X) = m v^2/2 - V, the Lagrangian", zero(pair(thd, Xd) - (m * (vv[0]**2 + vv[1]**2) / 2 - Vp)))
# Cartan on a 2-form: L_X d theta = d(iota_X d theta), so iota_X d theta = 0 gives L_X d theta = 0 (Kelvin)
Wd = W(thd, E3)
LXWd = sp.Matrix(3, 3, lambda i, j: sum(Xd[l] * sp.diff(Wd[i, j], E3[l]) + Wd[l, j] * sp.diff(Xd[l], E3[i])
                                        + Wd[i, l] * sp.diff(Xd[l], E3[j]) for l in range(3)))
dI = W(idd, E3)
check("7c L_X d theta = d(iota_X d theta) for general fields", zero(list(LXWd - dI)))

# Newtonian limit of -m c^2 alpha: in coordinates (t, x) with metric -c^2 dt^2 + dx^2, the unit body is
# u = gamma (d_t + v d_x) and its clock is alpha = g(u, .)/g(u, u) = gamma (dt - v dx / c^2)
vs = sp.Symbol("v", real=True)
gam_ = 1 / sp.sqrt(1 - vs**2 / c**2)
alpha_t, alpha_x = gam_, -gam_ * vs / c**2           # alpha(u/gamma) = 1 with u/gamma = d_t + v d_x
check("7d alpha(u) = 1 for u = gamma (d_t + v d_x); alpha(d_t + v d_x) = 1/gamma",
      zero(gam_ * (alpha_t + alpha_x * vs) - 1))
th_t = sp.series(-m * c**2 * alpha_t, vs, 0, 3).removeO()
th_x = sp.series(-m * c**2 * alpha_x, vs, 0, 3).removeO()
check("7e -m c^2 alpha = m v dx - (m c^2 + m v^2/2) dt + O(v^3)",
      zero(th_t - (-m * c**2 - m * vs**2 / 2)) and zero(th_x - m * vs))

# ---------------------------------------------------------------------------
print("Part 8: Scotti's Cartan derivative and his action equation (section 10)")
# Event space (t, x, y). A spatial 1-form lam = lam_1 dx + lam_2 dy (no dt), a flow X = d_t + v.
lam = [0, sp.Function("l1")(t, xx, yy), sp.Function("l2")(t, xx, yy)]
LXl = lie(Xd, lam, E3)
spatial = [sp.diff(lam[i], t) + sum(vv[k - 1] * sp.diff(lam[i], E3[k]) + lam[k] * sp.diff(vv[k - 1], E3[i])
                                    for k in (1, 2)) for i in (1, 2)]
check("8a Theorem II: modulo dt, L_X lam = d_t lam + L_v lam (spatial Lie derivative)",
      zero([LXl[1] - spatial[0], LXl[2] - spatial[1]]))
check("8b and L_X dt = 0 for every flow (dt(X) = 1), so the ideal of forms with a factor dt is kept",
      zero(lie(Xd, [1, 0, 0], E3)))
# Scotti (30) for a barotropic fluid, per unit mass: d_t lam + L_v lam = d(E_k - Z) - dp/rho with
# lam = v_flat, E_k = |v|^2/2 and dp/rho = dh. With W = Z + h depending on t and x, this is
# the spatial part of i_X d theta = 0 for theta = lam - (E_k + W) dt.
Wt = sp.Function("W")(t, xx, yy)
lamv = [0, vv[0], vv[1]]
Ek = (vv[0]**2 + vv[1]**2) / 2
thb = [-(Ek + Wt), vv[0], vv[1]]
ib = iota_d(Xd, thb, E3)
lhs30 = [s_ - sp.diff(Ek - Wt, E3[i]) for s_, i in zip([sp.diff(lamv[i], t) + sum(vv[k - 1] * sp.diff(lamv[i], E3[k])
         + lamv[k] * sp.diff(vv[k - 1], E3[i]) for k in (1, 2)) for i in (1, 2)], (1, 2))]
check("8c Scotti (30) minus its right side = the spatial part of i_X d theta",
      zero([lhs30[0] - ib[1], lhs30[1] - ib[2]]))
for i in range(2):
    check(f"8d component {i}: i_X d theta = (d_t + v.grad) v + grad W, Euler with pressure",
          zero(ib[i + 1] - (along(Xd, vv[i], E3) + sp.diff(Wt, E3[i + 1]))))
check("8e the dt component of i_X d theta is -v.(spatial part), even with W depending on t",
      zero(ib[0] + vv[0] * ib[1] + vv[1] * ib[2]))

# ---------------------------------------------------------------------------
print("Part 9: discrete exterior calculus and a variational integrator (section 11)")
# A 3 x 3 grid of squares, each cut into two triangles. Chains with integer coefficients;
# a discrete k-form is a k-cochain, and d is the coboundary (the transpose of the boundary).
nx = 3
verts = [(i, j) for j in range(nx + 1) for i in range(nx + 1)]
vid = {v: k for k, v in enumerate(verts)}
edges, faces = [], []
def edge(a, b):
    """Index and orientation (+1 or -1) of the edge from vertex a to vertex b."""
    e = (min(a, b), max(a, b))
    if e not in edges:
        edges.append(e)
    return edges.index(e), (1 if a < b else -1)
for i in range(nx):
    for j in range(nx):
        v00, v10, v01, v11 = vid[(i, j)], vid[(i + 1, j)], vid[(i, j + 1)], vid[(i + 1, j + 1)]
        faces.append([edge(v00, v10), edge(v10, v11), edge(v11, v00)])   # anticlockwise
        faces.append([edge(v00, v11), edge(v11, v01), edge(v01, v00)])
B1 = sp.zeros(len(verts), len(edges))       # boundary of edges
for k, (a, b) in enumerate(edges):
    B1[a, k], B1[b, k] = -1, 1
B2 = sp.zeros(len(edges), len(faces))       # boundary of faces
for f, fe in enumerate(faces):
    for k, o in fe:
        B2[k, f] += o
check("9a d d = 0 exactly: (B1 B2)^T = 0 for the coboundaries d0 = B1^T, d1 = B2^T",
      (B1 * B2).is_zero_matrix)
theta_c = sp.Matrix([sp.Symbol(f"t{k}") for k in range(len(edges))])   # a general 1-cochain
dtheta_c = B2.T * theta_c
loop = B2 * sp.ones(len(faces), 1)          # the boundary of the whole region, as a 1-chain
check("9b discrete Stokes: the sum of d theta over all faces = theta on the boundary loop",
      zero(sum(dtheta_c) - (theta_c.T * loop)[0]))
check("9c the boundary loop is a cycle (a closed chain)", (B1 * loop).is_zero_matrix)

# Discrete Hamilton's principle: L_d(q0, q1) = h [m ((q1 - q0)/h)^2 / 2 - (V(q0) + V(q1))/2].
hs = sp.Symbol("h", positive=True)
q0_, q1_, q2_ = sp.symbols("q_0 q_1 q_2")
Vq = sp.Function("V")
Ld = lambda a, b: hs * (m * ((b - a) / hs)**2 / 2 - (Vq(a) + Vq(b)) / 2)
DEL = sp.diff(Ld(q0_, q1_), q1_) + sp.diff(Ld(q1_, q2_), q1_)          # D2 L_d + D1 L_d = 0
verlet = m * (q2_ - 2 * q1_ + q0_) / hs**2 + sp.diff(Vq(q1_), q1_)
check("9d the discrete Euler-Lagrange equation is the Stormer-Verlet scheme", zero(DEL + hs * verlet))
# The map (q, p) -> (q', p') with p = -D1 L_d(q, q'), p' = D2 L_d(q, q'): velocity Verlet.
qq, pp = sp.symbols("q p")
ydum = sp.Symbol("y")
F = lambda x: -sp.diff(Vq(ydum), ydum).subs(ydum, x)   # force -V'(x) at any argument
q_new = qq + hs * pp / m + hs**2 * F(qq) / (2 * m)
p_new = pp + hs * (F(qq) + F(q_new)) / 2
check("9e this map satisfies p = -D1 L_d(q, q') and p' = D2 L_d(q, q')",
      zero(pp + sp.diff(Ld(qq, q1_), qq).subs(q1_, q_new))
      and zero(p_new - sp.diff(Ld(q0_, q1_), q1_).subs({q0_: qq, q1_: q_new})))
J = sp.Matrix([[sp.diff(q_new, qq), sp.diff(q_new, pp)], [sp.diff(p_new, qq), sp.diff(p_new, pp)]])
check("9f its Jacobian has determinant 1 for every potential V: dp ^ dq is kept exactly",
      zero(J.det() - 1))
# RK4 on the oscillator q' = p, p' = -q: one step is a matrix with determinant != 1.
A = sp.Matrix([[0, 1], [-1, 0]])
I2 = sp.eye(2)
R4 = I2 + hs * A + (hs * A)**2 / 2 + (hs * A)**3 / 6 + (hs * A)**4 / 24
check("9g RK4 on the oscillator: det = 1 - h^6/72 + h^8/576, so areas shrink",
      zero(R4.det() - (1 - hs**6 / 72 + hs**8 / 576)))

print(f"sympy {sp.__version__}")
print(f"CHECKS {COUNT}")
print(f"FAILURES {FAILED}")
