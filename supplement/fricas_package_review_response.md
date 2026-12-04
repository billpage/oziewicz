# Response to the FriCAS-side review of the operator-calculus package specification

> The review's foundation (a free evaluation algebra with symbolic pairings, its own generator
> type, `eval` with two maps, Boolean equality) is accepted, and its faithfulness sketch is
> correct with a shorter proof. Three of its claims do not fit what Oziewicz's Grassmann and
> Cartan calculus needs: forms require even generators, so they form a graded-commutative
> algebra of named forms with $`\iota_X`$ an antiderivation, not a module of the operator
> algebra; definitions among generators are substitutions, not coefficient maps; and the
> proposed first Cartan milestone does not close with $`\mathrm{cr}_\xi`$, while without it it
> is the enveloping algebra of the Lie superalgebra $`(\mathfrak L \otimes K[\varepsilon]) \rtimes K\,\partial_\varepsilon`$.
> Rank-one maps $`x \otimes \xi`$ are $`\mathrm{cr}_x \mathrm{ev}_\xi`$ for commutators but not for
> products (checked in Lean). Step 1 is accepted with three amendments.

**Status.** Written on 3 December 2026 by Claude at Bill Page's request. It answers
[`fricas_package_review.md`](fricas_package_review.md) (abbreviated *the review*; S*n* its
suggestions) on [`fricas_package_spec.md`](fricas_package_spec.md) (*the spec*; FS-R*n*,
FS-T1, FS-Q1, T*n*, M*n* as there). The reasoning below is mathematical and checks the review
against the texts; it adds one recorded Lean result (§4) and no FriCAS runs. On 3 December Bill Page
also asked whether a FriCAS package is still the right approach, given Lean and AI-assisted
reasoning. He decided the same day to pause the package (§7); this response does not depend on that.

Notation: $`R`$ is the commutative ring of scalars, $`K`$ a field, $`V`$ a module of vectors
and $`V^*`$ its dual; $`\xi, \eta`$ are covectors, $`x, y, X, Y`$ vectors; $`\mathrm{cr}_\xi`$ is
left multiplication by $`\xi`$ on forms and $`\mathrm{ev}_x = \iota_x`$ the contraction, first
slot; $`|\omega|`$ is the degree of a form $`\omega`$.

## 1. Summary

| Suggestion | Verdict | Section |
|---|---|---|
| S1 symbolic pairings, `FreeClifford(R)` | accepted; definitions among generators are not coefficient maps | 2, 3.2 |
| S2 a generator type | accepted; "all generators odd" rejected for forms | 2, 3.1 |
| S3 forms and multivectors as two modules | accepted for the operator algebra; named forms need an algebra, not a module | 3.1 |
| S4 no relation-group parameter; build here first | accepted (the order is Bill Page's decision); the Graded rung is not covered | 3.1 |
| S5 `eval` with two maps; no `DeRhamComplex` target | accepted | 2 |
| S6 no written form in the domain | accepted; withdraws the addition to FS-R4 | 2 |
| S7 Boolean `=` | accepted | 2 |
| S8 faithfulness at rank $`\max(k, l)`$ | accepted, shorter proof, one caveat | 5 |
| S9 scalars as a parameter | accepted | 2 |
| S10 scope; M4a and M4b | M4a amended; M4b needs another design | 3.3 |
| S11 a separate BSD repository | Bill Page's decision | 7 |
| S12 Clifford generators as defined elements | accepted | 2 |

## 2. Accepted

- **S1.** A pairing value $`\xi x`$ that the kinds of $`\xi`$ and $`x`$ do not force to zero is an
  indeterminate of $`R`$. That is the universal case: a concrete pairing is a specialisation of
  coefficients, and FS-T1 says it extends to the algebra. A function-valued domain parameter
  would identify types by closures, as the review's probe shows.
- **S2.** The probe in which `XDistributedPolynomial(Symbol, Polynomial Integer)` read the scalar
  `s` as a generator settles the need for a generator type with no coercion from `Symbol`.
- **S5, S7, S9.** `eval` sends atoms and generators; `DeRhamComplex` has no interior product and
  an operator on it is not an element of a FriCAS domain; `=` is fixed by `BasicType`; and the
  scalar ring is a parameter, `Polynomial Integer` by default.
- **S6.** Keeping the written form inside the domain would repeat the problem that led
  fricas-symbolic to two constructors (its decision 0001), and the `Unittest` strings already
  carry the printed form. The sentence added to FS-R4 on 2 December is withdrawn.
- **S12.** $`\gamma_v = e_v + i_{\phi v}`$ is Oziewicz (1986), eq. (23.2), so a Clifford generator
  is a defined element; the vacuum check against `CliffordAlgebra(3, K, P)`, which agrees with
  $`P`$ and fails with $`P^T`$, is the right kind of test.

## 3. Amendments

### 3.1 Forms need even generators

S2 states that "an even generator that commutes with everything is a scalar and belongs in
$`R`$". For forms this is false. A named 2-form $`F`$ commutes with every form but is not a
scalar, because $`\iota_X F \neq 0`$, and $`F \wedge F \neq 0`$ in rank 4 or more. The forms that
S3 itself names, $`F`$, $`\Omega`$, $`d\alpha`$, are of even degree, as are most of the
electromagnetic forms of *Magnetismo*.

So the named higher-degree forms of S3 cannot be a module of `FreeClifford` with relations only
among the $`\mathrm{ev}`$'s: they multiply among themselves. The proposal for step 2:

- **The algebra.** $`\Phi`$ is the free graded-commutative $`R`$-algebra on named forms
  $`\omega`$ of declared degree $`|\omega| \geq 1`$: $`\omega \wedge \eta = (-1)^{|\omega||\eta|}\, \eta \wedge \omega`$,
  and $`\omega \wedge \omega = 0`$ for odd $`|\omega|`$. This is the Graded rung of spec §10.4
  with even atoms; the $`\mathrm{cr}`$-only part of `FreeClifford`, which S4 says covers that
  rung, has odd generators only.
- **The contractions.** For a named vector $`X`$, $`\iota_X`$ is defined on generators and
  extended as an antiderivation,
  $`\iota_X(\varphi \wedge \psi) = \iota_X \varphi \wedge \psi + (-1)^{|\varphi|}\, \varphi \wedge \iota_X \psi`$.
  On a generator, $`\iota_X \omega`$ is a new named form $`\omega_X`$ of degree $`|\omega| - 1`$,
  with $`\omega_{XY} = -\omega_{YX}`$ (a canonical sorted name with a sign); at degree 0 it is
  the scalar atom $`\omega(X_1, \dots, X_k)`$, alternating in its arguments. For a named 1-form
  $`\xi`$ this is $`\xi_X = \xi X`$, the pairing atom of S1, and the construction reduces to
  $`\mathrm{cr}`$ and $`\mathrm{ev}`$.
- **Consistency.** $`\iota_X \iota_Y + \iota_Y \iota_X`$ is the anticommutator of two odd
  antiderivations, hence an even derivation, and an even derivation that vanishes on generators
  vanishes on $`\Phi`$. It vanishes on generators by the sign rule $`\omega_{XY} = -\omega_{YX}`$.
  So $`\iota_X \iota_Y = -\iota_Y \iota_X`$, and $`\iota_X^2 = 0`$, hold on all of $`\Phi`$
  without further relations.
- **The question in S3.** The review asks whether the module of named elements is free with no
  relations beyond the anticommutation of the $`\mathrm{ev}`$'s. It is not: $`\mathrm{ev}_{X_1} \cdots \mathrm{ev}_{X_k}\, \omega`$
  is a scalar times $`1`$, so every longer $`\mathrm{ev}`$-word on $`\omega`$ is zero. In
  $`\Phi`$ this is built in by degree.

Example: $`\iota_X(F \wedge F) = 2\, F_X \wedge F`$, with $`F_X`$ of degree 1, which no word in
named 1-forms produces.

Consequence for step 1: `GeneratorSymbol` should record a degree as well as the kind, so that
step 2 does not change the type.

### 3.2 Definitions are substitutions; relations are a quotient

S1 counts definitions such as $`\gamma = \alpha + f \beta`$ among "maps on coefficients". But
$`\gamma`$ is a generator, so the definition relates generators, and coefficient maps cannot
express it. It needs `substitute(w, γ, α + f·β)`, the universal property with the free model
as its own target (`eval` into `FreeClifford(R)`).

Relations among atoms that cannot be solved for one atom, such as the symmetry
$`g(X, Y) = g(Y, X)`$ when both atoms occur, or a determinant condition, need $`R`$ to be a
quotient: a polynomial ring with a Gröbner-reduced ideal of side conditions. `SideConditions`
(spec §5) therefore stays in step 1.

### 3.3 The Cartan milestones

**M4a as proposed does not close.** The review puts $`d`$, $`\iota_X`$, $`L_X`$ and
$`\mathrm{cr}_\xi`$ together, without functions. But $`d\,\mathrm{cr}_\xi + \mathrm{cr}_\xi\, d = \mathrm{cr}_{d\xi}`$,
multiplication by an even 2-form, so $`\mathrm{cr}_\xi`$ brings in §3.1.

**Without $`\mathrm{cr}_\xi`$ it is a Lie superalgebra.** Let $`\mathfrak L`$ be the free Lie
algebra on the named vector fields over $`K`$ (characteristic 0), $`\varepsilon`$ an odd
variable with $`\varepsilon^2 = 0`$, and

```math
\mathfrak g = (\mathfrak L \otimes K[\varepsilon]) \rtimes K\, \partial_\varepsilon ,
\qquad L_X = X \otimes 1, \quad \iota_X = X \otimes \varepsilon, \quad d = \partial_\varepsilon .
```

The brackets of $`\mathfrak g`$ are $`[X \otimes a, Y \otimes b] = [X, Y] \otimes ab`$ and
$`\partial_\varepsilon`$ acting on the second factor. They give exactly Cartan's relations:

```math
[\iota_X, \iota_Y] = 0, \quad [d, \iota_X] = L_X, \quad [L_X, \iota_Y] = \iota_{[X, Y]},
\quad [L_X, L_Y] = L_{[X, Y]}, \quad [d, L_X] = 0, \quad [d, d] = 0 ,
```

with graded commutators. Because $`\mathfrak g`$ is a Lie superalgebra by construction, the
Jacobi identities need no check, and its enveloping algebra has a Poincaré–Birkhoff–Witt basis:
ordered monomials in a basis of $`\mathfrak g`$, with odd elements to power at most 1. A basis
of $`\mathfrak L`$ is the Lyndon basis that FriCAS's `LiePolynomial` provides. That is a
decidable M4a covering T21–T23, with $`d^2 = \tfrac12 [d, d] = 0`$ and $`\iota_X^2 = 0`$ as
consequences.

**M4b needs another design.** With functions, $`d f \neq f\, d`$ as operators
($`d f - f d = \mathrm{cr}_{df}`$), so functions cannot be the central scalar ring of
`FreeClifford(R)`. M4b is the enveloping algebra of a Lie–Rinehart pair, the "later rung" of
spec §10.4. Divergence (T24) needs a volume form or a Batalin–Vilkovisky operator and lies
outside both.

## 4. What *Calculus* needs that the review does not reach

**Rank-one maps** $`x \otimes \xi`$ (the endomorphisms of *Calculus* ch. 10, including
$`\kappa = \tau \otimes T`$). On multivectors, $`\mathrm{cr}_x \mathrm{ev}_\xi`$ restricted to degree
1 is $`y \mapsto (\xi y)\, x`$. Its commutators are those of $`\mathfrak{gl}(V)`$, but its products
are not those of rank-one maps:

```math
[\mathrm{cr}_x \mathrm{ev}_\xi, \mathrm{cr}_y \mathrm{ev}_\eta] = (\xi y)\, \mathrm{cr}_x \mathrm{ev}_\eta - (\eta x)\, \mathrm{cr}_y \mathrm{ev}_\xi ,
\qquad
\mathrm{cr}_x \mathrm{ev}_\xi\, \mathrm{cr}_y \mathrm{ev}_\eta = (\xi y)\, \mathrm{cr}_x \mathrm{ev}_\eta - \mathrm{cr}_x \mathrm{cr}_y\, \mathrm{ev}_\xi \mathrm{ev}_\eta ,
```

where the two-body term vanishes only in degree 1. Both are proved in Lean for every module over
every commutative ring, [`lean/Oziewicz/RankOne.lean`](../lean/Oziewicz/RankOne.lean)
(`rank_one_comm`, `rank_one_mul`). Recorded result: `lean_build` of commit `b1a0690`, Lean
4.36.0 with Mathlib v4.36.0, 3 December 2026, log `20261203-114310-build-oziewicz`, status
`ok`; `#print axioms` (run `20261203-114320-oziewicz_axioms_rankone`) gives `propext`,
`Classical.choice` and `Quot.sound` for both. CI does not build Lean. So commutators of rank-one maps can be computed in `FreeClifford`, products cannot,
and the trace with $`\mathrm{tr}\, 1_V = N`$ does not exist in the rank-free algebra at all.
`RankOneAlgebra` (spec M3) stays a separate domain, and "FockOperators reduces to two `apply`
functions" (S3) does not cover it.

**Dimension-dependent operations** (the Hodge dual, volume forms, determinants of full rank)
depend on $`N`$ and belong with wish W7, not with step 1.

## 5. Faithfulness (S8)

The review's sketch is correct. A shorter proof: the named covectors and vectors span a
$`K`$-space $`W`$ of dimension $`k + l`$ with the pairing form, possibly degenerate. With
$`n = \max(k, l)`$, $`W`$ embeds isometrically in the hyperbolic space $`K^n \oplus (K^n)^*`$
(steps 1–2 of the sketch construct the embedding). Over a field, the Clifford algebra of a
subspace injects into that of the whole space (extend a basis and use Chevalley's basis), and
$`Cl(K^n \oplus (K^n)^*) \cong \mathrm{End}(\Lambda (K^n)^*)`$. So the free model acts faithfully
on forms of rank $`n`$.

Caveat: the sketch assumes the pairing atoms are independent indeterminates. With side
conditions (an $`\alpha X = 1`$, a symmetric $`g`$, an invertible $`s`$), a failure in the free
model gives a numerical counterexample only if the side conditions have a rational point
avoiding the denominators of step 1.

## 6. Step 1, amended

The review's step 1 (§4 there), with:

1. `GeneratorSymbol` records a degree as well as the kind (§3.1);
2. `substitute` for defined generators (§3.2);
3. `SideConditions` as a quotient of $`R`$ (§3.2).

## 7. Open, for Bill Page

- S4's order (build `FreeClifford` here, then factor out the shared layer) reverses FS-R15.
  This response agrees with the review, because the Graded rung with even atoms (§3.1) is
  part of what the shared layer must carry, and it is not yet designed.
- S11, a separate BSD repository. The review's reason holds whichever order is chosen.
- ~~Whether a FriCAS package is still the right approach~~ Decided (Bill Page, 3 December
  2026): paused here. Lean is the record for this project; the package may be built later as
  an extension of fricas-symbolic, with the spec, the review and this response as its
  requirements.

## References

- Z. Oziewicz, "From Grassmann to Clifford", in J. S. R. Chisholm and A. K. Common (eds.),
  *Clifford Algebras and Their Applications in Mathematical Physics*, NATO ASI Series C 183
  (Reidel, 1986), pp. 245–255, <https://doi.org/10.1007/978-94-009-4728-3_20>; read in [`grassmann_to_clifford.md`](grassmann_to_clifford.md).
- C. Chevalley, *The Algebraic Theory of Spinors* (Columbia University Press, 1954).
- G. S. Rinehart, "Differential forms on general commutative algebras", *Trans. Amer. Math.
  Soc.* 108 (1963) 195–222, <https://doi.org/10.1090/S0002-9947-1963-0154906-3>.
- V. G. Kac, "Lie superalgebras", *Advances in Mathematics* 26 (1977) 8–96,
  <https://doi.org/10.1016/0001-8708(77)90017-2> (Poincaré–Birkhoff–Witt for Lie superalgebras).
- C. Reutenauer, *Free Lie Algebras* (Oxford University Press, 1993) (Lyndon bases).
