# Two boosts make a boost: the composite through the mass centres, and the observer's Wigner rotation

> Textbooks say that two boosts in different directions compose to a boost and a rotation, the Thomas-Wigner rotation of OI3. This note asks what the composite is without reference to an observer. **Definition CB0**: for bodies $`X, Y`$ the boost $`L_{YX}`$ is OI6's polynomial in the bivector $`X \wedge Y`$, and $`P_u`$ is the space inversion of the observer along $`u`$, which fixes $`u`$ and reverses its rest space. **Proposition CB1**: $`L_{YX} = P_Y P_m = P_m P_X`$, where $`m = X + Y`$ points along the mass centre of two equal masses, and $`P_m`$ exchanges $`X`$ and $`Y`$; in the spacetime algebra this is Urbantke's product of two reflections, used in OI2. **Theorem CB2**: the composite of the boosts $`X \to Y \to Z`$ is $`C = L_{ZY} L_{YX} = P_{m'} P_m`$ with $`m' = Y + Z`$, so it is a pure boost: its rapidity $`a`$ is twice the distance between the two centres in velocity space, it moves only the plane of $`m`$ and $`m'`$, and it is the boost from $`m`$ to $`Cm`$ and the square of the boost from $`m`$ to $`m'`$. **Proposition CB3**: $`\cosh a = S^2/(2(1 + \gamma_{XY})(1 + \gamma_{YZ})) - 1`$ with $`S = 1 + \gamma_{XY} + \gamma_{YZ} + \gamma_{ZX}`$, the characteristic polynomial of $`C`$ is $`(x - 1)^2 (x^2 - 2x\cosh a + 1)`$, its generator is a rational multiple of $`X \wedge Y + Y \wedge Z + X \wedge Z`$, and $`\cosh(a/2) = \cosh(r_{XZ}/2) \cos(\theta/2)`$ with $`\theta`$ the Wigner angle of OI3, so $`a \le r_{XZ}`$, the hyperbolic midline inequality. **Proposition CB4**: every observer $`W`$ sees $`C`$ as the composite of the two boosts $`W \to P_m W \to CW`$, so $`\cosh(a/2) = \cosh(r_W/2) \cos(\theta_W/2)`$ for the rapidity $`r_W`$ from $`W`$ to $`CW`$ and the Wigner angle $`\theta_W`$ that $`W`$ sees; $`\theta_W = 0`$ exactly for observers on the axis of $`C`$, and $`\theta_W`$ tends to $`\pi`$ far from it. The Wigner rotation belongs to the composite together with an observer, not to the composite. On step 2's example $`\cosh a = 5227/3848`$ against $`\gamma_{SC} = 37/24`$. **Proposition CB5**: in the spacetime algebra $`(1 + ZY)(1 + YX) = (Y + Z)(X + Y)`$, so the rotor of $`C`$ is a product of two vectors, with scalar part $`S`$. **Proposition CB6**: three boosts $`X_1 \to X_2 \to X_3 \to X_4`$ have the rotor $`(X_3 + X_4) X_3 (X_2 + X_3)(X_1 + X_2)`$, whose grade-4 part is $`X_4 \wedge X_3 \wedge X_2 \wedge X_1`$; so the composite is a screw, a boost with a rotation $`\beta`$ of its own, exactly when the four bodies are linearly independent, with $`\cosh(a/2)\cos(\beta/2)`$ and $`\sinh(a/2)\sin(\beta/2)`$ given by the Gram determinant and the gamma factors, and every observer sees a Wigner rotation of at least $`\beta`$; four coplanar bodies can even give a pure rotation; and any two boosts compose with no rotation of their own exactly when their four bodies are dependent. **Proposition CB7**: masses do not enter the boosts; for unequal masses the boost still factors through the mass centre, $`L_{YX} = L_{YZ} L_{ZX}`$, and the centre's space inversion exchanges the reduced momenta, not the momenta, which no Lorentz transformation can exchange. CB1, CB2, the exchange and the rotor identities of CB5 and CB6 are proved in Lean; the rest is checked exactly with SymPy, CB5 and CB6 also with Sage's Clifford algebra, and numerically. The mathematics is classical hyperbolic geometry (two half-turns make a translation); Tuynman (2013) writes the area through the midpoints; van Wyk (1999) states that two boosts out of one observer compose to a boost and classifies one family of three; the observer dependence and the criteria of CB6 were not found stated in the papers read. No new prediction.

*Ladder abstract — see the [full list](README.md#the-ladder).*

**Status.** Analysis note, step 9 of the ladder. Theorem prefix **CB**. Companion script:
[`src/verify_composite_boosts.py`](../src/verify_composite_boosts.py) (Parts A to I; §13);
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
- Tuynman ([arXiv:1307.2567](https://arxiv.org/abs/1307.2567), 2013) writes the area of a spherical
  or hyperbolic triangle through the midpoints of its sides, $`\sin(\Omega/2)`$ being the determinant
  of the three unit midpoints, and on the sphere uses the product of the half-turns at the
  midpoints, which fixes a vertex. Abstract read; the body read only through an automated summary
  of the PDF (7 December 2026). With $`\Omega = \theta`$ his eq. (0) agrees with OI3 (Part D, D11).
- O'Donnell and Visser (2011, [arXiv:1102.2001](https://arxiv.org/abs/1102.2001)) decompose a
  product of two boosts into a rotation and a pure boost and give the Wigner angle in the form of
  OI3; as far as an automated summary of the PDF shows, they do not treat three boosts,
  classify the composite, or use midpoints.
- Van Wyk (1999), read in full (a copy supplied by Bill Page, 7 December 2026). §XI sorts products
  of boosts and rotations into three types: $`L(a, b, 0, \phi)`$, which leaves two space-like
  vectors invariant (a pure boost in some plane), $`L(a, b, \theta, 0)`$, which leaves a time-like
  vector invariant (a pure rotation of some observer), and the null type $`L(a, b)`$. He states that
  the product of any two boosts always has the first type, citing his 1991 paper for the count of
  parameters. His boosts $`L(\hat u, \phi)`$ are taken from one frame, so in our terms they are
  $`L_{UO}`$ and $`L_{PO}`$ with a common observer $`O`$: this is CB6 (6) with a repeated body, and
  CB2 (1) is its analogue for a shared body $`Y`$. He does not give the axis, the centres, the
  rapidity or the observer dependence. He then classifies one product of three boosts whose
  rotation axes coincide by whether $`\cos(\theta/2)\cosh(\phi/2)`$ is less than, equal to or greater than
  1 (his (43), (55), (67)), the dependent case of CB6 (3), and adds that when the directions of
  three or more boosts are independent one "must expect" more than five parameters; CB6 (3)
  makes this a criterion. His decomposition (12), $`R(\hat n, \theta_1) L R(\hat n, \theta_2)`$ with
  $`\theta_1 + \theta_2 = \theta_W`$ fixed, splits the Wigner angle between two rotations of the same
  frame; it is not the change of observer of CB4.
- Ben-Menahem (1985): abstract read; the Wigner rotation is separated from the product of two
  boosts by three-space tensor algebra.
- Not found in the papers read (7 December 2026): that the composite of two boosts is a pure boost
  along the axis through the two equal-mass centres with rapidity twice their distance, that the
  Wigner angle runs from $`0`$ to $`\pi`$ with the observer (CB4), or the criteria of CB6 (3) and (6).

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

## 8. Three boosts and more

**Proposition CB6.** For bodies $`X_1, X_2, X_3, X_4`$ let $`T = L_{X_4X_3} L_{X_3X_2} L_{X_2X_1}`$,
$`G_4 = [\gamma_{ij}]`$ with $`\gamma_{ii} = 1`$, $`P = (1 + \gamma_{12})(1 + \gamma_{23})(1 + \gamma_{34})`$ and

```math
S_4=1+\sum_{i < j}\gamma_{ij}+\gamma_{12}\gamma_{34}-\gamma_{13}\gamma_{24}+\gamma_{14}\gamma_{23} .
```

1. In $`\mathrm{Cl}(V, -g)`$ the rotor of $`T`$ is $`R = (1 + X_4X_3)(1 + X_3X_2)(1 + X_2X_1) = (X_3 + X_4)\, X_3\, (X_2 + X_3)(X_1 + X_2)`$, with $`R\tilde R = 8P`$, scalar part $`\langle R\rangle_0 = S_4`$ and grade-4 part $`\langle R\rangle_4 = X_4 \wedge X_3 \wedge X_2 \wedge X_1`$, whose square $`\langle R\rangle_4 \langle R\rangle_4^{\sim} = \det G_4 \le 0`$.
2. So $`T`$ is a boost of rapidity $`a`$ in a time-like plane times a rotation by $`\beta`$ in the orthogonal plane (a screw), with

```math
\cosh\frac a2\cos\frac\beta2=\frac{|S_4|}{\sqrt{8P}},\qquad \sinh\frac a2\sin\frac\beta2=\frac{\sqrt{-\det G_4}}{\sqrt{8P}},\qquad
\chi_T(x)=(x^2-2x\cosh a+1)(x^2-2x\cos\beta+1),
```

   and $`\mathrm{tr}\, T = (S_4^2 - \det G_4)/(2P)`$, the coefficient of $`x^2`$ being $`(S_4^2 + \det G_4)/P - 2`$.
3. $`T`$ has a rotation of its own exactly when $`\det G_4 \ne 0`$, that is, when the four bodies are linearly independent: seen from $`X_1`$, the velocities of $`X_2, X_3, X_4`$ do not lie in one plane. When they are dependent, $`T`$ is a pure boost, a null rotation or a pure rotation as $`S_4^2 >, =, < 8P`$.
4. For every observer $`W`$, with $`T = L_{TW, W} H_W`$, $`n`$ the direction of the velocity of $`TW`$ relative to $`W`$, and $`k`$ the axis of the rotation $`H_W`$ by $`\theta_W`$:

```math
\cosh\frac{r_W}2\cos\frac{\theta_W}2=\cosh\frac a2\cos\frac\beta2,\qquad
\sinh\frac{r_W}2\sin\frac{\theta_W}2\,|n\cdot k|=\sinh\frac a2\sin\frac\beta2 ,
```

   and $`r_W \ge a`$, $`\theta_W \ge \beta`$, with equality on the axis of the screw. Every observer sees a Wigner rotation of at least $`\beta`$. For two boosts, $`\beta = 0`$, the second equation forces $`n \perp k`$, and the first is CB4.
5. Four boosts $`X_1 \to \dots \to X_5`$: the rotor is $`(X_4 + X_5)(X_3 + X_4)(X_2 + X_3)(X_1 + X_2)`$, the product of the four consecutive midpoints, so the composite has a rotation of its own exactly when these four midpoints are linearly independent.
6. Two arbitrary boosts $`L_{B_2A_2}`$ and $`L_{B_1A_1}`$, which need not share a body: the rotor $`(1 + B_2A_2)(1 + B_1A_1)`$ has grade-4 part $`B_2 \wedge A_2 \wedge B_1 \wedge A_1`$, so the product has a rotation of its own exactly when the four bodies are linearly independent, that is, when the two boost axes do not lie in one hyperbolic plane of velocity space. With $`G`$ the $`\gamma`$-matrix of $`(B_2, A_2, B_1, A_1)`$, $`S = \langle (1 + B_2A_2)(1 + B_1A_1)\rangle_0`$ and $`P_2 = (1 + \gamma_{A_1B_1})(1 + \gamma_{A_2B_2})`$: $`\mathrm{tr} = (S^2 - \det G)/P_2`$ and the coefficient of $`x^2`$ is $`2(S^2 + \det G)/P_2 - 2`$. CB2 (a shared body) and van Wyk's two boosts out of one observer (§1) are the cases with a repeated vector.

*Proof.* Item 1: CB5 applied to the last two factors, and $`1 + X_4X_3 = (X_3 + X_4) X_3`$. For
four vectors $`\langle abcd\rangle_0 = (a\cdot b)(c\cdot d) - (a\cdot c)(b\cdot d) + (a\cdot d)(b\cdot c)`$,
and the only term of the expanded product with four different bodies is $`X_4X_3X_2X_1`$, whose
grade-4 part is their wedge; each factor has $`(1 + YX)(1 + XY) = 2(1 + \gamma_{XY})`$. For a
4-blade $`A = X_4 \wedge X_3 \wedge X_2 \wedge X_1`$, $`A\tilde A`$ is the Gram determinant of the four
vectors for the product $`X \cdot Y = \gamma_{XY}`$, which has signature $`(+, -, -, -)`$, so it is $`\le 0`$.
Item 2: a unit even element is $`\pm\exp(\tfrac12(a + I\beta)\hat B)`$ with $`\hat B^2 = 1`$ and $`I^2 = -1`$
commuting with $`\hat B`$ (Hestenes 1966), whose scalar and grade-4 parts are $`\cosh(a/2)\cos(\beta/2)`$
and $`I \sinh(a/2)\sin(\beta/2)`$. Item 4: the rotor of $`L_{TW,W}`$ is
$`\cosh(r_W/2) + \sinh(r_W/2)\, nW`$ and that of $`H_W`$ is $`\cos(\theta_W/2)`$ plus $`\sin(\theta_W/2)`$ times
the unit bivector of the rest space of $`W`$ dual to $`k`$, which is $`\pm I kW`$; their product has
scalar part $`\cosh\tfrac{r_W}2\cos\tfrac{\theta_W}2`$ and grade-4 part
$`\pm I \sinh\tfrac{r_W}2\sin\tfrac{\theta_W}2\,(n\cdot k)`$. That $`r_W \ge a`$ is the classical statement that
a screw motion of hyperbolic space moves the points of its axis least; it and $`\theta_W \ge \beta`$ are
checked numerically here. Item 5: CB5 applied to both pairs. Item 6: as item 1, with the
expansion of a product of two rotors. ∎ Lean: `rotor_product3`,
`rotor_product4` (in any ring). SymPy: Part G, exact for four paths; Part H numerically for 2000
random paths and observers; item 6 exactly for two boosts out of one observer, two boosts with
skew axes, two with coplanar axes, and a shared body (Part G).

*Examples.* Add to step 2's $`S, B, C`$ a fourth body $`D`$ with velocity $`(2/7, -2/7, 4/7)`$. Then
$`\det G_4 = -529/225`$, $`S_4 = 1753/120`$, $`P = 71669/2880`$, and the path $`S \to B \to C \to D`$
composes to a screw with $`a \approx 0.776`$ and $`\beta \approx 31.7°`$ (numerical): no observer sees it
as a pure boost. With $`D`$ at velocity $`(5/13, 0, 0)`$ instead, in the plane of the other three,
$`\det G_4 = 0`$, $`S_4 = 119/9`$, $`P = 19721/864`$ and $`S_4^2/(4P) - 1 = 54125/59163 < 1`$: the three
boosts compose to a pure rotation by $`\beta \approx 23.8°`$ about an observer who sees no boost at
all, although $`T`$ carries $`S`$ to $`D \ne S`$. For the closed path $`D = S`$, $`S_4 = 2(1 + \gamma_{SB} + \gamma_{BC} + \gamma_{CS})`$
and $`S_4^2/(4P) - 1 = 25109/29341`$, OI3's rotation (SymPy, Part G, exact).

---

## 9. Unequal masses

**Proposition CB7.** Let bodies $`X, Y`$ have masses $`m_X, m_Y`$, momenta $`p_X = m_X X`$, $`p_Y = m_Y Y`$,
mass centre $`Z`$ along $`m_X X + m_Y Y`$ (MC3), reduced momenta $`k_X = m_X(X - \gamma_{XZ} Z) = -k_Y`$
(MD1, OI6 (4)) and energies $`\varepsilon_X = m_X\gamma_{XZ}`$, $`\varepsilon_Y = m_Y\gamma_{YZ}`$ relative to $`Z`$.

1. No Lorentz transformation exchanges $`p_X`$ and $`p_Y`$ unless $`m_X = m_Y`$, since it preserves $`g(p, p) = -m^2`$; the 4-velocities are exchanged by $`P_m`$, $`m = X + Y`$, whatever the masses (CB1).
2. The space inversion at the mass centre exchanges the reduced momenta and, up to a multiple of $`Z`$, the momenta:

```math
P_Z\,k_X=k_Y,\qquad P_Z\,p_X=p_Y+(\varepsilon_X-\varepsilon_Y)\,Z .
```

3. The boost factors through the centre, as two collinear boosts and as two space inversions at the midpoints between each body and the centre: $`L_{YX} = L_{YZ} L_{ZX} = P_{Y+Z} P_{Z+X}`$.
4. The centre divides the rapidity $`r = r_{XY}`$ so that $`m_X \sinh r_{XZ} = m_Y \sinh r_{ZY} = |k_X|`$, that is, $`\tanh r_{XZ} = m_Y \sinh r/(m_X + m_Y\cosh r)`$; equal masses give $`r_{XZ} = r/2`$.

So the masses do not enter the boosts or their composites: CB1 to CB6 depend on the bodies' unit
vectors alone. A choice of masses picks a point on each segment and with it a factorization
(item 3, which holds for any point of the segment); the midpoint of CB1 is distinguished because
its space inversion is the only one that exchanges the two bodies. For step 8, $`P_Z`$ is the space
inversion of the rest space of the centre: it reverses every $`k_i`$ and every relative position
$`r_i - r_j`$, and maps a
solution of MD1 to a solution when $`V`$ is invariant under it, which is standard and adds nothing
to the dynamics.

*Proof.* Item 2: $`k_X`$ lies in the rest space of $`Z`$, so $`P_Z k_X = -k_X = k_Y`$, and
$`p_X = \varepsilon_X Z + k_X`$. Item 3: boosts in one time-like plane commute and add rapidities,
and CB2 for the collinear bodies $`X, Z, Y`$ gives the second form. Item 4: $`|k_X| = m_X \sinh r_{XZ}`$
and $`r_{XZ} + r_{ZY} = r`$. ∎ SymPy: Part I, exact for two pairs of masses.

---

## 10. Physical reading

- **Two bodies define a third, and the third exchanges them.** Step 8 took Oziewicz's remark
  that two bodies define a third, their mass centre. For equal masses CB1 gives the centre a
  kinematic role: its space inversion swaps the two bodies, and every boost between bodies is
  such a swap followed by a space inversion at a body. For unequal masses the centre's
  inversion swaps only the reduced momenta (CB7).
- **The composite of two boosts has no rotation of its own.** "Boost times rotation" is the
  polar decomposition relative to the first observer (OI3). As a Lorentz transformation the
  composite is a boost in the plane of the two centres, with rapidity $`a \le r_{XZ}`$.
- **The Wigner angle depends on the observer.** Observers on the axis see none; the first body
  $`X`$ sees OI3's $`\theta`$; observers far from the axis see an angle near $`\pi`$, at the price of a
  large boost $`r_W`$. The invariant is the pair $`(a, \Pi)`$, and every observer's pair
  $`(r_W, \theta_W)`$ satisfies $`\cosh(a/2) = \cosh(r_W/2)\cos(\theta_W/2)`$.
- **Three boosts can have a rotation of their own.** When four bodies are not in one hyperbolic
  plane (velocities, seen from one of them, not coplanar), three boosts compose to a screw, and
  every observer sees a Wigner rotation of at least $`\beta`$. This needs three space dimensions; in
  2+1 dimensions every composite of boosts is a pure boost, a null rotation or a pure rotation.
- **What composes.** The boosts compose to a boost, not to the boost between the end bodies.
  This is TV6 seen from the other side: no link built from the pair alone composes along the
  pair groupoid, but two boosts that share a body are closed under composition up to the
  choice of pair. Two boosts whose axes do not lie in one hyperbolic plane are not, and neither
  are three boosts along a path that leaves such a plane (CB6).

---

## 11. What this does not do

- It makes no new prediction: every formula is a rewriting of the Lorentz group and of
  hyperbolic geometry, and the trace and angle formulas follow from OI3.
- For five or more boosts it gives the invariants as the scalar and grade-4 parts of the
  product of rotors, but no criterion in terms of the bodies alone (CB-SP4).
- Several papers likely to contain parts of CB2, CB4 or CB6 were not read in full (CB-SP3).

---

## 12. Open items

- **CB-SP1.** Three boosts along a path $`X_1 \to X_2 \to X_3 \to X_4`$: when is the composite a
  pure boost, and what is its invariant angle? *Answered by CB6:* a pure boost or pure rotation
  exactly when the four bodies are linearly dependent; otherwise a screw whose invariants are
  given by $`S_4`$, $`\det G_4`$ and $`P`$.
- **CB-SP2.** Unequal masses: is there a factorization through the mass centre, and does it say
  anything about step 8's dynamics? *Answered by CB7:* the boost factors through the centre for
  any masses, but the masses do not enter the boosts; the centre's space inversion exchanges the
  reduced momenta; nothing new for the dynamics.
- **CB-SP3.** Literature. *Answered in part* (§1, read 7 December 2026): Tuynman (2013), O'Donnell
  and Visser (2011), the abstract of Ben-Menahem (1985). Van Wyk (1999) read in full: it states CB2 (1) for two
  boosts out of one observer and the dependent case of CB6 (3) for one family. Not read, because
  they are behind the publisher's paywall: van Wyk (1984; 1991, which associates a triangle with
  the decomposition), Ben-Menahem (1985), Baylis and Jones (1988, on symmetry properties of
  products of boosts). CB4 and the criteria of CB6 may be there. Ungar's gyromidpoints and gyroparallelograms were not read. A
  textbook reference for the half-turn and midline statements is still wanted.
- **CB-SP4.** Five or more boosts: a criterion, in terms of the bodies, for the composite to have
  no rotation of its own. The grade-4 part of a product of more than four vectors is not a single
  wedge.

---

## 13. Verification

`PYTHONPATH=src python3 -u src/verify_composite_boosts.py` runs every check below and ends with
`CHECKS 103` and `FAILURES []` (run of 7 December 2026, SymPy 1.14.0, NumPy 2.5.3, Python 3; about
two minutes). Parts A to E, G and I are exact (SymPy); Parts F and H are numerical (NumPy).

| Part | What is checked | How |
|---|---|---|
| A | OI6: the boost polynomial, the cube relation, $`\bar X(X) = \gamma v_{XY}`$, step 8's $`k_i`$ | symbolic bodies in 3+1 on the hyperboloid; three rational bodies with masses 2, 3, 5 |
| B | CB1, CB2, the exchange $`P_m X = Y`$ | exact rationals: TV7's triangle, a right triangle, a non-planar triangle in 3+1 |
| C | the trace and characteristic polynomial of a boost times a rotation in a plane containing its direction | symbolic $`\cosh r, \sinh r, \cos\theta, \sin\theta`$ |
| D | CB2 (2), (3), CB3 on the three triangles; OI3's $`25109/29341`$; Tuynman's $`\sin^2(\theta/2)`$ as the determinant of the unit midpoints (D11) | exact rationals and square roots |
| E | CB4 for eight rational observers and an observer on the axis | exact |
| F | the eigenvalues of CB2, CB3, CB4 | 2000 random triples and 2000 random observers, speeds up to 0.95; worst relative errors about $`10^{-13}`$ |
| G | CB6 (2), (3): trace and $`x^2`$ coefficient; dependent bodies give $`(x - 1)^2(x^2 - 2cx + 1)`$ and, for $`c < 1`$, a fixed observer; CB6 (6) for two arbitrary boosts | exact, for two independent paths in 3+1, a coplanar path and a closed path; four pairs of boosts |
| H | CB6 (2), (4): eigenvalues from $`S_4`$, $`\det G_4`$, $`P`$; the observer equations; $`r_W \ge a`$, $`\theta_W \ge \beta`$ | 2000 random paths with a random observer each; worst errors about $`10^{-12}`$ |
| I | CB7 | exact, masses 2 and 7, and 1 and 3 |

`src/verify_composite_boosts.sage` checks CB5, CB6 (1) and (5), and the correspondence between
rotors and the boost polynomials, with Sage's `CliffordAlgebra` instead of matrices, exactly over
$`\mathbb Q`$ for three triangles, four three-boost paths and one four-boost path. Run
`20261207-112602-verify_composite_boosts`, SageMath 10.10, 7 December 2026: `CHECKS 33`,
`FAILURES []`. This check shares no code with the SymPy script.

Lean: `lean/Oziewicz/BoostPolynomial.lean`, theorems `gen_self`, `gen_cube`, `gen_antisymm`,
`boost_X`, `boost_Y`, `boost_isometry` (OI6), `par_par`, `par_mid_swap`, `boost_eq_par_mid`,
`boost_eq_mid_par` (CB1), `composite_eq_par_par` (CB2), `rotor_product` (CB5), `rotor_product3`
and `rotor_product4` (CB6 (1), (5)). Stated for any module over any commutative ring with a
symmetric bilinear form $`B`$, bodies with $`B(X, X) = -1`$, and a scalar $`c`$ with
$`c(1 + \gamma) = 1`$ in place of $`1/(1 + \gamma)`$; the three rotor identities in any ring.

### 13.1 Build record

`lean_build` of commit `474ea57` (branch `claude/boost-polynomial-step9`) on the owner's server,
7 December 2026, Lean 4.36.0 with Mathlib v4.36.0 (build log `20261207-104414-build-oziewicz`):
ok, `Oziewicz.BoostPolynomial` built in 21 s. Axioms (run `20261207-104455-axioms-boost-polynomial`,
project `oziewicz`): `propext` for `rotor_product`; `propext`, `Quot.sound` for `gen_self` and
`par_mid_swap`; `propext`, `Classical.choice`, `Quot.sound` for the other ten.

Second build, after CB6: `lean_build` of commit `53f8353`, 7 December 2026 (build log
`20261207-111820-build-oziewicz`): ok. Axioms (run `20261207-111843-axioms-boost-polynomial-2`):
`propext` for `rotor_product`, `rotor_product3`, `rotor_product4`; as above for the others.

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
- C. B. van Wyk, "Momentum and spin of a particle with spin unity", *J. Math. Phys.* 40 (1999)
  2716-2734, [doi:10.1063/1.532725](https://doi.org/10.1063/1.532725). Read in full, 7 December
  2026: §II, eqs. (1)-(16); §V, eqs. (43), (48)-(51); §VI, (55); §VII, (67)-(68); §XI. Also van Wyk, *Am. J. Phys.* 52 (1984) 853-854,
  [doi:10.1119/1.13538](https://doi.org/10.1119/1.13538), and *J. Math. Phys.* 32 (1991) 425-430,
  [doi:10.1063/1.529429](https://doi.org/10.1063/1.529429), not read.
- A. Ben-Menahem, "Wigner's rotation revisited", *Am. J. Phys.* 53 (1985) 62-66,
  [doi:10.1119/1.13953](https://doi.org/10.1119/1.13953). Abstract read, 7 December 2026.
- W. E. Baylis and G. Jones, "Special relativity with Clifford algebras and 2×2 matrices, and the
  exact product of two boosts", *J. Math. Phys.* 29 (1988) 57-62,
  [doi:10.1063/1.528135](https://doi.org/10.1063/1.528135). Not read (paywalled).
- G. M. Tuynman, "Areas of spherical and hyperbolic triangles in terms of their midpoints",
  [arXiv:1307.2567](https://arxiv.org/abs/1307.2567) (2013). Abstract read; body through an automated
  summary, 7 December 2026.
- K. O'Donnell and M. Visser, "Elementary analysis of the special relativistic combination of
  velocities, Wigner rotation, and Thomas precession", *Eur. J. Phys.* 32 (2011),
  [doi:10.1088/0143-0807/32/4/016](https://doi.org/10.1088/0143-0807/32/4/016),
  [arXiv:1102.2001](https://arxiv.org/abs/1102.2001). Through an automated summary of the PDF,
  7 December 2026: §4.1, eqs. (38)-(40), (69)-(70).
- D. Hestenes, *Space-Time Algebra*, Gordon and Breach (1966). For the exponential form of a
  rotor (CB6 (2)); not re-read for this note.
