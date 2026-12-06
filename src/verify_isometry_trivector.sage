# Checks for supplement/isometry_trivector.md: Oziewicz and Page, "Isometry from
# Trivector" (draft, 7 January 2010, not committed). Equation numbers are the draft's.
#
# Run: sage verify_isometry_trivector.sage   (SageMath 10.10; CI cannot run Sage)
# Judged by the two last lines, CHECKS n and FAILURES [...].
#
# Part A works at the level of scalar products: the Gram entries g_ij = X_i . X_j and
# the constants a, b, c, ... are independent generators of a polynomial ring, so every
# identity there is checked for all vectors and all metrics (exact, general).
# Parts B and C build the operators on E = Q^5 at fixed rational vectors and metrics
# (two metrics, three seeds), with the constants a, b, c symbolic: exact at those
# points, a spot check in the vectors. The general isometry statement behind them is
# proved in Lean (lean/Oziewicz/IsometryMultivector.lean).
#
# Conventions read from the draft (section 2):
#   X.Y = g(X, Y) with g symmetric;
#   (A^B).(C^D) = (B.C)(A.D) - (B.D)(A.C)                                   (6)
#   an m-vector squares to (-1)^(m(m-1)/2) det(Gram)                        (5)
#   a k-form on a k-vector: (-1)^(k(k-1)/2) det(a_i(X_j))                   (1), (4)
# Bivectors in coordinates: A^B -> A B^T - B A^T; then (6) is tr(W1 g W2 g)/2.

import time
from itertools import combinations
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

def sgn(m):
    return (-1)^(m*(m-1)//2)

# ---------------------------------------------------------------------------
# Part A. Gram level (general).
# ---------------------------------------------------------------------------

def gram_ring(n, extra):
    gnames = ["g%d%d" % (i, j) for i in range(n) for j in range(i, n)]
    R = PolynomialRing(QQ, gnames + extra)
    G = matrix(R, n, n)
    for i in range(n):
        for j in range(i, n):
            G[i, j] = G[j, i] = R("g%d%d" % (i, j))
    return R, G

def dot2(G, A, B, C, D):
    # (A^B).(C^D) of (6); A, B, C, D are indices into the Gram matrix
    return G[B, C]*G[A, D] - G[B, D]*G[A, C]

# --- n = 3, the trivector: (9), (56), (57), (59)-(61), and the structure of L on W ---
R3, G3 = gram_ring(3, ["a", "b", "c"])
a, b, c = R3("a"), R3("b"), R3("c")
P, Q, Rv = 0, 1, 2
t2 = (-G3[0, 0]*G3[1, 1]*G3[2, 2] + G3[0, 0]*G3[1, 2]^2 + G3[1, 1]*G3[2, 0]^2
      + G3[2, 2]*G3[0, 1]^2 - 2*G3[0, 1]*G3[1, 2]*G3[2, 0])        # (9) as printed
chk("A3 (5)/(9): (P^Q^R)^2 = -det Gram", lambda: t2 == sgn(3)*G3.det())
kap = vector(R3, [c, -b, a])            # coordinates of v = aR - bQ + cP in (P, Q, R)  (57)
v2 = kap*G3*kap
Pv, Qv, Rvv = G3*kap                    # P.v, Q.v, R.v
M3 = matrix(R3, [[G3[0, 0], G3[1, 0] - a, G3[2, 0] - b],
                 [G3[0, 1] + a, G3[1, 1], G3[2, 1] - c],
                 [G3[0, 2] + b, G3[1, 2] + c, G3[2, 2]]])                 # (56)
C3 = M3 - G3
D3 = M3.det()
chk("A3 (56): M + M^T = 2 Gram", lambda: M3 + M3.transpose() == 2*G3)
chk("A3 (57): C kappa = 0 (v spans the kernel of the constants)", lambda: C3*kap == 0)
chk("A3 (59): det M = v^2 - t^2", lambda: D3 == v2 - t2)
chk("A3 (59) must fail: det M = v^2 + t^2", lambda: D3 == v2 + t2, False)
QR2 = sgn(2)*(G3[1, 1]*G3[2, 2] - G3[1, 2]^2)
PR2 = sgn(2)*(G3[0, 0]*G3[2, 2] - G3[0, 2]^2)
PQ2 = sgn(2)*(G3[0, 0]*G3[1, 1] - G3[0, 1]^2)
RQ_RP = dot2(G3, Rv, Q, Rv, P)
QP_QR = dot2(G3, Q, P, Q, Rv)
PQ_PR = dot2(G3, P, Q, P, Rv)
N60 = matrix(R3, [
    [c^2 - QR2, RQ_RP + Rvv - c*b, QP_QR - Qv + a*c],
    [RQ_RP - Rvv - c*b, b^2 - PR2, PQ_PR + Pv - a*b],
    [QP_QR + Qv + a*c, PQ_PR - Pv - a*b, a^2 - PQ2]])
adj3 = M3.adjugate()
chk("A3 (60): the printed matrix is adj(M), so (60) is M^-1", lambda: N60 == adj3)
chk("A3 (60) must fail: the printed matrix is adj(M)^T", lambda: N60 == adj3.transpose(), False)
biv = [(Q, Rv), (Rv, P), (P, Q)]          # column (Q^R, R^P, P^Q)
row = [(Rv, Q), (P, Rv), (Q, P)]          # row    (R^Q, P^R, Q^P)
Dia = matrix(R3, 3, 3, lambda i, j: dot2(G3, biv[i][0], biv[i][1], row[j][0], row[j][1]))
Skw = matrix(R3, [[0, Rvv, -Qv], [-Rvv, 0, Pv], [Qv, -Pv, 0]])
Cst = matrix(R3, [[c^2, -c*b, a*c], [-c*b, b^2, -a*b], [a*c, -a*b, a^2]])
chk("A3 (61): diad + v.skew + constants = adj(M)", lambda: Dia + Skw + Cst == adj3)
chk("A3 (61) must fail with the sign of the skew term changed", lambda: Dia - Skw + Cst == adj3, False)
chk("A3 (61): the constant matrix is kappa kappa^T", lambda: Cst == kap.column()*kap.row())
chk("A3 (58): det(2 M^-1) * det M = 8, so 8 g^t = (v^2 - t^2) alpha^beta^gamma",
    lambda: (2*adj3).det() == 8*D3^2)
# L on W in the basis (P, Q, R): L X = X K / det M with K = -adj(M) M^T (Lean: L_mul_X)
K3 = -adj3*M3.transpose()
I3 = identity_matrix(R3, 3)
chk("A3 L|W is a g-isometry: K^T G K = det^2 G", lambda: K3.transpose()*G3*K3 == D3^2*G3)
chk("A3 L v = -v", lambda: K3*kap == -D3*kap)
chk("A3 det L|W = -1: det K = -det^3", lambda: K3.det() == -D3^3)
chk("A3 tr L|W = -1 + 2 gamma_t, gamma_t = (v^2+t^2)/(v^2-t^2)",
    lambda: K3.trace() == -D3 + 2*(v2 + t2))
chk("A3 (L+1)(L^2 - 2 gamma_t L + 1) = 0 on W",
    lambda: (K3 + D3*I3)*(K3*K3 - 2*(v2 + t2)*K3 + D3^2*I3) == 0)
chk("A3 must fail: (L^2 - 2 gamma_t L + 1) = 0 on W",
    lambda: K3*K3 - 2*(v2 + t2)*K3 + D3^2*I3 == 0, False)
# IT6: (1 - L) w = u for w = G^-1 M u / 2 on W, so the Wall form chi(u, a) = w.a is M^T / 2
chk("A3 IT6: (1 - L)(G^-1 M / 2) = id on W, Wall form = M^T/2",
    lambda: (D3*I3 - K3)*G3.adjugate()*M3 == 2*D3*G3.det()*I3)
chk("A3 IT6 must fail with M^T in place of M",
    lambda: (D3*I3 - K3)*G3.adjugate()*M3.transpose() == 2*D3*G3.det()*I3, False)
K0 = K3.subs({a: 0, b: 0, c: 0})
chk("A3 v = 0: L|W = -id (K = -adj(G) G = -det(G) id)", lambda: K0 == -G3.det()*I3)

# --- n = 2, the bivector: (7), (42)-(44) ---
R2, G2 = gram_ring(2, ["c"])
cc = R2("c")
b2 = sgn(2)*G2.det()
chk("A2 (7): (P^Q)^2 = (P.Q)^2 - P^2 Q^2", lambda: b2 == G2[0, 1]^2 - G2[0, 0]*G2[1, 1])
M2 = matrix(R2, [[-G2[0, 0], G2[1, 0] + cc], [-G2[0, 1] + cc, G2[1, 1]]])   # (42)
chk("A2 det of (42) = b^2 - c^2", lambda: M2.det() == b2 - cc^2)
N44 = matrix(R2, [[-G2[1, 1], G2[1, 0] + cc], [-G2[0, 1] + cc, G2[0, 0]]])
chk("A2 (44): the printed matrix is -adj(42), so 2/(c^2-b^2) times it is 2 M^-1",
    lambda: N44 == -M2.adjugate())
chk("A2 (44) must fail: the printed matrix is +adj(42)", lambda: N44 == M2.adjugate(), False)

# --- n = 4: (10), (71)-(78) ---
def pf4(C):
    return C[0, 1]*C[2, 3] - C[0, 2]*C[1, 3] + C[0, 3]*C[1, 2]

R4, G4 = gram_ring(4, ["a", "b", "c", "k", "l", "m"])
a4, b4, c4, k4, l4, m4 = [R4(s) for s in "abcklm"]
M4 = matrix(R4, [[G4[0, 0], G4[1, 0] - a4, G4[2, 0] - b4, G4[3, 0] - c4],
                 [G4[0, 1] + a4, G4[1, 1], G4[2, 1] - k4, G4[3, 1] - l4],
                 [G4[0, 2] + b4, G4[1, 2] + k4, G4[2, 2], G4[3, 2] - m4],
                 [G4[0, 3] + c4, G4[1, 3] + l4, G4[2, 3] + m4, G4[3, 3]]])  # (71)
C4 = M4 - G4
chk("A4 (71): M + M^T = 2 Gram", lambda: M4 + M4.transpose() == 2*G4)
K4 = -M4.adjugate()*M4.transpose()
D4 = M4.det()
chk("A4 IT6: (1 - L)(G^-1 M / 2) = id on W, Wall form = M^T/2",
    lambda: (D4*identity_matrix(R4, 4) - K4)*G4.adjugate()*M4 == 2*D4*G4.det()*identity_matrix(R4, 4))
chk("A4 (72): am - bl + ck is the Pfaffian of c (not the permanent)",
    lambda: pf4(C4) == a4*m4 - b4*l4 + c4*k4)
chk("A4 (74): det c = (am - bl + ck)^2", lambda: C4.det() == (a4*m4 - b4*l4 + c4*k4)^2)
V73 = matrix(R4, [[0, -m4, l4, -k4], [m4, 0, -c4, b4], [-l4, c4, 0, -a4], [k4, -b4, a4, 0]])
chk("A4 (74): det of the matrix in (73) = det c", lambda: V73.det() == C4.det())
chk("A4 (75): sum v_X . X = tr(matrix(73) Gram) = 0", lambda: (V73*G4).trace() == 0)
d4 = lambda A, B, C, D: dot2(G4, A, B, C, D)
f10 = (sgn(2)*(G4[0, 0]*G4[1, 1] - G4[0, 1]^2))*(sgn(2)*(G4[2, 2]*G4[3, 3] - G4[2, 3]^2)) \
    + d4(0, 1, 0, 3)*d4(2, 3, 1, 2) + d4(0, 1, 2, 3)*d4(2, 3, 0, 1) + d4(0, 1, 1, 3)*d4(2, 3, 2, 0) \
    + d4(0, 1, 1, 2)*d4(2, 3, 3, 0) + d4(0, 1, 0, 2)*d4(2, 3, 3, 1)
chk("A4 (10) as printed is not (P^Q^R^S)^2 (misprint)", lambda: f10 == sgn(4)*G4.det(), False)
f10c = f10 - d4(0, 1, 1, 2)*d4(2, 3, 3, 0) + d4(0, 1, 1, 2)*d4(2, 3, 0, 3)
chk("A4 (10) with (R^S).(S^P) replaced by (R^S).(P^S) = det Gram", lambda: f10c == sgn(4)*G4.det())
print("A4 (10) printed minus det Gram:", f10 - G4.det())
# b of (76), with the sum over i<j, k<l (the printed full sum is 4 times this)
co = {}
for (k, l) in combinations(range(4), 2):
    i, j = [x for x in range(4) if x not in (k, l)]
    co[(k, l)] = Permutation([i+1, j+1, k+1, l+1]).sign()*C4[i, j]
bsq = sum(co[p]*co[q]*dot2(G4, p[0], p[1], q[0], q[1]) for p in co for q in co)
mid4 = M4.det() - sgn(4)*G4.det() - C4.det()
chk("A4 (30): det(G + C) = f^2 - b^2 + det c", lambda: mid4 == -bsq)
chk("A4 (77)-(78) and Table 1 as printed, det = f^2 + b^2 + det c, fail (sign of b^2)",
    lambda: mid4 == bsq, False)
chk("A4 (78) with the full sum of (76) (16 b^2) fails too", lambda: mid4 == 16*bsq, False)
print("A4 quadratic term of det(G + C) / b^2 =", mid4/bsq)

# --- n = 5: Table 1 ---
R5, G5 = gram_ring(5, ["c%d%d" % (i, j) for i in range(5) for j in range(i+1, 5)])
C5 = matrix(R5, 5, 5)
for i in range(5):
    for j in range(i+1, 5):
        C5[i, j] = R5("c%d%d" % (i, j))
        C5[j, i] = -C5[i, j]
tco = {}
for (i, j) in combinations(range(5), 2):
    rest = tuple(x for x in range(5) if x not in (i, j))
    tco[rest] = tco.get(rest, 0) + Permutation([i+1, j+1] + [x+1 for x in rest]).sign()*C5[i, j]
t5sq = 0
for p in tco:
    for q in tco:
        t5sq += tco[p]*tco[q]*sgn(3)*matrix(R5, 3, 3, lambda r, s: G5[p[r], q[s]]).det()
vco = vector(R5, 5)
for (i, j) in combinations(range(5), 2):
    for (k, l) in combinations([x for x in range(5) if x not in (i, j)], 2):
        if i < k:
            mm = [x for x in range(5) if x not in (i, j, k, l)][0]
            vco[mm] += Permutation([i+1, j+1, k+1, l+1, mm+1]).sign()*C5[i, j]*C5[k, l]
v5sq = vco*G5*vco
p5sq = sgn(5)*G5.det()
D5 = (G5 + C5).det()
chk("A5 (30): det(G + C) = p^2 - t^2 + v^2", lambda: D5 == p5sq - t5sq + v5sq)
chk("A5 Table 1 as printed, det = p^2 + t^2 + v^2, fails (sign of t^2)",
    lambda: D5 == p5sq + t5sq + v5sq, False)
# --- Part A, continued: products of reflections and the trivector decomposition ---
# Reflections R_i = id - 2 X_i (x) gX_i / X_i^2, in coordinates on W = span(X_i):
# G_ii R_i = G_ii id - 2 e_i (row i of G). The product R_1 R_2 ... R_n (R_n applied first)
# is L|W = -M^-1 M^T for M = G + c with c_ij = +X_i.X_j (i < j), -X_i.X_j (i > j).
for n in (2, 3, 4):
    Rn, Gn = gram_ring(n, [])
    In = identity_matrix(Rn, n)
    Rprod, prodd = In, 1
    for i in range(n):
        ei = matrix(Rn, n, 1, lambda r, s: 1 if r == i else 0)
        Rprod = Rprod*(Gn[i, i]*In - 2*ei*Gn[i:i+1, :])
        prodd *= Gn[i, i]
    U = matrix(Rn, n, n, lambda i, j: Gn[i, j] if i < j else 0)
    Mtri = Gn + (U - U.transpose())
    chk("A (66) n=%d: R_1...R_n = isometry from the multivector with c_ij = X_i.X_j (i<j)" % n,
        lambda: Mtri*Rprod + prodd*Mtri.transpose() == 0)
    Mtri2 = Gn - (U - U.transpose())
    chk("A (66) n=%d must fail with c_ij = -X_i.X_j (i<j)" % n,
        lambda: Mtri2*Rprod + prodd*Mtri2.transpose() == 0, False)
# Trivector: L = R_v o L_Pi, where L_Pi is the bivector isometry (41) of b_Pi = i_gv t
# with c = v^2 (as printed in (41), gb Y = i_gY b read by (4) and the sign of c flipped,
# see Part C), and b_Pi^2 = v^2 t^2. Coordinates on W in the basis (P, Q, R).
e3 = [vector(R3, [1 if i == j else 0 for i in range(3)]) for j in range(3)]
def gw(A, B):          # coordinates of u -> i_{g u}(A ^ B) = (A.u) B - (B.u) A
    return (B.column()*A.row() - A.column()*B.row())*G3
GbPi = Pv*gw(e3[1], e3[2]) + Qv*gw(e3[2], e3[0]) + Rvv*gw(e3[0], e3[1])
VRv = v2*I3 - 2*kap.column()*(G3*kap).row()        # v^2 R_v
chk("A trivector: L = R_v o L_Pi with L_Pi = id + 2/(v^2(v^2-t^2)) {v^2 gb_Pi + gb_Pi^2}",
    lambda: v2^2*K3 == VRv*(v2*D3*I3 + 2*v2*GbPi + 2*GbPi*GbPi))
chk("A trivector: must fail with c = -v^2",
    lambda: v2^2*K3 == VRv*(v2*D3*I3 - 2*v2*GbPi + 2*GbPi*GbPi), False)
chk("A trivector: R_v and L commute", lambda: VRv*K3 == K3*VRv)
def d2c(A, B, C, D):
    return (B*G3*C)*(A*G3*D) - (B*G3*D)*(A*G3*C)
tms = [(Pv, e3[1], e3[2]), (Qv, e3[2], e3[0]), (Rvv, e3[0], e3[1])]
bPi2 = sum(x[0]*y[0]*d2c(x[1], x[2], y[1], y[2]) for x in tms for y in tms)
chk("A trivector: b_Pi^2 = v^2 t^2", lambda: bPi2 == v2*t2)
chk("A trivector: gb_Pi^3 = b_Pi^2 gb_Pi (31)", lambda: GbPi^3 == bPi2*GbPi)
chk("A trivector: b_Pi is orthogonal to v", lambda: GbPi*kap == 0)

print("Part A done, %.1f s" % (time.time() - T0))

# ---------------------------------------------------------------------------
# Parts B and C: operators on E = Q^5 at fixed rational points, constants symbolic.
# Denominators are cleared: DL = det(M) L is a polynomial matrix in a, b, c.
# ---------------------------------------------------------------------------
nE = 5
S = PolynomialRing(QQ, ["a", "b", "c"])
aS, bS, cS = S.gens()
E5 = [vector(S, [1 if i == j else 0 for i in range(nE)]) for j in range(nE)]
I5 = identity_matrix(S, nE)

def wedge(X, Y):
    return X.column()*Y.row() - Y.column()*X.row()

def metrics():
    yield "diag(-1,1,1,1,1)", diagonal_matrix(QQ, [-1, 1, 1, 1, 1])
    set_random_seed(7)
    A = random_matrix(QQ, nE, nE, num_bound=3, den_bound=2)
    yield "random symmetric", A + A.transpose() + diagonal_matrix(QQ, [1, -2, 3, 1, 2])

for mname, eta in metrics():
    etaS = eta.change_ring(S)
    dt = lambda X, Y: X*etaS*Y
    bdot = lambda W1, W2: (W1*etaS*W2*etaS).trace()/2      # (6)
    for seed in (1, 2, 3):
        set_random_seed(seed)
        Pv_, Qv_, Rv_ = [random_vector(QQ, nE, num_bound=4, den_bound=3).change_ring(S)
                         for _ in range(3)]
        tag = "%s, seed %d" % (mname, seed)
        # --- Part B: trivector, (51)-(65) ---
        X3 = matrix(S, [Pv_, Qv_, Rv_]).transpose()
        Gr = X3.transpose()*etaS*X3
        Ms = matrix(S, [[Gr[0, 0], Gr[1, 0] - aS, Gr[2, 0] - bS],
                        [Gr[0, 1] + aS, Gr[1, 1], Gr[2, 1] - cS],
                        [Gr[0, 2] + bS, Gr[1, 2] + cS, Gr[2, 2]]])            # (56)
        Del = Ms.det()
        DL = Del*I5 - 2*X3*Ms.adjugate()*X3.transpose()*etaS                 # det(M) * (52)
        vv = aS*Rv_ - bS*Qv_ + cS*Pv_                                         # (57)
        t2s = sgn(3)*Gr.det()
        v2s = dt(vv, vv)
        chk("B (59) det M = v^2 - t^2 [%s]" % tag, lambda: Del == v2s - t2s)
        chk("B (52)+(56) L is a g-isometry [%s]" % tag,
            lambda: DL.transpose()*etaS*DL == Del^2*etaS)
        chk("B L v = -v [%s]" % tag, lambda: DL*vv == -Del*vv)
        chk("B det L = -1 [%s]" % tag, lambda: DL.det() == -Del^nE)
        chk("B tr L = dim E - 4 + 2 gamma_t [%s]" % tag,
            lambda: DL.trace() == (nE - 4)*Del + 2*(v2s + t2s))
        chk("B (L-1)(L+1)(L^2 - 2 gamma_t L + 1) = 0 [%s]" % tag,
            lambda: (DL - Del*I5)*(DL + Del*I5)*(DL*DL - 2*(v2s + t2s)*DL + Del^2*I5) == 0)
        WQR, WRP, WPQ = wedge(Qv_, Rv_), wedge(Rv_, Pv_), wedge(Pv_, Qv_)
        gt = lambda Y: WQR*dt(Pv_, Y) + WRP*dt(Qv_, Y) + WPQ*dt(Rv_, Y)       # (55)
        Aop = matrix(S, [vv*dt(vv, Y) for Y in E5]).transpose()              # v (x) gv
        Bop = matrix(S, [-gt(Y)*etaS*vv for Y in E5]).transpose()            # i_gv o gt
        gtE = [gt(Y) for Y in E5]
        Cop = etaS.inverse()*matrix(S, nE, nE, lambda i, j: bdot(gtE[i], gtE[j]))
        found = [(sA, sB, sC) for sA in (1, -1) for sB in (1, -1) for sC in (1, -1)
                 if Del*I5 - 2*(sA*Aop + sB*Bop + sC*Cop) == DL]
        if seed == 1:
            print("B (63) sign patterns (A, B, C) that give L [%s]:" % mname, found)
        chk("B (63) as printed: L = id - 2/(v^2-t^2){A + B - C} [%s]" % tag,
            lambda: found == [(1, 1, -1)])
        chk("B (64) tr(v (x) gv) = v^2 [%s]" % tag, lambda: Aop.trace() == v2s)
        chk("B (64) tr(i_gv o gt) = 0 [%s]" % tag, lambda: Bop.trace() == 0)
        chk("B job 1: tr(g^-1 (gt)^* g^ gt) = 3 t^2 [%s]" % tag, lambda: Cop.trace() == 3*t2s)
        chk("B job 1 must fail: = -3 t^2 [%s]" % tag, lambda: Cop.trace() == -3*t2s, False)
        X3q, Grq = X3.change_ring(QQ), Gr.change_ring(QQ)
        L0 = identity_matrix(QQ, nE) - X3q*(2*Grq.inverse()*X3q.transpose()*eta)   # v = 0
        chk("B v = 0: L^2 = id [%s]" % tag, lambda: L0*L0 == 1)
        chk("B v = 0: L = -id on W [%s]" % tag, lambda: L0*X3q == -X3q)
        # --- Part C: bivector, (31)-(50) ---
        M2s = matrix(S, [[-dt(Pv_, Pv_), dt(Qv_, Pv_) + cS],
                         [-dt(Pv_, Qv_) + cS, dt(Qv_, Qv_)]])                 # (42)
        D2 = M2s.det()
        dab = 2*M2s.adjugate()*matrix(S, [etaS*Pv_, etaS*Qv_])                # det * (alpha; beta)
        al, be = dab[0], dab[1]
        DLc = D2*I5 + Pv_.column()*al.row() - Qv_.column()*be.row()           # det * (40)
        b2s = dt(Pv_, Qv_)^2 - dt(Pv_, Pv_)*dt(Qv_, Qv_)                     # (7)
        gb = matrix(S, [Qv_*dt(Pv_, Y) - Pv_*dt(Qv_, Y) for Y in E5]).transpose()  # gb Y = i_gY(P^Q)
        tagc = "C, " + tag
        # D2 = det(42) = b^2 - c^2 = -(c^2 - b^2); DLc = D2 L_c
        chk("C det(42) = b^2 - c^2 [%s]" % tagc, lambda: D2 == b2s - cS^2)
        chk("C (40)+(42) L_c is a g-isometry [%s]" % tagc,
            lambda: DLc.transpose()*etaS*DLc == D2^2*etaS)
        chk("C (44): alpha, beta from the printed matrix [%s]" % tagc,
            lambda: 2*matrix(S, [[-dt(Qv_, Qv_), dt(Qv_, Pv_) + cS], [-dt(Pv_, Qv_) + cS, dt(Pv_, Pv_)]])
            * matrix(S, [etaS*Pv_, etaS*Qv_]) == -dab)
        chk("C (41) as printed, with gb Y = i_gY(P^Q) read by (4), fails [%s]" % tagc,
            lambda: DLc == D2*I5 - 2*(cS*gb + gb*gb), False)
        chk("C (41) holds with c -> -c (equivalently gb -> -gb) [%s]" % tagc,
            lambda: DLc == D2*I5 - 2*(-cS*gb + gb*gb))
        chk("C (41) tr L_c = dim E + 4 b^2/(c^2 - b^2) [%s]" % tagc,
            lambda: DLc.trace() == nE*D2 - 4*b2s)
        chk("C (31) gb^3 = b^2 gb [%s]" % tagc, lambda: gb^3 == b2s*gb)
        chk("C (32) (id + gb)(id + (gb^2 - gb)/(1 - b^2)) = id [%s]" % tagc,
            lambda: (I5 + gb)*((1 - b2s)*I5 + gb*gb - gb) == (1 - b2s)*I5)
        # al = D2 alpha, be = D2 beta
        chk("C (45) alpha P [%s]" % tagc, lambda: al*Pv_ == -2*(cS*dt(Pv_, Qv_) + b2s))
        chk("C (45) beta P [%s]" % tagc, lambda: be*Pv_ == -2*cS*dt(Pv_, Pv_))
        chk("C (45) alpha Q [%s]" % tagc, lambda: al*Qv_ == -2*cS*dt(Qv_, Qv_))
        chk("C (45) beta Q [%s]" % tagc, lambda: be*Qv_ == -2*(cS*dt(Pv_, Qv_) - b2s))
        chk("C (46) (alpha^beta)(P^Q) = -4 b^2/(c^2 - b^2) [%s]" % tagc,
            lambda: -matrix(S, [[al*Pv_, al*Qv_], [be*Pv_, be*Qv_]]).det() == 4*b2s*D2)
        chk("C (47) P.(L_c P) = gamma P^2 [%s]" % tagc,
            lambda: dt(Pv_, DLc*Pv_) == -(cS^2 + b2s)*dt(Pv_, Pv_))
        chk("C (47) Q.(L_c Q) = gamma Q^2 [%s]" % tagc,
            lambda: dt(Qv_, DLc*Qv_) == -(cS^2 + b2s)*dt(Qv_, Qv_))
        chk("C (48) (L-1)(L^2 - 2 gamma L + 1) = 0 [%s]" % tagc,
            lambda: (DLc - D2*I5)*(DLc*DLc + 2*(cS^2 + b2s)*DLc + D2^2*I5) == 0)
        chk("C (48) must fail without the factor (L-1) [%s]" % tagc,
            lambda: DLc*DLc + 2*(cS^2 + b2s)*DLc + D2^2*I5 == 0, False)
        chk("C (49) tr L_c = dim E - 2 + 2 gamma [%s]" % tagc,
            lambda: DLc.trace() == (nE - 2)*D2 - 2*(cS^2 + b2s))
        b2q = QQ(b2s)
        gbq = gb.change_ring(QQ)
        L0c = identity_matrix(QQ, nE) - 2/b2q*gbq*gbq                          # (33)
        chk("C (33) L_b^2 = id and tr = dim E - 4 [%s]" % tagc,
            lambda: L0c*L0c == 1 and L0c.trace() == nE - 4)
        chk("C (33) is (41) at c = 0 [%s]" % tagc,
            lambda: DLc.subs({cS: 0}).change_ring(QQ) == b2q*L0c)
        # (36) with gamma^2 = 1 + b^2, in Q[g]/(g^2 - 1 - b^2) at this point
        Tg.<gg> = PolynomialRing(QQ)
        Kq.<gq> = Tg.quotient(gg^2 - 1 - b2q)
        etaK = eta.change_ring(Kq)
        gbK = gbq.change_ring(Kq)
        IK = identity_matrix(Kq, nE)
        inv1 = 1/(gq + 1)
        Lb = IK + gbK + gbK*gbK*inv1                                           # (36)
        Lmb = IK - gbK + gbK*gbK*inv1
        PK = Pv_.change_ring(QQ).change_ring(Kq)
        chk("C (36) L_b is a g-isometry when gamma^2 = 1 + b^2 [%s]" % tagc,
            lambda: Lb.transpose()*etaK*Lb == etaK)
        chk("C (36) L_b^-1 = L_-b [%s]" % tagc, lambda: Lb*Lmb == IK)
        chk("C (37) tr L_b = dim E - 2 + 2 gamma [%s]" % tagc, lambda: Lb.trace() == nE - 2 + 2*gq)
        chk("C (38) (L - 1)(L^2 - 2 gamma L + 1) = 0 [%s]" % tagc,
            lambda: (Lb - IK)*(Lb*Lb - 2*gq*Lb + IK) == 0)
        chk("C (36) P.(L_b P) = gamma P^2 [%s]" % tagc,
            lambda: PK*etaK*(Lb*PK) == gq*QQ(dt(Pv_, Pv_)))
        chk("C (50) (41) with c = gamma + 1 is (36) [%s]" % tagc,
            lambda: ((gq + 1)^2 - b2q == 2*(gq + 1))
            and IK + (2/((gq + 1)^2 - b2q))*((gq + 1)*gbK + gbK*gbK) == Lb)
        phi = S.hom([0, 0, -(gq + 1)], Kq)
        chk("C (36) is the isometry (40)+(42) at c = -(gamma + 1) [%s]" % tagc,
            lambda: DLc.apply_map(phi) == phi(D2)*Lb)
    print("%s done, %.1f s" % (mname, time.time() - T0))

print("CHECKS %d" % NCHECKS)
print("FAILURES %s" % FAILS)
