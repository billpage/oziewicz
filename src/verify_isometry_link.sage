# Checks for IT13 of supplement/isometry_trivector.md: the link problem L V = W' for
# the isometries of Oziewicz and Page, "Isometry from Trivector" (draft, 2010, not
# committed). The link criterion itself is proved in Lean (L_link, L_link_iff,
# L_link_first in lean/Oziewicz/IsometryMultivector.lean); this script checks examples
# and the statements about n = 2 and n = 3 that the Lean file does not cover.
#
# Run: sage verify_isometry_link.sage   (SageMath 10.10; CI cannot run Sage)
# Judged by the two last lines, CHECKS n and FAILURES [...].
#
# L Y = Y - 2 X M^{-1} X^T g Y with X the matrix whose columns are X_1..X_n,
# G = X^T g X, M = G + c, c skew. Link recipe (IT13): X_1 = u = V - W',
# c_{j1} = s . X_j with s = V + W', the other entries of c free.
#
# Part A: random rational metrics and vectors on Q^5, n = 2, 3, 4, free entries of c
#         symbolic, with det(M) L as a polynomial matrix (exact at those points).
# Part B: n = 2 against the boost-link of Oziewicz's "Concepts" (bodies_first.md,
#         RV3), and the coplanar link as the binary boost R_{W'} R_s.
# Part C: n = 3 in 1+3 dimensions, W = span(V, W', z), the one-parameter family, at
#         gamma = 5/3; Part D the same with the rapidity symbolic (k = e^rho).

import time
from sage.version import version

NCHECKS, FAILS = 0, []

def chk(lbl, f, want=True):
    global NCHECKS
    NCHECKS += 1
    try:
        ok = bool(f()) == want
    except Exception as ex:
        FAILS.append(lbl + " (error: %s)" % ex)
        return
    if not ok:
        FAILS.append(lbl)

T0 = time.time()
print("Sage", version)

def Lop(g, X, c):
    M = X.transpose()*g*X + c
    return identity_matrix(M.base_ring(), g.nrows()) - 2*X*M.inverse()*X.transpose()*g

def refl(g, a):
    return identity_matrix(g.base_ring(), g.nrows()) - 2*a.column()*a.row()*g/(a*g*a)

def dot(g, a, b):
    return a*g*b

# ---------------------------------------------------------------------------
# Part A. The recipe on Q^5, generic vectors, two metrics.
# ---------------------------------------------------------------------------

def rand_vec(d):
    return vector(QQ, [QQ(randint(-5, 5)) for _ in range(d)])

def metrics(d, seed):
    set_random_seed(seed)
    A = random_matrix(ZZ, d, d, x=-4, y=5)
    g2 = (A + A.transpose()).change_ring(QQ)
    while g2.det() == 0:
        A = random_matrix(ZZ, d, d, x=-4, y=5)
        g2 = (A + A.transpose()).change_ring(QQ)
    return [diagonal_matrix(QQ, [-1] + [1]*(d-1)), g2]

def DLop(g, X, c):
    # det(M) L, polynomial in the free entries of c (cleared denominator)
    M = X.transpose()*g*X + c
    return M.det(), M.det()*identity_matrix(M.base_ring(), g.nrows()) - 2*X*M.adjugate()*X.transpose()*g

d = 5
for seed in [1, 2]:
    for mi, g0 in enumerate(metrics(d, seed)):
        set_random_seed(100*seed + mi)
        V = rand_vec(d)
        m = rand_vec(d)
        while dot(g0, m, m) == 0:
            m = rand_vec(d)
        Wp = refl(g0, m)*V                      # same square as V
        u, s = V - Wp, V + Wp
        for n in [2, 3, 4]:
            names = ["t%d%d" % (i, j) for i in range(1, n) for j in range(i+1, n)]
            K = PolynomialRing(QQ, names) if names else QQ
            g = g0.change_ring(K)
            cols = [u] + [rand_vec(d) for _ in range(n-1)]
            X = matrix(K, cols).transpose()
            c = matrix(K, n, n)
            for j in range(1, n):
                c[j, 0] = dot(g0, s, cols[j]); c[0, j] = -c[j, 0]
            k = 0
            for i in range(1, n):
                for j in range(i+1, n):
                    c[i, j] = K.gen(k); c[j, i] = -K.gen(k); k += 1
            D, DL = DLop(g, X, c)
            VK, WK = V.change_ring(K), Wp.change_ring(K)
            lbl = "A seed %d metric %d n %d" % (seed, mi, n)
            chk(lbl + ": det M not identically 0", lambda: D != 0)
            chk(lbl + ": L V = W'", lambda: DL*VK == D*WK)
            chk(lbl + ": isometry", lambda: DL.transpose()*g*DL == D^2*g)
            chk(lbl + ": det L = (-1)^n", lambda: DL.det() == (-1)^n*D^d)
            # must fail: wrong sign of the fixed column
            cw = copy(c)
            for j in range(1, n):
                cw[j, 0], cw[0, j] = -c[j, 0], c[j, 0]
            Dw, DLw = DLop(g, X, cw)
            chk(lbl + ": wrong sign fails", lambda: DLw*VK == Dw*WK, False)
            # must fail: u not in W (X_1 replaced by s)
            Ds, DLs = DLop(g, matrix(K, [s] + cols[1:]).transpose(), c)
            chk(lbl + ": u not in W fails", lambda: DLs*VK == Ds*WK, False)
        print("  seed %d metric %d, %.1f s" % (seed, mi, time.time() - T0))
print("Part A done, %.1f s" % (time.time() - T0))

# ---------------------------------------------------------------------------
# Part B. n = 2: Oziewicz's boost-link (bodies_first.md, RV3), signature (-,+,+).
# ---------------------------------------------------------------------------

g = diagonal_matrix(QQ, [-1, 1, 1])
Sv = vector(QQ, [5/4, 3/4, 0])        # u_S = (3/5, 0)
Bv = vector(QQ, [5/3, 0, 4/3])        # u_B = (0, 4/5)
Ev = vector(QQ, [1, 0, 0])            # the eagle
w = vector(QQ, [0, -105/148, 140/111])
gw = sqrt(1 + dot(g, w, w))
chk("B: gamma_w rational", lambda: gw in QQ)
def L_Ew(x):
    return x - ((gw - 1)*dot(g, Ev, x) - dot(g, w, x))*Ev - (dot(g, Ev, x) - dot(g, w, x)/(gw + 1))*w
LEw = matrix(QQ, [L_Ew(e) for e in identity_matrix(QQ, 3).columns()]).transpose()
chk("B: Concepts boost links S to B", lambda: LEw*Sv == Bv)
u, s = Sv - Bv, Sv + Bv

def link2(P):
    X = matrix(QQ, [u, P]).transpose()
    c = matrix(QQ, [[0, -dot(g, s, P)], [dot(g, s, P), 0]])
    return Lop(g, X, c)

LE = link2(Ev)
chk("B: IT13 link in span(u, E) = Concepts boost L_{E^w}", lambda: LE == LEw)
chk("B: plane of L_{E^w} contains u", lambda: matrix([Ev, w, u]).rank() == 2)
Lc = link2(s)                          # plane span(S, B)
chk("B: coplanar link = R_B R_s (binary boost)", lambda: Lc == refl(g, Bv)*refl(g, s))
chk("B: coplanar link maps S to B", lambda: Lc*Sv == Bv)
Rr = Lc.inverse()*LE
chk("B: L_{E^w} = L_coplanar R with R S = S", lambda: Rr*Sv == Sv)
chk("B: R proper", lambda: Rr.det() == 1)
# RV3 records cos t = 1081/1369 for this rotation of the street's rest space
chk("B: rotation angle cos t = 1081/1369", lambda: (Rr.trace() - 1)/2 == 1081/1369)
chk("B: wrong angle fails", lambda: (Rr.trace() - 1)/2 == 1081/1368, False)
print("B: (tr R - 1)/2 =", (Rr.trace() - 1)/2)
print("Part B done, %.1f s" % (time.time() - T0))

# ---------------------------------------------------------------------------
# Part C. n = 3 in 1+3: W = span(V, W', z), X = (u, s, z), c_32 = tau free.
# ---------------------------------------------------------------------------

Rt.<tau> = PolynomialRing(QQ)
K = FractionField(Rt)
g = diagonal_matrix(K, [-1, 1, 1, 1])
V = vector(K, [1, 0, 0, 0])
Wp = vector(K, [5/3, 4/3, 0, 0])
z = vector(K, [0, 0, 1, 0])
u, s = V - Wp, V + Wp
gam = -dot(g, V, Wp)
X = matrix(K, [u, s, z]).transpose()
c = matrix(K, [[0, -dot(g, s, s), -dot(g, s, z)], [dot(g, s, s), 0, -tau], [dot(g, s, z), tau, 0]])
L = Lop(g, X, c)
I4 = identity_matrix(K, 4)
chk("C: L V = W'", lambda: L*V == Wp)
chk("C: isometry", lambda: L.transpose()*g*L == g)
chk("C: det L = -1", lambda: L.det() == -1)
chk("C: L z' = z' for z' orthogonal to W", lambda: L*vector(K, [0, 0, 0, 1]) == vector(K, [0, 0, 0, 1]))
# the vector v of (57): kernel of c, in the basis X
v = dot(g, s, s)*z + tau*u
chk("C: v spans ker c", lambda: c*vector(K, [tau, 0, dot(g, s, s)]) == 0)
chk("C: L v = -v", lambda: L*v == -v)
# gamma of the bivector factor of IT10, from the trace (IT9)
gt = (L.trace() - 4 + 4)/2                      # tr L = dim E - 4 + 2 gamma_t
t2 = -(X.transpose()*g*X).det()                 # t^2 = -det G for n = 3
v2 = dot(g, v, v)
chk("C: gamma_t = (v^2 + t^2)/(v^2 - t^2)", lambda: gt == (v2 + t2)/(v2 - t2))
chk("C: gamma_t = (80 + 3 tau^2)/(48 + 3 tau^2)", lambda: gt == (80 + 3*tau^2)/(48 + 3*tau^2))
tan2 = dot(g, v, u)^2*dot(g, z, z)/(dot(g, v, z)^2*dot(g, u, u))
chk("C: (gamma - 1)/(gamma_t - 1) = 1 + (gamma + 1)/2 tan^2 phi",
    lambda: (gam - 1)/(gt - 1) == 1 + (gam + 1)/2*tan2)
chk("C: gamma_t = gamma fails off tau = 0", lambda: gt == gam, False)
# factor through the binary boost
B = refl(g, Wp)*refl(g, s)
Q = B.inverse()*L
chk("C: B^-1 L fixes V", lambda: Q*V == V)
chk("C: B^-1 L is a reflection", lambda: Q*Q == I4 and (I4 - Q).rank() == 1)
nvec = (I4 - Q).column_space().basis()[0]
chk("C: its vector is orthogonal to V", lambda: dot(g, nvec, V) == 0)
chk("C: and lies in W", lambda: matrix(K, [u, s, z, nvec]).rank() == 3)
print("C: reflection vector of B^-1 L (spans its line):", nvec)
print("C: gamma_t =", gt, "  v =", v, "  v^2 =", v2, "  t^2 =", t2)
L0 = L.apply_map(lambda f: f.numerator()(0)/f.denominator()(0))
chk("C: tau = 0 gives B R_z", lambda: L0 == B*refl(g, z))
chk("C: B R_z = R_z B", lambda: B*refl(g, z) == refl(g, z)*B)
chk("C: L = B R_z fails for tau != 0", lambda: L == B*refl(g, z), False)
L1 = L.apply_map(lambda f: f.numerator()(1)/f.denominator()(1))
L2 = L.apply_map(lambda f: f.numerator()(-3)/f.denominator()(-3))
Rr = L1.inverse()*L2
chk("C: two links differ by a rotation fixing V", lambda: Rr*V == V and Rr.det() == 1)
print("Part C done, %.1f s" % (time.time() - T0))

# ---------------------------------------------------------------------------
# Part D. Part C with the rapidity symbolic: W' = (cosh rho, sinh rho, 0, 0), k = e^rho.
# ---------------------------------------------------------------------------

Rk.<k, tau> = PolynomialRing(QQ)
K = FractionField(Rk)
g = diagonal_matrix(K, [-1, 1, 1, 1])
I4 = identity_matrix(K, 4)
V = vector(K, [1, 0, 0, 0])
Wp = vector(K, [(k + 1/k)/2, (k - 1/k)/2, 0, 0])
z = vector(K, [0, 0, 1, 0])
u, s = V - Wp, V + Wp
gam = -dot(g, V, Wp)
X = matrix(K, [u, s, z]).transpose()
c = matrix(K, [[0, -dot(g, s, s), 0], [dot(g, s, s), 0, -tau], [0, tau, 0]])
L = Lop(g, X, c)
chk("D: L V = W'", lambda: L*V == Wp)
chk("D: det L = -1", lambda: L.det() == -1)
B = refl(g, Wp)*refl(g, s)
Q = B.inverse()*L
chk("D: B^-1 L fixes V and is a reflection", lambda: Q*V == V and Q*Q == I4 and (I4 - Q).rank() == 1)
n = vector(K, [0, tau*(k - 1), 2*(k + 1), 0])
chk("D: B^-1 L = R_n, n = tau (k-1) e1 + 2 (k+1) e2", lambda: Q == refl(g, n))
chk("D: n with k+1 -> k-1 fails", lambda: Q == refl(g, vector(K, [0, tau*(k - 1), 2*(k - 1), 0])), False)
gt = L.trace()/2                                # tr L = dim E - 4 + 2 gamma_t, dim E = 4
cos2 = dot(g, n, z)^2/(dot(g, n, n)*dot(g, z, z))
chk("D: gamma_t - 1 = (gamma - 1) cos^2 theta", lambda: gt - 1 == (gam - 1)*cos2)
chk("D: gamma_t - 1 = (gamma - 1) sin^2 theta fails", lambda: gt - 1 == (gam - 1)*(1 - cos2), False)
v = dot(g, s, s)*z + tau*u
t2 = -(X.transpose()*g*X).det()
chk("D: gamma_t = (v^2 + t^2)/(v^2 - t^2)", lambda: gt == (dot(g, v, v) + t2)/(dot(g, v, v) - t2))
print("Part D done, %.1f s" % (time.time() - T0))

print("CHECKS %d" % NCHECKS)
print("FAILURES %s" % FAILS)
