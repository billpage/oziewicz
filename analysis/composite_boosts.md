# Two boosts make a boost: the composite through the mass centres, and the observer's Wigner rotation

> Textbooks say that two boosts in different directions compose to a boost and a rotation, the Thomas-Wigner rotation of OI3. This note asks what the composite is without reference to an observer. **Definition CB0**: for bodies $`X, Y`$ the boost $`L_{YX}`$ is OI6's polynomial in the bivector $`X \wedge Y`$, and $`P_u`$ is the space inversion of the observer along $`u`$, which fixes $`u`$ and reverses its rest space. **Proposition CB1**: $`L_{YX} = P_Y P_m = P_m P_X`$, where $`m = X + Y`$ points along the mass centre of two equal masses, and $`P_m`$ exchanges $`X`$ and $`Y`$; in the spacetime algebra this is Urbantke's product of two reflections, used in OI2. **Theorem CB2**: the composite of the boosts $`X \to Y \to Z`$ is $`C = L_{ZY} L_{YX} = P_{m'} P_m`$ with $`m' = Y + Z`$, so it is a pure boost: its rapidity $`a`$ is twice the distance between the two centres in velocity space, it moves only the plane of $`m`$ and $`m'`$, and it is the boost from $`m`$ to $`Cm`$ and the square of the boost from $`m`$ to $`m'`$. **Proposition CB3**: $`\cosh a = S^2/(2(1 + \gamma_{XY})(1 + \gamma_{YZ})) - 1`$ with $`S = 1 + \gamma_{XY} + \gamma_{YZ} + \gamma_{ZX}`$, the characteristic polynomial of $`C`$ is $`(x - 1)^2 (x^2 - 2x\cosh a + 1)`$, its generator is a rational multiple of $`X \wedge Y + Y \wedge Z + X \wedge Z`$, and $`\cosh(a/2) = \cosh(r_{XZ}/2) \cos(\theta/2)`$ with $`\theta`$ the Wigner angle of OI3, so $`a \le r_{XZ}`$, the hyperbolic midline inequality. **Proposition CB4**: every observer $`W`$ sees $`C`$ as the composite of the two boosts $`W \to P_m W \to CW`$, so $`\cosh(a/2) = \cosh(r_W/2) \cos(\theta_W/2)`$ for the rapidity $`r_W`$ from $`W`$ to $`CW`$ and the Wigner angle $`\theta_W`$ that $`W`$ sees; $`\theta_W = 0`$ exactly for observers on the axis of $`C`$, and $`\theta_W`$ tends to $`\pi`$ far from it. The Wigner rotation belongs to the composite together with an observer, not to the composite. On step 2's example $`\cosh a = 5227/3848`$ against $`\gamma_{SC} = 37/24`$. **Proposition CB5**: in the spacetime algebra $`(1 + ZY)(1 + YX) = (Y + Z)(X + Y)`$, so the rotor of $`C`$ is a product of two vectors, with scalar part $`S`$. CB1, CB2, the exchange and CB5's identity are proved in Lean over any commutative ring; the rest is checked exactly with SymPy and numerically. The mathematics is classical hyperbolic geometry (two half-turns make a translation); the physical statement that two boosts always compose to a pure boost for the observers on one axis was not found in a short search. No new prediction.

*Ladder abstract — see the [full list](README.md#the-ladder).*

**Status.** Analysis note, step 9 of the ladder. Theorem prefix **CB**. Companion script:
[`src/verify_composite_boosts.py`](../src/verify_composite_boosts.py) (Parts A to F; §11);
Lean: [`lean/Oziewicz/BoostPolynomial.lean`](../lean/Oziewicz/BoostPolynomial.lean). Prompted by
Bill Page, 7 December 2026, after the supplement on the exponential of an endomorphism
([`exponential_endomorphism.md`](../supplement/exponential_endomorphism.md) §9b) asked what its
polynomial form of a boost gives for the composite of two boosts. Derivation and checks were
drafted with Claude (Anthropic) and are subject to review, and no separate reader has checked
them; every claim about what a paper says is a reading of the cited page.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/composite_boosts.pdf)

---

## 0. What this note asks, inherits and retracts

**Question.** The composite of two boosts is usually written, relative to the first body, as a
boost times a rotation. What is it as a Lorentz transformation, with no observer chosen, and how
does the rotation depend on the observer who decomposes it?

**Inherits.** From step 1: the boost MC1 and the mass centre MC3, which for two equal masses
points along $`X + Y`$. From step 2: the example $`S, B, C`$ of TV7 and the no-go theorem TV6.
From step 5: the setting OI0, the reflections in OI2, the Wigner rotation and polar
decomposition of OI3 (items 1, 3 and 5), the failure of the boosts to compose in OI4, and the
polynomial OI6. From step 8: the remark that two bodies define a third, their mass centre (MD0).
From the supplement on the exponential of an endomorphism: Observation 4.1 and (41) of Cisło,
Oziewicz and Page, EE6 and EE10.

**Retracts or corrects.** Nothing in the repository. A proposal made in the conversation that
led to this note, that the composite of two boosts has an invariant rotation angle $`\beta \ne 0`$
(a loxodromic element), was never committed and is wrong: $`\beta = 0`$ always (CB2). One earlier
statement is sharpened:

| Earlier statement | What happens to it |
|---|---|
| `observer_idempotents.md` OI3 (5): $`e_Z e_Y e_X`$ is the composite boost $`L_{ZX}`$ times the rotation $`H`$, times $`e_X`$ | The product $`L_{ZX} H`$ is itself a pure boost, $`P_{m'} P_m`$, whose rotor is $`(Y + Z)(X + Y)`$ normalised (CB2, CB5); $`H`$ is its polar factor relative to $`X`$, and another observer finds another angle (CB4) |

---

## 1. Sources

- Urbantke (1990, §3) writes a boost as the product of two reflections, in the body and in the
  bisector; Chruściel and Urbantke (2025, Prop. 4.2) do the same with the rotor $`-1 + vu`$.
  OI2 already uses this. CB1 is the same statement for vectors, with the space inversion
  $`v \mapsto u v u`$ in place of the reflection.
- The usual statement of the composite: Rhodes and Semon (introduction) and the textbook
  literature write the resultant of two non-collinear boosts as a boost and a rotation, which is
  OI3's polar decomposition relative to the first frame.
- Aravind (1997): the Wigner angle is the area of the triangle in rapidity space (used in OI3).
- That two point reflections (half-turns) of hyperbolic space compose to a translation along
  the line through their centres, by twice their distance, and that the segment joining the
  midpoints of two sides of a hyperbolic triangle is shorter than half the third side, are
  classical hyperbolic geometry. No textbook was read for this note; both statements are
  checked here directly.
- Not found in a short search (7 December 2026): a statement that the composite of two boosts is
  always a pure boost for the observers on the axis through the two equal-mass centres, or
  that the Wigner angle runs from $`0`$ to $`\pi`$ with the observer. Ungar's gyromidpoints, van
  Wyk (1984), Ben-Menahem (1985), O'Donnell and Visser (2011) and
  [arXiv:1307.2567](https://arxiv.org/abs/1307.2567) were not read (CB-SP3).

---

## 2. Setting

**Definition CB0.** As in OI0: $`V`$ is Minkowski space, $`g`$ of signature $`(-, +, +, +)`$,
$`c = 1`$; a body is a future unit time-like vector, $`\gamma_{XY} = -g(X, Y) = \cosh r_{XY}`$.
For bodies $`X, Y`$ the boost is OI6's polynomial

```math
L_{YX}=\mathrm{id}+\bar X_{XY}+\frac{\bar X_{XY}^2}{1+\gamma_{XY}},\qquad \bar X_{XY}(v)=X\,g(Y,v)-Y\,g(X,v).
```

For a future time-like $`u`$ (not necessarily unit) the **space inversion** of the observer
along $`u`$ is

```math
P_u(v)=-v+\frac{2\,g(u,v)}{g(u,u)}\,u ,
```

which fixes $`u`$, reverses every vector of its rest space, depends only on the line of $`u`$,
and has $`P_u^2 = \mathrm{id}`$. In the spacetime algebra $`\mathrm{Cl}(V, -g)`$ of OI0, for a
unit $`u`$, $`P_u(v) = u v u`$. In velocity space (the hyperboloid of bodies, a model of
hyperbolic 3-space) $`P_u`$ is the half-turn about the point $`u`$.

For three bodies $`X, Y, Z`$ put

```math
m=X+Y,\qquad m'=Y+Z,\qquad C=L_{ZY}\,L_{YX},\qquad S=1+\gamma_{XY}+\gamma_{YZ}+\gamma_{ZX} .
```

By MC3 the mass centre of two equal masses at $`X`$ and $`Y`$ is $`m/|m|`$, with
$`|m| = \sqrt{2(1 + \gamma_{XY})}`$; it is the midpoint of $`X`$ and $`Y`$ in velocity space.

---

## 3. One boost is two space inversions

**Proposition CB1.**

```math
L_{YX}=P_Y\,P_m=P_m\,P_X,\qquad P_m X=Y,\quad P_m Y=X .
```

The space inversion at the equal-mass centre exchanges the two bodies, and the boost is that
exchange followed (or preceded) by the space inversion at the body it ends (or starts) at.

*Proof.* $`g(m, X) = -(1 + \gamma_{XY}) = g(m, m)/2`$, so $`P_m X = -X + m = Y`$. The two
factorizations are an expansion in $`X, Y`$ and $`v`$, with $`g(X, X) = g(Y, Y) = -1`$. ∎ Lean:
`par_mid_swap`, `boost_eq_par_mid`, `boost_eq_mid_par`, over any module over any commutative
ring with a symmetric bilinear form. SymPy: Part B, exact, for three triangles.

---

## 4. Two boosts make a boost

**Theorem CB2.**

```math
C=L_{ZY}\,L_{YX}=P_{m'}\,P_m .
```

Hence:

1. $`C`$ is the identity on the 2-plane orthogonal to $`\Pi = \mathrm{span}(m, m')`$ and a boost in $`\Pi`$: its eigenvalues are $`1, 1, e^{a}, e^{-a}`$, with no rotation;
2. its rapidity is twice the distance in velocity space between the two equal-mass centres, $`\cosh(a/2) = -g(\hat m, \hat m')`$, hats denoting unit vectors;
3. $`C = L_{C\hat m,\, \hat m}`$, the boost of the pair $`(\hat m, C\hat m)`$, and $`C = L_{\hat m' \hat m}^2`$, the square of the boost from one centre to the other.

*Proof.* By CB1, $`L_{YX} = P_Y P_m`$ and $`L_{ZY} = P_{m'} P_Y`$, and $`P_Y^2 = \mathrm{id}`$. On the
complement of $`\Pi`$ both inversions are $`-\mathrm{id}`$, so $`C`$ is the identity there. In $`\Pi`$
it is the product of two half-turns, a translation along the line through $`\hat m`$ and
$`\hat m'`$ by twice their distance. For item 3, $`C\hat m = P_{m'} \hat m`$, so the midpoint of
$`\hat m`$ and $`C\hat m`$ lies on the line of $`m'`$, and CB1 for the pair $`(\hat m, C\hat m)`$ gives
$`L_{C\hat m, \hat m} = P_{m'} P_m = C`$; with $`\mu`$ the midpoint of $`\hat m`$ and $`\hat m'`$,
$`L_{\hat m'\hat m}^2 = P_{m'} P_\mu P_\mu P_m = C`$. ∎ Lean: `composite_eq_par_par`. SymPy:
Part B (the factorization), Part D (D1, D2, D10, the eigenvalues as the characteristic
polynomial), exact; Part F numerically for 2000 random triples.

So the composite of two boosts is a boost, but of another pair: the boosts $`L_{YX}`$ and
$`L_{ZY}`$ compose to the boost of the pair $`(\hat m, C\hat m)`$, not of $`(X, Z)`$. In the pair
groupoid of MC2 the arrows $`(X, Y)`$ and $`(Y, Z)`$ compose to $`(X, Z)`$; that is the failure of
the boosts to compose that TV6 and OI4 describe, and CB2 says what the boosts compose to
instead.

---

## 5. The invariants of the composite

**Proposition CB3.** With $`S`$ as in §2:

```math
\cosh a=\frac{S^2}{2(1+\gamma_{XY})(1+\gamma_{YZ})}-1,\qquad
\chi_C(x)=(x-1)^2\,(x^2-2x\cosh a+1),
```

```math
\tfrac12\,(C-C^{-1})=\frac{S}{2(1+\gamma_{XY})(1+\gamma_{YZ})}\,\big(\bar X_{XY}+\bar X_{YZ}+\bar X_{XZ}\big)=2\cosh\tfrac a2\;\bar X_{\hat m\hat m'} ,
```

and, with $`\bar X_C = (C - C^{-1})/2`$, $`\bar X_C^3 = \sinh^2 a\, \bar X_C`$ and
$`C = \mathrm{id} + \bar X_C + \bar X_C^2/(1 + \cosh a)`$: the composite is again of the form of
Observation 4.1 and (41), with the minimal polynomial of degree 3, never the degree-4 case with
roots $`\pm \sinh a, \pm i\sin\beta`$ (supplement EE6, Problem 6.2, and EE10). Relative to $`X`$,
with $`\theta`$ the Wigner angle of OI3 and $`H = L_{XZ} C`$,

```math
\mathrm{tr}\,C=2+2\cosh a=(1+\gamma_{XZ})(1+\cos\theta),\qquad
\cosh\frac a2=\cosh\frac{r_{XZ}}2\,\cos\frac\theta2 .
```

In particular $`a \le r_{XZ}`$, with equality only when $`\theta = 0`$: the distance between
the midpoints of two sides is at most half the third side, the hyperbolic midline inequality.

*Proof.* By OI3 (5), $`C = L_{ZX} H`$, with $`H`$ a rotation of the rest space of $`X`$ in the
plane of the rest-space parts of $`Y`$ and $`Z`$, which contains the direction of $`v_{XZ}`$. For a
boost of rapidity $`r`$ along a unit vector $`n`$ times a rotation by $`\theta`$ in a plane containing
$`n`$, a direct computation gives the trace $`(1 + \cosh r)(1 + \cos\theta)`$ and the characteristic
polynomial $`(x - 1)^2 (x^2 - 2x\cosh a + 1)`$ with $`2 + 2\cosh a`$ equal to that trace (Part C,
symbolic). By CB2 the trace is $`2 + 2\cosh a`$. OI3's
$`\cos\theta = S^2/((1 + \gamma_{XY})(1 + \gamma_{YZ})(1 + \gamma_{ZX})) - 1`$ then gives the formula
for $`\cosh a`$. The generator: CB2 (3) and OI6 (1) give $`\bar X_C = \bar X_{\hat m, C\hat m}`$, and
$`C\hat m = -\hat m + 2\cosh(a/2)\hat m'`$; expanding $`\hat m, \hat m'`$ in $`X, Y, Z`$ gives the sum
of the three bivectors. The cube relation and the polynomial are OI6 (2), (3) for the pair
$`(\hat m, C\hat m)`$. ∎ SymPy: Part C symbolic; Part D exact for three triangles (D1-D8); Part F
numerically.

*Example.* For step 2's bodies $`S, B, C`$ (TV7), with velocities $`(3/5, 0, 0)`$,
$`(0, 4/5, 0)`$ and $`(-3/13, -4/13, 0)`$: $`\gamma_{SB} = 25/12`$, $`\gamma_{BC} = 9/4`$,
$`\gamma_{CS} = 37/24`$, $`S = 55/8`$ (the sum, not the body), and the composite
$`L_{CB} L_{BS}`$ has

```math
\cosh a=\frac{5227}{3848}\approx 1.3584\quad(a\approx 0.8232),\qquad \gamma_{SC}=\frac{37}{24}\approx 1.5417\quad(r_{SC}\approx 0.9988),
```

$`\cosh(a/2) = 55\sqrt{1443}/1924 \approx 1.0859`$, and the rational factor of the generator is
$`165/481`$. The equal-mass centres have velocities $`(9/35, 16/35, 0)`$ and $`(-1/11, 4/11, 0)`$;
the composite is the boost of speed $`\tanh a \approx 0.677`$ along the line through them, while
$`S`$ sees it as a boost to $`C`$ (speed $`\approx 0.761`$) times TV7's rotation by
$`\theta \approx 31.16°`$, and $`\cosh(r_{SC}/2)\cos(\theta/2) \approx 1.0859`$ as CB3 requires
(SymPy, Part D, exact).

---

## 6. What an observer sees

**Proposition CB4.** Let $`W`$ be any body (observer) and $`U = P_m W`$. Then

```math
C=L_{CW,\,U}\;L_{U W},
```

so every observer sees $`C`$ as the composite of the two boosts $`W \to U \to CW`$, whose
equal-mass centres are again on the lines of $`m`$ and $`m'`$. With $`r_W`$ the rapidity from
$`W`$ to $`CW`$ and $`\theta_W`$ the angle of the Wigner rotation $`H_W = L_{W, CW}\, C`$ that $`W`$
finds,

```math
\cosh\frac a2=\cosh\frac{r_W}2\,\cos\frac{\theta_W}2,\qquad
\cosh r_W=\cosh a+|w_\perp|^2\,(\cosh a-1),
```

where $`w_\perp`$ is the part of $`W`$ orthogonal to $`\Pi`$ and $`|w_\perp|^2 = g(w_\perp, w_\perp) \ge 0`$.
So $`r_W \ge a`$; $`\theta_W = 0`$ exactly when $`W`$ lies in $`\Pi`$, on the axis of $`C`$, and as
$`|w_\perp| \to \infty`$, $`\cos(\theta_W/2) \to 0`$ and $`\theta_W \to \pi`$. Every angle in
$`[0, \pi)`$ is the Wigner angle of $`C`$ for some observer.

*Proof.* $`W + P_m W = -2 g(\hat m, W)\, \hat m`$, so the midpoint of $`W`$ and $`U`$ is $`\hat m`$, and
$`CW = P_{m'} U`$, so the midpoint of $`U`$ and $`CW`$ is $`\hat m'`$. By CB1,
$`L_{UW} = P_U P_m`$ and $`L_{CW, U} = P_{m'} P_U`$, whose product is $`P_{m'} P_m = C`$. CB3 for
the triangle $`(W, U, CW)`$ gives the first formula. For the second, in a frame adapted to
$`\hat m`$ and $`\Pi`$, $`C`$ is the boost of rapidity $`a`$ in $`\Pi`$; write
$`W = (w_0, w_1, w_\perp)`$ with $`w_0^2 - w_1^2 = 1 + |w_\perp|^2`$; then
$`-g(W, CW) = (w_0^2 - w_1^2)\cosh a - |w_\perp|^2`$. ∎ SymPy: Part E, exact for eight rational
observers (E1, E3, E4), and on the axis (E2); Part F numerically for 2000 random observers.

The minimal displacement is the one a classical result names: a translation of hyperbolic space
moves the points of its axis least. In physical terms, the observers on the axis are those for
whom the composite is reciprocal: $`C`$ carries $`W`$ to $`CW`$ and the velocity of $`CW`$ relative to
$`W`$ to minus the velocity of $`W`$ relative to $`CW`$, with no rotation of axes (MC1).

---

## 7. In the spacetime algebra

**Proposition CB5.** In any ring, $`Y^2 = 1`$ implies

```math
(1+ZY)(1+YX)=(Y+Z)(X+Y) .
```

In $`\mathrm{Cl}(V, -g)`$ the rotor of $`C`$ is therefore $`\hat m' \hat m`$, a product of two unit
time-like vectors, and OI3 (5) reads

```math
e_Z\,e_Y\,e_X=\tfrac14\,(Y+Z)(X+Y)\,e_X ,\qquad \langle (Y+Z)(X+Y)\rangle_0=S ,
```

so $`\cosh(a/2) = S/(2\sqrt{(1 + \gamma_{XY})(1 + \gamma_{YZ})})`$, the formula of CB3 without the
detour through $`\theta`$. With $`L_{\hat m'\hat m} = (1 + \hat m'\hat m)/\sqrt{2(1 + \cosh(a/2))}`$,
$`L_{\hat m'\hat m}^2 = \hat m'\hat m`$: this is Baylis and Sobczyk's $`L^2 = u_B u_A`$ (OI §6.3) for the
two centres.

*Proof.* $`(1 + ZY)(1 + YX) = 1 + YX + ZY + ZY\,YX = YX + Y^2 + ZX + ZY = (Y + Z)(X + Y)`$. The scalar
part of the product of two vectors is their dot product $`-g`$. ∎ Lean: `rotor_product`, in any
ring. The vector form is CB2.

---

## 8. Physical reading

- **Two bodies define a third, and the third exchanges them.** Step 8 took Oziewicz's remark
  that two bodies define a third, their mass centre. For equal masses CB1 gives the centre a
  kinematic role: its space inversion swaps the two bodies, and every boost between bodies is
  such a swap followed by a space inversion at a body.
- **The composite has no rotation of its own.** "Boost times rotation" is the polar
  decomposition relative to the first observer (OI3). As a Lorentz transformation the composite
  is a boost in the plane of the two centres, with rapidity $`a \le r_{XZ}`$.
- **The Wigner angle depends on the observer.** Observers on the axis see none; the first body
  $`X`$ sees OI3's $`\theta`$; observers far from the axis see an angle near $`\pi`$, at the price of a
  large boost $`r_W`$. The invariant is the pair $`(a, \Pi)`$, and every observer's pair
  $`(r_W, \theta_W)`$ satisfies $`\cosh(a/2) = \cosh(r_W/2)\cos(\theta_W/2)`$.
- **What composes.** The boosts compose to a boost, not to the boost between the end bodies.
  This is TV6 seen from the other side: no link built from the pair alone composes along the
  pair groupoid, but the boosts are closed under composition up to the choice of pair.

---

## 9. What this does not do

- It makes no new prediction: every formula is a rewriting of the Lorentz group and of
  hyperbolic geometry, and the trace and angle formulas follow from OI3.
- It treats equal masses only. For unequal masses the mass centre is not the midpoint, and its
  space inversion does not exchange the bodies (CB-SP2).
- It composes two boosts. For three or more the product of space inversions has four or more
  factors and need not be a pure boost (CB-SP1).
- The literature search was short (CB-SP3).

---

## 10. Open items

- **CB-SP1.** Three boosts along a path $`X_1 \to X_2 \to X_3 \to X_4`$ give
  $`P_{m_{34}} P_{X_3} P_{m_{23}} P_{m_{12}}`$, four half-turns, which is in general a boost with a
  rotation about its axis (loxodromic). When is it a pure boost, and what is its invariant angle
  in terms of the bodies? For a closed path it is OI3's rotation.
- **CB-SP2.** Unequal masses. Is there a factorization of $`L_{YX}`$, or of the composite, through
  the mass centre $`Z`$ of MC3 with masses $`m_X \ne m_Y`$, and does it say anything about step 8's
  dynamics in the clock of $`Z`$?
- **CB-SP3.** Literature. Ungar's gyromidpoints and gyrocentroids, van Wyk (1984), Ben-Menahem
  (1985), O'Donnell and Visser (2011) and [arXiv:1307.2567](https://arxiv.org/abs/1307.2567) were
  not read; the observer dependence of the Wigner angle (CB4) may be stated there. A textbook
  reference for the half-turn and midline statements of §1 should be read and cited.

---

## 11. Verification

`PYTHONPATH=src python3 -u src/verify_composite_boosts.py` runs every check below and ends with
`CHECKS 75` and `FAILURES []` (run of 7 December 2026, SymPy 1.14.0, NumPy 2.5.3, Python 3; about a
minute). Parts A to E are exact (SymPy); Part F is numerical (NumPy).

| Part | What is checked | How |
|---|---|---|
| A | OI6: the boost polynomial, the cube relation, $`\bar X(X) = \gamma v_{XY}`$, step 8's $`k_i`$ | symbolic bodies in 3+1 on the hyperboloid; three rational bodies with masses 2, 3, 5 |
| B | CB1, CB2, the exchange $`P_m X = Y`$ | exact rationals: TV7's triangle, a right triangle, a non-planar triangle in 3+1 |
| C | the trace and characteristic polynomial of a boost times a rotation in a plane containing its direction | symbolic $`\cosh r, \sinh r, \cos\theta, \sin\theta`$ |
| D | CB2 (2), (3), CB3 on the three triangles; OI3's $`25109/29341`$ | exact rationals and square roots |
| E | CB4 for eight rational observers and an observer on the axis | exact |
| F | the eigenvalues of CB2, CB3, CB4 | 2000 random triples and 2000 random observers, speeds up to 0.95; worst relative errors about $`10^{-13}`$ |

Lean: `lean/Oziewicz/BoostPolynomial.lean`, theorems `gen_self`, `gen_cube`, `gen_antisymm`,
`boost_X`, `boost_Y`, `boost_isometry` (OI6), `par_par`, `par_mid_swap`, `boost_eq_par_mid`,
`boost_eq_mid_par` (CB1), `composite_eq_par_par` (CB2) and `rotor_product` (CB5). Stated for any
module over any commutative ring with a symmetric bilinear form $`B`$, bodies with $`B(X, X) = -1`$,
and a scalar $`c`$ with $`c(1 + \gamma) = 1`$ in place of $`1/(1 + \gamma)`$; `rotor_product` in any
ring. Run in scratch on the owner's server, 7 December 2026 (runs `boost-polynomial-4`,
`boost-polynomial-5`, `boost-polynomial-rotor`), with axioms `propext`, `Classical.choice`,
`Quot.sound` at most. Build of the pushed commit: see §11.1.

### 11.1 Build record

`lean_build` of commit `474ea57` (branch `claude/boost-polynomial-step9`) on the owner's server,
7 December 2026, Lean 4.36.0 with Mathlib v4.36.0 (build log `20261207-104414-build-oziewicz`):
ok, `Oziewicz.BoostPolynomial` built in 21 s. Axioms (run `20261207-104455-axioms-boost-polynomial`,
project `oziewicz`): `propext` for `rotor_product`; `propext`, `Quot.sound` for `gen_self` and
`par_mid_swap`; `propext`, `Classical.choice`, `Quot.sound` for the other ten.

---

## References

- J. Cisło, Z. Oziewicz and W. S. Page, "Exponential of Endomorphism with Minimal Polynomial", in
  *Scientific Legacy of Professor Zbigniew Oziewicz*, World Scientific 2023, Chapter 5,
  [DOI](https://doi.org/10.1142/9789811271151_0005). Observation 4.1 and (41), read as in
  [`exponential_endomorphism.md`](../supplement/exponential_endomorphism.md).
- H. Urbantke, "Physical holonomy, Thomas precession, and Clifford algebra", *Am. J. Phys.* 58
  (1990) 747-750. Read in the preprint version (UWThPh 1988-39), §3, for OI2.
- P. T. Chruściel and H. Urbantke, "Thomas-Wigner rotation via Clifford algebras",
  [arXiv:2501.14855](https://arxiv.org/abs/2501.14855) (2025). Prop. 4.2, read for OI2.
- P. K. Aravind, "The Wigner angle as an anholonomy in rapidity space", *Am. J. Phys.* 65 (1997)
  634-636. Read for OI3.
- J. A. Rhodes and M. D. Semon, "Relativistic velocity space, Wigner rotation and Thomas
  precession", *Am. J. Phys.*, [doi:10.1119/1.1652040](https://doi.org/10.1119/1.1652040),
  [arXiv:gr-qc/0501070](https://arxiv.org/abs/gr-qc/0501070). Only the abstract and the opening of
  the introduction were seen (in a search, 7 December 2026), for the usual statement that the
  resultant of two non-collinear boosts is a boost and a rotation.
- W. E. Baylis and G. Sobczyk, "Relativity in Clifford's geometric algebras of space and
  spacetime", [arXiv:math-ph/0405026](https://arxiv.org/abs/math-ph/0405026) (2004). $`L^2 = u_B u_A`$,
  read for OI §6.3.
