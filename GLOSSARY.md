# Glossary

Terms used in the notes of [`analysis/`](analysis) and
[`supplement/`](supplement), with what each means *here*. A word is listed if it
is used in more than one note, if it has more than one sense (Oziewicz's usage
often differs from the textbook's), or if it is borrowed from outside the
subject. Each entry says what the word denotes, where it is **defined**, and
what not to **confuse** it with. Where an entry and a note disagree, the note
is right.

**Where is a word used?** `PYTHONPATH=src python3 -m ozlib.where_used WORD`.
**Where is a theorem or open item?** [`analysis/INDEX.md`](analysis/INDEX.md).

### Based lift

The link `g_XY = L_{Z->Y} L_{Z->X}^-1` built from boosts out of one body `Z`. It
carries `X` to `Y` and composes exactly, and it is not a pure boost and depends on
`Z`. **Defined:**
[`ternary_mass_centre.md`](analysis/ternary_mass_centre.md#6-the-no-go-theorem),
Proposition TV7. **Not to confuse with** the binary boost, which does not compose,
or the ternary boost at `Z`, which does not either.

### Binary velocity

Oziewicz's `v_XY = Y/gamma_XY - X`: the velocity of body `Y` in the rest space of
body `X`. It is the standard covariant relative velocity. **Defined:** long
version of *Many-body mass-centre* (1.4.7), (1.7.14); read in
[`mass_centre.md`](analysis/mass_centre.md#3-the-binary-velocity) Proposition
MC1. **Not to confuse with** Einstein's velocity, which is referred to one
fixed rest space and composes non-associatively; Oziewicz calls that one
*ternary*.

### Body (material body)

A time-like vector (derivation) `X` with `g(X, X) = det g = -c^2`, that is `c`
times a 4-velocity. In Oziewicz's later usage (emails of November 2018) also the
energy-momentum one-form `P` of the body. **Defined:**
[`mass_centre.md`](analysis/mass_centre.md#2-dictionary), Definition MC0. **Not
to confuse with** a point particle: Oziewicz's body is a congruence, a whole
position space.

### Basic algebra

The forms `beta` of a body `X` with `ev_X beta = 0 = ev_X d beta`: the de Rham algebra
of the quotient by the worldlines. **Defined:**
[`metric_free_body.md`](analysis/metric_free_body.md#8-position-space), Proposition MF9.
**Not to confuse with** `ker ev_X`, which is larger and is not stable under `d`.

### Clock

A one-form `alpha` with `alpha X = 1`. Oziewicz's Definition 1.4.1 leaves it free;
the metric clock `gX / det g` of (1.6.6) vanishes on the rest space of `X`, so it fixes
the body's simultaneity. As a form it is a connection on the worldlines, not a time.
**Defined:** [`mass_centre.md`](analysis/mass_centre.md#2-dictionary);
[`metric_free_body.md`](analysis/metric_free_body.md#9-the-clock-is-a-connection),
Proposition MF10. **Not to confuse with** proper time along a worldline, or with a time
function, which exists only where `alpha ∧ d alpha = 0` (MF11).

### Corner (Peirce corner)

For idempotents `e`, `f` of an algebra `A`, the subspace `f A e`. Corners compose by
the product of `A`, `(g A f)(f A e) ⊂ g A e`, so the idempotents and their corners form a
category. **Defined:**
[`observer_idempotents.md`](analysis/observer_idempotents.md#6-the-orientation-groupoid-in-the-algebra)
Proposition OI4. **Not to confuse with** the ideal `A e`. For observer idempotents the
corner is 1-dimensional in `End(V)` and 4-dimensional (the quaternions) in `Cl(V, -g)`.

### Eagle

The third observer `E` or `P` of a ternary velocity, from the eagle watching the
street and the bus in *Concepts of relative velocity* §2. In Oziewicz's phrase, a
"preferred exterior-observer". **Defined:**
[`bodies_first.md`](supplement/bodies_first.md#3-binary-and-ternary-velocity).
**Not to confuse with** an exterior body as such: what matters is whether the eagle
lies in the plane of the two bodies, and the mass centre of a pair does
([`ternary_mass_centre.md`](analysis/ternary_mass_centre.md#3-two-bodies-the-eagle-lies-in-the-plane)).

### Fock space

In [`grassmann_to_clifford.md`](supplement/grassmann_to_clifford.md), an
algebraic structure: a vector space with a vacuum `1`, creators `e_x` for `x`
in `L` and annihilators `i_alpha` for `alpha` in the dual `L*`, with
`i_alpha 1 = 0`, the anticommutation relations `{i_alpha, e_x} = alpha(x)`, and
the space spanned by what the creators make from `1`. It is the Grassmann
algebra of `L`, of dimension `2^n`. **Defined:**
[`grassmann_to_clifford.md`](supplement/grassmann_to_clifford.md#5-fermion-creation-and-annihilation-operators-pp-249250),
§5, after eq. (16). **Not to confuse with** the Fock space of quantum
mechanics: there creators and annihilators are labelled by one Hilbert space
and their anticommutator is its inner product, here they are labelled by a
space and its dual and the anticommutator is the pairing. No states or
probabilities are implied.

### Groupoid gamma (Minkowski factor)

`gamma_XY = (gX)Y / det g`. Numerically the Lorentz factor of the relative
motion of `X` and `Y`. **Defined:**
[`mass_centre.md`](analysis/mass_centre.md#2-dictionary). **Not to confuse
with** a different quantity: Oziewicz's Warning 1.6.4 says it is conceptually
distinct from the Lorentz factor; as a number it is the same.

### Lorentz-group-free boost (`b_u`)

Oziewicz's map of 2004: `b_u P = gamma_u (u + P)` when `P.u = 0`, and `b_u P = P`
otherwise. It acts on bodies and is not an isometry. **Defined:**
[`velocity_draft.md`](supplement/velocity_draft.md#2-the-argument-section-by-section), §6
of the draft. **Not to confuse with** the binary boost `L_{A∧gamma v_AB}`, which is an
isometry; the claim that a binary velocity cannot parameterize an isometry is true of
`b_u` only.

### Mass centre (centre of inertia)

Two senses. (1) Oziewicz's `Z` of Definition 2.1.3: a body, the direction of the
total 4-momentum, i.e. the centre-of-momentum frame. (2) Pryce's and Møller's:
a worldline, the energy-weighted mean position, which depends on the clock used. The
clock of `Z` picks out a covariant one, Pryce's (d), Møller's centre of gravity.
**Defined:** [`mass_centre.md`](analysis/mass_centre.md#4-the-mass-centre-is-the-centre-of-momentum-frame)
Theorem MC3 for (1), Proposition MC7 and
[`clock_centre.md`](analysis/clock_centre.md#3-each-clock-has-its-own-centre) for (2).
**Not to confuse** the two: the construction of the paper concerns (1).

### Natural operator

An operation on fields that needs no choice of coordinates: it commutes with pull-back by
every local diffeomorphism, so it is a natural transformation between functors from
manifolds to bundles (Kolář, Michor and Slovák 1993). On forms the natural operations are
exactly those built from linear combinations, `^` and `d` (Palais 1959; Navarro and
Sancho). **Used:** [`grammar_of_a_body.md`](analysis/grammar_of_a_body.md#1-the-method-grammar-is-invariance)
Theorem GB1, as the method of step 6. **Not to confuse with** "natural" in Oziewicz's
*Magnetismo*, where natural forms are those of space-time before any body splits them.

### Observer idempotent

The idempotent that represents a body. In `End(V)` it is the rank-one projector
`X ⊗ clock_X` (MC6); in the spacetime algebra `Cl(V, -g)` it is `e_X = (1 + X)/2`. Both
split vectors into time and rest space, but products of the first carry only `gamma`,
and products of the second carry the boost and the Thomas-Wigner rotation. **Defined:**
[`mass_centre.md`](analysis/mass_centre.md#7-the-mass-centre-as-an-idempotent) Theorem
MC6;
[`observer_idempotents.md`](analysis/observer_idempotents.md#2-setting) Definition
OI0. Without a metric, `e = (1 + ev_X + cr_alpha)/2` acting on forms
([`grammar_of_a_body.md`](analysis/grammar_of_a_body.md#3-the-third-observer-needs-no-metric)
GB3). **Not to confuse with** the idempotent `(1 + B)/2` of a unit boost bivector `B`,
which every observer moving in the plane of `B` shares.

### Orientation groupoid

The groupoid whose objects are bodies and whose arrows from `X` to `Y` are the Lorentz
transformations `Λ` with `ΛX = Y`: a velocity together with a relative orientation of the
two rest frames. The arrows from `X` to itself are the rotations of its rest space.
Equivalently: the action groupoid of the Lorentz group on velocity space, the gauge
groupoid of `G -> H`, or the oriented orthonormal frame groupoid of the tangent bundle of
velocity space (Mackenzie 2005, Ex. 1.1.9, 1.1.15, 1.1.12). Forgetting the rotations (the
anchor) gives the pair groupoid. A loop of boosts returns a rotation, the Thomas-Wigner
rotation, which is the holonomy of velocity space. **Defined:**
[`observer_idempotents.md`](analysis/observer_idempotents.md#61-what-the-orientation-groupoid-is)
§6.1; asked for in
[`ternary_mass_centre.md`](analysis/ternary_mass_centre.md#11-open-items) TV-SP1.
**Not to confuse with** the pair groupoid, which has one arrow per pair and in which every
loop is the identity.

### Pair groupoid

The groupoid with exactly one arrow from each body to each other body. Oziewicz's
relativity groupoid is one, with the binary velocity as the arrow; composition is forced
and associativity automatic. **Defined:** Oziewicz 2007, §§2-3;
[`mass_centre.md`](analysis/mass_centre.md#3-the-binary-velocity) Proposition MC2.
**Not to confuse with** the orientation groupoid, which keeps the rotation of rest frames.

### Pfaff sequence (Pfaff class)

For a 1-form `alpha`, the sequence `alpha, d alpha, alpha ^ d alpha, d alpha ^ d alpha, ...`; the
number of its non-vanishing terms is the Pfaff class (Kiehn's Pfaff topological
dimension). For a clock: class at most 2 means a time function exists. **Used:**
[`grammar_of_a_body.md`](analysis/grammar_of_a_body.md#4-the-pfaff-sequence-of-one-body)
Proposition GB4. **Not to confuse with** the class of the Pfaffian equation `alpha = 0`,
which does not change when `alpha` is rescaled; the class of the form can.

### Position space

The space of places of one body `X`: the quotient "spacetime / `X`", or
algebraically the scalars `f` with `Xf = 0` and the basic forms, `ev_X beta = 0 =
ev_X d beta`. In Oziewicz's reading it belongs to the body, and there is no position
space without one. Needs no metric and no clock. **Defined:** *Many-body mass-centre*
§1.1, §3.1; *Concepts of relative velocity* §5; read in
[`bodies_first.md`](supplement/bodies_first.md#1-oziewiczs-reading-the-body-is-primitive);
corrected in
[`metric_free_body.md`](analysis/metric_free_body.md#8-position-space), Proposition MF9.
**Not to confuse with** a hypersurface of simultaneous events, which needs a clock and
is a set of events, not of places; or with `ker ev_X` over all of `F`, which contains
`t`; or with the factor algebra (3.1.18), which is the algebra of an instant.

### Pure boost

A Lorentz transformation that moves only one time-like 2-plane, as a boost, and is the identity
on its orthogonal complement: eigenvalues `1, 1, e^a, e^-a`. In the textbook sense a boost is
"pure" *relative to a frame*: it carries the frame's time axis within such a plane, with no
rotation of axes. A pure boost is pure relative to the observers on its axis and to no others.
**Defined:** [`composite_boosts.md`](analysis/composite_boosts.md#4-two-boosts-make-a-boost),
Theorem CB2, where the composite of two boosts is shown to be one. **Not to confuse with** the
polar factor `L_ZX` of a composite relative to the observer `X` (OI3 (5)), which is pure relative
to `X` but is not the composite.

### Reciprocity of clocks

`Gamma_XY = Gamma_YX`, Oziewicz's symmetry of the gamma factor, (1.4.13) and Postulate
1.6.3. For spanning bodies it is equivalent to a symmetric bilinear form with
`alpha_i = b(X_i, .)`. **Defined:**
[`metric_free_body.md`](analysis/metric_free_body.md#6-reciprocity-of-clocks-is-the-metric),
Theorem MF4. **Not to confuse with** reciprocity of velocities, below, which Oziewicz
rejects.

### Reciprocity

Einstein's assumption that if `B` moves with velocity `v` relative to `A`,
then `A` moves with `-v` relative to `B`. Oziewicz's binary velocities are not
reciprocal as vectors, because `v_AB` and `v_BA` lie in different rest spaces;
they are reciprocal after the boost carries one rest space to the other.
**Defined:** [`mass_centre.md`](analysis/mass_centre.md#3-the-binary-velocity)
Proposition MC1, part 3; its role in the "astonishing conflict" in
[`bodies_first.md`](supplement/bodies_first.md#6-the-astonishing-conflict).
**Not to confuse with** the reciprocity of a ternary velocity for one fixed
observer, (2.3) of *Ternary relative velocity*, which holds as vectors.

### Unit-process surface

The surface `H = {L = 1}` of unit processes in `der F` at a point. Its tangent plane at
`X` is the clock with no first-order clock effect. It is a central quadric exactly when
clocks are reciprocal. **Defined:**
[`metric_free_body.md`](analysis/metric_free_body.md#7-the-surface-of-unit-processes),
Proposition MF7. **Not to confuse with** a hypersurface of events; it lies in the
space of vectors at one point. It is the indicatrix of Finsler geometry.

### Split (projection, `Pi_X`)

The decomposition of a vector into a part along a body `X` and a part in its
rest space, `Y = gamma_XY X + Pi_X Y`. **Defined:**
[`mass_centre.md`](analysis/mass_centre.md#2-dictionary).

### Ternary velocity

The velocity `w(E, S, B)` of a body `B` relative to `S` as observed by a third
body `E`: the solution of `L_{E∧w} S = B` with `E.w = 0` (*Concepts of relative
velocity* §3), the boost-link. His 2004 draft used the name for another object, the
binary velocity carried to the rest space of `E`; the two agree only in the plane
([`ternary_mass_centre.md`](analysis/ternary_mass_centre.md#5-how-far-the-ternary-falls-below-the-binary),
Proposition TV10). It equals the binary velocity when `E` lies in the plane of `S`
and `B`, and differs from it by a Thomas-Wigner rotation otherwise.
**Defined:** [`bodies_first.md`](supplement/bodies_first.md#3-binary-and-ternary-velocity),
Propositions RV2 and RV3. **Not to confuse with** the binary velocity, which
needs no third body. At the mass centre of a pair it is the fraction in (2.2.10)
([`ternary_mass_centre.md`](analysis/ternary_mass_centre.md#3-two-bodies-the-eagle-lies-in-the-plane),
Theorem TV2).

### Thomas-Wigner rotation

The rotation left by boosts that do not close: the product of the boosts round a
triangle of bodies, or the difference between a ternary and a binary boost. It equals
the area of the triangle in velocity space, and it is the physical content of the
non-associativity of Einstein addition. **Defined:**
[`bodies_first.md`](supplement/bodies_first.md#3-binary-and-ternary-velocity)
Proposition RV3;
[`ternary_mass_centre.md`](analysis/ternary_mass_centre.md#6-the-no-go-theorem)
Theorem TV6; as a product of observer idempotents,
[`observer_idempotents.md`](analysis/observer_idempotents.md#5-three-bodies-the-loop-is-the-wigner-rotation)
Theorem OI3. The angle depends on the observer: for the composite of two boosts it is
zero for observers on the composite's axis and tends to `pi` far from it,
[`composite_boosts.md`](analysis/composite_boosts.md#6-what-an-observer-sees) Proposition CB4. Three boosts among four linearly independent bodies
compose to a screw, and then every observer sees at least its angle `beta`,
[`composite_boosts.md`](analysis/composite_boosts.md#8-three-boosts-and-more) Proposition CB6.
**Not to confuse with** a failure of associativity of the groupoid, which
is automatic and carries no orientation.
