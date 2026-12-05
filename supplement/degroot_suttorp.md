# De Groot and Suttorp's centre of energy, and the questions of 2019

> In 2019 Oziewicz and Bill Page read chapter IV of S. R. de Groot and L. G. Suttorp, *Foundations of Electrodynamics* (1972), the covariant equations of motion of a composite particle, against Oziewicz's programme of putting spin in $`dP`$. This supplement reads §3 of that chapter in the repository's terms and answers the questions their letters raised. De Groot and Suttorp's centre of energy is the centre of the clock $`g(p, \cdot)`$ of step 4, Pryce's (d) (DS1). For a free body any constant clock moves its centre along $`p`$, so their $`p = m u`$ (119) is a theorem and $`m = -c^{-2} p \cdot u`$ (120) is a definition; Oziewicz's proposal of 3 November 2019, to keep (120) as an axiom and give up (119), has the logic reversed (DS2, Lean). A clock that turns with the body, Mathisson and Pirani's $`u_\alpha s^{\alpha \beta} = 0`$, gives $`p = m u - c^{-2} a \cdot s`$ and free helical motions, whose radii fill exactly Møller's disk; a free body with $`u \wedge p \ne 0`$ is one of these helices (DS3, Lean). With fields, (122) and (123) are exact and (124) is first order: $`p - m u`$ is driven by the force and torque (DS4). $`L_u P = 0`$ is not equivalent to $`dP = 0`$, even with $`P(u) = 1`$: it is $`\iota_u dP = 0`$ (DS5). $`u \wedge p`$ has the dimension of a torque, not of a spin, and by (117) it is minus the rate of change of spin (DS6). $`\det g`$ is a density of weight 2: its sign can be proved, its value $`-c^2`$ is a choice of units (DS7, Lean). The split of $`dP`$ discussed on 4 November 2019 is MG1, acceleration plus rotation, and neither part is spin (DS8). The book gets its conservation laws from the balance law (158) of a symmetric tensor of particles and fields; for a body with an action form $`\theta`$ they come instead from $`X(\theta Z) = (L_Z \theta)(X) + d\theta(X, Z)`$, a symmetry giving a constant of motion along $`X`$ with no metric and no integral (DS9, Lean). The book's (112) and its non-relativistic Hamiltonian (I.15)-(I.16) have such a $`\theta`$; its interacting relativistic particles do not, and for dust the two laws agree up to the density. No new prediction.

**Status.** Supplement (a reading of a source, with the questions of a correspondence), prefix
**DS**. Requested by Bill Page, 4 December 2026, after the book was found in his correspondence
with Oziewicz: look at the book and start a supplement on the questions raised in the
letters. Companion files: [`src/verify_degroot.py`](../src/verify_degroot.py) (SymPy, 41
exact checks) and [`lean/Oziewicz/DeGroot.lean`](../lean/Oziewicz/DeGroot.lean) (Lean 4
with Mathlib). **Every statement of what the book says is a reading** of the page images of
pp. 180-193 (§3a to §3c) of the 1972 English edition and, for DS9, of pp. 6, 110-111, 129,
146-147 and 155-156; the rest of the chapter was read only in the text layer, which garbles
formulas. The letters between Oziewicz and Bill Page (22
May to 4 November 2019) are used for background and are paraphrased, not quoted. Drafted
with Claude (Anthropic) and subject to review. The book is not committed. **Revised 4
December 2026:** DS9 added at Bill Page's request.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/degroot_suttorp.pdf)

---

## 0. What this supplement inherits and retracts

**Inherits** from [`clock_centre.md`](../analysis/clock_centre.md) (step 4): the setting
CS0, the centre of a clock CS1, the spin $`P \wedge L`$ CS2, Pryce's (d) and Møller's disk
CS3, and spin as the second moment of $`d\pi`$ CS5. From
[`magnetismo.md`](magnetismo.md), MG1 ($`\mathcal D + \mathcal M = 1`$). From
[`grammar_of_a_body.md`](../analysis/grammar_of_a_body.md), GB4 (the Pfaff sequence and
$`d\alpha = \alpha \wedge a + \Omega`$). From
[`heat_and_helicity.md`](../analysis/heat_and_helicity.md), HH4 (helicity is not spin).

**Refines** CS1. CS0 takes a clock to be a constant covector. Mathisson and Pirani's
condition uses the body's own velocity, a clock that turns along the world line, and that is
why it allows helices (DS3). So "a supplementary condition is a choice of clock" holds with
a qualification: a constant clock gives a straight centre, a turning one need not.

**Adds a source** to MC-SP3 of [`mass_centre.md`](../analysis/mass_centre.md) (spin in
$`dP`$, Oziewicz 2018-2019): the letters of 2019 that it refers to were a reading of this
chapter. Nothing earlier is retracted.

---

## 1. The book and what was read

S. R. de Groot and L. G. Suttorp, *Foundations of Electrodynamics* (North-Holland,
Amsterdam 1972), xii + 535 pp. Suttorp's university page hosts the
[table of contents](https://staff.science.uva.nl/l.g.suttorp/articles/found_table_of_contents.pdf)
and [chapter IV](https://staff.science.uva.nl/l.g.suttorp/articles/found_chap4.pdf),
pp. 168 onwards. The book derives the macroscopic laws of electrodynamics from point
particles: classical and non-relativistic (Part A), covariant (Part B, chapters III to V),
quantum (Parts C and D).

Chapter IV, §3 ("The equations of motion of a composite particle in a field") is the part
the letters discuss:

| Subsection | Pages | Equations | Content |
|---|---|---|---|
| a. Introduction | 180-181 | (61)-(63) | balance law $`\partial_\beta t^{\alpha \beta} = f^\alpha`$ for the symmetric tensor (62) of particles and fields, Lorentz force density (63) |
| b. Covariant centre of energy | 181-187 | (64)-(90) | total momentum (65), centre (66) on the plane $`\Sigma \perp p`$, condition (67), inner angular momentum (68); the centres form one world line (69)-(83); convergence (84)-(90) |
| c. Charged dipole particles | 187-195 | (91)-(130) | $`dp/ds`$ (96), $`ds^{\alpha \beta}/ds`$ (102), force (115) and torque (116); free case (117)-(121); with fields (122)-(126) |

The book cites, for the centre of energy, Nakano (1956), Tulczyjew (1959) and Dixon (1964)
(p. 181), and for the derivation, Suttorp and de Groot (1970) (p. 180). It cites Møller
(1949) for the failure of $`u_\alpha s^{\alpha \beta} = 0`$ (p. 183) and Mathisson,
Weyssenhoff and Raabe and others for its use (p. 184). None of these papers was read for
this note except Møller (1949), read for step 4.

Two chapters are relevant to other work in Bill Page's projects and were not read here:
the appendix of chapter VI (Weyl transforms and the Wigner function, pp. 341-365), and
chapter VIII (covariant position and spin operators of the Dirac particle, pp. 409 ff.),
the quantum form of the centre problem (CS-SP4).

---

## 2. Notation

The book's conventions are kept. Coordinates $`R^\alpha = (ct, \mathbf R)`$, metric
$`g = \mathrm{diag}(-1, 1, 1, 1)`$, indices lowered with $`g`$. For a vector $`x`$ the
covector $`g(x, \cdot)`$ has components $`x_\alpha`$.

| Symbol | Meaning | Book |
|---|---|---|
| $`t^{\alpha \beta}`$, $`f^\alpha`$ | symmetric energy-momentum tensor of particles and fields; external force density | (62), (63) |
| $`p^\alpha`$ | total momentum on a plane space-like $`\Sigma`$, time-like | (65) |
| $`X^\alpha(s)`$ | centre of energy, on the plane with normal $`n \parallel p`$ | (66) |
| $`s`$, $`u^\alpha = dX^\alpha/ds`$ | proper time of the centre, its velocity; $`u_\alpha u^\alpha = -c^2`$ | p. 183, (95) |
| $`s^{\alpha \beta}`$ | inner angular momentum about $`X`$ (the spin tensor) | (68) |
| $`\mathfrak f^\alpha`$, $`\mathfrak d^{\alpha \beta}`$ | total force and total torque | (97), (103) |
| $`m`$ | $`-c^{-2} p_\alpha u^\alpha`$ | (120) |
| $`a^\alpha`$ | $`du^\alpha/ds`$ | not in the book |

From step 4: a **clock** is a covector $`\zeta`$ with $`\zeta(p) \ne 0`$, and
$`(\mathrm{ev}_\zeta s)^\beta = \zeta_\alpha s^{\alpha \beta}`$. For vectors $`p, u`$,
$`(p \wedge u)^{\alpha \beta} = p^\alpha u^\beta - p^\beta u^\alpha`$, so

```math
\mathrm{ev}_\zeta (p \wedge u) = \zeta(p)\, u - \zeta(u)\, p .
```

The book's two equations of motion are

```math
\frac{dp^\alpha}{ds} = \mathfrak f^\alpha \quad (96), \qquad
\frac{ds^{\alpha \beta}}{ds} = \mathfrak d^{\alpha \beta} - (u^\alpha p^\beta - u^\beta p^\alpha) \quad (102),
```

and for a free particle $`dp/ds = 0`$, $`ds/ds = p \wedge u`$ (117).

---

## 3. Results

**DS1 (dictionary).** The book's centre of energy (66), with condition (67)
$`p_\alpha s^{\alpha \beta} = 0`$, is the centre $`C[\zeta]`$ of CS1 for the clock
$`\zeta = g(p, \cdot)`$, that is Pryce's (d) and Møller's centre of gravity (CS3), and (68)
is $`L`$ taken about that centre, so (67) reads $`\mathrm{ev}_{g(p, \cdot)}\, s = 0`$. The
book's proof that these centres form one world line (69)-(83), for small enough force
densities, is CS1 for a system that is not closed. Its remark on Møller (p. 183) is the
statement that $`u_\alpha s^{\alpha \beta} = 0`$ is a different clock (DS3).

*Reading*, not a theorem: (66) is the energy-weighted mean on the plane orthogonal to
$`p`$, which is the mean of positions on $`\zeta = \tau`$ weighted by $`\zeta`$ of momentum
for $`\zeta = g(p, \cdot)`$ (CS0).

**DS2 (a constant clock moves its centre along $`p`$).** Let a free body satisfy (117) and
$`\mathrm{ev}_\zeta s = 0`$ for all $`s`$, with $`\zeta`$ constant. Then

```math
0 = \frac{d}{ds} \mathrm{ev}_\zeta s = \mathrm{ev}_\zeta (p \wedge u) = \zeta(p)\, u - \zeta(u)\, p ,
```

so $`u = (\zeta(u)/\zeta(p))\, p`$. For $`\zeta = g(p, \cdot)`$, constant because $`dp/ds = 0`$,
the middle expression is the book's (118), $`p_\alpha p^\alpha u^\beta - p_\alpha u^\alpha p^\beta = 0`$,
and the conclusion is (119), $`p^\alpha = m u^\alpha`$, with $`m`$ *defined* by (120) as the
factor. With $`u_\alpha u^\alpha = -c^2`$, $`p_\alpha p^\alpha = -m^2 c^2`$.

*Proof.* The algebraic step, $`\zeta(p) u = \zeta(u) p`$ with $`\zeta(p)`$ a unit implies
$`u = \zeta(p)^{-1} \zeta(u) p`$, is `DeGroot.parallel_of_evWedge`, for any module over any
commutative ring and any covector, no metric. The differentiation is the linearity of
$`\mathrm{ev}_\zeta`$ for constant $`\zeta`$. (Lean; SymPy Part A, which also checks
(118)-(120).) ∎

So in the book (119) is a consequence of the choice of clock (67) and of the absence of
force, and (120) is the name of a proportionality factor. Nothing in (120) is an axiom about
mass.

**DS3 (a turning clock: Mathisson and Pirani).** Take $`\zeta = g(u, \cdot)`$, so
$`u_\alpha s^{\alpha \beta} = 0`$, for a free body. Since $`u`$ turns,

```math
0 = \frac{d}{ds}\, u_\alpha s^{\alpha \beta}
  = a_\alpha s^{\alpha \beta} + (u \cdot p)\, u^\beta - (u \cdot u)\, p^\beta ,
\qquad
p^\beta = m u^\beta - c^{-2} a_\alpha s^{\alpha \beta} ,
```

with $`m = -c^{-2} u \cdot p`$. So $`p`$ leaves the direction of $`u`$ by exactly
$`c^{-2} a \cdot s`$. In the rest frame of $`p = (M, 0, 0, 0)`$ with $`c = 1`$ and total
angular momentum $`J^{12} = j`$, every circle

```math
X(t) = (t,\; R \cos \omega t,\; R \sin \omega t,\; 0), \qquad \omega = -M/j ,
```

with spin $`s = J - X \wedge p`$ satisfies (117) and $`u_\alpha s^{\alpha \beta} = 0`$, for
every $`R`$. Its speed is $`R M/j`$, so it is time-like exactly for $`R < j/M`$, Møller's
radius $`|S|/(Mc)`$ of CS3. **The free helical motions fill Møller's disk.**

*Proof.* The rearrangement is `DeGroot.momentum_of_moving_clock` (Lean) with
$`w = a \cdot s`$. The helix is SymPy Part C: $`u_\alpha s^{\alpha \beta} = 0`$ on the whole
circle forces $`\omega = -M/j`$ and leaves $`R`$ free; $`u \wedge p \ne 0`$ on it. ∎

This is the book's footnote on p. 193 and its remark on p. 184: the condition
$`u_\alpha s^{\alpha \beta} = 0`$ gives helical motions even in the force-free case. Costa,
Herdeiro, Natário and Zilhão (arXiv:1109.1019, abstract) conclude that the helical
motions are physically equivalent descriptions that differ by the choice of representative
point, and that their radius is confined to the disk of centroids. DS3 is an exact instance
of that result, not a new one: each point of Møller's disk is the centre of a moving
observer (CS3, part 2), and each circle about the centre of $`g(p, \cdot)`$ inside the
disk is a world line that keeps $`u_\alpha s^{\alpha \beta} = 0`$.

**DS4 (with fields).** Differentiating (67) and inserting (96) and (102) gives, with no
approximation,

```math
(u \cdot p)\, p^\alpha = (p \cdot p)\, u^\alpha - s^{\alpha \beta} \mathfrak f_\beta - \mathfrak d^{\alpha \beta} p_\beta \quad (122),
```

and contracting with $`u_\alpha`$, with $`u \cdot u = -c^2`$, gives (123). If the force and
torque are of first order in the fields and $`u_\alpha s^{\alpha \beta}`$ vanishes at order
zero, then

```math
p^\alpha = m u^\alpha + \frac{1}{m c^2}\, s^{\alpha \beta} \mathfrak f_\beta + c^{-2}\, \mathfrak d^{\alpha \beta} u_\beta \quad (124)
```

solves (122) at orders zero and one, with $`m`$ as in (120) to first order. (SymPy Part B;
(124) on a boosted $`u`$ and a spin with $`u_\alpha s^{\alpha \beta} = 0`$, symbolic force
and torque.)

So the book's $`p \ne m u`$ is caused by the external field. The second term of (124) is of
the kind Shockley and James (1967) called hidden momentum; that identification is not
checked here. It is not a property of a free body.

**DS5 ($`L_u P`$ against $`dP`$).** For a one-form $`P`$ and a vector field $`u`$,
$`L_u P = \iota_u dP + d(\iota_u P)`$ (Cartan). If $`\iota_u P`$ is constant, then
$`L_u P = 0`$ if and only if $`\iota_u dP = 0`$. This follows from $`dP = 0`$, but the
converse fails: $`P = x^1 dx^2`$, $`u = \partial_3`$ has $`\iota_u P = 0`$,
$`L_u P = 0`$, $`\iota_u dP = 0`$ and $`dP = dx^1 \wedge dx^2 \ne 0`$. (SymPy Part D,
Cartan's formula for general fields in four dimensions and the example.)

The book has no Lie derivative here. Its (96) and (117) are derivatives along one world
line, and $`p`$ is defined only on that line, as an integral over $`\Sigma(s)`$, so $`dp`$
as an exterior derivative is not defined for it. To speak of $`dP`$ one must first extend
$`p`$ to a field. CS5 does this with a momentum density.

**DS6 ($`u \wedge p`$ is not a spin).** $`s^{\alpha \beta}`$ has the dimension of momentum
times length; $`u \wedge p`$ has the dimension of momentum times velocity, which is that
of $`ds/ds`$, a torque. For a free body (117) says $`u \wedge p = -ds/ds`$. With the book's
clock it vanishes (DS2) while $`s`$ need not: a free body spinning about a fixed centre
has $`p`$, $`u`$ and $`s`$ constant and $`s \ne 0`$. So the spin of a body is not a
function of $`p`$, $`u`$ and their derivatives along its line. It needs the first moment
(68), a place (CS0), or a density (CS5). (No new check: DS2 and (117).)

**DS7 ($`\det g`$).** Under a change of basis $`J`$, $`g \mapsto J^{\mathsf T} g J`$ and

```math
\det (J^{\mathsf T} g J) = (\det J)^2 \det g ,
```

so over an ordered field the sign of $`\det g`$ is invariant and its value is not. In the
book's coordinates $`(ct, \mathbf R)`$, $`\det g = -1`$; in $`(t, \mathbf R)`$ it is
$`-c^2`$, which is the normalisation $`(gX)X = \det g = -c^2`$ of *Many-body mass-centre*
(1.6.5) (see LA, §1). So $`\det g < 0`$, the Lorentzian signature in four dimensions, is a
statement that can be proved; $`\det g = -c^2`$ is the choice of seconds for time and metres
for length. (Lean `DeGroot.det_congr`, `DeGroot.det_congr_neg`; SymPy Part E.)

**DS8 (the split of $`dP`$).** The decomposition of a two-form relative to a body with
$`\alpha X = 1`$,

```math
F = \alpha \wedge \iota_X F + \iota_X (\alpha \wedge F) = \mathcal D F + \mathcal M F ,
```

is MG1 (proved in Lean, `Observers.D_add_M`). For $`P = m \alpha`$,
$`dP = dm \wedge \alpha + m\, d\alpha`$, and by GB4
$`d\alpha = \alpha \wedge a + \Omega`$: the $`\mathcal D`$ part is the acceleration
(with the change of mass), the $`\mathcal M`$ part the rotation $`\Omega`$, and
$`\alpha \wedge dP = m\, \alpha \wedge \Omega`$. The rotation is vorticity, which is not
the spin locally (CS5: on a rotor the $`\rho\, d\alpha`$ term gives $`-I \Omega`$, the
$`d\rho \wedge \alpha`$ term $`+2 I \Omega`$), and its grade-3 integral is helicity, which is
independent of spin (HH4). (No new check.)

**DS9 (two routes to conservation laws).** The book's route is a balance law. For a set of
charged particles, (157) is rewritten (p. 155) as

```math
\partial_\beta t^{\alpha \beta} = f^\alpha \quad (158), \qquad
t^{\alpha \beta} = c \sum_i m_i \int u_i^\alpha u_i^\beta\, \delta^{(4)}\{R_i(s_i) - R\}\, ds_i + (\text{field terms}) \quad (159),
```

with the Lorentz force density $`f^\alpha = c^{-1} F^{\alpha \beta} j_\beta`$ (160) of the
external field only, so (158) "reduces to a conservation law" when there is none (p. 156).
A conserved quantity is then the integral over $`\Sigma`$ of $`t^{\alpha \beta} K_\alpha`$
for a Killing field $`K`$ of $`g`$: the momentum (65) for translations, the angular momentum
for Lorentz rotations, which needs $`t`$ symmetric. (The Killing contraction is standard,
not the book's wording.)

The other route belongs to a body $`X`$ with an action form $`\theta`$ and an equation of
motion $`\iota_X d\theta = 0`$. For any one-form $`\theta`$ and derivations $`X, Z`$, with
$`d\theta(X, Z) = X(\theta Z) - Z(\theta X) - \theta[X, Z]`$ and
$`(L_Z \theta)(X) = Z(\theta X) - \theta[Z, X]`$,

```math
X(\theta Z) = (L_Z \theta)(X) + d\theta(X, Z) .
```

So if $`\iota_X d\theta = 0`$ and $`(L_Z \theta)(X) = X f`$ for some scalar $`f`$, then
$`\theta Z - f`$ is constant along $`X`$. A symmetry needs to hold only on $`X`$, not as
$`L_Z \theta = 0`$ everywhere.

*Proof.* Substitute the two definitions and use $`[Z, X] = -[X, Z]`$. ∎ (Lean
`DeGroot.noether_identity` and `DeGroot.conserved_of_symmetry`, for derivations of any
commutative algebra over any commutative ring and any $`A`$-linear $`\theta`$; SymPy F1.)

Where the book has such a $`\theta`$:

**(i) One particle in a given field.** With $`f^{\alpha \beta} = \partial^\alpha a^\beta - \partial^\beta a^\alpha`$
(III.10), checked on p. 129, and $`u \cdot u = -c^2`$,

```math
\theta = m\, g(u, \cdot) + c^{-1} e\, g(a, \cdot) = -m c^2 \alpha_u + c^{-1} e\, g(a, \cdot), \qquad
(\iota_u d\theta)_\beta = m a_\beta - c^{-1} e f_{\beta \alpha} u^\alpha ,
```

so $`\iota_u d\theta = 0`$ is (112), $`m a^\alpha = c^{-1} e F^{\alpha \beta} u_\beta`$
(p. 147). Here $`\alpha_u = g(u, \cdot)/(u \cdot u)`$ is the body's metric clock: the action
form is the clock times $`-mc^2`$, plus the potential. Any normalised extension of $`u`$ off
the world line gives the same equation, so the objection of DS5, that $`p`$ lives on one
line, does not arise here. (SymPy F2.)

**(ii) N particles, non-relativistic.** (I.15)-(I.16) (p. 6), without external fields, is
$`\iota_X d\theta = 0`$ on extended phase space $`(t, R_i, P_i)`$ with
$`\theta = \sum_i P_i \cdot dR_i - H\, dt`$. Time, translations, rotations and Galilean boosts
satisfy $`L_Z \theta = df`$, with constants $`-H`$, $`P`$, $`L`$ and $`tP - MR`$; the last
is the mass-centre theorem, the Galilean case of CS1. Appendix II (A27) (p. 110) makes the
corresponding split for each atom, its centre of mass and relative coordinates, as a canonical
transformation.
(SymPy F3, three particles with the Coulomb terms of (I.16).)

**(iii) N particles, relativistic.** The book gives no $`\theta`$ for (157). The particles
interact through retarded fields, and the momentum in those fields is in (159) but in no
particle's $`\theta`$. A Hamiltonian of the kind in (ii) cannot replace it: by the
no-interaction theorem of Currie, Jordan and Sudarshan (1963), if the canonical coordinates
are the particles' positions and their world lines are invariant, only free particles are
possible. Bakamjian and Thomas avoid it by giving up the second condition
([`ternary_mass_centre.md`](../analysis/ternary_mass_centre.md), step 2). The
book does not cite either in the pages read.

The two routes agree where both apply. For dust, $`t^{\alpha \beta} = \rho m u^\alpha u^\beta`$
(the particle part of (159), smeared out), with $`\theta = m\, g(u, \cdot)`$ and a Killing field
$`K`$,

```math
\partial_\beta (t^{\alpha \beta} K_\alpha) = \rho\, X(\theta K) + (\theta K)\, \partial_\beta(\rho u^\beta),
\qquad (L_K \theta)(u) = 0, \qquad X(\theta K) = d\theta(u, K) = m\, a \cdot K .
```

So the particle part of the balance law, contracted with $`K`$, is the action-form law
weighted by the density, plus the continuity equation. (SymPy F4.)

| | Balance law (158) | Action form $`\theta`$ |
|---|---|---|
| Symmetry | Killing field of $`g`$ | $`(L_Z \theta)(X) = X f`$ |
| Needs | metric, symmetric $`t`$ including the fields, integral over $`\Sigma`$ | $`\theta`$ only: no metric, no integral |
| Conserved | $`\int_\Sigma t(K, \cdot)`$ for the whole system | $`\theta Z - f`$ along each $`X`$ |
| Applies to | relativistic particles interacting through fields | one particle in a given field; the non-relativistic Hamiltonian |

This bears on Oziewicz's wish of May 2019 to do without the energy-momentum tensor. The
action form is a dynamics without $`t`$, and DS9 shows where it stops: when relativistic
particles interact, the momentum held by the field needs $`t`$, or an action form for the
field itself (DS-SP5).

---

## 4. The questions of 2019, point by point

The letters are paraphrased. Dates are those of the messages.

| Date | Question or claim in the letters | Answer |
|---|---|---|
| 22-23 May 2019 | After the Carbondale meeting, Oziewicz asks for the English edition and takes up Bill Page's suggestion that the mass centre could clarify chapter IV | DS1: the chapter's centre is the centre of the clock $`g(p, \cdot)`$, which is CS3 |
| 25-27 May 2019 | Oziewicz reads (96)-(117) as $`L_u P = 0`$ and takes it to be equivalent to $`dP = 0`$; Bill Page: it is not; Oziewicz: almost, if $`P(u) = 1`$ | DS5: Bill Page was right. With $`P(u)`$ constant, $`L_u P = 0`$ is $`\iota_u dP = 0`$, implied by $`dP = 0`$ but weaker. The book's equations are derivatives along one line, not Lie derivatives |
| 25-27 May 2019 | Bill Page: $`p`$ in (65) is a total over $`\Sigma`$, $`u = dX/ds`$, and nothing assumes $`p \parallel u`$. Oziewicz: total momentum and centre of energy should be the same | Bill Page's reading is the book's (pp. 183, 188). A momentum and a world line cannot be the same; what can coincide is the direction of $`u`$ and $`p`$, which holds free with a constant clock (DS2), and fails with fields (DS4) or with a turning clock (DS3) |
| 25-27 May 2019 | Oziewicz: replace the tensor $`t`$ by the differential $`dp`$ and do without an energy-momentum tensor; spin $`s`$ should come from $`dp`$ | DS6: the spin (68) is a first moment of $`t`$, which $`p(s)`$ does not carry. With a density it is the second moment of $`d\pi`$ (CS5), not its local value. Without $`t`$, conservation laws need an action form, which interacting relativistic particles lack (DS9) |
| 3 Nov 2019 | Oziewicz accepts (120) as an axiom and rejects (119); a body is a pair $`\{P, u\}`$ with mass $`u(P)`$ and spin $`u \wedge P`$ | DS2: in the book (119) is the theorem and (120) the definition. Rejecting (119) for a free body means choosing a clock other than $`g(p, \cdot)`$, and then the body is on a Mathisson helix (DS3). $`u \wedge P`$ is a torque, not a spin (DS6) |
| 3 Nov 2019 | Normalise clocks by $`u^2 = \det g`$ and prove $`\det g = -c^2`$; with spin he cannot prove $`\det g < 0`$ | DS7: the sign can be a theorem, the value is a choice of units |
| 3 Nov 2019 | Many clocks $`u`$ give $`u(P) = m`$, so a body of given mass could have many spins; mass and spin together may fix the pair | CS1 and CS2: each clock has its own centre, the spin $`P \wedge L`$ is the same for all of them, and their centres fill Møller's disk (CS3); mass and spin do not pick a clock |
| 3 Nov 2019 | Model a slowly rotating star | CS6 (axisymmetric dust, circulation and spin) and HH5 (rings and the axis) |
| 4 Nov 2019 | The split $`dP = u \wedge (u \cdot dP) + u \cdot (u \wedge dP)`$; is the first part an electric spin and the second a magnetic spin? Bill Page: spin is in the second part, $`u \wedge dP`$ | DS8: the split is MG1. The parts are acceleration and rotation; the rotation is vorticity, which is not spin (CS5, HH4) |

One reference in the letters does not match the English edition: the clock $`u`$ is said
to be defined on p. 145 after formula (99). In the 1972 edition $`u = dX/ds`$ is defined on
p. 183 and again with (95) on p. 188, and (99) is on p. 189; p. 145 is in chapter III (the
fields of a point charge, (93)-(98)). The reference may be to another edition or printing
(DS-SP1).

---

## 5. Assessment

| Claim | Standing |
|---|---|
| (120) is primary, (119) is to be rejected | Reversed: (119) follows from (67) and (117); (120) defines $`m`$ (DS2) |
| A free body has spin $`u \wedge P \ne 0`$ | Only on a Mathisson helix, with a turning clock (DS3); $`u \wedge P`$ is a torque (DS6) |
| $`L_u P = 0`$ is equivalent to $`dP = 0`$ | No; it is $`\iota_u dP = 0`$ when $`P(u)`$ is constant (DS5) |
| Spin can be read from $`dp`$ without a tensor | Not for a world-line $`p`$ (DS6); as a second moment for a density (CS5) |
| Conservation laws need an energy-momentum tensor | Not with an action form, for one particle in a given field or the non-relativistic Hamiltonian; yes for relativistic interaction through fields (DS9) |
| $`\det g = -c^2`$ is a theorem | Its sign can be; its value is units (DS7) |
| The book needs Lie derivatives | It does not use them here; its derivatives are along the line (DS5) |

What the chapter offers the project is a worked example of CS1 with interactions: one clock,
$`g(p, \cdot)`$, a proof that it gives one world line, and the exact cost of an external
field, $`p - m u`$ in (122)-(124). What it does not offer is Oziewicz's wish of 2019, a
body whose spin is fixed by $`P`$ and its own clock alone: the chapter needs the moment
(68), as step 4 does.

---

## 6. Open items

- **DS-SP1.** Which edition did Oziewicz read? A translation (Russian, for example) would
  explain the p. 145 reference; whether one exists, and its pagination, were not checked.
- **DS-SP2.** The book's $`t^{\alpha \beta}`$ (62) includes the fields, and chapter III has an
  alternative tensor with "local" character (appendix, p. 157), used in the appendix to
  chapter IV. Does the clock that DS1 uses change with the choice of tensor, and is this
  the question of CS-SP1 (which clock when energy current and mass current differ)?
- **DS-SP3.** Hidden momentum (124) in Oziewicz's terms: is $`p - m u`$ a relative quantity,
  depending on the reference body, or a property of the body in the field?
- **DS-SP4.** Chapter VIII: the covariant position operator of the Dirac particle (Suttorp
  and de Groot 1970) against Pryce's (e) and CS-SP4.
- **DS-SP5.** Can the field have an action form too, so that (158) becomes a law of the DS9
  kind (as in the multisymplectic formulation of field theory), and what does $`\theta`$ then
  become for a body in Oziewicz's algebraic setting? Not attempted.

---

## 7. Verification

`PYTHONPATH=src python3 -u src/verify_degroot.py` runs 41 exact checks (SymPy) and ends
with `ALL CHECKS PASSED`.

| Part | What is checked |
|---|---|
| A | DS2: $`\frac{d}{ds}\mathrm{ev}_\zeta s`$ for a constant clock; (118) for $`\zeta = g(p, \cdot)`$; (119), (120), $`p \cdot p = -m^2 c^2`$ |
| B | DS4: (122) from (67), (96), (102); (123); (124) at orders zero and one |
| C | DS3: Mathisson-Pirani rearrangement; the free helix (parametrised by coordinate time, which leaves both conditions unchanged), $`\omega = -M/j`$, speed $`RM/j`$, $`u \wedge p \ne 0`$ |
| D | DS5: Cartan's formula for general fields; the counterexample |
| E | DS7: $`\det(J^{\mathsf T} g J)`$; $`(ct, \mathbf R)`$ against $`(t, \mathbf R)`$; sign under rescaling |
| F | DS9: the identity for general fields; (112) as $`\iota_u d\theta = 0`$ with the sign of (III.10); (I.15)-(I.16) for three particles in three dimensions, and the constants of time, translation, rotation and boost; the dust balance law contracted with a general Killing field |

**Lean.** `lean/Oziewicz/DeGroot.lean`, Lean 4.36.0 with Mathlib v4.36.0:

| Theorem | Statement in words |
|---|---|
| `DeGroot.parallel_of_evWedge` | For any module over any commutative ring and any covector $`\zeta`$: if $`\zeta(p) u - \zeta(u) p = 0`$ and $`\zeta(p)`$ is a unit, then $`u = \zeta(p)^{-1} \zeta(u)\, p`$ (DS2) |
| `DeGroot.momentum_of_moving_clock` | The same setting: if $`\zeta(p) u - \zeta(u) p + w = 0`$ and $`\zeta(u)`$ is a unit, then $`p = \zeta(u)^{-1}(\zeta(p) u + w)`$ (DS3, with $`w = a \cdot s`$) |
| `DeGroot.det_congr` | For square matrices over a commutative ring, $`\det(J^{\mathsf T} g J) = (\det J)^2 \det g`$ (DS7) |
| `DeGroot.det_congr_neg` | Over an ordered field with $`\det J \ne 0`$: $`\det(J^{\mathsf T} g J) < 0 \iff \det g < 0`$ (DS7) |
| `DeGroot.noether_identity` | For derivations $`X, Z`$ of any commutative algebra $`A`$ over any commutative ring and any $`A`$-linear one-form $`\theta`$: $`X(\theta Z) = (L_Z \theta)(X) + d\theta(X, Z)`$, with $`L_Z`$ as `Acceleration.lieForm` (DS9) |
| `DeGroot.conserved_of_symmetry` | The same setting: if $`d\theta(X, Y) = 0`$ for every $`Y`$ and $`(L_Z \theta)(X) = X f`$, then $`X(\theta Z - f) = 0`$ (DS9) |

The derivative along the world line is not formalised; the theorems are the algebraic
step after it. **Build record:** `lean_build` of commit `729de20` (branch
`claude/degroot-suttorp`, rebased on `main` at `8756434`), Lean 4.36.0 with Mathlib v4.36.0,
4 December 2026, status `ok` (log `20261204-123444-build-oziewicz`). `#print axioms` (run
`20261204-123456-degroot-axioms-rebased`): `parallel_of_evWedge` and
`momentum_of_moving_clock` use `propext`, `Classical.choice`; `det_congr` and
`det_congr_neg` use `propext`, `Classical.choice`, `Quot.sound`. The SymPy checks (Part A,
C, E) share no code with the Lean proofs. **DS9 build record:** `lean_build` of commit
`e64bc2d` (branch `claude/degroot-conservation`), Lean 4.36.0 with Mathlib v4.36.0, 4 December
2026, status `ok` ("Build completed successfully (3908 jobs)"; only the "consider adding
`module`" warnings), log `20261204-225234-build-oziewicz`. `#print axioms` (run
`20261204-225246-degroot-axioms-e64bc2d`): `noether_identity` and `conserved_of_symmetry` use
`propext`, `Classical.choice`, `Quot.sound`. SymPy Part F checks the identity in coordinates
and shares no code with Lean. CI does not build Lean.

---

## References

- S. R. de Groot and L. G. Suttorp, *Foundations of Electrodynamics* (North-Holland, Amsterdam 1972), chapter IV, [author's copy of chapter IV](https://staff.science.uva.nl/l.g.suttorp/articles/found_chap4.pdf).
- L. G. Suttorp and S. R. de Groot, "Covariant equations of motion for a charged particle with a magnetic dipole moment", *Nuovo Cimento A* 65 (1970) 245-274, [doi:10.1007/BF02752917](https://doi.org/10.1007/BF02752917). Cited by the book; not read.
- W. G. Dixon, "A covariant multipole formalism for extended test bodies in general relativity", *Nuovo Cimento* 34 (1964) 317-339, [doi:10.1007/BF02734579](https://doi.org/10.1007/BF02734579). Cited by the book; not read.
- W. Tulczyjew, "Motion of multipole particles in general relativity theory", *Acta Phys. Polon.* 18 (1959) 393-409. Cited by the book; not read.
- D. G. Currie, T. F. Jordan and E. C. G. Sudarshan, "Relativistic invariance and Hamiltonian theories of interacting particles", *Rev. Mod. Phys.* 35 (1963) 350-375, [doi:10.1103/RevModPhys.35.350](https://doi.org/10.1103/RevModPhys.35.350). Not read; the statement of the theorem is as summarised in later papers.
- C. Møller, "Sur la dynamique des systèmes ayant un moment angulaire interne", *Ann. Inst. H. Poincaré* 11 (1949) 251-278, [Numdam](https://www.numdam.org/item/AIHP_1949__11_5_251_0/).
- M. H. L. Pryce, "The mass-centre in the restricted theory of relativity and its connexion with the quantum theory of elementary particles", *Proc. R. Soc. Lond. A* 195 (1948) 62-81, [doi:10.1098/rspa.1948.0103](https://doi.org/10.1098/rspa.1948.0103).
- L. F. O. Costa, C. Herdeiro, J. Natário and M. Zilhão, "Mathisson's helical motions for a spinning particle: are they unphysical?", [arXiv:1109.1019](https://arxiv.org/abs/1109.1019).
- Z. Oziewicz, "Many-body mass-centre: Homological Algebra for relativity of position-spaces", *J. Phys.: Conf. Ser.* 532 (2014) 012021, [doi:10.1088/1742-6596/532/1/012021](https://doi.org/10.1088/1742-6596/532/1/012021).
