# Supplement

Background, worked test cases, and summaries of unpublished drafts (written for
this repository; the drafts themselves are not committed). Supplements are not
ladder steps: they cite the ladder's results by label, and their own labels are
not listed in `analysis/INDEX.md`.

- **[`bodies_first.md`](bodies_first.md)** (prefix RV). Oziewicz's reading of
  relativity, with the body rather than position space as primitive, from
  *Concepts of relative velocity* (2011) and *Many-body mass-centre* (2014;
  long version 2017). Separates a metric-free layer from the layer that needs
  the metric, shows that Einstein's ternary velocity reduces to the binary one
  when the observer lies in the plane of the two bodies (RV2) and differs by a
  Thomas-Wigner rotation otherwise (RV3), reads the "astonishing conflict" of
  *Ternary relative velocity* (2007): the formulas are right, the conflict
  needs more than its premises state (step 2 says what), and the proposed test (4.2) compares
  two quantities of standard relativity (RV5, RV6); and withdraws the 2025
  chat applications (Pioneer, rotation curves, wide binaries, cosmic rays).
  Companion script `src/verify_relative_velocity.py`.
- **[`oziewicz_on_science.md`](oziewicz_on_science.md)**. What Oziewicz said about
  how science should be done (science is subjective, based on dissent, everybody
  has a right to be right, against Popper's demarcation): each slogan with its
  place in his 2013 papers and his 2009 talk, a paraphrase of his case against
  Popper, and where it sits uneasily with itself (2009 against 2013 on
  refutation), with facts the 2013 paper states that this repository does not
  adopt, and with the method of this repository. Supports the README's In
  memoriam section.
- **[`velocity_draft.md`](velocity_draft.md)**. A summary of Oziewicz's unpublished draft
  *Why Einstein's addition of velocities is non-associative?* (22 November 2004,
  `velocity.pdf`, not committed and not known to be public): its argument section by
  section, 98 exact checks of it and of the public revision of March 2007 (one side remark
  in (9.6) fails), where its claims stand, and what the revision dropped and added. Its
  ternary velocity is not the boost-link of 2005 and 2007. Companion script `src/verify_velocity_draft.py`.
- **[`poirier_reddiger.md`](poirier_reddiger.md)** (prefix PR). Poirier (2012) and Reddiger and
  Poirier (2025) read in Oziewicz's terms: a dictionary, the Born weight as a measure on the leaf
  space of a congruence (PR1, no metric), what "Poirier's $`C`$ is a coordinate on Keres's
  $`z`$-space" does and does not mean (PR2), Reddiger and Poirier's rotating example as a leaf
  space and a Born measure without a time function (PR3), and the centre of a clock against the
  Born mean (PR4). Kiehn is deferred. Companion script `src/verify_poirier_reddiger.py`.
- **[`matolcsi_spacetime.md`](matolcsi_spacetime.md)** (prefix MT). A reading of chapter II
  (special relativistic spacetime models) of T. Matolcsi, *Spacetime Without Reference
  Frames* (1993), the book Oziewicz cited for the reference-frame-free method. Its relative
  velocity is the binary velocity of step 1 (MT1); it has the non-reciprocity and the boost
  that carries one mutual velocity to minus the other (MT2), the Thomas-Wigner rotation
  without the name, as the non-transitivity of "physically equal" vectors (MT3), and an
  addition formula that is composition in the pair groupoid (MT4). Its regular observer is
  `α ∧ dα = 0` (MT6). Where Matolcsi and Oziewicz part is the status of the boost: a
  convention with a price, or a false axiom. §8 adds the second edition (2018, CC BY 4.0)
  and Matolcsi and Gohér (2001): the velocity is the *standard* one, tied to a
  synchronization (MT8); the Thomas rotation is named (MT9); the addition formula changes
  form, and two displays of the second edition are misprints (MT8, MT10). §9: Oziewicz's clock form
  is a synchronization, his reciprocity of clocks is Einstein's (MT11), and a shared clock
  is his Galilean algebra inside Minkowski spacetime (MT12). 55 exact checks;
  the first edition is not committed.
  Companion script `src/verify_matolcsi.py`.
- **[`grassmann_to_clifford.md`](grassmann_to_clifford.md)**. A summary of Oziewicz's
  "From Grassmann to Clifford" (1986), every formula restated and keyed to the paper's
  equation numbers: the pair of Grassmann algebras of multivectors and multiforms as
  primary, exterior multiplication and its transpose as fermion operators with no metric,
  and the Clifford product on the same space from `γ_v = e_v + i_{φv}` for a linear map `φ`
  from vectors to covectors, not necessarily symmetric. Compared with three later texts.
  His own sequel (1997) constructs the product that 1986 postulates and concedes that the
  antisymmetric part `ω` of `φ` labels isomorphic algebras; its Conjecture 8.2 on the
  minimum polynomial of `γ^μ ⊗ γ_μ` holds in every dimension (§12.5). Jadczyk (2021) proves
  the construction and shows `ω` is a gauge; one sign in his eq. (68) is wrong under his
  own conventions (§10.4). Sobczyk's globally dual null vectors are the 1986 dual pair, his
  locally dual ones the 1986 construction for one `φ` (§11). Conclusion (§13): what is
  given without a choice is the evaluation of covectors on vectors; a metric is the choice
  of a subspace of the doubled space. 90 exact checks; none of the papers is committed.
  Companion script `src/verify_grassmann_clifford.py`.
- **[`magnetismo.md`](magnetismo.md)** (prefix MG). A summary of Oziewicz's unpublished lecture notes
  *Magnetismo e Electricidad* (UNAM FES Cuautitlán, 2014–2020; last version 18 July 2020, not
  committed), the source of his observer operators: a body with its clock carries a derivation
  `D` (simultaneity) and an algebra map `M` (places), `D + M = id = U²` for the unipotent
  `U = ev + cr` (MG1). Two definitions exchange places and simultaneity (MG2); the private
  differential exists exactly when the simultaneity ideal is a differential ideal, that is when
  the clock does not rotate (MG3, the algebraic Frobenius theorem); with a rotating clock the
  magnetic Gauss law gains `−Ω ∧ E` and Faraday's law the acceleration term (MG4); the metric
  intertwines vector and form operators only for `g(L, L) = 1` (MG5). MG1, MG2, MG5 are
  `F`-linear (MG1 checked over any commutative ring); MG3, MG4 need `d`. The idempotent
  `(1 + U)/2`, not in the notes, needs no metric (GB3) and is step 5's `e_X`. 36 exact checks.
  Companion script `src/verify_magnetismo.py`.
- **[`cartan_calculus_in_sympy.md`](cartan_calculus_in_sympy.md)** (prefix CT). A tutorial on
  the methods the `verify_*.py` scripts use for the exterior algebra and Cartan's calculus:
  a form as a dictionary keyed by sorted tuples or bitmasks, the signs of the wedge product,
  the interior product and `d` as parities of index-pair counts, the Lie derivative by
  Cartan's formula, pointwise operators as `2^n × 2^n` matrices (evaluation is the transpose
  of creation; the CAR), the Clifford product on the same space, and how a check is made
  exact (generic coefficients, rational spot checks, `α(X) = 1` exactly or modulo an ideal,
  unknown coefficients, pullback). Conventions, pitfalls and a map of which script uses
  what, and why the scripts do not use an existing library (GAlgebra, SageMath, CLIFFORD,
  Maple DifferentialGeometry, FriCAS, Lean/Mathlib). 42 exact checks. Companion script
  `src/verify_cartan_tutorial.py`; cross-check with Maple's DifferentialGeometry in
  `src/verify_cartan_dg.mpl` (58 checks) and `src/compare_cartan_dg.py`; cross-check of the
  Clifford construction with SageMath in `src/verify_clifford_sage.sage` (26 checks) and
  `src/compare_clifford_sage.py`; the observer identities in ranks 2 to 8 and over
  Z, GF(3), GF(2) in `src/verify_observers_sage.sage` (204 checks).
- **[`lie_acceleration.md`](lie_acceleration.md)** (prefix LA). Oziewicz's proposal, in
  §1.8 of the long version of *Many-body mass-centre* and in letters of 2015 to 2020, to
  define the acceleration of one body relative to another as the Lie derivative
  $`L_X v_{XY}`$ of their binary velocity, set against Matolcsi's relative acceleration and
  the unfinished question of 2017: Lie or covariant derivative? The two differ by a
  convective term, $`\nabla_U v = L_X v + \nabla_v U`$; for an inertial reference the Lie
  acceleration is the local derivative $`\partial_t v`$, the upper convected derivative of
  the velocity field, so it depends on the congruence and not only on the world line. Its
  time-like part is the reference's own acceleration; mutual accelerations fail to be
  reciprocal by the variation of $`\gamma`$; accelerations alone have no composition law
  and compose only with the velocities, twisted by their bracket; the 2003 acceleration of
  an observer projector (Cruz Guzmán and Oziewicz) is the same bracket in the body's rest
  space. Ends with a hypothesis: the congruence is part of the physical state.
  Lean (`lean/Oziewicz/Acceleration.lean`) and SymPy (`src/verify_lie_acceleration.py`).
- **[`fricas_package_spec.md`](fricas_package_spec.md)** (prefix FS; paused 3 December 2026,
  see its status). A specification for a
  FriCAS/Spad package for Oziewicz's operator calculus in abstract form, with no basis and no
  dimension: Grassmann algebras of forms and multivectors, the operators cr and ev, observers
  as idempotents, Clifford algebras of an arbitrary bilinear form, Cartan's calculus, and the
  solving of simple equations. Based on a review of the project's checks and of the
  translations of *Calculus without Infinitesimals* and *Magnetismo*. Its key observation,
  tested in FriCAS 1.4.0 (`src/verify_free_clifford.input`, 19 tests): identities proved in
  the Clifford algebra of a free module with a symbolic bilinear form hold in every rank, so
  MG1 and OI1, OI3 hold in every rank. Requirements, proposed domains, a test corpus with
  source references, milestones, a wish list and open questions. §10 takes the design of
  [fricas-symbolic](https://github.com/billpage/fricas-symbolic) (axiom groups, a ladder of
  free-algebra normalisers, evaluation by the universal property, Lean mirrors) as the model
  for a layer shared with that project, uses FriCAS and Lean side by side, and proves MG1, the
  Galois relation and OI1 for every module in Lean 4 with Mathlib
  (`lean/Oziewicz/Observers.lean`).
- **[`fricas_package_review.md`](fricas_package_review.md)**. A review of the spec from the
  FriCAS side (2 December 2026, a separate conversation, unchanged): symbolic pairings, a
  generator type, forms and multivectors as two modules of one algebra, no relation-group
  parameter, a faithfulness bound at rank $`\max(k, l)`$, and Clifford generators as defined
  elements $`\gamma_v = e_v + i_{\phi v}`$.
- **[`fricas_package_review_response.md`](fricas_package_review_response.md)**. The response:
  accepts the foundation; forms need even generators (a graded-commutative algebra of named
  forms with antiderivations); definitions are substitutions; Cartan's operators without
  functions form the enveloping algebra of a Lie superalgebra; rank-one maps are
  $`\mathrm{cr}_x \mathrm{ev}_\xi`$ for commutators but not products (Lean,
  `lean/Oziewicz/RankOne.lean`).
- **[`degroot_suttorp.md`](degroot_suttorp.md)** (prefix DS). Chapter IV, §3 of de Groot and
  Suttorp, *Foundations of Electrodynamics* (1972), the book Oziewicz and Bill Page read in
  2019, set against the questions of their letters. Its centre of energy is the centre of the
  clock $`g(p, \cdot)`$, Pryce's (d) (DS1); for a free body a constant clock moves its centre
  along $`p`$, so $`p = m u`$ (119) is a theorem and (120) a definition, the reverse of
  Oziewicz's proposal of November 2019 (DS2); the Mathisson–Pirani clock turns with the body
  and gives $`p = m u - c^{-2} a \cdot s`$ and free helices whose radii fill Møller's disk
  (DS3); with fields (122)-(124) (DS4); $`L_u P = 0`$ is $`\iota_u dP = 0`$, not $`dP = 0`$
  (DS5); $`u \wedge p`$ is a torque, not a spin (DS6); the sign of $`\det g`$ is invariant,
  its value is units (DS7); the split of $`dP`$ is MG1 (DS8); the book's conservation laws
  come from the balance law (158) of a tensor, those of an action form $`\theta`$ from
  $`X(\theta Z) = (L_Z \theta)(X) + d\theta(X, Z)`$, which covers (112) and the
  non-relativistic Hamiltonian but not interacting relativistic particles (DS9). 41 exact
  checks and six Lean theorems; the book is not committed. Companion script `src/verify_degroot.py`, Lean
  `lean/Oziewicz/DeGroot.lean`.
- **[`cartan_mechanics.md`](cartan_mechanics.md)** (prefix CM). A tutorial on Cartan's form of
  mechanics: the equation of motion $`\iota_X d\theta = 0`$ for an action form $`\theta`$, where
  $`d\theta`$ fixes the direction of the motion and a clock $`\alpha(X) = 1`$ its parameter; six
  examples (Hamilton, Lagrange, the oscillator and pendulum with the Poincaré–Cartan integral
  invariant, Noether, a free relativistic body with $`\theta = -mc^2 \alpha`$, dust with Euler
  and Kelvin); a reading of Scotti (2016), whose action equation is the barotropic case of
  $`\iota_X d\theta = 0`$; what discrete exterior calculus (Desbrun, Hirani, Leok and Marsden
  2005) keeps exactly on a mesh ($`d`$, Stokes, circulations; not contraction or the wedge
  product) and how a variational integrator keeps the integral invariant step by step; and four
  questions on a body's clock (CM-SP1 to CM-SP4). Cartan's formula, $`d \circ d = 0`$, the
  identity $`L_X d\theta = d(\iota_X d\theta)`$ behind Kelvin's theorem and the step of CM-SP1
  are proved in Lean (`lean/Oziewicz/CartanMechanics.lean`); 45 exact checks
  (`src/verify_cartan_mechanics.py`), a numerical figure (`src/cartan_integral_invariant.py`)
  and a numerical comparison of Verlet and RK4 (`src/cartan_discrete_numerics.py`).
- **[`souriau.md`](souriau.md)** (prefix SO). A reading of Souriau's *Structure of Dynamical
  Systems* (1970; English 1997). Mechanics starts from the closed Lagrange 2-form, whose kernel
  is the motion; the action form is only a local primitive (SO1). His characteristic foliation
  holds for derivations of any commutative algebra (SO2, Lean). His relativistic barycentre is the
  CS1 centre of the clock $`g(P, \cdot)`$, Pryce's (d) (SO3). With a time for each particle,
  $`d\sigma = 0`$ forbids interaction, which bears on how Oziewicz's bodies, each with its own
  clock, can interact (SO4, SO-SP2). The scalar product in his Lagrange form is a Legendre map,
  which MF7's unit surface supplies without a metric; a clock not tied to its process gives no
  dynamics (SO5, SO-SP4). 14 exact checks (`src/verify_souriau.py`) and four Lean theorems
  (`lean/Oziewicz/Souriau.lean`).
- **[`isometry_trivector.md`](isometry_trivector.md)** (prefix IT). A summary of the unpublished
  draft *Isometry from Trivector* by Oziewicz and Bill Page (last version 7 January 2010, not
  committed) and its correspondence of 2009–2010. The ansatz $`L = \mathrm{id} - \sum_i X_i \otimes \alpha^i`$
  with $`\alpha = 2(G + c)^{-1} gX`$ is an isometry for any module over any commutative ring (IT1,
  Lean); on the span it is minus the Cayley transform of the skew matrix $`c`$ (IT3), and it is
  Wall's parametrization in coordinates, with $`c`$ the skew part of the Wall form (IT6). The
  draft's formulas check, with four misprints in its determinants (IT7) and one sign convention in
  (41) (IT8). Its open jobs are answered: the trivector isometry is a reflection in $`v`$ times the
  bivector isometry of $`i_{gv} t`$ with $`c = v^2`$, minimal polynomial
  $`(L - 1)(L + 1)(L^2 - 2\gamma_t L + 1)`$, always improper (IT9, IT10); and a product of
  reflections in $`X_1, \dots, X_n`$ is the isometry from $`X_1 \wedge \dots \wedge X_n`$ with
  $`c_{ij} = X_i \cdot X_j`$ for $`i < j`$ (IT12). The link problem $`LV = W'`$ fixes one column of
  $`c`$ and leaves $`(n - 1)(n - 2)/2`$ entries free: one link per plane through $`V - W'`$ for a
  bivector (Oziewicz's boost-links), a one-parameter family of improper links for a trivector, the
  binary boost times a reflection of the rest space (IT13). 397 exact checks (SageMath, two scripts)
  and nine Lean theorems. Companion files `src/verify_isometry_trivector.sage`,
  `src/verify_isometry_link.sage`, `lean/Oziewicz/IsometryMultivector.lean`.
- **[`exponential_endomorphism.md`](exponential_endomorphism.md)** (prefix EE). Cisło, Oziewicz and
  Page, "Exponential of endomorphism with minimal polynomial" (begun 2014, published 2023 as
  Chapter 5 of the Oziewicz memorial volume, [doi:10.1142/9789811271151_0005](https://doi.org/10.1142/9789811271151_0005)),
  read from its last LaTeX source with its history from the correspondence. The Main Result is
  Lagrange interpolation of $`e^x`$ at the roots and the multiple-root formulas its Hermite case
  (EE1). The formulas check, with three sign misprints, in (28), in $`g_0`$ of (79), and in
  (94)–(95) and (97), where $`(b \wedge b)^2 = +4 \det(b \circ g)`$ (EE3, EE5, EE9); Corollary 2.1
  needs $`\deg m_X = \mathrm{rank}\, E`$ and Observation 2.1 fails for roots that differ by
  $`2\pi i k`$, for example a rotation by $`\pi`$ (EE2, EE4). Extensions: the rescaled
  endomorphisms are $`\sinh X`$, which answers Problems 6.2 and 6.3 (EE6); quadratic relations
  exist exactly when the roots are symmetric, as they are for every isometry generator, and they
  are the equations of the $`\lfloor n/2 \rfloor`$-dimensional group of isometries that are
  polynomials in $`X`$, not of $`\exp(tX)`$ (EE7, EE8: Oziewicz's question of June 2016); the four
  minimal polynomials of Lorentz generators in dimension 4 (EE10); the second Lorentz factor of
  (98) is right for the bivector of $`\sinh X`$ (EE11); Oziewicz and Lounesto on confluent limits
  were both right (EE12). The 2014 FriCAS script behind the paper is rerun (§9a): its limits give
  the corrected (79). 109 exact checks (SymPy), 24 FriCAS-against-SymPy comparisons, 18 recorded
  FriCAS tests and twelve Lean theorems. Companion files `src/verify_exponential_endomorphism.py`,
  `src/verify_exponential_endomorphism.input`, `src/sandbox_exp_of_end.input`,
  `src/compare_fricas_exponential.py`, `lean/Oziewicz/ExponentialEndomorphism.lean`.
