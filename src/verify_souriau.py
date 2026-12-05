"""Exact checks (SymPy) for supplement/souriau.md (prefix SO).

Part A (SO3): Souriau's relativistic barycentre, the line where the angular momentum M_X about X
satisfies M_X . P = 0 (his 14.6-14.7, 14.59), is the CS1 centre of the clock g(P, .), for two
free particles in Minkowski space (signature + - - - as in Souriau).
Part B (SO4): Souriau's 15.57-15.59. Two particles in one dimension with the Lagrange form
sigma = sum_j (m_j dv_j - F_j dt_j) ^ (dr_j - v_j dt_j): on the synchronous evolution space a
two-body potential satisfies d sigma = 0; on the asynchronous one (a time t_j for each
particle) d sigma = 0 forces F_j to depend on (t_j, r_j) only.
Part C (SO5): the scalar product in Souriau's 12.40 is a Legendre map. Without a link between
velocity and momentum the kernel of sigma is too large; MF7's unit surface supplies the link
without a metric (the Cartan form of l(v) = L(1, v) is the natural clock dL), free motion is then
straight when l'' != 0, MF7's example L^4 = t^4 - x^4 has l''(0) = 0, and a clock not tied to
the process gives no dynamics.

Run:  PYTHONPATH=src python3 -u src/verify_souriau.py      (a few seconds)
"""
import sympy as sp
COUNT, FAILED = 0, []
def check(name, ok):
    global COUNT; COUNT += 1
    print(("  ok    " if ok else "  FAIL  ") + name, flush=True)
    if not ok: FAILED.append(name)
zero = lambda e: sp.simplify(sp.expand(e)) == 0

# --- A. Souriau's barycentre is the CS1 centre of the clock g(P, .) ----------------------
# Minkowski, signature (+,-,-,-) as in Souriau; two free particles x_i + s p_i.
g = sp.diag(1, -1, -1, -1); n = 4
x = [sp.Matrix(sp.symbols(f"x{i}_0:4")) for i in range(2)]
p = [sp.Matrix(sp.symbols(f"p{i}_0:4")) for i in range(2)]
P = p[0] + p[1]
wedge = lambda a, b: a * b.T - b * a.T                  # (a ^ b)^{mu nu}
L = wedge(x[0], p[0]) + wedge(x[1], p[1])               # angular momentum about the origin
low = lambda v: g * v
Pl = low(P)
tau = sp.Symbol("tau")
ev = lambda zeta, B: (zeta.T * B).T                     # (ev_zeta B)^nu = zeta_mu B^{mu nu}
C = (tau * P - ev(Pl, L)) / (P.T * Pl)[0]               # CS1 with zeta = g(P, .)
LC = L - wedge(C, P)                                    # angular momentum about C
check("A1 M_C . P = 0 on the CS1 line of the clock g(P,.): Souriau's barycentre condition",
      all(zero(e) for e in LC * Pl))
check("A2 the line is parallel to P", all(zero(e) for e in sp.diff(C, tau) - P / (P.T * Pl)[0]))
lam = sp.Symbol("lam"); X = sp.Matrix(sp.symbols("X0:4"))
sol = sp.solve(list(((L - wedge(X, P)) * Pl)), list(X), dict=True)
check("A3 conversely, M_X . P = 0 has a one-parameter family of solutions (a line)",
      len(sol) == 1 and len(sol[0]) == 3)

# --- B. Interactions: synchronous versus asynchronous evolution space (Souriau 15.57-15.59)
# Two particles in one dimension. Coordinates and the Lagrange form
#   sigma = sum_j (m_j dv_j - F_j dt_j) ^ (dr_j - v_j dt_j)
# with one time t (synchronous) or two times t1, t2 (asynchronous).
m1, m2 = sp.symbols("m1 m2", positive=True)
def lagrange(coords, times, rs, vs, Fs, ms):
    N = len(coords); idx = {c: k for k, c in enumerate(coords)}
    S = sp.zeros(N, N)
    for t, r, v, F, m in zip(times, rs, vs, Fs, ms):
        a = sp.zeros(N, 1); b = sp.zeros(N, 1)
        a[idx[v]] += m; a[idx[t]] += -F               # m dv - F dt
        b[idx[r]] += 1; b[idx[t]] += -v               # dr - v dt
        S += a * b.T - b * a.T
    return S
def d_of_2form(S, coords):
    N = len(coords); out = []
    for i in range(N):
        for j in range(i + 1, N):
            for k in range(j + 1, N):
                out.append(sp.diff(S[j, k], coords[i]) - sp.diff(S[i, k], coords[j]) + sp.diff(S[i, j], coords[k]))
    return out
t, r1, r2, v1, v2 = sp.symbols("t r1 r2 v1 v2")
Vp = sp.Function("V")
Fs = [-sp.diff(Vp(r1 - r2), r1), -sp.diff(Vp(r1 - r2), r2)]
Ss = lagrange([t, r1, r2, v1, v2], [t, t], [r1, r2], [v1, v2], Fs, [m1, m2])
check("B1 synchronous: a two-body potential V(r1 - r2) satisfies Maxwell's principle d sigma = 0",
      all(zero(e) for e in d_of_2form(Ss, [t, r1, r2, v1, v2])))
t1, t2 = sp.symbols("t1 t2")
F1 = sp.Function("F1")(t1, t2, r1, r2, v1, v2); F2 = sp.Function("F2")(t1, t2, r1, r2, v1, v2)
coordsA = [t1, t2, r1, r2, v1, v2]
SA = lagrange(coordsA, [t1, t2], [r1, r2], [v1, v2], [F1, F2], [m1, m2])
dA = [e for e in (sp.expand(e) for e in d_of_2form(SA, coordsA)) if e != 0]
expected = {sp.Derivative(F1, t2), sp.Derivative(F1, r2), sp.Derivative(F1, v1), sp.Derivative(F1, v2),
            sp.Derivative(F2, t1), sp.Derivative(F2, r1), sp.Derivative(F2, v1), sp.Derivative(F2, v2)}
got = {list(e.atoms(sp.Derivative))[0] for e in dA if len(sp.Add.make_args(e)) == 1}
check("B2 asynchronous: d sigma = 0 is exactly dF1/d(t2, r2, v1, v2) = dF2/d(t1, r1, v1, v2) = 0, "
      "so F_j depends on (t_j, r_j) only: no interaction (Souriau 15.59)",
      got == expected and len(dA) == len(expected))
FA = [-sp.diff(Vp(r1 - r2), r1), -sp.diff(Vp(r1 - r2), r2)]
SAV = lagrange(coordsA, [t1, t2], [r1, r2], [v1, v2], FA, [m1, m2])
check("B3 asynchronous with V(r1 - r2): d sigma != 0 unless V'' = 0",
      any(not zero(e) for e in d_of_2form(SAV, coordsA)))
# --- C. The scalar product is a Legendre map (SO5) --------------------------------------
def W(th, xs):
    n = len(xs); return sp.Matrix(n, n, lambda i, j: sp.diff(th[j], xs[i]) - sp.diff(th[i], xs[j]))
def two(a, b):      # a ^ b for 1-forms given as coefficient lists
    a, b = sp.Matrix(a), sp.Matrix(b); return a * b.T - b * a.T
tc, rc, vc, pc, mc = sp.symbols("t_c r_c v_c p_c m_c")
Fc = sp.Function("Fc")(tc, rc)
# C1: velocity and momentum as independent coordinates, no Legendre link: (dp - F dt) ^ (dr - v dt)
SC1 = two([-Fc, 0, 0, 1], [-vc, 1, 0, 0])           # on (t, r, v, p)
check("C1 on (t, r, v, p) with no link between v and p: rank 2 in dimension 4, kernel 2 (motion not determined)",
      SC1.rank() == 2)
# C2: with the link p = m v (Souriau's scalar product in 12.40), on (t, r, v)
SC2 = two([-Fc, 0, mc], [-vc, 1, 0])
check("C2 with p = m v, on (t, r, v): rank 2 in dimension 3, kernel 1", SC2.rank() == 2)
# C3, C4: no metric, a 1-homogeneous unit function L(t, x) = t l(x/t) (MF7)
lf = sp.Function("l"); xc = sp.Symbol("x_c")
Lc = tc * lf(xc / tc)
a_t = sp.diff(Lc, tc).subs({tc: 1, xc: vc}); a_x = sp.diff(Lc, xc).subs({tc: 1, xc: vc})
lv = sp.diff(lf(vc), vc)
thL = [-(vc * lv - lf(vc)), lv, 0]                   # Cartan form of the Lagrangian l(v) on (t, x, v)
check("C3 the Cartan form of l(v) = L(1, v) is the natural clock dL at X = (1, v) (MF7)",
      zero(thL[0] - a_t) and zero(thL[1] - a_x))
wc, Ac = sp.symbols("w_c A_c")
Xc = [1, wc, Ac]
Wl = W(thL, [tc, xc, vc])
ixd = [sum(Xc[i] * Wl[i, j] for i in range(3)) for j in range(3)]
lvv = sp.diff(lf(vc), vc, 2)
check("C4 iota_X d theta = 0 gives (v - w) l'' = 0 (dv) and A l'' = 0 (dx): if l'' != 0, straight lines",
      zero(ixd[2] - (vc - wc) * lvv) and zero(ixd[1] - Ac * lvv) and zero(ixd[0] + vc * Ac * lvv))
# C5: MF7's example L^4 = t^4 - x^4: l(v) = (1 - v^4)^(1/4) has l''(0) = 0
lex = (1 - vc**4) ** sp.Rational(1, 4)
check("C5 for L^4 = t^4 - x^4, l''(0) = 0 and l''(1/2) != 0: at rest the Legendre map degenerates",
      zero(sp.diff(lex, vc, 2).subs(vc, 0)) and not zero(sp.diff(lex, vc, 2).subs(vc, sp.Rational(1, 2))))
# C6: a clock not tied to the process: alpha = dt is closed, and iota_X d alpha = 0 for every X
E3c = [tc, xc, sp.Symbol("y_c")]
Xg = [sp.Function(f"Xc{i}")(*E3c) for i in range(3)]
Wa = W([1, 0, 0], E3c)
check("C6 a closed clock not tied to the process: iota_X d alpha = 0 for every X (no dynamics)",
      all(zero(sum(Xg[i] * Wa[i, j] for i in range(3))) for j in range(3)))

# C7: the Hessian of L at (1, v) is l''(v) times a fixed rank-one matrix whose null vector is X,
# so l''(v) != 0 exactly when MF7's curvature kappa = -Hess L on ker alpha is nonzero
HL = sp.Matrix(2, 2, lambda i, j: sp.diff(Lc, [tc, xc][i], [tc, xc][j])).subs({tc: 1, xc: vc})
check("C7 Hess L at (1, v) = l''(v) [[v^2, -v], [-v, 1]], with null vector X = (1, v)",
      all(zero(e) for e in HL - lvv * sp.Matrix([[vc**2, -vc], [-vc, 1]])))
# C8: Galilean limit. With l(0) = 1, l'(0) = 0 and kappa = -l''(0) (MF7 part 2), the Lagrangian
# -m c^2 l(v) is -m c^2 + (1/2) m c^2 kappa v^2 + ...; with kappa = h/c^2 (MF7 part 5) the kinetic
# term is (1/2) m h v^2, the scalar product of Souriau's 12.40.
cc, hc = sp.symbols("c_c h_c", positive=True)
l0 = 1 - hc / (2 * cc**2) * vc**2 + sp.Symbol("k4") * vc**4      # l(0) = 1, l'(0) = 0, kappa = h/c^2
ser = sp.series(-mc * cc**2 * l0, vc, 0, 3).removeO()
check("C8 -m c^2 l(v) = -m c^2 + (1/2) m h v^2 + O(v^4) when kappa = -l''(0) = h/c^2",
      zero(ser - (-mc * cc**2 + mc * hc * vc**2 / 2)) and zero(-sp.diff(l0, vc, 2).subs(vc, 0) - hc / cc**2))

print("sympy", sp.__version__); print("CHECKS", COUNT); print("FAILURES", FAILED)
