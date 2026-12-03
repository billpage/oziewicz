# Acceleration as a Lie derivative: Oziewicz's proposal, Matolcsi's acceleration, and an unfinished discussion

> In his last papers and letters Oziewicz defined the acceleration of a body $`Y`$ relative to a body $`X`$ as the Lie derivative $`L_X v_{XY}`$ of their binary velocity, and from 2017 until 2020 he and Bill Page asked whether this, or Matolcsi's covariant acceleration, is the right one for dynamics. This supplement collects the material and answers the question in part. Oziewicz's acceleration is a Lie bracket of the two bodies, for derivations of any commutative algebra (LA1, proved in Lean). It differs from the material acceleration, which is Matolcsi's for an inertial reference, by exactly the convective term: $`\nabla_U v = L_X v + \nabla_v U`$ (LA2). For an inertial reference it is the local derivative $`\partial_t v`$ of the velocity field, which is Matolcsi and Ván's upper convected derivative (LA3). It therefore depends on the congruence and not only on the world line: one circular orbit has Oziewicz acceleration zero in a rigidly rotating congruence and the centripetal value in a translating one, and the factor $`(c^2 - v^2)/(c^2 - uv)`$ found in Bill Page's worksheet of December 2020 is this effect (LA4). Its time-like part is the reference's own acceleration (LA5), mutual accelerations fail to be reciprocal by exactly the variation of the groupoid factor (LA6), and accelerations compose only up to a bracket of the two velocities (LA7). Lie derivatives of clock forms, not of velocity vectors, give accelerations that are properties of a world line (LA8), and with a metric the Levi-Civita connection adds no data (LA9). For non-inertial observers the Lie acceleration is defined where Matolcsi's is not; for the dynamics of a point body it is half of the answer.

**Status.** Supplement (a review of sources, with new results), prefix **LA**. Requested by
Bill Page, 3 December 2026: find and review the material on Oziewicz's proposal to define
relativistic acceleration by a Lie derivative, including Matolcsi's related work, as a
discussion with Oziewicz that was not finished. Companion files:
[`src/verify_lie_acceleration.py`](../src/verify_lie_acceleration.py) (SymPy, 38 exact checks)
and [`lean/Oziewicz/Acceleration.lean`](../lean/Oziewicz/Acceleration.lean) (Lean 4 with
Mathlib). **Every statement of what a source says is a reading**: of the page for
Oziewicz's long version and Matolcsi's second edition (OCR text), of the arXiv text for
Matolcsi and Matolcsi (2005), and, for Matolcsi and Ván (2007) and Jantzen, Carini and Bini
(1992), of the equations as reported by a summarising tool, not checked line by line. The
correspondence between Oziewicz and Bill Page is used for background and is paraphrased,
not quoted. Drafted with Claude (Anthropic) and subject to review.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/lie_acceleration.pdf)

---

## 0. What this supplement inherits and retracts

**Inherits** the binary velocity MC1 and the dictionary MC0 of
[`mass_centre.md`](../analysis/mass_centre.md), and MF10 of
[`metric_free_body.md`](../analysis/metric_free_body.md): part 3 (for a unit body and its
metric clock, $`L_u \alpha = -g(\nabla_u u, \cdot)`$), part 4 (the time-like part of a
relative acceleration) and part 5 (the gauge). From
[`magnetismo.md`](magnetismo.md), MG3: the one-body acceleration $`a = \mathcal L_L S`$ of a
clock $`S`$.

**Refines** MF10, part 4: the time-like part of $`L_X v_{XY}`$ vanishes for every body
$`Y`$ if and only if $`L_X \alpha_X = 0`$ (LA5).

**Corrects** a remark in Bill Page's worksheet of 6 December 2020 (§2.3): the term
$`v\, u_x`$ that it calls convective is the base frame's view of a local derivative; in the
ship's own coordinates Oziewicz's acceleration has no convective term (LA4).

---

## 1. Notation

$`F`$ is a commutative algebra of scalars and $`\mathrm{der}\,F`$ its derivations (vector
fields); $`[A, B] = A \circ B - B \circ A`$ is their bracket and $`L_A B = [A, B]`$. A body
is a derivation $`X`$ with a clock, a one-form $`\alpha_X`$ with $`\alpha_X X = 1`$
(Oziewicz 1.4.1). With a metric $`g`$, the clock is $`\alpha_X = gX/((gX)X)`$ (1.6.6), and
bodies are normalised by $`(gX)X = \det g = -c^2`$ (1.6.5). The groupoid factor of two
bodies is

```math
\gamma = \alpha_X Y = \alpha_Y X \qquad (1.4.13),
```

symmetric by postulate. The body $`Y`$ normalised to the clock of $`X`$, and the binary
velocity (1.4.7), are

```math
U = \frac{Y}{\gamma}, \qquad v_{XY} = U - X, \qquad \alpha_X v_{XY} = 0 .
```

$`\nabla`$ is a torsion-free connection, $`\nabla_A B - \nabla_B A = [A, B]`$; with a metric
it is the Levi-Civita connection. Two accelerations of $`Y`$ relative to $`X`$ are compared:

```math
a^{\mathrm{Oz}}_{XY} = L_X v_{XY} \quad \text{(Oziewicz, Definition 1.8.1)}, \qquad a^{\mathrm{mat}}_{XY} = \nabla_U v_{XY} = \frac{1}{\gamma}\nabla_Y v_{XY} \quad \text{(material)} .
```

The second is the derivative of the relative velocity along the body, per unit of the
reference's time. For a one-form $`\beta`$, $`(L_A \beta)(Z) = A(\beta Z) - \beta [A, Z]`$.
In coordinate examples $`X = \partial_t`$ is an inertial reference with clock
$`\mathrm{d}t`$, $`v`$ the three-velocity field of $`Y`$ relative to it, and
$`(v \cdot \nabla) v`$ the convective term of fluid mechanics. Equation numbers
(1.x.y) are those of Oziewicz's long version (2017).

---

## 2. Sources

### 2.1 Oziewicz's texts

**Long version of *Many-body mass-centre* (revised 11 April 2017), §1.8 "Accelerations are
mutual".** §1.8.1 reads the Euler derivative of fluid mechanics, $`Y = \partial_t + v^i
\partial_i = X + v_{XY}`$ (1.8.3), as the definition of a relative velocity field, and
Newton's and Euler's acceleration as a composition of derivations, which is not a tensor
(1.8.5)-(1.8.6). §1.8.2 repeats §1.2.2: Einstein's acceleration $`\nabla_X X`$ concerns one
body only and is absolute, and following Keres (1972 §2.8, 1973, 1976) a relative
acceleration should be the Lie derivative of a relative velocity, "not Christoffel
derivation". §1.8.3 gives **Definition 1.8.1**:

```math
\text{Acceleration} \equiv L_X v_{XY} = \Big[X, \frac{1}{\gamma} Y\Big] = \frac{1}{\gamma}[X, Y] + \Big(X \frac{1}{\gamma}\Big) Y \qquad (1.8.9),
```

with coordinate forms (1.8.11)-(1.8.13) and the Newtonian limit (1.8.14)-(1.8.17), where
the acceleration is $`(\partial_t)_x (\partial x / \partial t)_y`$: a second partial
derivative whose two derivatives are taken in different directions. He stresses that it is
a vector field on spacetime, not the second derivative of a trajectory. §1.8.4 gives the
mutual accelerations (1.8.18)-(1.8.19),

```math
L_X v_{XY} = \frac{1}{\gamma}[X, Y] - \frac{1}{2}\gamma\Big(X \frac{v^2}{c^2}\Big) Y, \qquad L_Y v_{YX} = \frac{1}{\gamma}[Y, X] - \frac{1}{2}\gamma\Big(Y \frac{v^2}{c^2}\Big) X ,
```

says they are not reciprocal, names two "strange" ones, $`L_X v_{YX}`$ and $`L_Y v_{XY}`$
(1.8.20), asks for their magnitudes, and guesses that accelerations in the groupoid are not
space-like. MF10 settled the guess. §1.3.5-1.3.6 define the Lie derivation by
$`L_X = (d + \mathrm{ev}_X)^2`$ and stress that it is unique, while the conditions on a
Christoffel derivation leave freedom, "as was observed by Cartan in 1923".

**Short version (2014).** Oziewicz wrote on 12 April 2017 that its Hypothesis 3.4 (p. 14)
already defines acceleration as the Lie derivative of the relative velocity vector (3.7),
giving the commutator $`[X, Y]`$. The published text was not re-read here (LA-SP1).

***Magnetismo* (lecture notes, 2014 to 2020).** One-body acceleration is the Lie
derivative of the clock, $`\mathcal L_L S = a`$, with $`dS = S \wedge a + \Omega`$ (MG3,
the notes' (7.8.5)).

***Relativity groupoid, instead of relativity group* (2007).** The abstract assigns
kinematics to the associative Frobenius algebra of observers and dynamics to the
non-associative Frölicher-Richardson operator algebra, the setting of brackets.

### 2.2 The correspondence

Paraphrased from Bill Page's email archive; dates are those of the messages.

| Date | Content |
|---|---|
| 20-21 May 2011 | On Hamilton and Lisle's river model of black holes: Oziewicz asks where the acceleration of the river is; the covariant derivative of an observer field splits into an acceleration part and a rotation part. Bill Page: dynamics without an observer may be a contradiction. |
| 21-23 Nov 2015 | Matolcsi (1993) p. 198, §4.5. Bill Page: Matolcsi calls relative acceleration a vector "of cotype $`I \otimes I`$", and the expression $`g \cdot \dot r`$ there is a covector; since absolute acceleration is a covector in the same sense, an observer might be specified by a time-like vector field together with a one-form. Oziewicz agrees: that is what their papers accept. |
| 11-12 Apr 2017 | Oziewicz first reads Matolcsi's acceleration as a second derivative of a scalar, as in Newton and Euler. Bill Page points to the propositions of §4.2 and §4.5 and to Matolcsi's formula for relative acceleration (eq. (8) of the paper published as Matolcsi and Matolcsi 2005). Oziewicz: Matolcsi differentiates the function $`r(t)`$ twice; his own acceleration is the commutator of Hypothesis 3.4, which in coordinates is a second time derivative taken in two different directions. He sends the long version with acceleration for finite light speed added. |
| 13-14 Apr 2017 | Oziewicz now reads Matolcsi's acceleration as a covariant derivative and proposes that it is $`D_X(Y/\gamma) - D_X X`$ projected onto $`\ker gX`$, with $`\gamma^2`$ in Matolcsi's denominator against $`\gamma`$ in his. He asks whether dynamics is a covariant derivative or a Lie derivative, notes that the Lie derivative is unique while connections are not, and asks why an acceleration must lie in the rest space. Bill Page: perhaps covariant derivatives give a "relative" mechanics and the Lie derivative an "absolute" one; part of a relative acceleration should be time-like, because the observer changes; the draft's Corollary 7.8 (later (1.8.18)) shows non-reciprocal accelerations. |
| 14-15 Apr 2017 | Oziewicz: Newton's third law fails for finite light speed; if the acceleration has a time-like part, so must the force; if the correct acceleration is Matolcsi's, what does the commutator mean? Acceleration is a consequence, not a premise. Bill Page: he prefers the Lie derivative; the observer algebra should be extended by derivations. |
| 20 Apr-1 May 2020 | On $`dP = u \wedge (u \cdot dP) + u \cdot (u \wedge dP)`$: Oziewicz calls the first term a self-force and the second spin, and says acceleration is mass-free, the Lie derivative of velocity, now gathered in §1.8. Bill Page accepts acceleration as a Lie derivative of velocity, absolute and relative, and notes that $`u \cdot dP`$ is the Lie derivative of the momentum along the clock. |
| 22-23 Jul 2020 | Oziewicz: connection, parallel transport, geodesics and probably curvature are not needed; the universe is binary velocities and binary accelerations. Bill Page: the important objects are endomorphisms $`x \otimes \xi`$, idempotent or nilpotent; acceleration and rotation appear as the annihilators. |
| 12-17 Aug 2020 | Bill Page: the absolute ("convective") acceleration $`\mathrm{ev}_P(d\,gP) = L_P(gP)`$ is the one-form of Einstein's $`\nabla_P P`$ for a normalised $`P`$, intrinsic to the body; the relative acceleration of §1.8.1 must be a Lie derivative of the relative velocity; can dynamics be written with $`L_Z v_{Zi}`$ relative to the mass centre (MC-SP4)? Oziewicz: one can try. Bill Page proposes to continue with hydrodynamics, and Oziewicz agrees. |
| 7-9 Sep 2020 | Oziewicz proposes that accelerations compose, $`[P, Q] \circ [Q, S] = [P, S]`$, giving a groupoid of accelerations beside that of velocities. Bill Page: the bracket should be $`[P, Q/\gamma_{PQ}]`$; it is not clear how changes in different directions compose; and does calling $`L_X v_{XY}`$ the acceleration of $`Y`$ imply that the state of $`X`$ does not change? This is the last exchange on the subject found. |

### 2.3 Bill Page's worksheet and talk (2020-2021)

*Oziewicz intrinsic relativity in classical relativistic coordinates* (Maple
DifferentialGeometry worksheet, draft of 6 December 2020; emailed to D. Cyganski on 7
December 2020 and to G. M. Koczan on 21 October 2021) works in 1+1 dimensions with a base
station, a ship and a projectile, against Cyganski's Rindler worksheet. Its §7 computes
$`L_X v_{XY}`$ (worksheet (7.1)-(7.5)) and finds:

- the relation between the Lie and covariant derivatives through zero torsion, (7.7)-(7.11),
  which is LA2;
- a time-like part that vanishes when the ship is inertial, (7.5) and (7.22), which is LA5;
- for a projectile field uniform in the base frame, Oziewicz's acceleration (7.6) differs
  from Cyganski's transformed acceleration by the factor $`(c^2 - v^2)/(c^2 - uv)`$, which
  LA4 explains;
- non-reciprocal mutual accelerations, (7.23).

Bill Page presented the calculation at the Seminar on Fundamental Problems in Physics on
20 October 2021. Koczan then asked for a simplified formula and an interpretation for an
inertial observer; LA3 gives one. Bill Page's submission to GOL 2021 (*Applied Category
Theory Graph-Operad-Logic, Zbigniew Oziewicz in memoriam*) was titled *Concepts of Relative
Acceleration*; its text was not found (LA-SP3).

### 2.4 Matolcsi

***Spacetime Without Reference Frames*, 2nd edition (2018).** Non-relativistic part: the
absolute acceleration of a world line function is $`\ddot r`$ (I.2.1.2); an observer
$`U`$ has the acceleration field $`A_U = DU \cdot U`$ (I.3.1.2); relative acceleration is the second
derivative of the motion in the observer's space, so it is defined only for rigid
observers, whose spaces are affine. For a rigid rotation-free observer
$`\ddot r_U = \ddot r - A_U(r)`$ (I.6.2.1); for a rotating one the Coriolis and centrifugal
terms appear (I.6.3.2). Relativistic part: the absolute acceleration $`\ddot r(s)`$ is
spacelike and orthogonal to $`\dot r`$ (II.2.3.4), $`A_U := DU \cdot U`$ (II.3.1.2), and
the relative acceleration is defined only relative to a standard inertial frame
(II.4.5). With $`u`$ the frame and $`s`$ proper time, Matolcsi and Matolcsi (2005), eqs.
(7)-(9), write it as

```math
\mathbf v_{\mathbf u} = \frac{\dot r}{-\mathbf u \cdot \dot r} - \mathbf u, \qquad \mathbf a_{\mathbf u} = \frac{1}{(-\mathbf u \cdot \dot r)^2}\Big(\ddot r + \frac{\dot r\,(\mathbf u \cdot \ddot r)}{-\mathbf u \cdot \dot r}\Big), \qquad -\mathbf u \cdot \dot r = \gamma_{\mathbf u} ,
```

the second derivative of the motion with respect to $`\mathbf u`$-time (the printed (8)
lacks a parenthesis). The book adds that the relative acceleration does not equal the
absolute one.

**Matolcsi and Gruber (1996)** (in the Project): the spacelike derivative is absolute, a
time-like derivative exists only relative to a velocity field $`u`$, $`D_u = u \cdot D`$.

**Matolcsi and Ván, *Absolute time derivatives* (2007).** In non-relativistic spacetime,
the material time derivative of a spacelike vector relative to a rotating observer is
$`\partial_0 + \mathbf v \cdot \nabla + \Omega`$, a covariant derivative (their (27)); the
upper convected derivative of continuum mechanics is the Lie derivative along the flow,
$`L_u c = D_u c - c \cdot (\nabla u)^*`$, with relative form
$`(\partial_0 + \mathbf v \cdot \nabla) c - c \cdot (\nabla \mathbf v)^*`$ (their (29)-(30));
the lower convected derivative is a Lie derivative of a covector (31)-(34); Jaumann's is a
symmetrised combination (35); and $`L_u u = 0`$ (§6.2). They do not discuss acceleration.

### 2.5 Others

**Jantzen, Carini and Bini (1992)** define three temporal derivatives along an observer
congruence $`u`$: Fermi-Walker, Lie (the projection $`P(u)`$ of $`L_u`$) and co-rotating Fermi-Walker, which
differ by the rotation and expansion tensors (their (2.14), (2.18)), and three relative
accelerations of a world line $`U = \gamma(u + \nu)`$,

```math
a_{(\mathrm{tem})}(U, u) = \big[\nabla_{(\mathrm{tem})}(u) + \nabla(u)_{\nu}\big]\, \nu \qquad (5.3), (5.6) .
```

Each is a temporal derivative plus a spatial covariant derivative along $`\nu`$: Oziewicz's
acceleration, projected, is the first term of their Lie version (LA2, LA3).

**Not read:** Keres (1972) §2.8, which Oziewicz credits (MF-SP5); Koczan (2021,
*Acta Phys. Pol. A* 139, 401), which defines a relativistic acceleration by differentiating
velocity subtraction (abstract only); Scotti (2016), a Cartan-calculus formulation of
Euler's equations that Bill Page cited on 17 August 2020.

---

## 3. Results

Lean statements are about derivations of an arbitrary commutative algebra over an arbitrary
commutative ring, as in Oziewicz's algebraic setting; nothing in them says that a body is
time-like or that $`u`$ is $`1/\gamma`$. Coordinate checks are SymPy, exact.

### LA1 (the acceleration is a bracket of the two bodies)

For derivations $`X, Y`$ and a scalar $`u`$ (standing for $`1/\gamma`$), with
$`v_{XY} = uY - X`$ and $`U = uY`$:

```math
L_X v_{XY} = [X, uY] = u\,[X, Y] + (Xu)\, Y = [U, v_{XY}] .
```

The first equality is (1.8.9), and $`X(1/\gamma) = -\tfrac12 \gamma\, X(v^2/c^2)`$ turns it
into (1.8.18) (check A6). The last says that the Lie derivative along the reference and
along the body give the same vector: Oziewicz's acceleration is the bracket of the two
bodies, each normalised to the reference's clock, $`[X, U]`$.

*Lean:* `Acceleration.accel_eq`, `Acceleration.accel_along_body`. *Checks:* A5, A10.

### LA2 (Lie acceleration against material acceleration)

For any torsion-free $`\nabla`$,

```math
\nabla_U v_{XY} = L_X v_{XY} + \nabla_{v_{XY}} U .
```

*Proof.* $`\nabla_{X + v} v = \nabla_X v + \nabla_v v`$ and $`L_X v = \nabla_X v - \nabla_v X`$,
so the difference is $`\nabla_v X + \nabla_v v = \nabla_v U`$. $`\square`$

The material acceleration is Oziewicz's plus the derivative of the body's field along the
relative velocity: Euler's split of a material derivative into a local and a convective
part, relative to any reference. Bill Page's worksheet (7.9) has the same relation through
zero torsion. For an inertial reference in Minkowski space, $`\nabla X = 0`$ and the
convective term is $`\nabla_v v`$.

*Lean:* `Acceleration.material_eq_lie_add`. *Checks:* A8 (inertial, 3+1, general field),
B2 (Rindler reference), D6.

### LA3 (inertial reference: the local derivative)

Let $`X = \partial_t`$ be inertial in Minkowski space with clock $`\mathrm{d}t`$, and
$`Y = \gamma(\partial_t + v)`$ with $`v = v^i(t, x)\, \partial_i`$. Then $`v_{XY} = v`$ and

```math
L_X v_{XY} = \partial_t v, \qquad \frac{1}{\gamma} \nabla_Y v_{XY} = \partial_t v + (v \cdot \nabla) v = \mathbf a_{\mathbf u} ,
```

the last being Matolcsi's (8) with $`\mathbf u = X`$, $`\dot r = Y`$, $`\ddot r = \nabla_Y Y`$
(check A9, $`c = 1`$). No factor $`\gamma`$ survives in $`L_X v_{XY}`$: the terms of (1.8.9)
cancel. So Matolcsi's relative acceleration is the material acceleration, the derivative
along the body, and Oziewicz's is the local, Eulerian derivative at a fixed place of the
reference; this is the content of his Newtonian (1.8.15). In Matolcsi and Ván's terms,
$`L_U w = \partial_t w + (v \cdot \nabla) w - (w \cdot \nabla) v`$ is the upper convected
derivative of a spacelike field $`w`$, and for $`w = v`$ it is $`\partial_t v`$ (checks H1,
H2): **Oziewicz's acceleration is the upper convected (Oldroyd) derivative of the relative
velocity field.** This is also the simple interpretation for an inertial observer that
Koczan asked for in October 2021 (if it is his, LA-SP4).

The April 2017 reading of Matolcsi, $`D_X(Y/\gamma) - D_X X`$ projected onto the rest space,
differentiates along the reference; (8) differentiates along the body, per unit of
reference time, and for an inertial frame needs no projection.

*Checks:* A3, A4, A7, A9, H1, H2.

### LA4 (the Lie acceleration depends on the congruence)

$`L_X v_{XY}`$ is not determined by the world line of a body; it depends on how the body is
extended to a field. *Example.* Let $`X = \partial_t`$ and take the circular orbit
$`x = R\cos \omega t`$, $`y = R \sin \omega t`$. It lies in the rigidly rotating congruence
$`U = \partial_t + \omega(x\,\partial_y - y\,\partial_x)`$ and in the translating congruence
$`U = \partial_t + \omega R(-\sin\omega t\, \partial_x + \cos\omega t\, \partial_y)`$. On the
orbit:

| Congruence | $`L_X v_{XY}`$ | $`\nabla_U v_{XY}`$ |
|---|---|---|
| rigid rotation | $`0`$ | $`-\omega^2 (x, y)`$ |
| translation | $`-\omega^2 (x, y)`$ | $`-\omega^2 (x, y)`$ |

(checks C1-C4). The material acceleration, what an accelerometer on the body would read
through $`\nabla_Y Y`$, is the same for both.

*The worksheet's factor.* In Bill Page's 1+1 example a projectile field $`u(t)`$,
uniform in the base frame, is seen from a ship with constant velocity $`v`$. With
$`X = \partial_{t'}`$ the ship (Oziewicz's normalisation) and $`e = \partial_{x'}`$:

```math
L_X v_{XY} = \frac{\dot u\,\sqrt{1 - v^2/c^2}}{(1 - uv/c^2)^2}\, e = \frac{\partial u'}{\partial t'}\Big|_{x'}\, e, \qquad \nabla_U v_{XY} = \frac{\dot u\,(1 - v^2/c^2)^{3/2}}{(1 - uv/c^2)^3}\, e ,
```

the first being the worksheet's (7.6) and the second the standard transformed acceleration
(Cyganski's `a1fromvu`). Their ratio is $`(c^2 - v^2)/(c^2 - uv)`$ (checks D2-D5). The cause
is the relativity of simultaneity: a field uniform for the base is not uniform for the ship,
$`\partial u'/\partial x' \ne 0`$ (D7), so in the ship's coordinates the material
acceleration has a convective term $`u' \partial_{x'} u'`$ and Oziewicz's has none (D8). The
worksheet's reading of $`v\, u_x`$ as a convective term is the base frame's view of this.

So $`L_X v_{XY}`$ is a property of a pair of congruences. That agrees with Oziewicz's
ontology, where a body is a derivation and its position space a congruence (Keres's
$`y`$-space), but it means that $`L_X v_{XY}`$ cannot be the acceleration of a point body
in Newton's second law.

### LA5 (the time-like part is the reference's acceleration)

If $`\alpha_X v = 0`$ then $`\alpha_X(L_X v) = -(L_X \alpha_X)(v)`$ (MF10, part 4).
Since $`(L_X \alpha_X)(X) = X(1) = 0`$ always, and $`\mathrm{der}\,F`$ is spanned by $`X`$
and $`\ker \alpha_X`$, the time-like part of $`L_X v_{XY}`$ vanishes for every body $`Y`$
if and only if $`L_X \alpha_X = 0`$. For a metric clock and a unit $`X`$, $`L_X \alpha_X`$
is the one-form of Einstein's $`\nabla_X X`$, up to sign (check B5; MF10, part 3). So
$`L_X v_{XY}`$ does not presuppose that the reference is unchanged: the reference's own
acceleration is its time-like part. This answers Bill Page's question of 9 September 2020
and Oziewicz's of 13 April 2017 (why must an acceleration lie in the rest space?): a
projection onto $`\ker \alpha_X`$ removes exactly the reference's acceleration. Matolcsi's
frames are inertial, so his relative acceleration is spacelike without projection.

*Lean:* `Acceleration.clock_of_accel`. *Checks:* B1, B3, B4, B5; worksheet (7.5), (7.22).

### LA6 (mutual accelerations)

For the symmetric factor $`\gamma`$,

```math
L_X v_{XY} + L_Y v_{YX} = \Big(X\frac{1}{\gamma}\Big) Y + \Big(Y\frac{1}{\gamma}\Big) X, \qquad L_Y v_{XY} = \Big(Y\frac{1}{\gamma}\Big) Y + [X, Y] .
```

Mutual accelerations fail to be reciprocal by exactly the rate of change of the groupoid
factor along the two bodies; with $`\gamma = 1`$ (Newtonian) they are reciprocal. In terms
of speeds the sum is $`-\tfrac12\gamma\big[X(v^2/c^2)\, Y + Y(v^2/c^2)\, X\big]`$; Bill
Page's email of 15 April 2017 kept only the first term. The second equation is one of the
"strange" accelerations of (1.8.20); the other, $`L_X v_{YX}`$, is its mirror image.

*Lean:* `Acceleration.mutual_sum`, `Acceleration.strange_accel`. *Checks:* E1-E3 (general
fields of rapidities $`a(t, x)`$, $`b(t, x)`$ in 1+1).

### LA7 (accelerations do not compose by addition)

With $`\gamma = 1`$ and velocities $`v_{PQ} = Q - P`$, for three bodies $`P, Q, S`$:

```math
L_P v_{PS} = L_P v_{PQ} + L_Q v_{QS} - [v_{PQ}, v_{QS}], \qquad \nabla_S v_{PS} = \nabla_Q v_{PQ} + \nabla_S v_{QS} + \nabla_{v_{QS}} v_{PQ} .
```

Velocities compose (here by addition, in general by Oziewicz's groupoid law (18) of 2007),
but accelerations, Lie or material, compose only up to a defect built from the two relative
velocities: their bracket, or the derivative of one along the other. So the groupoid of
accelerations proposed on 7 September 2020 cannot be one in which $`[P, Q]`$ and
$`[Q, S]`$ compose to $`[P, S]`$ by themselves; Bill Page's objection, that the two changes
are taken in different directions, is the bracket term. A composition of pairs
(velocity, acceleration), the 1-jets of the velocity morphisms, is the natural candidate
(LA-SP5).

*Lean:* `Acceleration.compose_newtonian`. *Checks:* F1-F3.

### LA8 (Lie derivatives of clock forms are world-line quantities)

For a body with $`g(Y, Y)`$ constant, $`L_Y(gY) = g(\nabla_Y Y)`$ (check G1): Einstein's
acceleration is the Lie derivative of the body's own clock form, with no connection, and
like $`\nabla_Y Y`$ it depends only on $`Y`$ along its world line. This is the "absolute
(convective) acceleration" $`L_P(gP)`$ of Bill Page's email of 17 August 2020, MF10 part 3,
and MG3. For the relative velocity, with $`\nabla X = 0`$,

```math
L_U(g\, v_{XY}) = g(\nabla_U v_{XY}) + \tfrac12\, d\big(g(v_{XY}, v_{XY})\big)
```

(check G2; in general the term $`g(v, \nabla_{\cdot} X)`$ is added): the Lie derivative of
the velocity *form* along the body is the material acceleration up to an exact form. This
is the identity on which Cartan-calculus forms of Euler's equation rest. It supports the
point of November 2015, which Oziewicz accepted, that acceleration is naturally a covector:
a Lie derivative of a vector field gives the local part (LA3), a Lie derivative of a
one-form gives the material part.

### LA9 (with a metric, the connection is not additional data)

The remark after (1.3.14), that the Christoffel conditions leave freedom, and Oziewicz's
letters of April and July 2020, hold for connections with torsion. A torsion-free
connection compatible with $`g`$ is unique, the Levi-Civita connection, and the Koszul
formula expresses it through brackets and $`g`$ alone:

```math
2\, g(\nabla_A B, C) = A\, g(B, C) + B\, g(A, C) - C\, g(A, B) + g([A, B], C) - g([A, C], B) - g([B, C], A) .
```

So once $`g`$ is accepted, as Oziewicz accepts it (§1.5, "metric is ambient"), the material
acceleration is as intrinsic as the Lie one: it is built from Lie brackets and the metric.
Cartan's freedom of 1923 is the freedom of torsion. (Standard; Kobayashi and Nomizu, vol. I,
Theorem IV.2.2. Not checked here.)

---

## 4. The unfinished discussion, point by point

1. **Lie or covariant derivative for dynamics (13 April 2017).** Both, for different
   questions (LA2): the Lie acceleration is the unsteadiness of the relative flow at a
   fixed place of the reference, the material acceleration follows the body. They differ by
   a convective term, and the Lie one depends on the congruence (LA4). For the dynamics of
   a point body, where force is compared with what an accelerometer reads, the material
   acceleration is the one; for a continuum both terms appear in Euler's equation. With a
   metric the covariant derivative needs no extra structure (LA9).
2. **What Matolcsi's acceleration is (April 2017).** The derivative of the relative velocity
   along the body per unit of reference time, for an inertial frame (LA3); not a derivative
   along the reference followed by a projection. Matolcsi's relative acceleration exists only
   for rigid (non-relativistic) or inertial (relativistic) observers; Oziewicz's exists for
   every pair of bodies.
3. **Must an acceleration lie in the rest space? (14 April 2017).** No; its time-like part is
   the reference's own acceleration (LA5), which a projection would discard.
4. **Non-reciprocity and Newton's third law (14-15 April 2017).** The defect is
   $`X(1/\gamma) Y + Y(1/\gamma) X`$ (LA6). Whether it describes precession or radiation, as
   the letters speculated, needs a dynamics, which neither letter had.
5. **Acceleration as a covector (November 2015, August 2020).** Supported by LA8.
6. **Composition of accelerations (September 2020).** Not by addition (LA7); possibly as
   1-jets.
7. **Does $`L_X v_{XY}`$ assume that $`X`$ does not change? (September 2020).** No (LA5).
8. **Dynamics relative to the mass centre (August 2020, MC-SP4).** By LA4 any such dynamics
   in terms of $`L_Z v_{Zi}`$ depends on the congruences chosen for the bodies $`i`$; for
   point bodies the material accelerations $`\nabla_{U_i} v_{Zi}`$ are the candidates. Open.

---

## 5. What the Lie acceleration offers non-inertial observers and dynamics

- **Generality.** It is defined for any two bodies with clocks: no rigidity, no inertial
  frame, no synchronisation beyond the reference's clock. Matolcsi's relative acceleration
  needs a rigid or an inertial observer. For non-inertial observers this is a real gain.
- **Algebra.** It needs no connection, no coordinates and no manifold: LA1, LA5, LA6 and
  LA7 hold for derivations of any commutative algebra (Lean).
- **What it measures.** The unsteady part of the relative velocity field (LA3), the
  quantity that vanishes for a stationary relative flow. A non-inertial observer sees it
  acquire a time-like part equal to its own acceleration (LA5).
- **What it does not measure.** The acceleration of a point body. For that, add the
  convective term $`\nabla_v U`$ (LA2), which with a metric is built from brackets and
  $`g`$ (LA9), or take Lie derivatives of clock and velocity forms (LA8).
- **Where it is natural.** Relativistic continuum mechanics relative to an arbitrary
  reference, which is where Bill Page and Oziewicz agreed in August 2020 to go next: $`a^{\mathrm{mat}} = a^{\mathrm{Oz}} + \nabla_v U`$ is Euler's split, and
  the upper convected derivative is already the objective rate of rheology.

A proposal to test, in the spirit of the letters: describe the motion of $`Y`$ relative to
$`X`$ by the pair $`\big(L_X v_{XY},\ \nabla_{v_{XY}} U\big)`$, the unsteady and the
convective accelerations, whose sum is the material acceleration and whose first term alone
is metric-free; and ask which combination enters a force law that is compatible with the
mass centre of step 1.

---

## 6. Open items

- **LA-SP1.** Hypothesis 3.4 and (3.7) of the short version (2014), described in Oziewicz's
  letter of 12 April 2017, were not re-read.
- **LA-SP2.** Keres (1972) §2.8, the source Oziewicz credits for relative acceleration as a
  Lie derivative, is not located (MF-SP5).
- **LA-SP3.** The text or slides of *Concepts of Relative Acceleration* (GOL 2021) were not
  found; Bill Page may hold them.
- **LA-SP4.** Koczan's interpretation for an inertial observer (October 2021): is it LA3?
- **LA-SP5.** Composition of accelerations beyond the Newtonian case (LA7), and whether pairs
  (velocity, acceleration) compose as a groupoid of 1-jets.
- **LA-SP6.** A force law with the decomposition of §5, and MC-SP4 with material accelerations.
- **LA-SP7.** LA8 and LA9 are not formalised in Lean (they need a metric on derivations).
- **LA-SP8.** Matolcsi and Ván (2007) and Jantzen, Carini and Bini (1992) were read through a
  summarising tool; their equations should be read on the page.

---

## 7. Verification

**SymPy** (exact): `PYTHONPATH=src python3 -u src/verify_lie_acceleration.py`, 38 checks, all
pass (`CHECKS 38`, `FAILURES []`), run on 3 December 2026 with SymPy 1.14.0. It writes no
files. CI does not run it (the workflow checks the markdown only).

| Part | Result | What is checked |
|---|---|---|
| A | LA1-LA3 | inertial reference in 3+1 with a general field $`v(t, x, y, z)`$, $`c`$ symbolic: (1.4.13), (1.8.9), (1.8.18), $`L_X v = \partial_t v`$, material $`= \partial_t v + (v \cdot \nabla) v`$, LA2, Matolcsi's (8) |
| B | LA2, LA5 | Rindler reference with an inertial body: LA2, the time-like part, $`L_X \alpha_X = -g(\nabla_X X)`$ |
| C | LA4 | one circular orbit in two congruences |
| D | LA4 | Bill Page's worksheet: (7.6), Cyganski's acceleration, the factor, the ship's coordinates |
| E | LA6 | general fields of rapidities $`a(t, x)`$, $`b(t, x)`$ |
| F | LA7 | Newtonian composition, Lie and material |
| G | LA8 | $`L_Y(gY) = g(\nabla_Y Y)`$; $`L_U(g v)`$ |
| H | LA3 | Matolcsi and Ván's upper convected derivative |

**Lean 4.36.0 with Mathlib v4.36.0:** module `Oziewicz.Acceleration`, theorems
`accel_eq`, `accel_along_body`, `strange_accel`, `mutual_sum`, `compose_newtonian`,
`clock_of_accel`, `material_eq_lie_add`, for derivations of any commutative algebra over
any commutative ring (`material_eq_lie_add` for any operation $`\nabla`$ additive in both
slots with zero torsion). **Recorded build:** `lean_build` of commit `f2f8aa0` (branch
`claude/lie-acceleration`), 3 December 2026, status `ok` ("Build completed successfully
(3894 jobs)"; only the harmless "consider adding `module`" warnings), log
`20261203-123344-build-oziewicz/build.out`. **Axioms** (`lean/Axioms.lean`, run
`20261203-123357-axioms_f2f8aa0` with `project="oziewicz"`, status `ok`):

```text
'Acceleration.accel_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Acceleration.accel_along_body' depends on axioms: [propext, Classical.choice, Quot.sound]
'Acceleration.strange_accel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Acceleration.mutual_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Acceleration.compose_newtonian' depends on axioms: [propext, Classical.choice, Quot.sound]
'Acceleration.clock_of_accel' depends on axioms: [propext, Quot.sound]
'Acceleration.material_eq_lie_add' depends on axioms: [propext, Quot.sound]
```

In words: `accel_eq` is (1.8.9) with $`u`$ in place of $`1/\gamma`$; `accel_along_body` is
$`[X, v] = [uY, v]`$; `strange_accel` and `mutual_sum` are LA6 for any $`u`$ (the symmetry
$`\alpha_X Y = \alpha_Y X`$ enters only through using one $`u`$ for both directions);
`compose_newtonian` is the first equation of LA7; `clock_of_accel` is LA5's identity for any
$`A`$-linear form $`\alpha`$ with $`\alpha v = 0`$; `material_eq_lie_add` is LA2 for any
operation additive in both slots with torsion equal to the bracket. CI does not build Lean.

---

## References

- Z. Oziewicz, "Many-body mass-centre: Homological Algebra for relativity of
  position-spaces", *J. Phys.: Conf. Ser.* 532 (2014) 012021,
  <https://doi.org/10.1088/1742-6596/532/1/012021>; long version revised 11 April 2017
  (unpublished; see [`mass_centre.md`](../analysis/mass_centre.md) §1).
- Z. Oziewicz, "Relativity groupoid, instead of relativity group", *Int. J. Geom. Methods
  Mod. Phys.* 4 (2007), [arXiv:math/0608770](https://arxiv.org/abs/math/0608770).
- Z. Oziewicz, *Magnetismo e Electricidad* (lecture notes, UNAM, 2014-2020), as read in
  [`magnetismo.md`](magnetismo.md).
- T. Matolcsi, *Spacetime Without Reference Frames*, 2nd ed. (Society for the Unity of
  Science and Technology, Budapest, 2018), CC BY 4.0; 1st ed. Akadémiai Kiadó, 1993. See
  [`matolcsi_spacetime.md`](matolcsi_spacetime.md) and the bibliography for links.
- T. Matolcsi and M. Matolcsi, "Thomas rotation and Thomas precession", *Int. J. Theor.
  Phys.* 44 (2005) 63-77, [arXiv:math-ph/0506041](https://arxiv.org/abs/math-ph/0506041).
- T. Matolcsi and T. Gruber, "Spacetime without reference frames: an application to the
  kinetic theory", *Int. J. Theor. Phys.* 35 (1996) 1523-1539.
- T. Matolcsi and P. Ván, "Absolute time derivatives", *J. Math. Phys.* 48 (2007) 053507,
  [arXiv:math-ph/0608065](https://arxiv.org/abs/math-ph/0608065); and "Can material time
  derivative be objective?", *Phys. Lett. A* 353 (2006) 109-112,
  [arXiv:math-ph/0510037](https://arxiv.org/abs/math-ph/0510037).
- R. T. Jantzen, P. Carini and D. Bini, "The many faces of gravitoelectromagnetism",
  *Ann. Phys.* 215 (1992) 1, [arXiv:gr-qc/0106043](https://arxiv.org/abs/gr-qc/0106043).
- D. Bini, P. Carini and R. T. Jantzen, "The intrinsic derivative and centrifugal forces in
  general relativity: I", *Int. J. Mod. Phys. D* 6 (1997) 1-38,
  [arXiv:gr-qc/0106013](https://arxiv.org/abs/gr-qc/0106013).
- G. M. Koczan, "Relativistic relative velocities and relativistic acceleration",
  *Acta Phys. Pol. A* 139 (2021) 401, [arXiv:2106.01308](https://arxiv.org/abs/2106.01308)
  (abstract only).
- A. Scotti, "Fluid dynamics in the spirit of Cartan", [arXiv:1607.06437](https://arxiv.org/abs/1607.06437) (not re-read).
- H. Keres, "Representations of Newtonian theory", in *Gravitation: Problems and Prospects*
  (Naukova Dumka, Kiev, 1972) 62-82 (not located).
- S. Kobayashi and K. Nomizu, *Foundations of Differential Geometry*, vol. I (Interscience,
  1963), Theorem IV.2.2.
- B. Page, *Oziewicz intrinsic relativity in classical relativistic coordinates*, Maple
  worksheet, draft of 6 December 2020 (unpublished).
