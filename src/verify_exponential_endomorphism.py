"""Exact checks (SymPy) for supplement/exponential_endomorphism.md (prefix EE).

The paper: J. Cislo, Z. Oziewicz and W. S. Page, "Exponential of endomorphism with minimal
polynomial", Chapter 5 of *Scientific Legacy of Professor Zbigniew Oziewicz* (World Scientific,
2023), doi:10.1142/9789811271151_0005. Equation numbers below are those of the printed chapter (proofs of 15 May 2023);
its mathematics is identical to the LaTeX source CisloOziewiczPage2022R3.tex (14 July 2022).

Method. The coefficients g_i of exp X = sum_i g_i X^i depend only on the roots r_j of the
minimal polynomial m_X and on the values e^{r_j}. So most checks treat E_j = e^{r_j} (and
F_j = e^{-r_j}) as independent symbols: an identity that holds with E_j free holds for every
ring of scalars in which the formulas make sense. The reference is Hermite interpolation: the
unique polynomial p of degree < n with p^(k)(r_j) = e^{r_j} for k below the multiplicity of r_j
(Lagrange interpolation when the roots are distinct). Then p(X) = exp X (EE1).

Part A  general result, the companion matrix and the ODE (paper §§1-2)
Part B  degree 2 (§3)            Part C  degree 3 (§4)
Part D  degree 4, distinct roots, (x^2 - r1^2)(x^2 - r2^2), Hanson's decomposition (§§5-6)
Part E  multiple roots (§§4, 7, 8)
Part F  isometry, the bivector, the Lorentz factor (§§9-10)
Part G  the inverse and the quadratic relations (Oziewicz's question of 30 June 2016)
Part H  confluent limits (Oziewicz against Lounesto, September 2014)

Run:  PYTHONPATH=src python3 -u src/verify_exponential_endomorphism.py      (about a minute)
"""
import itertools
import sympy as sp

COUNT, FAILED = 0, []


def check(name, ok):
    global COUNT
    COUNT += 1
    print(("  ok    " if ok else "  FAIL  ") + name, flush=True)
    if not ok:
        FAILED.append(name)


def zero(e):
    return sp.cancel(sp.together(sp.expand(e))) == 0


x, t = sp.symbols("x t")


def hermite(roots, vals):
    """Coefficients [g_0..g_{n-1}] of the p with p^(k)(r) = vals[r] for k < multiplicity of r.

    roots: list with repetitions; vals: dict root -> value (all derivatives of exp equal it)."""
    n = len(roots)
    g = sp.symbols(f"c0:{n}")
    p = sum(g[i] * x**i for i in range(n))
    eqs, seen = [], {}
    for r in roots:
        k = seen.get(r, 0)
        seen[r] = k + 1
        eqs.append(sp.diff(p, x, k).subs(x, r) - vals[r])
    sol = sp.solve(eqs, g, dict=True)[0]
    return [sp.cancel(sol[c]) for c in g]


def reduce_mod(poly, m):
    return sp.Poly(sp.rem(sp.expand(poly), sp.expand(m), x), x)


def coeffs_low(poly, n):
    P = sp.Poly(sp.expand(poly), x)
    return [P.coeff_monomial(x**i) for i in range(n)]


def esym(vals, k):
    if k == 0:
        return sp.Integer(1)
    return sum(sp.Mul(*c) for c in itertools.combinations(vals, k))


# ============================================================================ Part A
print("A. general result, companion matrix, ODE")
for n in range(2, 7):
    r = sp.symbols(f"r1:{n + 1}")
    E = sp.symbols(f"E1:{n + 1}")
    # the paper's Main Result (10)-(11): g_i = (-1)^{i+n+1} sum_j e^{r_j} f_ij / prod_{m!=j}(r_j - r_m)
    gp = []
    for i in range(n):
        s = 0
        for j in range(n):
            others = [r[m] for m in range(n) if m != j]
            den = sp.Mul(*[r[j] - o for o in others])
            s += E[j] * esym(others, n - i - 1) / den
        gp.append((-1) ** (i + n + 1) * s)
    p = sum(gp[i] * x**i for i in range(n))
    check(f"A1 n={n}: Main Result (10)-(11) is Lagrange interpolation, p(r_j) = e^(r_j) for all j",
          all(zero(p.subs(x, r[j]) - E[j]) for j in range(n)))

# companion matrix U(k) of (7) has characteristic polynomial m, n = 4, symbolic k
n = 4
k = sp.symbols("k0:4")
U = sp.zeros(n, n)
for i in range(1, n):
    U[i, i - 1] = 1
for i in range(n):
    U[i, n - 1] = k[i]
m4 = x**4 - k[3] * x**3 - k[2] * x**2 - k[1] * x - k[0]
check("A2 charpoly of U(k) (7) is x^4 - k3 x^3 - k2 x^2 - k1 x - k0",
      zero(U.charpoly(x).as_expr() - m4))

# ODE (14): g_0' = k_0 g_{n-1}, g_i' = g_{i-1} + k_i g_{n-1}, with g_i(t) for exp(tX)
for n in (3, 4):
    r = sp.symbols(f"r1:{n + 1}")
    vals = {r[j]: sp.exp(t * r[j]) for j in range(n)}
    # exp(tX): roots of X are r_j, exp(tX) = sum g_i(t) X^i with p(r_j) = e^{t r_j}
    gt = hermite(list(r), vals)
    mpoly = sp.expand(sp.Mul(*[x - rr for rr in r]))
    kk = [-sp.Poly(mpoly, x).coeff_monomial(x**i) for i in range(n)]
    ok = zero(sp.diff(gt[0], t) - kk[0] * gt[n - 1])
    ok = ok and all(zero(sp.diff(gt[i], t) - gt[i - 1] - kk[i] * gt[n - 1]) for i in range(1, n))
    check(f"A3 n={n}: g(t) solves the ODE (14)-(15) g' = U(k) g", ok)
    check(f"A4 n={n}: g(0) = (1, 0, ..., 0), the c of (15)",
          all(zero(gt[i].subs(t, 0) - (1 if i == 0 else 0)) for i in range(n)))
    # Corollary (19): m_X(d/dt) g_i = 0
    ok = True
    for i in range(n):
        f = gt[i]
        for rr in r:
            f = sp.diff(f, t) - rr * f
        ok = ok and zero(f)
    check(f"A5 n={n}: (d/dt - r_1)...(d/dt - r_n) g_i = 0 (Corollary, (19)-(20))", ok)

# exp(U) c with a concrete rational companion matrix (roots 1, 2, 3): first column of exp(U)
Uc = sp.Matrix([[0, 0, 6], [1, 0, -11], [0, 1, 6]])          # m = (x-1)(x-2)(x-3) = x^3-6x^2+11x-6
gc = hermite([1, 2, 3], {1: sp.E, 2: sp.E**2, 3: sp.E**3})
check("A6 g = exp(U(k)) c, exact for m = (x-1)(x-2)(x-3), (16)",
      all(zero(sp.simplify(Uc.exp()[i, 0] - gc[i])) for i in range(3)))

# Observation 2.1, (9): the degree of m_{exp X} can drop. Two counterexamples, exact.
J = sp.Matrix([[0, -1], [1, 0]])
X2 = sp.pi * J                                               # roots +- i pi
eX2 = sp.simplify(X2.exp())
check("A7 X = pi J (roots +-i pi): exp X = -id, so m_{exp X} = x + 1 has degree 1, not 2",
      eX2 == -sp.eye(2))
X4 = sp.diag(sp.pi * J, 2 * sp.pi * J)                        # SO(4), angles pi and 2 pi
eX4 = sp.simplify(X4.exp())
check("A8 SO(4) angles pi, 2pi: exp X = diag(-1,-1,1,1), m_{exp X} = x^2 - 1 has degree 2, not 4",
      eX4 == sp.diag(-1, -1, 1, 1) and (eX4**2 - sp.eye(4)) == sp.zeros(4))
check("A9 ... while m_X = (x^2 + pi^2)(x^2 + 4 pi^2) has degree 4 (X^2 + pi^2 != 0 != X^2 + 4pi^2)",
      (X4**2 + sp.pi**2 * sp.eye(4)) != sp.zeros(4) and (X4**2 + 4 * sp.pi**2 * sp.eye(4)) != sp.zeros(4)
      and sp.simplify((X4**2 + sp.pi**2 * sp.eye(4)) * (X4**2 + 4 * sp.pi**2 * sp.eye(4))) == sp.zeros(4))
# Jordan block: exp keeps the block size (exp' = exp != 0)
a = sp.Symbol("a")
Jb = sp.Matrix([[a, 1, 0], [0, a, 1], [0, 0, a]])
N = Jb.exp() - sp.exp(a) * sp.eye(3)
check("A10 Jordan block J(a,3): exp J - e^a has nilpotency index 3, m_{exp J} = (x - e^a)^3",
      sp.simplify(N**2) != sp.zeros(3) and sp.simplify(N**3) == sp.zeros(3))
# Corollary of §2: {v, vX, ..., vX^{n-1}} need not span E. Lorentz boost generator in 1+3:
gL = sp.diag(1, -1, -1, -1)
B01 = sp.zeros(4)
B01[0, 1], B01[1, 0] = 1, -1                                   # bivector e0 ^ e1
Xb = B01 * gL
check("A11 boost generator X = (e0^e1) o g in dim 4: X^3 = X, so deg m_X = 3 < 4 = dim E",
      Xb**3 == Xb and Xb**2 != Xb and Xb**2 != sp.eye(4) and Xb != sp.zeros(4)
      and sp.Matrix.hstack(sp.eye(4).reshape(16, 1), Xb.reshape(16, 1), (Xb**2).reshape(16, 1)).rank() == 3)

# ============================================================================ Part B
print("B. degree 2")
r1, r2 = sp.symbols("r1 r2")
g0t = -(r2 * sp.exp(t * r1) - r1 * sp.exp(t * r2)) / (r1 - r2)        # (27)
g1t = (sp.exp(t * r1) - sp.exp(t * r2)) / (t * (r1 - r2))
check("B1 (26)-(27): g0(t) + g1(t) t r_j = e^(t r_j), j = 1, 2",
      all(zero(sp.simplify(g0t + g1t * t * rr - sp.exp(t * rr))) for rr in (r1, r2)))
m = lambda f: f.subs(t, -t)
id_coeff = g0t * m(g0t) + t**2 * r1 * r2 * g1t * m(g1t)               # reduce X^2 = (r1+r2) X - r1 r2
X_coeff = t * (g1t * m(g0t) - g0t * m(g1t)) - t**2 * (r1 + r2) * g1t * m(g1t)
check("B2 exp(tX) exp(-tX) = id: identity part is g0(t)g0(-t) + t^2 r1 r2 g1(t)g1(-t) = 1",
      zero(sp.simplify(sp.expand(id_coeff - 1))))
printed = g0t * m(g0t) - t**2 * r1 * r2 * g1t * m(g1t)
check("B3 (28) as printed, with - t^2 r1 r2, fails (value at r1=1, r2=-1, t=1 is cosh^2 1 + sinh^2 1)",
      not zero(sp.simplify(printed.subs({r1: 1, r2: -1, t: 1}) - 1)))
check("B4 (28) second relation g0(-t)g1(t) - g0(t)g1(-t) = t(r1+r2) g1(t)g1(-t) holds",
      zero(sp.simplify(sp.expand(X_coeff))))
r = sp.Symbol("r")
check("B5 Example 3.1: exp X = cosh r + (sinh r / r) X for m = x^2 - r^2; g0^2 - (r g1)^2 = 1",
      all(zero(sp.simplify(sp.cosh(r) + sp.sinh(r) / r * s - sp.exp(s))) for s in (r, -r))
      and zero(sp.simplify(sp.cosh(r)**2 - sp.sinh(r)**2 - 1)))

# ============================================================================ Part C
print("C. degree 3")
r1, r2, r3 = sp.symbols("r1 r2 r3")
E1, E2, E3 = sp.symbols("E1 E2 E3")
ref = hermite([r1, r2, r3], {r1: E1, r2: E2, r3: E3})
d1 = (r1 - r2) * (r1 - r3); d2 = (r2 - r1) * (r2 - r3); d3 = (r3 - r1) * (r3 - r2)
g0 = r2 * r3 * E1 / d1 + r1 * r3 * E2 / d2 + r1 * r2 * E3 / d3
g1 = -((r2 + r3) * E1 / d1 + (r1 + r3) * E2 / d2 + (r1 + r2) * E3 / d3)
g2 = E1 / d1 + E2 / d2 + E3 / d3
check("C1 (34) and the unnumbered display after it: g0, g1, g2 for three distinct roots", all(zero(a - b) for a, b in zip((g0, g1, g2), ref)))
mm = x**3 - (r1 + r2 + r3) * x**2 + (r1 * r2 + r2 * r3 + r3 * r1) * x - r1 * r2 * r3
check("C2 (32)-(33): k2 = r1+r2+r3, -k1 = r1r2+r2r3+r3r1, k0 = r1r2r3",
      zero(sp.expand((x - r1) * (x - r2) * (x - r3)) - mm))
# Example 4.1: m = x^3 - r^2 x
E, F = sp.symbols("E F")                  # e^r, e^-r
ch, sh = (E + F) / 2, (E - F) / 2
ref = hermite([0, r, -r], {0: 1, r: E, -r: F})
check("C3 (37): exp X = id + (sinh r/r) X + ((cosh r - 1)/r^2) X^2 for m = x^3 - r^2 x",
      all(zero(a - b) for a, b in zip(ref, (1, sh / r, (ch - 1) / r**2))))
G0, G1, G2 = 1, sh / r, (ch - 1) / r**2
EF = {F: 1 / E}
check("C4 (35)-(36): g0^2 = 1 and g1^2 = 2 g0 g2 + r^2 g2^2",
      zero((G1**2 - 2 * G0 * G2 - r**2 * G2**2).subs(EF)))
check("C5 (38): m_{exp X} = x^3 - (1 + 2 cosh r)(x^2 - x) - 1",
      zero(sp.expand((x - 1) * (x - E) * (x - F) - (x**3 - (1 + 2 * ch) * (x**2 - x) - 1)).subs(EF)))
# Observation 4.1 (39)-(41) in the diagonal model X = diag(0, r, -r)
Xd = sp.diag(0, r, -r)
Xbar = (sh / r) * Xd
gam = ch
lhs = sp.eye(3) + Xbar + Xbar**2 / (1 + gam)
check("C6 (39): Xbar^3 = (sinh r)^2 Xbar", all(zero(e) for e in (Xbar**3 - sh**2 * Xbar).subs(EF)))
check("C7 (41): exp X = id + Xbar + Xbar^2 / (1 + gamma)",
      all(zero(e) for e in (lhs - sp.diag(1, E, F)).subs(EF)))
check("C8 (40): gamma +- sqrt(gamma^2 - 1) = e^{+-r} (gamma^2 - 1 = sinh^2 r)",
      zero((gam**2 - 1 - sh**2).subs(EF)) and zero((gam + sh - E).subs(EF)))
# Problem 4.1: m = (x - r1)(x - r2)^2
ref = hermite([r1, r2, r2], {r1: E1, r2: E2})
g0 = r2**2 * E1 / (r1 - r2)**2 + (r1 * (r2 - 1) / (r2 - r1) - r1 * r2 / (r2 - r1)**2) * E2
g1 = -(2 * r2 * E1 / (r1 - r2)**2 + ((r1 + r2) / (r2 - r1) - 2 * r2 / (r2 - r1)**2) * E2)
g2 = E1 / (r1 - r2)**2 + (1 / (r2 - r1) - 1 / (r2 - r1)**2) * E2
check("C9 (42)-(43) multiple root (x-r1)(x-r2)^2: g0", zero(g0 - ref[0]))
check("C10 ... g1", zero(g1 - ref[1]))
check("C11 ... g2", zero(g2 - ref[2]))

# ============================================================================ Part D
print("D. degree 4")
r = sp.symbols("r1:5")
Es = sp.symbols("E1:5")
ref = hermite(list(r), dict(zip(r, Es)))
dd = [sp.Mul(*[r[j] - r[mm_] for mm_ in range(4) if mm_ != j]) for j in range(4)]
o = lambda j: [r[mm_] for mm_ in range(4) if mm_ != j]
g0 = -sum(sp.Mul(*o(j)) * Es[j] / dd[j] for j in range(4))
g1 = sum(esym(o(j), 2) * Es[j] / dd[j] for j in range(4))
g2 = -sum(esym(o(j), 1) * Es[j] / dd[j] for j in range(4))
g3 = sum(Es[j] / dd[j] for j in range(4))
check("D1 (47)-(50): g0..g3 for four distinct roots", all(zero(a - b) for a, b in zip((g0, g1, g2, g3), ref)))
mp = sp.expand(sp.Mul(*[x - rr for rr in r]))
check("D2 (44)-(45): k3 = e1, k2 = -e2, k1 = e3, k0 = -e4 (sums over unordered pairs and triples)",
      zero(mp - (x**4 - esym(r, 1) * x**3 + esym(r, 2) * x**2 - esym(r, 3) * x + esym(r, 4))))

r1, r2 = sp.symbols("r1 r2")
E1, F1, E2, F2 = sp.symbols("E1 F1 E2 F2")
EF = {F1: 1 / E1, F2: 1 / E2}
ch1, sh1, ch2, sh2 = (E1 + F1) / 2, (E1 - F1) / 2, (E2 + F2) / 2, (E2 - F2) / 2
k0, k2 = -(r1 * r2)**2, r1**2 + r2**2
m_rr = x**4 - k2 * x**2 - k0
check("D3 (51)-(52): (x^2-r1^2)(x^2-r2^2) = x^4 - k2 x^2 - k0, k2 = r1^2+r2^2, k0 = -(r1 r2)^2",
      zero(sp.expand((x**2 - r1**2) * (x**2 - r2**2)) - m_rr))
check("D4 (53)-(54): (r1^2 - r2^2)^2 = k2^2 + 4 k0", zero((r1**2 - r2**2)**2 - (k2**2 + 4 * k0)))
ref = hermite([r1, -r1, r2, -r2], {r1: E1, -r1: F1, r2: E2, -r2: F2})
D = r1**2 - r2**2
mainA = [-(r2**2 * ch1 - r1**2 * ch2) / D, (-r2**2 * sh1 / r1 + r1**2 * sh2 / r2) / D,
         (ch1 - ch2) / D, (sh1 / r1 - sh2 / r2) / D]
check("D5 (57): g0..g3 for (x^2 - r1^2)(x^2 - r2^2)", all(zero(a - b) for a, b in zip(mainA, ref)))
# quadratic relations (56): coefficients of P(x)P(-x) - 1 reduced mod m
gs = sp.symbols("g0:4")
P = sum(gs[i] * x**i for i in range(4))
R = reduce_mod(P * P.subs(x, -x) - 1, m_rr)
rel0 = gs[0]**2 + k0 * (gs[2]**2 - 2 * gs[1] * gs[3] - k2 * gs[3]**2) - 1
rel2 = 2 * gs[0] * gs[2] - gs[1]**2 + k2 * (gs[2]**2 - 2 * gs[1] * gs[3]) - (k2**2 + k0) * gs[3]**2
check("D6 (56): P(x)P(-x) - 1 mod m = rel0 + rel2 x^2, the two lines of (56) (odd coefficients vanish identically)",
      zero(R.coeff_monomial(1) - rel0) and zero(R.coeff_monomial(x**2) - rel2)
      and zero(R.coeff_monomial(x)) and zero(R.coeff_monomial(x**3)))
sub = dict(zip(gs, mainA))
check("D7 (57) satisfies (56)", zero(rel0.subs(sub).subs(EF)) and zero(rel2.subs(sub).subs(EF)))
# Hanson's decomposition, Definition 6.1 (59) and Problem 6.1 (60), as polynomials in x modulo m
Y1 = (x**3 - r2**2 * x) / (r1**2 - r2**2)
Y2 = (x**3 - r1**2 * x) / (r2**2 - r1**2)
check("D8 (60)(a): X = Y1 + Y2 and Y1 Y2 = 0 mod m",
      zero(Y1 + Y2 - x) and reduce_mod(sp.together(Y1 * Y2) * (r1**2 - r2**2)**2, m_rr).is_zero)
check("D9 (60)(b): Y1^3 = r1^2 Y1 and Y2^3 = r2^2 Y2 mod m",
      reduce_mod((Y1**3 - r1**2 * Y1) * (r1**2 - r2**2)**3, m_rr).is_zero
      and reduce_mod((Y2**3 - r2**2 * Y2) * (r1**2 - r2**2)**3, m_rr).is_zero)
# Diagonal model X = diag(r1, -r1, r2, -r2): polynomials in X act by values at the roots
Xd = sp.diag(r1, -r1, r2, -r2)
Yd1, Yd2 = sp.diag(r1, -r1, 0, 0), sp.diag(0, 0, r2, -r2)
check("D10 Y_i in the diagonal model are the projections of X on the planes of r1 and r2",
      all(zero(e) for e in (Y1.subs(x, r1) - r1, Y1.subs(x, -r1) + r1, Y1.subs(x, r2), Y1.subs(x, -r2))))
eX = sp.diag(E1, F1, E2, F2)
Yb1, Yb2 = (sh1 / r1) * Yd1, (sh2 / r2) * Yd2
rhs = sp.eye(4) + Yb1 + Yb2 + Yb1**2 / (1 + ch1) + Yb2**2 / (1 + ch2)
check("D11 (62): exp X = id + Ybar1 + Ybar2 + Ybar1^2/(1+gamma1) + Ybar2^2/(1+gamma2)",
      all(zero(e) for e in (rhs - eX).subs(EF)))
expY1 = sp.eye(4) + (sh1 / r1) * Yd1 + (ch1 - 1) / r1**2 * Yd1**2
check("D12 (63): exp Y1 = id + (sinh r1/r1) Y1 + ((cosh r1 - 1)/r1^2) Y1^2",
      all(zero(e) for e in (expY1 - sp.diag(E1, F1, 1, 1)).subs(EF)))
# Problem 6.2, (64) (answer): the minimal polynomial of Xbar = sum (sinh r_i / r_i) Y_i
Xbar = sp.diag(sh1, -sh1, sh2, -sh2)
check("D13 Problem 6.2: Xbar = sum (sinh r_i/r_i) Y_i has roots +-sinh r1, +-sinh r2",
      all(zero(e) for e in ((sh1 / r1) * Yd1 + (sh2 / r2) * Yd2 - Xbar).subs(EF)))
# Xbar = a X + b X^3 with
aa = (r1**2 * sh2 / r2 - r2**2 * sh1 / r1) / (r1**2 - r2**2)
bb = (sh1 / r1 - sh2 / r2) / (r1**2 - r2**2)
check("D14 Xbar = a X + b X^3, a = (r1^2 sinh r2/r2 - r2^2 sinh r1/r1)/(r1^2-r2^2), "
      "b = (sinh r1/r1 - sinh r2/r2)/(r1^2-r2^2): a = g1 and b = g3 of (57)",
      all(zero(e) for e in (aa * Xd + bb * Xd**3 - Xbar).subs(EF))
      and zero((aa - mainA[1]).subs(EF)) and zero((bb - mainA[3]).subs(EF)))
check("D15 ... so exp X = g0 + g2 X^2 + Xbar: the odd part of exp X is Xbar",
      all(zero(e) for e in (mainA[0] * sp.eye(4) + mainA[2] * Xd**2 + Xbar - eX).subs(EF)))
check("D19 ... that is, Xbar = sinh X = (exp X - exp(-X))/2, and g0 + g2 X^2 = cosh X",
      all(zero(e) for e in (Xbar - (eX - sp.diag(F1, E1, F2, E2)) / 2).subs(EF))
      and all(zero(e) for e in (mainA[0] * sp.eye(4) + mainA[2] * Xd**2 - (eX + sp.diag(F1, E1, F2, E2)) / 2).subs(EF)))
# Problem 6.3, (65): sinh r1/r1 = sinh r2/r2 gives g3 = 0 and g1 = s
s = sp.Symbol("s")
g1s = (-r2**2 * s + r1**2 * s) / D
check("D16 Problem 6.3: if sinh r1/r1 = sinh r2/r2 = s then g3 = 0 and g1 = s", zero(g1s - s))
Xe = sp.diag(sp.pi * J, 2 * sp.pi * J)
g0e = (-sp.pi**2 * 1 - (-4 * sp.pi**2) * (-1)) / (-sp.pi**2 + 4 * sp.pi**2)
g2e = (-1 - 1) / (-sp.pi**2 + 4 * sp.pi**2)
check("D17 ... realised by SO(4) angles pi, 2 pi (s = 0): exp X = -(5/3) id - (2/(3 pi^2)) X^2",
      g0e == sp.Rational(-5, 3) and sp.simplify(g0e * sp.eye(4) + g2e * Xe**2 - Xe.exp()) == sp.zeros(4))
# and impossible for a Lorentz generator: roots a and i beta
aR, bR = sp.symbols("a beta", positive=True)
check("D18 ... impossible for Lorentz (r1 = a, r2 = i beta, real): sinh a/a > 1 > sin beta/beta "
      "(series: sinh a/a - 1 and 1 - sin b/b have positive leading terms a^2/6, b^2/6)",
      sp.series(sp.sinh(aR) / aR - 1, aR, 0, 4).removeO() == aR**2 / 6
      and sp.series(1 - sp.sin(bR) / bR, bR, 0, 4).removeO() == bR**2 / 6)

# ============================================================================ Part E
print("E. multiple roots")
r1, r2, r3 = sp.symbols("r1 r2 r3")
E1, E2, E3 = sp.symbols("E1 E2 E3")
ref = hermite([r1, r2, r3, r3], {r1: E1, r2: E2, r3: E3})
a1, a2 = (r1 - r2) * (r1 - r3)**2, (r2 - r1) * (r2 - r3)**2
b1, b2 = (r3 - r1) * (r3 - r2), (r3 - r1)**2 * (r3 - r2)**2
g0 = -(r2 * r3**2 * E1 / a1 + r1 * r3**2 * E2 / a2
       + (r1 * r2 * (r3 - 1) / b1 - r1 * r2 * r3 * (2 * r3 - r1 - r2) / b2) * E3)
g1 = (r3 * (2 * r2 + r3) * E1 / a1 + r3 * (2 * r1 + r3) * E2 / a2
      + ((r1 * r2 + r2 * r3 + r3 * r1) / b1
         - (3 * r3**2 * (r1 + r2) - 2 * r3 * (r1**2 + r1 * r2 + r2**2)) / b2) * E3)
g2 = -((r2 + 2 * r3) * E1 / a1 + (r1 + 2 * r3) * E2 / a2
       + ((r1 + r2 + r3) / b1 - (3 * r3**2 - (r1**2 + r1 * r2 + r2**2)) / b2) * E3)
g3 = E1 / a1 + E2 / a2 + (1 / b1 - (2 * r3 - r1 - r2) / b2) * E3
for i, (a_, b_) in enumerate(zip((g0, g1, g2, g3), ref)):
    check(f"E1.{i} (67)-(70) (x-r1)(x-r2)(x-r3)^2: g{i}", zero(a_ - b_))
# Solution 7.1 "Verification", (71)-(72): m = x^2 (x^2 - r^2)
r = sp.Symbol("r")
E, F = sp.symbols("E F")
ver = [1, 1, -1 / r**2 + (E + F) / (2 * r**2), -1 / r**2 + (E - F) / (2 * r**3)]
ref = hermite([0, 0, r, -r], {0: 1, r: E, -r: F})
check("E2 (71)-(72): exp X for m = x^2 (x^2 - r^2)", all(zero(a_ - b_) for a_, b_ in zip(ver, ref)))
sub = {r1: r, r2: -r, r3: 0, E1: E, E2: F, E3: 1}
check("E3 ... equals (67)-(70) at r3 = 0, r1 = -r2 = r", all(zero(a_.subs(sub) - b_) for a_, b_ in zip((g0, g1, g2, g3), ver)))
# limit r2 -> 0 of (57) gives the same
R1, R2 = sp.symbols("R1 R2")
mA = [-(R2**2 * sp.cosh(R1) - R1**2 * sp.cosh(R2)) / (R1**2 - R2**2),
      (-R2**2 * sp.sinh(R1) / R1 + R1**2 * sp.sinh(R2) / R2) / (R1**2 - R2**2),
      (sp.cosh(R1) - sp.cosh(R2)) / (R1**2 - R2**2), (sp.sinh(R1) / R1 - sp.sinh(R2) / R2) / (R1**2 - R2**2)]
limA = [sp.limit(f, R2, 0) for f in mA]
verh = [1, 1, (sp.cosh(R1) - 1) / R1**2, -(1 / R1**2 - sp.sinh(R1) / R1**3)]
check("E4 (71): the limit r2 -> 0 of (57) gives the same group polynomial",
      all(sp.simplify(a_ - b_) == 0 for a_, b_ in zip(limA, verh)))
# Problem 7.2 double roots, (73)-(76) (x - r1)^2 (x - r2)^2
r1, r2 = sp.symbols("r1 r2")
ref = hermite([r1, r1, r2, r2], {r1: E1, r2: E2})
d, e = r1 - r2, r2 - r1
g0 = -((r2**2 * (r1 - 1) / d**2 - 2 * r2**2 * r1 / d**3) * E1 + (r1**2 * (r2 - 1) / e**2 - 2 * r1**2 * r2 / e**3) * E2)
g1 = ((r2**2 + 2 * r1 * r2) / d**2 - 6 * r1 * r2 / d**3) * E1 + ((r1**2 + 2 * r1 * r2) / e**2 - 6 * r1 * r2 / e**3) * E2
g2 = -(((r1 + 2 * r2) / d**2 - 3 * (r1 + r2) / d**3) * E1 + ((2 * r1 + r2) / e**2 - 3 * (r1 + r2) / e**3) * E2)
g3 = (1 / d**2 - 2 / d**3) * E1 + (1 / e**2 - 2 / e**3) * E2
for i, (a_, b_) in enumerate(zip((g0, g1, g2, g3), ref)):
    check(f"E5.{i} (73)-(76) (x-r1)^2(x-r2)^2: g{i}", zero(a_ - b_))
# Problem 7.3 triple root, (77)-(79), R of (78) (x - r1)(x - r2)^3
ref = hermite([r1, r2, r2, r2], {r1: E1, r2: E2})
Rr = 1 / (2 * (r2 - r1)) - 1 / (r2 - r1)**2 + 1 / (r2 - r1)**3
c3 = (r1 - r2)**3
g0 = -(r2**3 * E1 / c3 - (1 - r2 + r2**2 / 2 + Rr * r2**3) * E2)
g1 = 3 * r2**2 * E1 / c3 + (1 - r2 + Rr * 3 * r2**2) * E2
g2 = -(3 * r2 * E1 / c3 - (sp.Rational(1, 2) - Rr * 3 * r2) * E2)
g3 = E1 / c3 + Rr * E2
check("E6.0 (79) g0 as printed, -(1 - r2 + r2^2/2 + R r2^3) e^r2, fails", not zero(g0 - ref[0]))
g0c = -(r2**3 * E1 / c3 - (1 - r2 + r2**2 / 2 - Rr * r2**3) * E2)
check("E6.0c ... with the sign of R r2^3 changed, -(1 - r2 + r2^2/2 - R r2^3) e^r2, it holds", zero(g0c - ref[0]))
for i, (a_, b_) in enumerate(zip((g1, g2, g3), ref[1:]), start=1):
    check(f"E6.{i} (79) (x-r1)(x-r2)^3: g{i}", zero(a_ - b_))
# parabolic (x - r)^n
r = sp.Symbol("r")
for n in (2, 3, 4):
    ref = hermite([r] * n, {r: E})
    par = coeffs_low(E * sum((x - r)**i / sp.factorial(i) for i in range(n)), n)
    check(f"E7 n={n}: (81) exp X = e^r sum_(i<n) (X - r)^i / i! for m = (x - r)^n", all(zero(a_ - b_) for a_, b_ in zip(par, ref)))
printed = {2: [(1 - r) * E, E],
           3: [(1 - r + r**2 / 2) * E, (1 - r) * E, E / 2],
           4: [(1 - r + r**2 / 2 - r**3 / 6) * E, (1 - r + r**2 / 2) * E, (1 - r) * E / 2, E / 6]}
for n in (2, 3, 4):
    ref = hermite([r] * n, {r: E})
    check(f"E8 n={n}: Problems 8.1-8.3, (82)-(84), as printed", all(zero(a_ - b_) for a_, b_ in zip(printed[n], ref)))

# ============================================================================ Part F
print("F. isometry, bivector, Lorentz factor")
# a small exact Clifford algebra for a diagonal metric: blades as bitmasks
def blade_mul(A, B, q):
    s, a = 1, A >> 1
    while a:
        s *= (-1) ** bin(a & B).count("1")
        a >>= 1
    c, common, i = sp.Integer(s), A & B, 0
    while common:
        if common & 1:
            c *= q[i]
        common >>= 1
        i += 1
    return A ^ B, c


def cmul(u, v, q):
    out = {}
    for A, a in u.items():
        for B, b in v.items():
            C, c = blade_mul(A, B, q)
            out[C] = sp.expand(out.get(C, 0) + c * a * b)
    return {k_: v_ for k_, v_ in out.items() if v_ != 0}


qs = sp.symbols("q0:4")                                      # e_i^2 = q_i, g = diag(q)
bs = {(0, 1): sp.Symbol("b01"), (0, 2): sp.Symbol("b02"), (0, 3): sp.Symbol("b03"),
      (1, 2): sp.Symbol("b12"), (1, 3): sp.Symbol("b13"), (2, 3): sp.Symbol("b23")}
bv = {(1 << i) | (1 << j): v for (i, j), v in bs.items()}   # b = sum_{i<j} b^{ij} e_i e_j
bmat = sp.zeros(4)
for (i, j), v in bs.items():
    bmat[i, j], bmat[j, i] = v, -v
gq = sp.diag(*qs)
Xq = bmat * gq                                               # X = b o g, X^i_k = b^{ij} g_jk
check("F1 X = b o g is g-antisymmetric: X^T g + g X = 0", (Xq.T * gq + gq * Xq).expand() == sp.zeros(4))
check("F2 Corollary 9.1, (87): tr X = tr X^3 = 0", zero(Xq.trace()) and zero((Xq**3).trace()))
cp = Xq.charpoly(x).as_expr()
check("F3 (89), first line: X^4 - (1/2) tr(X^2) X^2 + det X = charpoly, so it annihilates X (Cayley-Hamilton)",
      zero(cp - (x**4 - (Xq**2).trace() / 2 * x**2 + Xq.det())))
check("F4 (89): 2 det X tr(id) = (tr X^2)^2 - 2 tr X^4 with tr(id) = 4",
      zero(8 * Xq.det() - ((Xq**2).trace()**2 - 2 * (Xq**4).trace())))
bb2 = cmul(bv, bv, qs)
b2 = bb2.get(0, 0)                                           # scalar part of b^2
bwb = bb2.get(15, 0)                                         # b ^ b = grade-4 part of b^2
bwb_sq = cmul({15: bwb}, {15: bwb}, qs).get(0, 0)            # (b ^ b)^2, a scalar
check("F5 (93): 2 <b^2>_0 = tr((b o g)^2)", zero(2 * b2 - (Xq**2).trace()))
check("F6 b^2 has grades 0 and 4 only", set(bb2) <= {0, 15})
check("F7 (94) corrected: (b ^ b)^2 = +4 det(b o g)", zero(bwb_sq - 4 * Xq.det()))
check("F8 (94) as printed, (b ^ b)^2 = -4 det(b o g), fails", not zero(bwb_sq + 4 * Xq.det()))
check("F9 (95) corrected: m_{b o g} = x^4 - <b^2>_0 x^2 + (1/4)(b ^ b)^2 (= charpoly)",
      zero(cp - (x**4 - b2 * x**2 + bwb_sq / 4)))
# examples that fix the sign without any convention on the wedge
al, be, aa_ = sp.symbols("alpha beta a", positive=True)
def charpoly_of(bdict, q):
    M = sp.zeros(4)
    for (i, j), v in bdict.items():
        M[i, j], M[j, i] = v, -v
    return (M * sp.diag(*q)).charpoly(x).as_expr()
cpE = charpoly_of({(0, 1): al, (2, 3): be}, (1, 1, 1, 1))
check("F10 Euclidean b = alpha e01 + beta e23: m = (x^2 + alpha^2)(x^2 + beta^2), "
      "constant term + alpha^2 beta^2 = det X > 0", zero(cpE - (x**2 + al**2) * (x**2 + be**2)))
cpL = charpoly_of({(0, 1): aa_, (2, 3): be}, (1, -1, -1, -1))
check("F11 Lorentz b = a e01 + beta e23, g = diag(1,-1,-1,-1): m = (x^2 - a^2)(x^2 + beta^2), "
      "det X = -a^2 beta^2 < 0, sign of det g", zero(cpL - (x**2 - aa_**2) * (x**2 + be**2)))
# Lorentz classes: simple b (b ^ b = 0) and null b
Ms = sp.zeros(4); Ms[0, 1], Ms[1, 0] = aa_, -aa_
Xs = Ms * gL
check("F12 simple boost b = a e01: m = x(x^2 - a^2), X semisimple (kernel of dimension 2)",
      sp.simplify(Xs**3 - aa_**2 * Xs) == sp.zeros(4) and Xs.rank() == 2)
Mn = sp.zeros(4); Mn[0, 2], Mn[2, 0] = 1, -1; Mn[1, 2], Mn[2, 1] = 1, -1     # (e0 + e1) ^ e2, null
Xn = Mn * gL
check("F13 null rotation b = (e0 + e1) ^ e2: X^3 = 0 != X^2, m = x^3 (parabolic, §8)",
      Xn**3 == sp.zeros(4) and Xn**2 != sp.zeros(4))
check("F14 ... exp X = id + X + X^2/2 is a g-isometry", (lambda P: (P.T * gL * P - gL) == sp.zeros(4))(sp.eye(4) + Xn + Xn**2 / 2))
# in dimension 4, x^2 (x^2 - r^2) is never the minimal polynomial of a g-antisymmetric X:
# det = 0 forces rank <= 2 (antisymmetric b has even rank), so 0 is semisimple when r != 0.
check("F15 antisymmetric 4x4 b: det b = Pf(b)^2 (so det X = 0 gives rank b <= 2)",
      zero(bmat.det() - (bs[(0, 1)] * bs[(2, 3)] - bs[(0, 2)] * bs[(1, 3)] + bs[(0, 3)] * bs[(1, 2)])**2))
# Lorentz factor (98): which candidate gives gamma = cosh a?
shA, snB = sp.sinh(aa_), sp.sin(be)
# rescaled bivector bbar has roots +-sinh a, +-i sin beta (sinh(i beta) = i sin beta)
cpbar = charpoly_of({(0, 1): shA, (2, 3): snB}, (1, -1, -1, -1))
check("F16 rescaled bivector bbar (roots +-sinh a, +-i sin beta) is a e01 + beta e23 with "
      "a -> sinh a, beta -> sin beta", zero(sp.expand(cpbar - (x**2 - shA**2) * (x**2 + snB**2))))
bb2_ = shA**2 - snB**2                                       # <bbar^2>_0 (Lorentz, from F5)
wedge_paper = 4 * shA**2 * snB**2                             # (bbar ^ bbar)^2 in the paper's sign
sq = sp.sqrt(sp.factor(bb2_**2 + wedge_paper))
cand2 = 1 + (bb2_ + sq) / 2
cand1 = 1 + sq
check("F17 (98) second candidate 1 + (bbar^2 + sqrt(bbar^4 + (bbar^bbar)^2))/2 = cosh^2 a for the "
      "rescaled bivector", sp.simplify(cand2 - sp.cosh(aa_)**2) == 0)
check("F18 (98) first candidate 1 + sqrt(...) is cosh^2 a + sin^2 beta: wrong unless beta = 0",
      sp.simplify(cand1 - sp.cosh(aa_)**2 - snB**2) == 0)
b2u, wu = aa_**2 - be**2, 4 * aa_**2 * be**2                 # the unrescaled b
cand2u = 1 + (b2u + sp.sqrt(sp.factor(b2u**2 + wu))) / 2
cand1u = 1 + sp.sqrt(sp.factor(b2u**2 + wu))
check("F19 ... and for the unrescaled b the second candidate is 1 + a^2 and the first 1 + a^2 + beta^2, "
      "neither cosh^2 a", sp.simplify(cand2u - 1 - aa_**2) == 0 and sp.simplify(cand1u - 1 - aa_**2 - be**2) == 0)
# Problem 9.1 (part): the Hodge dual *b = b I (grade 2) commutes with b o g, and
# m_{*X}(x) = m_X(i x) in signature (1,3), m_{*X} = m_X in Euclidean signature.
def dual_matrix(bdict, q):
    bb = {(1 << i) | (1 << j): v for (i, j), v in bdict.items()}
    d = cmul(bb, {15: sp.Integer(1)}, q)
    M = sp.zeros(4)
    for (i, j) in itertools.combinations(range(4), 2):
        v = d.get((1 << i) | (1 << j), 0)
        M[i, j], M[j, i] = v, -v
    return M
for qq, name, rot in (((1, -1, -1, -1), "Lorentz", sp.I), ((1, 1, 1, 1), "Euclidean", 1)):
    G = sp.diag(*qq)
    Xb_ = bmat * G
    Xd_ = dual_matrix(bs, qq) * G
    cpX = Xb_.charpoly(x).as_expr()
    check(f"F21 {name}: *X commutes with X and is g-antisymmetric",
          (Xb_ * Xd_ - Xd_ * Xb_).expand() == sp.zeros(4) and (Xd_.T * G + G * Xd_).expand() == sp.zeros(4))
    check(f"F22 {name}: m_(*X)(x) = m_X({'i x' if rot == sp.I else 'x'})",
          zero(Xd_.charpoly(x).as_expr() - cpX.subs(x, rot * x)))
# link problem in the Euclidean plane (104)-(105)
ph = sp.Symbol("phi", real=True)
R = sp.Matrix([[sp.cos(ph), -sp.sin(ph)], [sp.sin(ph), sp.cos(ph)]])
check("F20 (105): exp(phi J) = cosh(i phi) id + (sinh(i phi)/(i phi)) (phi J): r = i phi",
      sp.simplify((sp.cosh(sp.I * ph) * sp.eye(2) + sp.sinh(sp.I * ph) / (sp.I * ph) * ph * J - R).applyfunc(sp.expand_complex)) == sp.zeros(2))

# ============================================================================ Part G
print("G. inverse and quadratic relations")
# Oziewicz 30 June 2016: for (x-r1)(x-r2)(x-r3) there is no quadratic relation like (35).
r1, r2, r3 = sp.symbols("r1 r2 r3")
E1, E2, E3 = sp.symbols("E1 E2 E3")
gp = hermite([r1, r2, r3], {r1: E1, r2: E2, r3: E3})
gm = hermite([-r1, -r2, -r3], {-r1: 1 / E1, -r2: 1 / E2, -r3: 1 / E3})   # exp(Y), Y = -X
m3 = (x - r1) * (x - r2) * (x - r3)
Pp = sum(gp[i] * x**i for i in range(3))
Pm = sum(gm[i] * (-x)**i for i in range(3))                  # exp(-X) = sum g_i(-r) (-X)^i
check("G1 exp(-X) = sum_i g_i(-r1,-r2,-r3) (-X)^i is the inverse: P(x) Pm(x) = 1 mod m",
      all(zero(Pp.subs(x, rr) * Pm.subs(x, rr) - 1) for rr in (r1, r2, r3)))
naive = sum(gp[i] * (-x)**i for i in range(3))              # sum (-1)^i g_i(r) X^i
check("G2 sum (-1)^i g_i(r) X^i, the 'exp(-X)' with the same coefficient functions, is not the inverse",
      not zero(Pp.subs(x, r1) * naive.subs(x, r1) - 1))
check("G3 ... it is when the roots are symmetric, {r} = {-r}: m = x(x^2 - r^2)",
      all(zero((Pp * naive).subs({r2: r1 * 0, r3: -r1, E2: 1, E3: 1 / E1}).subs(x, v) - 1) for v in (0, r1, -r1)))
# number of relations: if m(-x) = +-m(x), P(x)P(-x) - 1 mod m is even: ceil(n/2) relations
ok = True
for n in range(2, 7):
    rr = sp.symbols(f"s1:{n // 2 + 1}")
    mpol = sp.Mul(*[x**2 - v**2 for v in rr]) * (x if n % 2 else 1)
    gg = sp.symbols(f"h0:{n}")
    PP = sum(gg[i] * x**i for i in range(n))
    Rm = reduce_mod(PP * PP.subs(x, -x) - 1, mpol)
    odd = [Rm.coeff_monomial(x**i) for i in range(1, n, 2)]
    ok = ok and all(zero(c) for c in odd)
check("G4 n = 2..6, m(-x) = +-m(x): the odd coefficients of P(x)P(-x) - 1 mod m vanish, "
      "leaving ceil(n/2) quadratic relations", ok)
# the relations (56) hold on the whole 2-torus exp(s Y1 + t Y2), not only on exp(tX)
r1, r2, s_, t_ = sp.symbols("r1 r2 s t")
vals = {r1: sp.exp(s_ * r1), -r1: sp.exp(-s_ * r1), r2: sp.exp(t_ * r2), -r2: sp.exp(-t_ * r2)}
gT = hermite([r1, -r1, r2, -r2], vals)
k0, k2 = -(r1 * r2)**2, r1**2 + r2**2
rel0 = gT[0]**2 + k0 * (gT[2]**2 - 2 * gT[1] * gT[3] - k2 * gT[3]**2) - 1
rel2 = 2 * gT[0] * gT[2] - gT[1]**2 + k2 * (gT[2]**2 - 2 * gT[1] * gT[3]) - (k2**2 + k0) * gT[3]**2
check("G5 (56) holds for exp(s Y1 + t Y2) with s, t independent: they cut out the group "
      "{P(X) : P(-X) P(X) = 1}, of dimension 2, not the curve exp(tX)",
      sp.simplify(rel0.rewrite(sp.exp)) == 0 and sp.simplify(rel2.rewrite(sp.exp)) == 0)
# P(X) is a g-isometry iff P(-X) P(X) = id, checked on a Lorentz generator
a_, b_ = sp.symbols("a beta", positive=True)
Mg = sp.zeros(4); Mg[0, 1], Mg[1, 0] = a_, -a_; Mg[2, 3], Mg[3, 2] = b_, -b_
Xg = Mg * gL
check("G6 Lorentz X = (a e01 + beta e23) o g: X^T g = -g X, so P(X)^T g P(X) = g P(-X) P(X)",
      (Xg.T * gL + gL * Xg) == sp.zeros(4) and ((Xg**3).T * gL + gL * Xg**3) == sp.zeros(4))

# ============================================================================ Part H
print("H. confluent limits")
r1, r2 = sp.symbols("r1 r2")
q = sp.Symbol("q")
mAq = [f.subs({R1: r1, R2: r1 + q}) for f in mA]
lim = [sp.simplify(sp.limit(f, q, 0)) for f in mAq]
ref = hermite([r1, -r1, r1, -r1], {r1: sp.exp(r1), -r1: sp.exp(-r1)})
check("H1 the limit r2 -> r1 of (57) exists and is the Hermite polynomial of (x^2 - r1^2)^2",
      all(sp.simplify((a_ - b_).rewrite(sp.exp)) == 0 for a_, b_ in zip(lim, ref)))
r = sp.Symbol("r")
Xi = sp.diag(r, -r, r, -r)                                   # isoclinic: X^2 = r^2 id, m = x^2 - r^2
limr = [f.subs(r1, r) for f in lim]
check("H2 for a semisimple X with X^2 = r^2 (isoclinic, Lounesto's limit) the limit polynomial "
      "still gives exp X", all(sp.simplify(e.rewrite(sp.exp)) == 0
                               for e in sum((limr[i] * Xi**i for i in range(4)), sp.zeros(4)) - Xi.exp()))
check("H3 ... but its coefficients are not unique there: exp X = cosh r + (sinh r / r) X as well",
      sp.simplify(sp.cosh(r) * sp.eye(4) + sp.sinh(r) / r * Xi - Xi.exp()) == sp.zeros(4))
Xj = sp.Matrix([[r, 1, 0, 0], [0, r, 0, 0], [0, 0, -r, 1], [0, 0, 0, -r]])
check("H4 for a non-semisimple X with m = (x^2 - r^2)^2 (Oziewicz's case) the limit polynomial is "
      "the only one and gives exp X", all(sp.simplify(e.rewrite(sp.exp)) == 0
                                          for e in sum((limr[i] * Xj**i for i in range(4)), sp.zeros(4)) - Xj.exp()))

print("sympy", sp.__version__)
print("CHECKS", COUNT)
print("FAILURES", FAILED)
