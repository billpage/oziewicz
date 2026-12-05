# Souriau's *Structure of Dynamical Systems*: the Lagrange form, the space of motions, the barycentre and the failure of interactions

> J.-M. Souriau's *Structure des systèmes dynamiques* (1970), read in its English translation (1997), puts mechanics on a closed 2-form, the Lagrange form $`\sigma`$ on the evolution space, whose kernel is the motion and whose quotient, the space of motions, is symplectic. He defines $`\sigma`$ from the forces for any system, takes $`d\sigma = 0`$ ("Maxwell's principle") as a separate law, and rejects the action form as a foundation, because its potentials are only local and gauge-dependent and have less symmetry than $`\sigma`$ (SO1, reading). His characteristic foliation (5.24) holds for derivations of any commutative algebra: the kernel of $`d\theta`$, and $`\ker\varphi \cap \ker d\varphi`$ for a 1-form, are closed under the bracket, and a clock makes the motion unique when no motion is invisible to it (SO2, Lean). His relativistic barycentre, the line where the angular momentum about the point annihilates $`P`$, is the CS1 centre of the clock $`g(P, \cdot)`$, hence Pryce's (d) (SO3, exact). On the asynchronous evolution space, where each particle keeps its own time as a relativistic model needs, $`d\sigma = 0`$ forbids every interaction; on the synchronous one interactions are allowed but the space depends on the Lorentz frame (SO4, exact). For Oziewicz, whose bodies each carry their own clock, this is the sharpest form found so far of the question how bodies interact. The scalar product in Souriau's Lagrange form is not a metric requirement but a Legendre map from velocity to momentum: without such a link the kernel is too large, and a clock not tied to its process gives no dynamics at all; the unit surface of MF7 supplies the link with no metric, its natural clock is the Cartan form of the free Lagrangian, free motion is straight exactly where MF7's curvature is nonzero, and in the Galilean limit that curvature is the scalar product (SO5, exact). No new prediction.

**Status.** Supplement (a reading of one book), prefix **SO**. Requested by Bill Page,
5 December 2026, after he added the English translation to the Project: "check it and
consider using it to extend your analysis". Read: §5 (foliations, integral invariants, the
characteristic foliation of a form), §9 (presymplectic manifolds), §12 (the evolution space,
the space of motions, the Lagrange form, Maxwell's principle, potentials), §13 (moments,
mass and centre of mass; relativistic mechanics), §14 (a particle with spin; mass and
barycentre of a relativistic system) and §15 (systems of particles; interactions), in the
text layer of the Project's copy. Equation numbers are Souriau's. **What is said here of the
book is a reading**, paraphrased; the book is not committed. Companion files:
[`src/verify_souriau.py`](../src/verify_souriau.py) (SymPy, 14 exact checks) and
[`lean/Oziewicz/Souriau.lean`](../lean/Oziewicz/Souriau.lean) (Lean 4 with Mathlib).
Drafted with Claude (Anthropic) and subject to review. **Revised 5 December 2026:** SO5
added at Bill Page's request, after his question whether the scalar product bears on
Oziewicz's metric-free approach.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/souriau.pdf)

---

## 1. Where the book bears on this project

| Souriau | Here |
|---|---|
| §5: the characteristic foliation of a form, integral invariants, first integrals | the kernel of $`d\theta`$ in [`cartan_mechanics.md`](cartan_mechanics.md) (CM); SO2 |
| §12: evolution space, Lagrange form $`\sigma`$, Maxwell's principle $`d\sigma = 0`$, space of motions | CM §§3-9, which start from an action form instead; SO1 |
| §13: Galilean moments, mass, centre of mass $`R = (pt + g)/m`$ (13.10) | the boost constant $`tP - MR`$ of CM §7 and DS9 (ii) |
| §14: the relativistic barycentre (14.56-14.59) | CS1, CS3 and DS1 ([`clock_centre.md`](../analysis/clock_centre.md), [`degroot_suttorp.md`](degroot_suttorp.md)); SO3 |
| §15: interactions on the synchronous and asynchronous evolution spaces (15.56-15.60) | DS9 (iii), LA-SP10, the no-interaction theorem; SO4 |
| §14-15: a particle with spin, alone and in a field | DS3, DS4 (Mathisson–Pirani, hidden momentum); SO-SP3 |
| §12: the scalar product in the Lagrange form (12.40) | MF7, MF8 ([`metric_free_body.md`](../analysis/metric_free_body.md)): the unit surface, its natural clock and curvature; SO5 |

---

## 2. Results

**SO1 (the Lagrange form first; reading).** For $`N`$ material points with masses $`m_j`$,
positions $`r_j`$, velocities $`v_j`$ and forces $`F_j`$, Souriau's evolution space is the space
of $`(t, r_1, \dots, r_N, v_1, \dots, v_N)`$, of dimension $`6N + 1`$ (12.29). On it he defines,
from the forces alone, the Lagrange form

```math
\sigma(\delta y)(\delta' y) = \sum_j \Big( \big( m_j\, \delta v_j - F_j\, \delta t,\; \delta' r_j - v_j\, \delta' t \big) - \big( m_j\, \delta' v_j - F_j\, \delta' t,\; \delta r_j - v_j\, \delta t \big) \Big) \qquad (12.40),
```

where $`\delta y, \delta' y`$ are tangent vectors and $`(\cdot, \cdot)`$ the scalar product, and
he generalises it by magnetic-type vectors $`B_j`$ (12.45). Whatever the forces, the equations
of motion are $`\iota_X \sigma = 0`$ (12.48): the motions are the kernel of $`\sigma`$, for any
choice of the $`B_j`$ (12.49). **Maxwell's principle** $`d\sigma = 0`$ (12.79) is a separate
law. It holds for gravitational and electromagnetic forces and fails, for example, for air
resistance (the examples after 12.82). It fixes the $`B_j`$ (12.82), makes $`\sigma`$ an integral
invariant of the motions, and makes the space of motions symplectic (12.100). Locally it is
equivalent to a potential and a vector potential, so that $`\sigma = d\varpi`$ with $`\varpi`$ the
Cartan form of a Lagrangian (12.92-12.96). Souriau declines to build on that Lagrangian
(12.98): the potentials exist only locally, the gauge is arbitrary, and the Lagrangian often
has less symmetry than $`\sigma`$. For a particle with spin there is no global potential at all,
while $`d\sigma = 0`$ still holds (footnote 212, pointing to 18.56).

*What this changes.* CM §§3-9 start from an action form $`\theta`$ and derive
$`\iota_X d\theta = 0`$ from Hamilton's principle. Souriau's order is the reverse: the closed
2-form is the invariant object, and $`\theta`$ is a local, gauge-dependent primitive of it. For
the free relativistic body of CM §8, $`\theta = -mc^2 \alpha`$ is global, so the two orders agree.
They part where a body has spin, and where forces are not closed (CM-SP3): there Souriau keeps
$`\sigma`$, whose kernel is still the motion, and gives up only its closedness.

**SO2 (the characteristic foliation, algebraically; Lean).** Souriau's (5.24): for a $`p`$-form
$`\varphi`$, the vectors in $`\ker \varphi \cap \ker d\varphi`$ are closed under the bracket, by
Cartan's formula and $`d \circ d = 0`$; so on a manifold they integrate to a foliation, the
*characteristic foliation* of $`\varphi`$, and $`\varphi`$ is the pull-back of a form on the
space of leaves (5.25). For a closed 2-form whose kernel has constant rank this is a
presymplectic manifold, and the leaves form a symplectic manifold (9.8-9.10); for $`\sigma`$ the
leaves are the motions (12.100). A *first integral* is a function constant on the leaves, that
is, killed by every vector of the kernel (5.22).

In Oziewicz's algebraic setting, derivations of any commutative algebra $`A`$ over any
commutative ring, with forms given by their values on derivations as in
[`CartanMechanics.lean`](../lean/Oziewicz/CartanMechanics.lean):

1. the kernel of $`d\theta`$ is closed under subtraction and under the bracket, for additive
   $`\theta`$ (`Souriau.kernel_sub`, `Souriau.kernel_bracket`). The proof is Souriau's:
   $`L_X d\theta = d(\iota_X d\theta) = 0`$ for $`X`$ in the kernel (CM, `kelvin_of_motion`), and
   $`\iota_{[X, Y]} = [L_X, \iota_Y]`$;
2. for an additive 1-form $`\varphi`$, $`\ker \varphi \cap \ker d\varphi`$ is closed under the
   bracket (`Souriau.char_foliation_one`): this is (5.24) for $`p = 1`$;
3. with a clock $`\alpha`$: if no nonzero element of the kernel of $`d\theta`$ is annihilated by
   $`\alpha`$, there is at most one $`X`$ in the kernel with $`\alpha(X) = 1`$
   (`Souriau.motion_unique`).

What does not survive without a manifold is the leaf as a set of points: there are no points
and no flows, only derivations. Souriau's first integrals do survive: they are the elements
$`f`$ of $`A`$ with $`X f = 0`$ for every $`X`$ in the kernel, and on a manifold they are the
functions on the space of motions. So in the algebraic setting the space of motions is
represented by its algebra of first integrals, and the Noether constants of DS9 are elements of
it.

**SO3 (the relativistic barycentre is the centre of the clock $`g(P, \cdot)`$; exact).** For an
isolated relativistic system with timelike total momentum $`P`$ and angular momentum $`M`$ about
the origin, Souriau takes as barycentre the trajectory of the elementary particle with the same
Poincaré moment (14.56): the set of events $`X`$ where the angular momentum about $`X`$,
$`M_X = M - X \wedge P`$ in the notation of [`clock_centre.md`](../analysis/clock_centre.md),
satisfies $`M_X \cdot P = 0`$ (14.6, 14.59). Its mass $`\sqrt{P \cdot P}`$ depends on the motion
(14.56-14.62). For two free particles, the CS1 line of the clock $`\zeta = g(P, \cdot)`$,
$`C(\tau) = (\tau P - \mathrm{ev}_\zeta M)/\zeta(P)`$, satisfies $`M_C \cdot P = 0`$, is parallel to
$`P`$, and the condition $`M_X \cdot P = 0`$ has exactly a line of solutions (checks A1-A3). This
is close to immediate from CS1, which already says that its line is the unique line along $`P`$
about which $`\mathrm{ev}_\zeta (M - C \wedge P) = 0`$; with $`\zeta = g(P, \cdot)`$ that condition
is Souriau's, and the checks confirm it in his form. So Souriau's barycentre is the CS1 centre
of the clock $`g(P, \cdot)`$, which CS3 identifies with
Pryce's definition (d) and Møller's centre of gravity, and DS1 with de Groot and Suttorp's
centre of energy. It is one more name for that line, not a new one; its spin condition is
Tulczyjew's. Souriau also notes (13.75) that the Galilean decomposition of the space of motions
into centre of mass and internal motion (13.14-13.24) has no relativistic counterpart, because
the Poincaré group has no suitable abelian normal subgroup. This bears on the separability
failure of Bakamjian–Thomas constructions discussed in
[`ternary_mass_centre.md`](../analysis/ternary_mass_centre.md) (TV-SP3).

**SO4 (interactions; exact).** For a system of particles Souriau defines two evolution spaces
(15.40-15.41): the *synchronous* one, with one time for all particles, and the *asynchronous*
one, the product of the particles' own evolution spaces, with a time $`t_j`$ for each. Both are
presymplectic with the same space of motions. An interaction is added on the synchronous space by
a potential $`v`$, through $`\sigma \to \sigma + \delta t\, \delta' v - \delta' t\, \delta v`$
(15.48), which keeps $`d\sigma = 0`$ (check B1). But the synchronous space depends on the Lorentz
frame. On the asynchronous space, with
$`\sigma = \sum_j (m_j\, dv_j - F_j\, dt_j) \wedge (dr_j - v_j\, dt_j)`$, Maxwell's principle forces
each $`F_j`$ to depend on $`t_j`$ and $`r_j`$ alone (15.59): for two particles in one dimension,
$`d\sigma = 0`$ is exactly the set of equations
$`\partial F_1 / \partial (t_2, r_2, v_1, v_2) = 0`$ and
$`\partial F_2 / \partial (t_1, r_1, v_1, v_2) = 0`$ (check B2), and a two-body potential violates
it (check B3). A particle can feel an external field, but not another particle. Souriau concludes
that this is why no relativistic model of interacting particles is known (15.60), adds that the
argument does not exclude one, and suggests giving up the description of a system by permanent
particles whose motions are modified by an interaction.

*For this project.* This is the counterpart, in Souriau's terms, of DS9 (iii) and the
no-interaction theorem of Currie, Jordan and Sudarshan. It also answers LA-SP10 in part: the
"larger algebra" with $`N`$ times is the asynchronous evolution space, and on it a closed Lagrange
form admits no interaction; one shared time is the synchronous space, which needs a frame. An
Oziewicz body carries its own clock, so a system of bodies is asynchronous by construction (SO-SP2).

**SO5 (the scalar product is a Legendre map; exact).** In (12.40) the scalar product pairs
$`m_j\, \delta v_j - F_j\, \delta t`$ with the displacement $`\delta' r_j - v_j\, \delta' t`$. If the
momentum $`p_j`$ and the force $`F_j`$ are taken as covectors, as a force $`-dV`$ naturally is, that
pairing is canonical and needs no metric:

```math
\sigma = \sum_j (dp_j - F_j\, dt) \wedge (dr_j - v_j\, dt) .
```

The metric enters only through the link $`p_j = m_j\, v_j^\flat`$ from velocity to momentum, a
Legendre map. The 2-form, its kernel, Maxwell's principle and the space of motions need no metric,
and the Lean proofs of SO2 use none. But the link cannot simply be dropped:

1. with $`v`$ and $`p`$ as independent coordinates, $`\sigma`$ has rank 2 in dimension 4, so its
   kernel is two-dimensional and the motion is not determined (check C1); the link $`p = m v`$
   brings the kernel down to one dimension (check C2);
2. Oziewicz's pair $`(X, \alpha)`$ with $`\alpha`$ as independent data has the same defect in
   extreme form: if the clock is closed, $`\iota_X d\alpha = 0`$ for every $`X`$ with
   $`\alpha(X) = 1`$, so the equation of motion of CM §8 says nothing (check C6).

The unit surface of MF7 supplies the link with no metric. Let $`L`$ be homogeneous of degree 1 on a
cone of event space, $`l(v) = L(1, v)`$, and let the clock of a unit process be MF7's natural clock
$`\alpha_X = dL_X`$. Then:

3. the Cartan form of the Lagrangian $`l(v)`$ (CM §5) is the natural clock at $`X = (1, v)`$
   (check C3), so CM §8's "the clock is the action form" holds without a metric;
4. $`\iota_X d\theta = 0`$ gives $`(v - w)\, l'' = 0`$ and $`A\, l'' = 0`$ for
   $`X = \partial_t + w\, \partial_x + A\, \partial_v`$, so where $`l'' \ne 0`$ free motion is straight
   (check C4);
5. the Hessian of $`L`$ at $`(1, v)`$ is $`l''(v)`$ times a fixed rank-one matrix whose null vector
   is $`X`$ (check C7), so $`l'' \ne 0`$ is MF7's condition that the curvature
   $`\kappa_X = -\mathrm{Hess}\, L_X`$ on $`\ker \alpha_X`$ is nonzero;
6. in the Galilean limit, with $`l(0) = 1`$, $`l'(0) = 0`$ and MF7's $`\kappa = h/c^2`$ for a ruler
   $`h`$ on the rest space, $`-mc^2\, l(v) = -mc^2 + \tfrac12 m\, h(v, v) + O(v^4)`$ (check C8):
   the scalar product in Souriau's Lagrange form is the ruler $`h`$, which MF7 obtains from the
   curvature of the unit surface;
7. MF7's own example $`L^4 = t^4 - x^4`$ has $`l''(0) = 0`$ (check C5): at rest its curvature
   vanishes, the Legendre map degenerates, the kernel jumps, and the free motion of a body at rest
   is not determined.

So MF7's curvature condition has a dynamical meaning: it is what makes free motion
deterministic. Souriau does use a metric elsewhere, in his symmetry groups (and so the moments)
and in his choice of centre (SO3), which matches MF8: the Legendre map decides which mass centre
is meant.

*For Oziewicz.* The structure of Cartan and Souriau is compatible with a metric-free approach at
the level of forms. The dynamical content is in the Legendre map, and Oziewicz's reciprocity of
clocks (postulate 1.6.3), which MF4 shows is the metric, is the choice that makes that map linear
(SO-SP4).

---

## 3. Open questions

- **SO-SP1 (the characteristic foliation of a clock).** By SO2, $`\ker \alpha \cap \ker d\alpha`$
  is closed under the bracket for any clock. For a free congruence ($`a = 0`$ in GB4,
  $`d\alpha = \Omega`$) that rotates, this is (a proposal, not checked) the direction of the
  rotation axis in the rest space: the clock's characteristic foliation is its vortex lines, and
  $`\ker d\alpha`$ is two-dimensional, spanned by $`X`$ and the axis, so the clock does not single
  out $`X`$ (SO2.3 fails). What is the space of these leaves, on which $`\alpha`$ descends by (5.25),
  and how is it related to the leaf space $`Z`$ of PR1 and to CM-SP2?
- **SO-SP2 (how Oziewicz's bodies interact).** Each body has its own clock, so a system of
  bodies lives on an asynchronous space, where SO4 forbids interaction with a closed Lagrange
  form. Must the interaction go through a field (as in de Groot and Suttorp, DS9 (iii)), or through
  one shared clock, for example the mass centre's (Bakamjian–Thomas, TV)? Which, if either,
  does the relativity groupoid choose?

  *Later (5 December 2026).* Two answers that use a shared clock, neither checked here.
  (a) Stueckelberg–Horwitz–Piron (SHP), the framework of the IARD meetings, keeps each
  particle's time $`t_j`$ as a coordinate, so the space is asynchronous, and adds one invariant
  parameter $`\tau`$ shared by all particles and the clock of none of them. On the space of
  $`(\tau, x_j, p_j)`$, with $`x_j`$ including $`t_j`$, the 2-form
  $`\sigma = d(\sum_j p_j \cdot dx_j - K\, d\tau)`$ is exact, hence closed, for any $`K`$, and
  $`K`$ may contain interaction. In Souriau's terms this is a synchronous evolution space with
  $`\tau`$ in place of $`t`$, so SO4 does not forbid interaction; the price is a parameter that
  no body measures. (b) Oziewicz's drafts choose the mass centre. The balance (2.1.4) of the
  62-page *Many-body mass-centre* ((8.3) of the text he emailed on 13 April 2017) sets the bound
  system, its centre $`Z`$ with total mass $`M`$ and the radiation $`G`$, against the free bodies
  $`X_i`$, and the reduced momentum (2.2.8) is said there to show "actual forces and
  accelerations". No force law follows (MC-SP2), so the shared clock carries a balance and
  not yet a dynamics. Both drafts cite Horwitz and Piron (1973) and Fanchi (2008), not Souriau.
  Whether SHP's $`\tau`$ can be read as the clock $`g(Z, \cdot)`$ of the mass centre, which
  would join (a) and (b), is a question, not a result.
- **SO-SP3 (spin).** Souriau's particle with spin (14.4) has an 8-dimensional space of motions,
  a straight trajectory parallel to $`P`$ and constant spin; in a field (§15) he cites Bargmann,
  Michel and Telegdi. How does this compare with the Mathisson–Pirani helices and the hidden
  momentum of DS3 and DS4? Not read in detail.
- **SO-SP4 (what ties the clock to the process).** In Oziewicz's framework, what fixes the clock
  $`\alpha`$ of a body from its process $`X`$? A metric does (postulate 1.6.3, MF4), and so does a
  unit surface without one (MF7, SO5). If nothing does, the pair carries no dynamics (check C6).
  Does Oziewicz ever state the link, or does he take it from the metric he set out to avoid?

---

## 4. Verification

`PYTHONPATH=src python3 -u src/verify_souriau.py` runs 14 exact checks with SymPy 1.14.0 and
prints `CHECKS 14` and `FAILURES []` (run 5 December 2026, a few seconds).

| Check | Result | What is checked |
|---|---|---|
| A1-A3 | SO3 | two free particles in Minkowski space (signature $`+---`$): the CS1 line of $`g(P, \cdot)`$ satisfies $`M_C \cdot P = 0`$, is parallel to $`P`$, and the condition has a line of solutions |
| B1 | SO4 | synchronous: $`d\sigma = 0`$ for a two-body potential $`V(r_1 - r_2)`$ |
| B2 | SO4 | asynchronous: $`d\sigma = 0`$ is exactly $`F_j = F_j(t_j, r_j)`$ |
| B3 | SO4 | asynchronous with $`V(r_1 - r_2)`$: $`d\sigma \ne 0`$ |
| C1, C2 | SO5 | $`\sigma`$ on $`(t, r, v, p)`$ without a link has a kernel of dimension 2; with $`p = mv`$ on $`(t, r, v)`$, of dimension 1 |
| C3, C4 | SO5 | for a general $`l`$: the Cartan form of $`l(v)`$ is $`dL`$ at $`(1, v)`$; the components of $`\iota_X d\theta`$ |
| C5 | SO5 | $`l''(0) = 0`$ for $`L^4 = t^4 - x^4`$, and $`l''(1/2) \ne 0`$ |
| C6 | SO5 | the clock $`dt`$ in 1+2 dimensions: $`\iota_X d\alpha = 0`$ for a general field $`X`$ |
| C7, C8 | SO5 | the Hessian of $`L`$ at $`(1, v)`$; the expansion of $`-mc^2 l(v)`$ with $`\kappa = h/c^2`$ |

**Lean.** [`lean/Oziewicz/Souriau.lean`](../lean/Oziewicz/Souriau.lean), in the setting of
`Oziewicz.CartanMechanics`.

| Theorem | Statement in words |
|---|---|
| `kernel_sub` | $`d\theta(X - Y, W) = d\theta(X, W) - d\theta(Y, W)`$ for additive $`\theta`$ |
| `kernel_bracket` | if $`X`$ and $`Y`$ are in the kernel of $`d\theta`$, so is $`[X, Y]`$ (Souriau 5.24) |
| `char_foliation_one` | if $`X, Y \in \ker \varphi \cap \ker d\varphi`$, so is $`[X, Y]`$ (5.24 for a 1-form) |
| `motion_unique` | with a clock $`\alpha`$, at most one $`X`$ in the kernel with $`\alpha(X) = 1`$, when no nonzero element of the kernel is annihilated by $`\alpha`$ |

Build record: `lean_build` of commit `25ca96d` (branch `claude/souriau`), Lean 4.36.0 with
Mathlib v4.36.0, 5 December 2026, status `ok` ("Build completed successfully (3912 jobs)"; only
the "consider adding `module`" warnings), log `20261205-140003-build-oziewicz`.
`#print axioms` (run `20261205-140015-so-axioms-25ca96d`): all four use `propext`,
`Classical.choice` and `Quot.sound`. CI does not build Lean.

---

## References

- J.-M. Souriau, *Structure des systèmes dynamiques* (Dunod, Paris, 1970). English translation:
  *Structure of Dynamical Systems: A Symplectic View of Physics*, translated by C. H. Cushman-de
  Vries, edited by R. H. Cushman and G. M. Tuynman, Progress in Mathematics 149 (Birkhäuser,
  Boston, 1997), [doi:10.1007/978-1-4612-0281-3](https://doi.org/10.1007/978-1-4612-0281-3).
  Read in the Project's copy of the translation; sections as listed in the status line.
- D. G. Currie, T. F. Jordan and E. C. G. Sudarshan, "Relativistic invariance and Hamiltonian
  theories of interacting particles", *Rev. Mod. Phys.* 35 (1963) 350-375,
  [doi:10.1103/RevModPhys.35.350](https://doi.org/10.1103/RevModPhys.35.350). Not read.
- In the repository: [`cartan_mechanics.md`](cartan_mechanics.md) (CM),
  [`degroot_suttorp.md`](degroot_suttorp.md) (DS1, DS3, DS4, DS9),
  [`lie_acceleration.md`](lie_acceleration.md) (LA-SP10),
  [`poirier_reddiger.md`](poirier_reddiger.md) (PR1),
  [`clock_centre.md`](../analysis/clock_centre.md) (CS1, CS3, CS6),
  [`grammar_of_a_body.md`](../analysis/grammar_of_a_body.md) (GB4),
  [`ternary_mass_centre.md`](../analysis/ternary_mass_centre.md) (TV),
  [`metric_free_body.md`](../analysis/metric_free_body.md) (MF4, MF7, MF8).
