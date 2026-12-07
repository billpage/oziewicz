# Independent check of CB5, CB6 and of the rotor-to-matrix correspondence of
# analysis/composite_boosts.md, with Sage's own CliffordAlgebra (not the SymPy matrices of
# src/verify_composite_boosts.py).
#
# Cl(V, -g) with g of signature (-, +, +, +): Sage's CliffordAlgebra(Q) sets v^2 = Q(v), so
# Q(x) = x0^2 - x1^2 - x2^2 - x3^2 = -g(x, x). A body is a rational future unit vector.
# Run: run_sage (skill research:sage), or `sage src/verify_composite_boosts.sage`. CI cannot run Sage.
# Prints CHECKS n and FAILURES [...].

Q = QuadraticForm(QQ, 4, [1, 0, 0, 0, -1, 0, 0, -1, 0, -1])
Cl = CliffordAlgebra(Q)
e = Cl.gens()
gmat = diagonal_matrix(QQ, [-1, 1, 1, 1])
CHECKS = 0
FAILURES = []

def check(name, ok):
    global CHECKS
    CHECKS += 1
    print(("  ok    " if ok else "  FAIL  ") + name)
    if not ok:
        FAILURES.append(name)

def body(*v):
    v = vector(QQ, list(v) + [0] * (3 - len(v)))
    gam = 1 / sqrt(1 - v * v)
    assert gam in QQ, v
    return vector(QQ, [gam] + list(gam * v))

def cl(u):
    return sum(u[i] * e[i] for i in range(4))

def grade(x, k):
    return sum((Cl.term(m, c) for m, c in x.monomial_coefficients().items() if len(m) == k), Cl.zero())

def scalar(x):
    return x.monomial_coefficients().get(Cl.one().support()[0], 0)

def vec_of(x):
    mc = x.monomial_coefficients()
    return vector(QQ, [mc.get(e[i].support()[0], 0) for i in range(4)])

def ip(a, b):
    return a * gmat * b

def wedge(A, B):
    return A.column() * (gmat * B).row() - B.column() * (gmat * A).row()

def boost(X, Y):
    Xb = wedge(X, Y)
    return identity_matrix(QQ, 4) + Xb + Xb^2 / (1 - ip(X, Y))

def gram(Xs):
    return matrix(QQ, len(Xs), len(Xs), lambda i, j: -ip(Xs[i], Xs[j]))

def action(Rt):
    """The matrix of v -> R v rev(R) / (R rev(R)) for an unnormalised rotor R."""
    n = scalar(Rt * Rt.transpose())
    return matrix(QQ, [vec_of(Rt * e[i] * Rt.transpose()) / n for i in range(4)]).transpose()

def S4(G):
    s = 1 + sum(G[i, j] for i in range(4) for j in range(i + 1, 4))
    return s + G[0, 1] * G[2, 3] - G[0, 2] * G[1, 3] + G[0, 3] * G[1, 2]

print("CB5 on three triangles")
tri = {"TV7": (body(3/5, 0), body(0, 4/5), body(-3/13, -4/13)),
       "T2": (body(0, 0), body(3/5, 0), body(0, 12/13)),
       "T3": (body(4/7, 4/7, 1/7), body(-2/5, 2/5, 1/5), body(2/7, -2/7, -4/7))}
for name, (X, Y, Z) in tri.items():
    x, y, z = cl(X), cl(Y), cl(Z)
    lhs = (1 + z * y) * (1 + y * x)
    check(f"{name}: (1 + ZY)(1 + YX) = (Y + Z)(X + Y)", lhs == (y + z) * (x + y))
    G = gram([X, Y, Z])
    check(f"{name}: its scalar part is S = 1 + sum gamma", scalar(lhs) == 1 + G[0, 1] + G[1, 2] + G[0, 2])
    check(f"{name}: it has no grade 4 part", grade(lhs, 4) == 0)
    check(f"{name}: v -> R v rev(R) is L_ZY L_YX (the boost polynomials)", action(lhs) == boost(Y, Z) * boost(X, Y))

print("CB6: three and four boosts")
paths = {"general 3+1": [body(3/5, 0), body(0, 4/5), body(-3/13, -4/13), body(2/7, -2/7, 4/7)],
         "general 3+1 (2)": [body(0, 0), body(4/7, 4/7, 1/7), body(-2/5, 2/5, 1/5), body(0, 0, 3/5)],
         "coplanar": [body(3/5, 0), body(0, 4/5), body(-3/13, -4/13), body(5/13, 0)],
         "closed": [body(3/5, 0), body(0, 4/5), body(-3/13, -4/13), body(3/5, 0)]}
for name, Xs in paths.items():
    x = [cl(u) for u in Xs]
    Rt = (1 + x[3] * x[2]) * (1 + x[2] * x[1]) * (1 + x[1] * x[0])
    G = gram(Xs)
    check(f"{name}: (1 + X4X3)(1 + X3X2)(1 + X2X1) = (X3 + X4) X3 (X2 + X3)(X1 + X2)",
          Rt == (x[2] + x[3]) * x[2] * (x[1] + x[2]) * (x[0] + x[1]))
    check(f"{name}: scalar part = S4", scalar(Rt) == S4(G))
    A = grade(Rt, 4)
    check(f"{name}: grade 4 part = X4 ^ X3 ^ X2 ^ X1, with A rev(A) = det G4 = {G.det()}",
          A == grade(x[3] * x[2] * x[1] * x[0], 4) and A * A.transpose() == G.det() * Cl.one())
    check(f"{name}: R R~ = 8 prod (1 + gamma_k,k+1)",
          Rt * Rt.transpose() == 8 * prod(1 + G[k, k + 1] for k in range(3)) * Cl.one())
    check(f"{name}: v -> R v rev(R) is the product of the three boost polynomials",
          action(Rt) == boost(Xs[2], Xs[3]) * boost(Xs[1], Xs[2]) * boost(Xs[0], Xs[1]))

X5 = [body(3/5, 0), body(0, 4/5), body(-3/13, -4/13), body(2/7, -2/7, 4/7), body(0, 0, 3/5)]
x = [cl(u) for u in X5]
Rt = (1 + x[4] * x[3]) * (1 + x[3] * x[2]) * (1 + x[2] * x[1]) * (1 + x[1] * x[0])
m = [x[k] + x[k + 1] for k in range(4)]
Gm = matrix(QQ, 4, 4, lambda i, j: scalar(m[i] * m[j] + m[j] * m[i]) / 2)
A4 = grade(Rt, 4)
check(f"four boosts: the rotor is m45 m34 m23 m12, with A rev(A) = det of the midpoints' Gram matrix = {Gm.det()}",
      Rt == m[3] * m[2] * m[1] * m[0] and A4 * A4.transpose() == Gm.det() * Cl.one()
      and action(Rt) == boost(X5[3], X5[4]) * boost(X5[2], X5[3]) * boost(X5[1], X5[2]) * boost(X5[0], X5[1]))

from sage.version import version as sage_version
print(f"Sage {sage_version}")
print("CHECKS", CHECKS)
print("FAILURES", FAILURES)
