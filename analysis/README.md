# Analysis

Derivations and review notes: what a paper of Oziewicz's appears to claim, the
derivation that tests it, and what was and was not checked. The notes form a
**derivation ladder**: each step states in its §0 what it inherits from the
steps before it and what it retracts.

Terms are defined in the [glossary](../GLOSSARY.md); to look up a theorem or
open item by its label, use [`INDEX.md`](INDEX.md).

## The ladder

Newest first: the most recent step is at the top, and the list runs back to
step 1 at the bottom. Each entry is repeated word for word under the note's own
title, and `check_abstracts` keeps the two copies equal.

- **9.** **[`composite_boosts.md`](composite_boosts.md)** \
  Textbooks say that two boosts in different directions compose to a boost and a
  rotation, the Thomas-Wigner rotation of OI3. This note asks what the composite
  is without reference to an observer. **Definition CB0**: for bodies $`X, Y`$
  the boost $`L_{YX}`$ is OI6's polynomial in the bivector $`X \wedge Y`$, and
  $`P_u`$ is the space inversion of the observer along $`u`$, which fixes $`u`$
  and reverses its rest space. **Proposition CB1**: $`L_{YX} = P_Y P_m = P_m
  P_X`$, where $`m = X + Y`$ points along the mass centre of two equal masses,
  and $`P_m`$ exchanges $`X`$ and $`Y`$; in the spacetime algebra this is
  Urbantke's product of two reflections, used in OI2. **Theorem CB2**: the
  composite of the boosts $`X \to Y \to Z`$ is $`C = L_{ZY} L_{YX} = P_{m'}
  P_m`$ with $`m' = Y + Z`$, so it is a pure boost: its rapidity $`a`$ is twice
  the distance between the two centres in velocity space, it moves only the
  plane of $`m`$ and $`m'`$, and it is the boost from $`m`$ to $`Cm`$ and the
  square of the boost from $`m`$ to $`m'`$. **Proposition CB3**: $`\cosh a =
  S^2/(2(1 + \gamma_{XY})(1 + \gamma_{YZ})) - 1`$ with $`S = 1 + \gamma_{XY} +
  \gamma_{YZ} + \gamma_{ZX}`$, the characteristic polynomial of $`C`$ is $`(x -
  1)^2 (x^2 - 2x\cosh a + 1)`$, its generator is a rational multiple of $`X
  \wedge Y + Y \wedge Z + X \wedge Z`$, and $`\cosh(a/2) = \cosh(r_{XZ}/2)
  \cos(\theta/2)`$ with $`\theta`$ the Wigner angle of OI3, so $`a \le r_{XZ}`$,
  the hyperbolic midline inequality. **Proposition CB4**: every observer $`W`$
  sees $`C`$ as the composite of the two boosts $`W \to P_m W \to CW`$, so
  $`\cosh(a/2) = \cosh(r_W/2) \cos(\theta_W/2)`$ for the rapidity $`r_W`$ from
  $`W`$ to $`CW`$ and the Wigner angle $`\theta_W`$ that $`W`$ sees; $`\theta_W
  = 0`$ exactly for observers on the axis of $`C`$, and $`\theta_W`$ tends to
  $`\pi`$ far from it. The Wigner rotation belongs to the composite together
  with an observer, not to the composite. On step 2's example $`\cosh a =
  5227/3848`$ against $`\gamma_{SC} = 37/24`$. **Proposition CB5**: in the
  spacetime algebra $`(1 + ZY)(1 + YX) = (Y + Z)(X + Y)`$, so the rotor of $`C`$
  is a product of two vectors, with scalar part $`S`$. **Proposition CB6**:
  three boosts $`X_1 \to X_2 \to X_3 \to X_4`$ have the rotor $`(X_3 + X_4) X_3
  (X_2 + X_3)(X_1 + X_2)`$, whose grade-4 part is $`X_4 \wedge X_3 \wedge X_2
  \wedge X_1`$; so the composite is a screw, a boost with a rotation $`\beta`$
  of its own, exactly when the four bodies are linearly independent, with
  $`\cosh(a/2)\cos(\beta/2)`$ and $`\sinh(a/2)\sin(\beta/2)`$ given by the Gram
  determinant and the gamma factors, and every observer sees a Wigner rotation
  of at least $`\beta`$; four coplanar bodies can even give a pure rotation; and
  any two boosts compose with no rotation of their own exactly when their four
  bodies are dependent. **Proposition CB7**: masses do not enter the boosts; for
  unequal masses the boost still factors through the mass centre, $`L_{YX} =
  L_{YZ} L_{ZX}`$, and the centre's space inversion exchanges the reduced
  momenta, not the momenta, which no Lorentz transformation can exchange. CB1,
  CB2, the exchange and the rotor identities of CB5 and CB6 are proved in Lean;
  the rest is checked exactly with SymPy, CB5 and CB6 also with Sage's Clifford
  algebra, and numerically. The mathematics is classical hyperbolic geometry
  (two half-turns make a translation); Tuynman (2013) writes the area through
  the midpoints; van Wyk (1999) states that two boosts out of one observer
  compose to a boost and classifies one family of three; the observer dependence
  and the criteria of CB6 were not found stated in the papers read. No new
  prediction.
- **8.** **[`mass_centre_dynamics.md`](mass_centre_dynamics.md)** \
  Step 1 found that Oziewicz's mass centre $`Z`$ comes with a balance law but no
  force law (MC-SP2), and Souriau showed that bodies which each keep their own
  time cannot interact through a closed Lagrange form (SO4). This note takes
  Oziewicz's remark that two bodies always define a third, the mass centre, and
  lets the clock of $`Z`$ be the one time that all bodies share. **Definition
  MD0**: with an interaction energy $`V`$ of the bodies' relative positions and
  momenta, $`(Mc^2 - V)\, Z = \sum_i m_i c^2 X_i`$, so $`Z`$ is the 4-velocity
  of the bodies' total momentum and $`M = M_0 + V/c^2`$, where $`M_0`$ is their
  invariant mass. **Proposition MD1**: on the evolution space of the time
  $`\tau`$ of $`Z`$, the positions $`r_i`$ and the reduced momenta $`k_i`$
  ($`\sum_i k_i = 0`$) in its rest space, the Cartan form $`\theta = \sum_i k_i
  \cdot dr_i - Mc^2\, d\tau`$ gives Hamilton's equations, and $`dr_i/d\tau = c^2
  k_i/\varepsilon_i`$ is Oziewicz's split velocity of body $`i`$ relative to
  $`Z`$; $`d\theta`$ is closed for every $`V`$, so the obstruction of SO4 does
  not arise; and $`\theta`$ depends on relative positions only, so the common
  translation of the bodies lies in the kernel of $`d\theta`$ and the dynamics
  leaves the place of the centre open. This is the classical form of the
  Bakamjian–Thomas construction in the point form, $`P = MZ`$. **Proposition
  MD2**: Oziewicz's balance (2.1.4) then holds at every instant, with $`G =
  -VZ`$, which is time-like, not null; (2.1.5) holds as printed, (2.1.6) lacks
  the term $`(E_G/c^2)^2`$, and the zero of $`V`$ is physical: it is the rest
  energy of the third body. **Proposition MD3**: a body keeps its mass exactly
  when $`g(p_i, f_i) = 0`$ for its force $`f_i = dp_i/d\tau`$; translation
  invariance of $`V`$ gives Newton's third law in the rest space of $`Z`$, and
  the time parts of the forces sum to $`-(dV/d\tau)\, Z/c^2`$. **Proposition
  MD4**: for two bodies with $`V = \kappa r^2/2`$, circular orbits have
  $`\omega^2 = \kappa/\mu_{\mathrm{dyn}}`$ with $`\mu_{\mathrm{dyn}} =
  \varepsilon_1 \varepsilon_2/(c^2(\varepsilon_1 + \varepsilon_2))`$; Oziewicz's
  $`\gamma`$-dependent reduced mass (2.2.9) is not this inertia (for equal
  masses it is $`(1 + 2\beta^2)/(1 + \beta^2)`$ times it, $`\beta = |k|/mc`$),
  and his (2.2.10) holds with $`\sum_i \varepsilon_i`$ in place of $`E_{ZZ}`$;
  the orbits are ellipses that precess by $`2\pi \lambda \mu^2 \omega \ell`$ per
  period to first order, $`\lambda = (m_1^{-3} + m_2^{-3})/8c^2`$, which a
  numerical integration confirms. **Proposition MD5**: the bodies' own energy
  centroid moves; conservation then places the interaction energy only up to a
  constant vector; and placing the bodies by energy instead makes a body's
  velocity differ in direction from its momentum, the pair $`(u, P)`$ that
  Oziewicz started from. Checked exactly with SymPy; MD2 and MD3 proved in Lean; the orbits are numerical. No new prediction: this is standard
  relativistic Hamiltonian dynamics written in Oziewicz's terms.
- **7.** **[`heat_and_helicity.md`](heat_and_helicity.md)** \
  Step 6 left four open items on the grammar of a body (GB-SP1, GB-SP3 to
  GB-SP5); this note takes them up. **Lemma HH1**: in a representation by a
  manifold, near any point a body is $`X = \partial_t`$, $`\alpha = dt + A(t,
  x)`$, a time-dependent connection on its worldlines, with acceleration $`a =
  \dot A`$ and rotation $`\Omega = d_x A - A \wedge \dot A`$. **Proposition
  HH2**: every body obeys the vorticity identity $`da = \alpha \wedge L_X a +
  L_X \Omega`$. **Proposition HH3**: so Kiehn's irreversibility splits, $`a
  \wedge da = -\alpha \wedge a \wedge L_X a + a \wedge L_X \Omega`$, so either
  the acceleration turns or the rotation changes about the acceleration. The
  rotation itself does not enter: a rigidly rotating body in Minkowski space
  is reversible, with $`a = d \ln \gamma`$, and a non-rotating Fermi frame
  whose acceleration $`g`$ turns is not, with $`a \wedge da \propto dt \wedge
  g \wedge \dot g`$; this answers GB-SP4. **Proposition HH4**: for dust
  $`\int_\Sigma p \wedge dp`$ is a conserved scalar, the helicity, and it is
  independent of the spin $`P \wedge L`$: circular flows have spin and no
  helicity, and a counter-helical flow has helicity and no spin; so GB-SP1 is
  answered no. **Proposition HH5**: for axisymmetric circular flow $`\alpha
  \wedge d\alpha = u_t^2\, dt \wedge d\phi \wedge d\ell`$, which vanishes
  exactly when the specific angular momentum $`\ell`$ is constant; a body that
  contains its axis then cannot rotate, but a ring can, as the potential
  vortex $`v = \ell/r`$, $`r > |\ell|`$. CS6's link between spin and the clock
  is the circulation, of grades 1 and 2, not grade 3. **Proposition HH6**: on
  such a ring with a closed momentum form, $`S = N \oint p/2\pi`$: the spin is
  a period, and Bohr–Sommerfeld gives the quantized vortex. **Proposition
  HH7**: pointwise the operators $`\mathrm{ev}`$, $`\mathrm{cr}`$ of several
  bodies generate the Clifford algebra of their span, of rank $`2^k`$ for a
  span of rank $`k`$; with $`d`$ the algebra is infinite; $`\mathcal D =
  \iota_\Phi`$ for the connection $`\Phi = X \otimes \alpha`$, whose curvature
  is $`-\Omega \otimes X`$; $`\Phi`$ is Oziewicz's observer, the idempotent of
  his 2007 algebra and of MC6, whose two extensions to forms are the operators
  of *Magnetismo*. **Proposition HH8** and **Theorem HH9**: granted finite
  order and polynomiality, which follow from Kolář, Michor and Slovák (23.4,
  24.1), the natural functions of a body are constants, its natural vector
  fields are multiples of $`X`$, and its natural forms are exactly the
  exterior polynomials in $`\alpha`$, $`L_X^n a`$ and $`L_X^n \Omega`$, which
  are the words in $`d`$, $`\wedge`$, $`\iota_X`$ and $`\alpha`$; this answers
  GB-SP5 for forms. **Conjecture HH10**: every natural vector-valued form is
  $`X \otimes \beta + \gamma \wedge I`$ with $`\beta, \gamma`$ natural forms;
  it holds for vector fields and $`(1,1)`$ tensors. Checked exactly with
  SymPy. No new prediction.
- **6.** **[`grammar_of_a_body.md`](grammar_of_a_body.md)** \
  A body is a process $`X`$ with a clock $`\alpha`$, $`\alpha X = 1`$, and
  Cartan's calculus offers only a few operations to build from it. By the
  theorems of Palais (1959) and Navarro and Sancho, the coordinate-free
  operations on forms are exactly those built from $`d`$, $`\wedge`$ and
  linear combinations, so for forms the grammar of the calculus is its
  invariance; this note takes that as its method. **Theorem GB1**: every
  operator built from $`X`$, $`\alpha`$, $`d`$, $`\wedge`$ and evaluation is
  natural, including the observer operators. **Proposition GB2**: one body
  carries three observers, Oziewicz's derivation $`\mathcal D = \alpha \wedge
  \iota_X`$ and algebra map $`\mathcal M = \iota_X (\alpha \wedge \cdot)`$,
  with $`\mathcal D + \mathcal M = 1`$, and $`e = \tfrac12(1 + \mathcal U)`$
  built from his unipotent $`\mathcal U = \iota_X + \alpha \wedge`$;
  $`\mathcal U \mathcal D \mathcal U = \mathcal M`$ and $`e \mathcal D e = e
  \mathcal M e = \tfrac12 e`$, and with a metric clock $`e`$ is step 5's
  $`e_X`$. **Proposition GB3**: $`e`$ needs no metric; its corner sees only
  the symmetrised clock factor $`s_{XY} = \tfrac12(\alpha_X Y + \alpha_Y X)`$,
  and round a triangle the loop is, at each event, a rotation if $`\det S >
  0`$ and a boost if $`\det S < 0`$, both of which occur; this answers OI-SP1.
  **Proposition GB4**: the forms of one body are the Pfaff sequence $`\alpha,
  d\alpha, \alpha \wedge d\alpha, d\alpha \wedge d\alpha`$; split by the body,
  $`d\alpha = \alpha \wedge a + \Omega`$ is acceleration plus rotation,
  $`\alpha \wedge d\alpha = \alpha \wedge \Omega`$ and $`d\alpha \wedge
  d\alpha = 2\, \alpha \wedge a \wedge \Omega`$; the Frobenius condition
  survives a change of clock scale, the top class does not, and for the
  momentum form $`p = E\alpha`$, $`p \wedge dp = E^2 \alpha \wedge d\alpha`$.
  **Proposition GB5**: in Kiehn's reading of Cartan's formula as a first law,
  a body's own process does no internal-energy change and its heat is its
  acceleration, $`Q = W = a`$. **Proposition GB6**: grade 3 is where
  observer-independence fails, three times: $`P \wedge L`$ (the spread of
  centres), $`\alpha \wedge d\alpha`$ (no time function) and $`X \wedge Y
  \wedge Z`$ (the Wigner rotation, $`T^2 = -\det G`$); at grade 4, $`L \wedge
  L = 2\, C \wedge P \wedge L`$ adds nothing, and $`X \wedge Y \wedge Z \wedge
  W = 0`$ exactly when two triangle rotations commute. Checked exactly with
  SymPy. No new prediction.
- **5.** **[`observer_idempotents.md`](observer_idempotents.md)** \
  Oziewicz (2007, §4) makes every body an idempotent of an associative algebra,
  and step 1 realised it as the rank-one projector $`X \otimes
  \mathrm{clock}_X`$ (MC6). This note represents the same bodies in the
  spacetime algebra $`A = \mathrm{Cl}(V, -g) \cong M_2(\mathbb H)`$, where a
  body squares to 1, and asks what products of the idempotents $`e_X = (1 +
  X)/2`$ contain. **Lemma OI1**: $`e_X Y e_X = \gamma_{XY} e_X`$, and the corner
  $`e_X A e_X`$ is a quaternion algebra, the spin of the rest space of $`X`$.
  **Proposition OI2**: $`e_Y e_X = \cosh(r/2)\, L_{YX} e_X`$, with $`L_{YX}`$
  the boost of MC1 and $`r`$ the rapidity. **Theorem OI3**: round a triangle,
  $`e_X e_Z e_Y e_X = \tfrac18 (1 + XZ)(1 + ZY)(1 + YX)\, e_X`$, which is the
  product of the three $`\cosh(r/2)`$ times $`H e_X`$, with $`H`$ the
  Thomas-Wigner rotation of the boost loop, and $`\tan(\theta/2) = \sqrt{\det
  G}/(1 + \gamma_{XY} + \gamma_{YZ} + \gamma_{ZX})`$ with $`\det G`$ the
  polynomial of TV8. On step 2's example it gives TV7's $`\cos\theta =
  25109/29341`$ exactly. The product $`(1 + XZ)(1 + ZY)(1 + YX)`$, its scalar
  part and the angle formula are Urbantke's (1990; Chruściel and Urbantke 2025),
  the formula is Macfarlane's (1962) and the hyperbolic Heron formula, and the
  equality of angle and area is Aravind's (1997); what is new, as far as the
  search found, is that the loop product of observer idempotents assembles
  Urbantke's product without square roots, for triangles and, path-ordered, for
  any polygon. In the notation of Baylis and Sobczyk (2004), OI2 is the
  idempotent form of their $`L^2 = u_B u_A`$, and OI3 is their polar
  decomposition $`L = BR`$ relative to the observer, with the Wigner rotation as
  the unitary factor. **Proposition OI4**: the corners $`e_Y A e_X`$ are
  4-dimensional, and their unit elements form the gauge groupoid with isotropy
  $`\mathrm{Spin}(3)`$, the orientation groupoid asked for in TV-SP1, which is
  answered in part. The boost is a covariant section that fails to compose by
  exactly $`H`$, as TV6 requires. **Proposition OI5**: rank-one projectors of
  $`\mathrm{End}(V)`$ have 1-dimensional corners, which is what Oziewicz's
  postulate (8) demands, and real loops, so the algebra of MC6 carries only the
  pair groupoid, and $`\mathrm{Cl}(V, g)`$ has no idempotent of this kind. The
  representation decides whether the algebra of observers sees the rotation.
  **Proposition OI6**: on vectors the boost $`L_{YX}`$ is the polynomial
  $`\mathrm{id} + \bar X + \bar X^2/(1 + \gamma_{XY})`$ in the bivector $`\bar X
  = X \wedge Y`$, with $`\bar X^3 = (\gamma_{XY}^2 - 1)\bar X`$, which is
  Observation 4.1 and (41) of Cisło, Oziewicz and Page, so it needs no square
  root; and step 8's reduced momenta are $`k_i = m_i \bar X_{Z X_i}(Z)`$.
  Checked exactly with SymPy; the triangle also numerically; OI6 proved in Lean.
  No new prediction.
- **4.** **[`clock_centre.md`](clock_centre.md)** \
  Step 3 found that a rotating body has no time function of its own and left
  open how its vorticity relates to Møller's spin (MF-SP1, MC-SP3). This note
  reads Pryce (1948) and Møller (1949) and corrects step 1. **Definition CS0**
  adds what a body as a congruence lacks: a place. **Theorem CS1**: for a closed
  system with total $`P`$ and bivector $`L`$, any covector $`\zeta`$ with $`\zeta(P) \ne 0`$ picks one line, the centre $`C[\zeta](\tau) = (\tau P - \mathrm{ev}_\zeta\,L)/\zeta(P)`$.
  This is Pryce's (2.8) with $`n`$ read as a clock, so it needs no metric, and a
  spin supplementary condition is a choice of clock. **Proposition CS2**: the
  spin is the trivector $`P \wedge L`$, independent of origin; two centres differ,
  modulo $`P`$, by $`(P \wedge L)(\zeta_1, \zeta_2, \cdot)/(\zeta_1(P) \zeta_2(P))`$, and all
  clocks give one line exactly when $`P \wedge L = 0`$. **Proposition CS3**: with the
  metric, the clock $`b(P, \cdot)`$ gives Pryce's definition (d), which he calls
  relativistically covariant and the most satisfactory, and Møller's centre of
  gravity; this answers MC-SP1 and corrects step 1: a covariant centre worldline
  exists, the "known" impossibility that *Many-body mass-centre* §2.1 cites to
  these authors is not what they say, and Oziewicz's own $`Z`$ with its clock has
  all that is needed to define it. What Pryce finds difficult is different: no
  definition is both covariant and has commuting coordinates. **Proposition
  CS4**: with one clock the centres of subsystems add; with each subsystem's own
  clock they do not, which is the pattern of step 2. **Proposition CS5**: $`S_{ij} = -(1/2) \int r^2 (d \pi)_{ij}`$ for a momentum density $`\pi`$, which supports
  Oziewicz's proposal that spin lies in $`dP`$, but only with mass as a density:
  two free bodies have $`d \alpha = 0`$ and $`S \ne 0`$, and on a rotor the $`\rho d \alpha`$ term alone gives $`-I \Omega`$. **Proposition CS6**: for axisymmetric dust
  the circulation of the clock is the specific angular momentum, so $`S = (c^2/4 \pi) \int \Delta \tau dm`$ with $`\Delta \tau`$ the Sagnac difference, and on a ring
  Møller's radius is $`c \Delta \tau/(4 \pi \gamma)`$. So the failure of a rotating
  body's clocks to close and the spread of its centres are one quantity. The
  time problem is not removed: a time function has to come from outside the
  body, and each outside clock has its own centre. Checked exactly with SymPy;
  CS1 and CS2 are also proved here, and CS6 is close to an identity. No new
  prediction.
- **3.** **[`metric_free_body.md`](metric_free_body.md)** \
  *Many-body mass-centre* gives each body a time-like derivation and a clock.
  This note drops "time-like", keeps only a pair $`(X, \alpha)`$ with $`\alpha X = 1`$, and asks how far that goes with no metric and no signature, whether the
  creation and evaluation operators can carry the weight put on them, and
  whether the paper's algebraic position space and time are adequate.
  **Definition MF0** fixes the setting and the factor $`\Gamma_{XY} = \alpha_X(Y)`$,
  which need not be symmetric. **Proposition MF1**: $`\{\mathrm{ev}_X, \wedge_\alpha\} = \alpha X`$
  gives the split with no metric; the image of $`\Pi`$ depends on the process alone
  and its kernel on the clock alone, and the clock is a contracting homotopy, so
  the Koszul complex has no homology. The operators are pointwise. **Proposition
  MF2**: the non-reciprocity (1.7.19), (1.7.20), (1.7.22) needs no metric; the
  direction of a relative velocity needs no clock, and its size does.
  **Proposition MF3**: the mass centre $`(P/M, \theta/M)`$, $`M^2 = \theta(P)`$, needs
  neither metric nor symmetry, and radiation is a square-zero pair with no
  split. **Theorem MF4**: if the bodies span and $`\Gamma`$ is symmetric, there is
  exactly one symmetric bilinear form $`b`$ with $`\alpha_i = b(X_i, \cdot)`$. Postulate
  1.6.3 is therefore the metric, not an addition to it: Oziewicz rejects
  Einstein's reciprocity of velocities and postulates a reciprocity of clocks,
  and that gives the metric and its isometry group. **Corollary MF5**: clocks
  can be chosen reciprocal for up to 10 bodies in dimension 4, so only the 11th
  tests the claim, and scale changes leave only cycle ratios. **Proposition
  MF6**: the signature is an output: $`\Gamma \ge 1`$ near every body gives one
  positive direction, $`\Gamma \le 1`$ gives a definite form, and $`\Gamma = 1`$ gives
  $`b = \alpha \otimes \alpha`$. **Proposition MF7**: unit processes form a surface $`L = 1`$ whose tangent plane is the natural clock, the only one with no first-order
  clock effect; reciprocity holds exactly when the surface is a central quadric,
  its centro-affine curvature decides whether $`c`$ is finite, and $`\Gamma \ge 1`$ is
  the reverse triangle inequality. **Proposition MF8**: requiring the mass
  centre to be a body whose vector and clock are both sums forces the quadric by
  a second route; on a non-quadric the two means differ. **Proposition MF9**:
  the paper's position space is not adequate: it gives two inequivalent
  definitions, and (3.1.18) names the factor algebra of the instant, which
  depends only on the clock. The basic algebra $`\mathrm{ev}_X\,b = 0 = \mathrm{ev}_X\,db`$ is the
  position space: it needs no clock and $`d`$ closes on it, also on a rotating
  disk, where the paper's factor differential does not exist. **Proposition
  MF10**: the clock is a connection on the worldline fibration: $`\Pi d \alpha`$ is
  its curvature, $`L_X \alpha`$ is Einstein's one-body acceleration without
  Christoffel symbols, and its holonomy on the disk is the Sagnac term.
  **Proposition MF11**: the clock is not a time: time scalars exist only where
  $`\alpha \wedge d \alpha = 0`$, and on a rotating body the reciprocal clock and a time
  function exclude each other. Checked exactly with SymPy except where the note
  says numerical; MF4 to MF8 and MF11 also rest on short proofs given here.
  Nothing here departs from standard relativity. Step 4 takes up the link
  between this vorticity and Møller's spin.
- **2.** **[`ternary_mass_centre.md`](ternary_mass_centre.md)** \
  Step 1 read the mass centre `Z` as the centre-of-momentum frame, and
  `supplement/bodies_first.md` read the ternary velocity `w(P, A, B)` as a
  family labelled by a third observer `P`. This note puts `Z` in the place of
  `P`, which Oziewicz's papers and the part of his correspondence that was
  read do not do; the question is his, the answers here go beyond what he
  published. **Definition TV0** fixes the notation. **Proposition TV1**: for
  `P` in the plane of `A` and `B`, `P ∧ w = A ∧ B`, so every coplanar eagle
  reads one bivector; this is (11.10) of Oziewicz's 2004 draft in other words.
  **Theorem TV2**: for two bodies `p_ZB = -p_ZA = (m_A m_B / M) w(Z, A, B)`
  and `v(Z, A, B) = (m_A v_AB - m_B v_BA) / M`, so the fraction in Oziewicz's
  (2.2.10) is a ternary velocity. **Corollary TV3**: a pair has one velocity,
  a Lorentz link and vector reciprocity in one rest space, with nothing
  exterior, so the conflict needs one `P` for all pairs; this corrects
  `bodies_first.md` §6. **Proposition TV4**: for three or more bodies `Z ∧ X_i
  ∧ X_j` is the sum of the other momenta wedged with `X_i ∧ X_j`, so `Z`
  leaves the plane of every pair; the eagle of RV3 is the mass centre of
  masses 4, 3, 12. **Proposition TV5**: `gamma_AB - 1 = cosh^2 r
  (gamma_ternary - 1)` with `r` the distance from `A` to the boost axis; this
  gives both halves of Oziewicz's Theorem 2.5 and answers RV-SP3.
  **Proposition TV10**: the ternary velocity of the 2004 draft, the binary
  velocity carried to the eagle's rest space, keeps the binary speed and is
  reciprocal only in the plane, whereas the boost-link of 2005 and 2007 is
  always reciprocal and slower; off the plane one eagle cannot have both.
  **Theorem TV6 (no-go)**: no Lorentz link depends covariantly on the pair
  alone, carries `A` to `B` and composes, because the Lorentz group is simple;
  the Galilei group has one. This is the exact form of a remark in §4 of the
  2004 draft. **Proposition TV7**: of the three properties the binary boost
  gives up composition (31.16° round the example triangle), ternary boosts at
  one eagle give up two (32.75°), and a lift based at `Z` gives up dependence
  on the pair alone. **Proposition TV8**: the Frobenius form of the algebra of
  observers has determinant `±(det gamma)^(2n)`, so it degenerates exactly
  when the bodies are linearly dependent; for three bodies that is the
  coplanar case Oziewicz and Page found in 2004. **Proposition TV9**:
  Oziewicz's reduced mass `mu_12` is Todorov's effective energy `epsilon_w`,
  and `v(Z, A, B)` is the velocity of Todorov's effective particle. The
  conflict therefore keeps one tooth, TV6, which bites the identification of
  velocity with an isometry; it is not a conflict with the relativity
  principle, and the rotation it leaves is Thomas precession. Checked exactly
  with SymPy, except where the note says numerical. No new prediction.
- **1.** **[`mass_centre.md`](mass_centre.md)** \
  Oziewicz's last word on the centre of inertia is chapter 2 of *Many-body
  mass-centre* (short version *J. Phys.: Conf. Ser.* 532 (2014) 012021; long
  version revised 11 April 2017), with corrections he sent by email up to
  September 2020. **Definition MC0** translates his symbols (`g`, `det g =
  -c^2`, body `X` with `(gX)X = det g`, clock, groupoid factor `gamma`, binary
  velocity `v_XY = Y/gamma - X`, Schrödinger energy `E_iG`) into standard
  covariant relativity. **Proposition MC1**: the binary velocity is the ordinary
  relative velocity of `Y` in the rest space of `X`; equations (1.7.15) and
  (1.7.19) to (1.7.23) hold exactly, and the boost that carries `X` to `Y`
  carries `v_XY` to `-v_YX`, so Einstein's reciprocity holds once the two
  vectors are compared in one rest space. **Proposition MC2**: the velocity
  groupoid is the pair groupoid of the set of bodies, so its associativity is
  automatic and is not a physical difference from the Lorentz group, whose
  isometries are fixed by Oziewicz's own postulates (1.6.1) to (1.6.5).
  **Theorem MC3**: the mass centre `Z` of Definition 2.1.3 is the 4-velocity of
  the total 4-momentum (the centre-of-momentum frame) and `M` is the invariant
  mass; (2.1.5), (2.1.6), (2.1.7) and (2.1.14) hold exactly for null radiation.
  **Corollary MC4**: the radicand of (2.1.15) is misprinted (`gamma_ZX - 1` for
  `gamma_ZX^2 - 1`), and it vanishes without radiation. **Proposition MC5**: the
  reduced momenta (2.2.4), (2.2.5), (2.2.8), (2.2.10) and (2.2.11) hold exactly
  without radiation, and (2.2.4) as printed is `c^2` times Planck's momentum,
  the factor Oziewicz reported missing on 5 September 2020. **Theorem MC6**: in
  the algebra of observers the mass centre is the idempotent `c = P/M^2`, the
  only trace-1 idempotent with `cP = P = Pc`; this settles the uniqueness
  question Oziewicz left open on 16 November 2012 and is the idempotent he
  described in November 2018. **Proposition MC7**: `Z` fixes the direction of
  the centre's worldline but not its position; each observer's energy centroid
  moves with `Z`, displaced by `(S x beta)/(Mc)` (Møller's disk), so the problem
  of Pryce (1948), which concerns the position, is not addressed. All of it is
  standard special relativity in another notation; what is not standard is the
  claim that it is impossible with the Lorentz group. Checked exactly with
  SymPy; the figure is numerical.

## Checks

```
PYTHONPATH=src python3 -m ozlib.check_abstracts analysis
PYTHONPATH=src python3 -m ozlib.check_index analysis
PYTHONPATH=src python3 -m ozlib.where_used groupoid
```
