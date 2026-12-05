"""Exact checks (SymPy) for supplement/souriau.md (prefix SO).

Part A (SO3): Souriau's relativistic barycentre, the line where the angular momentum M_X about X
satisfies M_X . P = 0 (his 14.6-14.7, 14.59), is the CS1 centre of the clock g(P, .), for two
free particles in Minkowski space (signature + - - - as in Souriau).
Part B (SO4): Souriau's 15.57-15.59. Two particles in one dimension with the Lagrange form
sigma = sum_j (m_j dv_j - F_j dt_j) ^ (dr_j - v_j dt_j): on the synchronous evolution space a
two-body potential satisfies d sigma = 0; on the asynchronous one (a time t_j for each
particle) d sigma = 0 forces F_j to depend on (t_j, r_j) only.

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
print("sympy", sp.__version__); print("CHECKS", COUNT); print("FAILURES", FAILED)
