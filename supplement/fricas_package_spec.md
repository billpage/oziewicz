# Specification: a coordinate-free operator calculus in FriCAS

> A specification for a FriCAS/Spad package that manipulates the expressions of Oziewicz's operator calculus (the Grassmann algebra of forms and multivectors, the creation and evaluation operators, his observers as idempotents, Clifford algebras of an arbitrary bilinear form, and Cartan's calculus) in abstract form, without a choice of basis and without fixing a dimension. It starts from a review of the project's verification work and of the English translations of *Calculus without Infinitesimals* and *Magnetismo*: every check so far was made in coordinates of a fixed rank, so rank independence was evidence, not proof. The design rests on one observation, tested in FriCAS 1.4.0: the operators of a computation generate the Clifford algebra of a *free* module with a symbolic bilinear form, and by the universal property an identity that holds there holds in every rank and over every commutative ring. FriCAS's own `CliffordAlgebra` already accepts a non-symmetric form and symbolic coefficients; with it, Oziewicz's observer identities MG1, the derivation property of $`\mathcal D`$, the algebra-map property of $`\mathcal M`$, and the idempotent identities OI1 and OI3 of step 5 are proved in every rank (19 tests, 4 must-fail variants). The specification sets out the mathematical model, numbered requirements, a proposed set of Spad domains and packages, a test corpus taken from Oziewicz's texts with source references (including identities that fail as printed), milestones, a wish list of features that FriCAS lacks, and open questions for the implementation conversation. A last section takes the foundations of Bill Page's fricas-symbolic project (terms modulo named axiom groups, a ladder of normalisers built as canonical forms of free algebras, evaluation by the universal property) as the model for a layer shared between the two projects, and its use of Lean as the model for verification, side by side with FriCAS; Lean 4 with Mathlib proves MG1, the derivation and Galois relations and OI1 for every module over every commutative ring.

**Status.** Supplement: a specification for software, not a ladder step and not a reading
of a paper. Requested by Bill Page, 2 December 2026, as the starting point for a separate
conversation on the implementation. Drafted with Claude (Anthropic) and subject to review.
Companion script [`src/verify_free_clifford.input`](../src/verify_free_clifford.input)
(FriCAS), the feasibility probe of §3.3, recorded in §3.3. Statements about Oziewicz's texts
cite the English translations of *Calculus without Infinitesimals* and *Magnetismo e
Electricidad* (2020) and the exact checks that accompany them; those translations are in a
private repository (`billpage/OziewiczCalculus`), available from Bill Page on request.
Claims about what the texts say are readings of the translations, not of the Spanish.
§10, added the same day, compares the design with
[fricas-symbolic](https://github.com/billpage/fricas-symbolic), proposes a layer shared with
it, and records a Lean 4 check, [`lean/Oziewicz/Observers.lean`](../lean/Oziewicz/Observers.lean).
Bill Page decided the same day to share foundational code with fricas-symbolic and to use
FriCAS and Lean side by side (FS-R14, FS-R15). A review from the FriCAS side,
[`fricas_package_review.md`](fricas_package_review.md), and the response,
[`fricas_package_review_response.md`](fricas_package_review_response.md), revise the design
of step 1; the spec's sections are not yet updated to match.

**Paused (Bill Page, 3 December 2026).** The project's main goal is to understand, verify and
extend Oziewicz's work. For that, Lean 4 with Mathlib is the record of what the notes rely on,
reasoning proposes, and FriCAS, Sage, SymPy and Maple serve as quick checks and for
exploration; FriCAS's `CliffordAlgebra` with symbolic coefficients already decides the free
model in a fixed rank (review S8). This package is paused at the spec, the review and the
response. It may still be built for FriCAS's own sake, as an extension and demonstration of
[fricas-symbolic](https://github.com/billpage/fricas-symbolic); this document, the review and
the response are its requirements.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/fricas_package_spec.pdf)

---

## 1. Purpose, principles and scope

**Purpose.** A user should be able to type the expressions met in Oziewicz's writing (for
example $`\mathcal U = \mathrm{ev}_X + \mathrm{cr}_\alpha`$, $`\mathcal D = \mathrm{cr}_\alpha \mathrm{ev}_X`$,
$`e = \tfrac12(1 + \mathcal U)`$, $`L_X = \mathrm{ev}_X d + d\, \mathrm{ev}_X`$,
$`\gamma_v = e_v + \iota_{\varphi v}`$, $`e_X e_Z e_Y e_X`$), have them reduced to a canonical
form, decide equalities, find the side conditions under which an equality holds, solve
simple equations for unknown coefficients or operators, and display the results in his
notation, all without naming a basis or a dimension.

**Principles.**

1. **No basis, no dimension.** Oziewicz works algebraically: a commutative ring $`F`$ of
   scalars, an $`F`$-module of vectors (derivations of $`F`$), forms in the dual module;
   points, a manifold and a dimension arise only in a representation
   ([`analysis/README.md`](../analysis/README.md), steps 6 and 7). The package works with
   *named elements* (generator symbols) and their pairings, never with an enumerated basis.
   A dimension, when an identity needs one, enters as a scalar symbol $`N`$ (for example
   $`\mathrm{tr} 1_V = N`$), not as a number.
2. **Equality is decided, or the system says what it decided.** Every domain has a
   canonical form where one is known (§3, §5). Where none is known, the system says so and
   offers a check in a representation, labelled as evidence.
3. **Representations test, they do not define.** Coordinate models (a basis, a rank, matrices,
   FriCAS's `DeRhamComplex`) exist as separate domains, used to test abstract results and to
   compare with the project's Python, Maple and Sage scripts.
4. **Side conditions are explicit.** A result that needs $`\alpha(X) = 1`$ or
   $`g(X, X) = 1`$ says so, and is computed either with the condition kept as a symbol
   (homogenised) or modulo the ideal it generates.
5. **Conventions are declared and tested.** The interior product contracts the first slot;
   $`\iota_{x \wedge y} = \iota_y \iota_x`$ (Oziewicz 1986, eq. (12)); the Lie bracket is
   $`[X, Y] = XY - YX`$; Clifford products follow $`x y = x \wedge y + B(x, y)`$. Each is a
   test with a must-fail variant (§6).

**Scope.** In scope: the algebraic (pointwise) layer completely; Cartan's calculus with an
explicit statement of what is decided; tensors needed by Oziewicz's observers; idempotent
algebra; equation solving of the kinds listed in §4.10. Out of scope for the first version:
numerical work, charts and atlases as primary objects, integration (chains and Stokes's
theorem appear only on the wish list), and analysis in the sense of limits.

## 2. What the review found

### 2.1 The structures Oziewicz uses

| Source | Structures and expressions |
|---|---|
| *Calculus without Infinitesimals*, ch. 2–4 | Algebraic structures over $`\mathbb Z`$; vector space without scalar product; covectors as exterior forms; duality $`\mathrm{ev}(f, x)`$; Dedekind–Weber and Gel'fand: points as algebra maps $`F \to \mathbb R`$ |
| ch. 5 | Vector field = derivation of $`F`$; flows as homomorphisms $`\Phi^*(f_1 f_2) = \Phi^* f_1\, \Phi^* f_2`$; Ślebodziński–Lie derivative |
| ch. 6 | Pfaff forms; "calculus is differential, differential is derivation"; exact forms and potentials |
| ch. 7 | Grassmann algebra; exterior and interior products $`e_\alpha`$, $`i_T`$; Theorem 7.6 (with the editor's correction, query 99): $`i_T e_\alpha - (-1)^p e_\alpha i_T = e_{i_T \alpha}`$; Task 7.5: $`i_{v \wedge w} = i_w i_v`$; $`d^2 = 0`$; $`L_T = i_T d + d i_T`$; the Grassmann coalgebra |
| ch. 8 | Graphs, categories, functors; pull-back and push-forward, $`(g h)^* = h^* g^*`$; the differential graded algebra |
| ch. 9 | Chains of submanifolds, boundary, the integral as a natural transformation, Stokes |
| ch. 10 | Observer $`(\tau, T)`$, $`\tau T = 1`$; the "Galois relations" $`e_\tau i_T e_\tau = (\tau T) e_\tau`$, $`i_T e_\tau i_T = (\tau T) i_T`$; projectors $`e_\tau i_T`$, $`i_T e_\tau`$; the split $`\alpha = \tau \wedge i_T \alpha + i_T(\tau \wedge \alpha)`$; $`\kappa = \tau \otimes T`$ and its acceleration $`L_T \kappa = (i_T d\tau) \otimes T`$; electromagnetism split by an observer |
| *Magnetismo*, ch. 3 | Derivations of the ring of scalars; $`X \circ Y`$ is not a derivation, $`[X, Y]`$ is; $`[fX, Y] = f[X, Y] - (Yf) X`$; Ricci's covectors and length vectors |
| ch. 4 | Nilpotents $`\mathrm{ev}_X^2 = \mathrm{cr}_\alpha^2 = 0`$, (4.7.1) $`\mathrm{ev}_X \mathrm{cr}_\beta = \mathrm{cr}_{\mathrm{ev}_X \beta} + (-1)^r \mathrm{cr}_\beta \mathrm{ev}_X`$, the unipotent $`\mathcal U`$ with $`\mathcal U^2 = \alpha X`$, idempotents $`\mathcal D`$, $`\mathcal M`$ (MG1 of [`magnetismo.md`](magnetismo.md)) |
| ch. 5 | Graded derivations of the Grassmann algebra and their graded commutators: $`[d, \mathrm{ev}_X] = L_X`$, $`[L_X, L_Y] = L_{[X, Y]}`$, $`[L_X, \mathrm{ev}_Y] = \mathrm{ev}_{[X, Y]}`$; $`L_X`$ on multivectors (Schouten bracket); $`\mathrm{div}(X \wedge Y) = (\mathrm{div} X) Y - (\mathrm{div} Y) X + [X, Y]`$, so $`\mathrm{div}`$ is not a derivation |
| ch. 6 | $`(d + \mathrm{cr}_\alpha)^2 = \mathrm{cr}_{d\alpha}`$, $`(d + \mathrm{ev}_X)^2 = L_X`$ |
| ch. 7 | A body with a clock; $`\mathcal M d \mathcal D`$ and the Frobenius condition; the split of $`F`$, $`dF = 0`$ into Faraday's law with an acceleration term; intertwining by a metric, $`g \circ \mathcal U = \mathcal U' \circ g`$, which needs $`\alpha = gX`$ |
| 1986, *From Grassmann to Clifford* ([`grassmann_to_clifford.md`](grassmann_to_clifford.md)) | Clifford algebra of an arbitrary bilinear form; eqs. (9), (12), (16), (22), (23.2): $`\gamma_v = e_v + \iota_{\varphi v}`$; the gauge by $`\exp(\iota_\omega)`$ |
| Analysis ladder | Rank-one projector $`X \otimes \mathrm{clock}_X`$ (MC6); observers $`\mathcal D`$, $`\mathcal M`$, $`e`$ and their corners (GB2, GB3); spacetime-algebra idempotents $`e_X = \tfrac12(1 + X)`$ and loops of them (OI1–OI3); centres $`(\tau P - \mathrm{ev}_\zeta L)/\zeta(P)`$ (CS1); $`P \wedge w = A \wedge B`$ (TV1); $`da = \alpha \wedge L_X a + L_X \Omega`$ (HH2) |

### 2.2 What the verification work taught

1. **Every check was made in coordinates of a fixed rank** (mostly 4). The SageMath run of
   [`cartan_calculus_in_sympy.md`](cartan_calculus_in_sympy.md) §13.6 extended MG1 to ranks 2
   to 8: evidence for "any rank", not a proof. The project's results are meant to be
   independent of dimension and basis (Bill Page, 23 November 2026). This is the main gap
   the package should close.
2. **Signs and orders were the main source of error.** The translations' checks found five
   printed identities in *Magnetismo* (5.2.9)–(5.2.10) that hold only with $`\mathcal D`$ and
   $`\mathcal M`$ exchanged, two printed statements (7.4.2), (7.4.5) that fail, a sign in
   *Calculus* Theorem 7.6 (query 99) and one in (10.14) (query 145). A system that makes
   such checks cheap, and that prints the corrected form, is what the work needs.
3. **The condition $`\alpha(X) = 1`$** had to be handled each time by hand: homogenised
   ($`s\, \mathcal M(a \wedge b) = \mathcal M a \wedge \mathcal M b`$ with $`s = \alpha(X)`$) or
   modulo the ideal $`(s - 1)`$.
4. **Every script re-implemented the same machinery** (§12 of the tutorial), with different
   basis orders and simplification strategies.
5. **Packages differ in conventions**: SageMath's `CliffordAlgebra` takes quadratic forms only
   and sets $`v^2 = Q(v)`$; Maple's DifferentialGeometry raises errors in top degree. FriCAS's
   `CliffordAlgebra` takes an arbitrary bilinear form (§3.3).

## 3. Mathematical model

### 3.1 Symbols

- $`F`$: a commutative ring of scalars containing $`\mathbb Z`$ (and $`\tfrac12`$ where an
  idempotent such as $`\tfrac12(1 + \mathcal U)`$ needs it).
- $`V`$: an $`F`$-module, the vectors (derivations of $`F`$); $`V^* = \mathrm{Hom}_F(V, F)`$,
  the covectors. The pairing of $`\xi \in V^*`$ and $`x \in V`$ is
  $`\langle \xi, x \rangle = \xi(x) = \xi x \in F`$.
- $`\Lambda V^*`$, $`\Lambda V`$: the exterior algebras (forms, multivectors).
- $`\mathrm{cr}_\xi \beta = \xi \wedge \beta`$ (creation, Oziewicz's $`\mathrm{cr}`$, the
  calculus's $`e_\xi`$) and $`\mathrm{ev}_x`$ (evaluation, the interior product $`i_x`$, the odd
  derivation of $`\Lambda V^*`$ with $`\mathrm{ev}_x \xi = \xi x`$).
- $`S`$: a finite set of **generator symbols**, each with a kind (scalar, vector, covector,
  or abstract Clifford generator) and a parity.
- $`W_S`$: the free module with basis $`S`$; $`B : S \times S \to R`$ a bilinear form given on
  generators, with values in a ring $`R`$ of **scalar atoms** (for example
  $`R = \mathbb Z[\,\langle \xi, x \rangle, g(x, y), \dots]`$, the atoms being independent
  indeterminates unless a side condition relates them).
- $`Cl(W, B)`$: the Clifford algebra of $`W`$ with the bilinear form $`B`$, symmetric or not,
  realised on $`\Lambda W`$ with Chevalley's product
  $`x \cdot u = x \wedge u + \iota^B_x u`$ for $`x \in W`$, where $`\iota^B_x`$ is the odd
  derivation of $`\Lambda W`$ with $`\iota^B_x y = B(x, y)`$. Then
  $`xy + yx = B(x, y) + B(y, x)`$, so the algebra depends only on the symmetric part, and
  the antisymmetric part changes how $`\Lambda W`$ is identified with it (1986, eq. (23.2);
  [`grassmann_to_clifford.md`](grassmann_to_clifford.md)).

### 3.2 The free model and why it is rank-free

A computation names finitely many elements: vectors $`X, Y, \dots`$, covectors
$`\alpha, \beta, \dots`$, bodies $`X, Y, Z`$ in a Clifford algebra. Treat them as the free
generators $`S`$ and their pairings as atoms. Two facts make this decisive.

**FS-T1 (universality).** Let $`A`$ be an associative algebra over a commutative ring $`F`$,
let $`a_s \in A`$ ($`s \in S`$) satisfy $`a_s a_t + a_t a_s = \bar b_{st} + \bar b_{ts}`$ with
central scalars $`\bar b_{st} \in F`$, and let $`R \to F`$ send each atom $`b_{st}`$ to
$`\bar b_{st}`$. Then $`s \mapsto a_s`$ extends to an algebra map
$`Cl(W_S, B) \otimes_R F \to A`$. So a polynomial identity among words in the generators,
with coefficients in $`R`$, that holds in $`Cl(W_S, B)`$ holds in $`A`$.
*Reason:* the universal property of a Clifford algebra as a quotient of the tensor algebra.

The operators on forms satisfy these relations in every rank: with $`A = \mathrm{End}_F(\Lambda V^*)`$,
$`a = \mathrm{ev}_x`$ or $`\mathrm{cr}_\xi`$,

```math
\mathrm{ev}_x \mathrm{ev}_y + \mathrm{ev}_y \mathrm{ev}_x = 0, \qquad
\mathrm{cr}_\xi \mathrm{cr}_\eta + \mathrm{cr}_\eta \mathrm{cr}_\xi = 0, \qquad
\mathrm{ev}_x \mathrm{cr}_\xi + \mathrm{cr}_\xi \mathrm{ev}_x = \xi x ,
```

which is (4.7.1) in degree 1, the canonical anticommutation relations of 1986, eq. (16).
The scalars act $`F`$-linearly, so they are central in $`A`$. Hence **an operator identity
proved in the free model holds for every module $`V`$ of every rank over every commutative
ring**, the proof of "any rank" that the coordinate checks could not give.

**Normal form (Wick ordering).** Order $`S`$ with every $`\mathrm{cr}`$ before every
$`\mathrm{ev}`$, and put $`B(\mathrm{ev}_x, \mathrm{cr}_\xi) = \xi x`$ and $`B = 0`$ on all other
pairs. Then Chevalley's ordered monomials are the normal-ordered words
$`\mathrm{cr}_{\xi_1} \cdots \mathrm{cr}_{\xi_k} \mathrm{ev}_{x_1} \cdots \mathrm{ev}_{x_l}`$, and the
Chevalley product is Wick's rule. $`Cl(W_S, B)`$ is a free $`R`$-module on these words for
any $`B`$ over any commutative ring, so equality of normal forms decides equality in the
free model.

**FS-Q1 (faithfulness, open).** The converse, that an identity failing in the free model
fails in some concrete rank, needs the free model to be represented faithfully on
$`\Lambda V^*`$ for some $`V`$. It holds when the pairing matrix of the named vectors and
covectors is square and generic (the Clifford algebra over the fraction field is then
simple), and is expected for rank at least $`|S|`$ in general. To be settled in the
implementation; until then a failure in the free model is reported with a counterexample in
a coordinate model of rank $`|S|`$.

### 3.3 Feasibility, tested in FriCAS 1.4.0

FriCAS's `CliffordAlgebra(n, K, B)` takes a bilinear form $`B`$ that need not be symmetric
and implements $`e_i e_j = e_i \wedge e_j + B_{ij}`$, with left and right contractions `lc`,
`rc` through the first slot of $`B`$ (probed 2 December 2026:
$`\mathrm{lc}(e_1, e_1 \wedge e_2) = B_{11} e_2 - B_{12} e_1`$). With $`K`$ = `Fraction Polynomial
Integer` and symbolic entries, it is already a small free model.
[`src/verify_free_clifford.input`](../src/verify_free_clifford.input) checks, with FriCAS's
`Unittest` package:

- **P1, MG1.** Generators $`\mathrm{cr}_\alpha, \mathrm{cr}_\beta, \mathrm{ev}_X`$ with
  $`B(\mathrm{ev}_X, \mathrm{cr}_\alpha) = s`$, $`B(\mathrm{ev}_X, \mathrm{cr}_\beta) = b`$:
  $`\mathcal U^2 = s`$, $`\mathcal D + \mathcal M = s`$, $`\mathcal D^2 = s\mathcal D`$,
  $`\mathcal M^2 = s\mathcal M`$, $`\mathcal D \mathcal M = 0 = \mathcal M \mathcal D`$,
  $`\mathcal U \mathcal D \mathcal U = s\mathcal M`$, and the Galois relations
  $`\mathrm{cr}\,\mathrm{ev}\,\mathrm{cr} = s\,\mathrm{cr}`$, $`\mathrm{ev}\,\mathrm{cr}\,\mathrm{ev} = s\,\mathrm{ev}`$.
- **P2.** $`[\mathcal D, \mathrm{cr}_\beta] = \mathrm{cr}_{\mathcal D \beta}`$ with $`\mathcal D \beta = b\alpha`$
  ($`\mathcal D`$ is a derivation), and
  $`s\, \mathcal M\, \mathrm{cr}_\beta = \mathrm{cr}_{\mathcal M \beta}\, \mathcal M`$ with
  $`\mathcal M \beta = s\beta - b\alpha`$ ($`\mathcal M`$ is an algebra map once $`s = 1`$);
  the versions without $`s`$, and with the anticommutator, must fail and do.
- **P3, OI1 and OI3** of [`analysis/observer_idempotents.md`](../analysis/observer_idempotents.md),
  for three bodies with $`X^2 = Y^2 = Z^2 = 1`$ and symbolic symmetric products
  $`c_{XY}, c_{YZ}, c_{ZX}`$: $`e_X Y e_X = c_{XY} e_X`$ and
  $`e_X e_Z e_Y e_X = \tfrac18 (1 + XZ)(1 + ZY)(1 + YX)\, e_X`$; the opposite orientation of
  the triangle must fail and does.

Recorded run: FriCAS 1.4.0 (release), 2 December 2026, saved on Bill Page's server as
`fricas-work/host-runs/20261202-132310-verify_free_clifford`; `statistics()`:
`unexpected failures: 0`, `expected failures: 4`, `unexpected passes: 0`, `total tests: 19`.
By FS-T1 these hold in every rank, every signature and over every commutative ring (with
$`\tfrac12`$ for P3). Two steps are not yet automatic: the passage from 1-forms
$`\beta`$ to all forms in P2 (an induction on degree, since $`\Lambda V^*`$ is generated by
$`V^*`$), and the faithfulness question FS-Q1.

The limits of the existing domain are what the package must remove: the rank $`n`$ and the
generators are fixed when the type is formed, the form is a matrix, there is no notion of
vector, covector and pairing, and no operators other than Clifford multiplication.

### 3.4 The non-pointwise layer: Cartan's calculus

$`d`$, $`L_X`$ and brackets act on coefficients, so they are not elements of any
$`Cl(W, B)`$. Oziewicz's setting is a **Lie–Rinehart pair** $`(F, V)`$ (Rinehart 1963): $`V`$ an
$`F`$-module and a Lie algebra, acting on $`F`$ by derivations, with
$`[x, f y] = f[x, y] + (xf) y`$ (*Magnetismo* 3.5). Forms are alternating $`F`$-multilinear maps
$`V^k \to F`$, and $`d`$ is given by Koszul's formula

```math
(d\omega)(x_0, \dots, x_k) = \sum_i (-1)^i x_i\big(\omega(\dots \hat x_i \dots)\big)
+ \sum_{i < j} (-1)^{i+j} \omega([x_i, x_j], \dots \hat x_i \dots \hat x_j \dots),
```

with hats for omission. The package decides an identity between $`k`$-forms by **evaluating
on fresh vector symbols** $`y_1, \dots, y_k`$: two forms are equal exactly when their values
on generic arguments are equal. That reduces every question to equality of scalars in the
**differential ring** generated by the atoms under the action of vector symbols, with the
rules

```math
x(f + g) = xf + xg, \quad x(fg) = (xf) g + f (xg), \quad
x(y f) - y(x f) = [x, y] f, \quad [x, y] = -[y, x], \quad \text{Jacobi},
```

and $`[x, f y] = f[x, y] + (xf) y`$. A normal form exists for free generators (the
Poincaré–Birkhoff–Witt theorem for Lie–Rinehart algebras, Rinehart 1963, for projective
modules), with brackets of generators in a Lyndon basis (FriCAS has `LiePolynomial`). Its
implementation is the hardest part of the package (milestone M4). Until then, identities of
this layer are checked in coordinate models with undefined-function coefficients, as the
project's SymPy and Maple checks were, and labelled as evidence.

### 3.5 Endomorphisms, tensors and metrics

The rank-one operator $`x \otimes \xi \in \mathrm{End}_F(V)`$ acts by
$`(x \otimes \xi)(y) = (\xi y)\, x`$, and

```math
(x \otimes \xi)(y \otimes \eta) = (\xi y)\, x \otimes \eta, \qquad
\mathrm{tr}(x \otimes \xi) = \xi x, \qquad \mathrm{tr} 1_V = N ,
```

with $`N`$ a scalar symbol. These words, with $`(x \otimes \xi)`$ as generators, form a free
model of their own (a groupoid algebra with factors $`\xi y`$): Oziewicz's 2007 bodies as
idempotents $`X \otimes \mathrm{clock}_X`$ (MC6, $`\kappa = \tau \otimes T`$ in *Calculus* ch.
10) live here. An endomorphism acts on forms in two ways, as the derivation extension and as
the algebra map $`\Lambda`$; a metric is a symbolic map $`g : V \to V^*`$ with atoms
$`g(x, y)`$, and intertwining statements such as *Magnetismo* (7.11.4),
$`g \circ \mathcal U = \mathcal U' \circ g`$, compare operators on $`\Lambda V`$ and $`\Lambda V^*`$.

### 3.6 Idempotents

For an associative unital algebra $`A`$ over a commutative ring, with side conditions on the
scalars, the package supports:

- **tests**: $`e^2 = e`$ (exactly, homogenised, or modulo the side conditions); orthogonal
  families $`e_i e_j = \delta_{ij} e_i`$; completeness $`\sum e_i = 1`$;
- **Peirce decomposition** $`a = eae + ea(1 - e) + (1 - e)ae + (1 - e)a(1 - e)`$ and the
  **corner** $`eAe`$, with a spanning set in the free model;
- **minimal polynomial** of an element over the scalars (the least $`k`$ with $`a^k`$ in the span
  of $`1, a, \dots, a^{k-1}`$), and the **spectral idempotents** it defines when its roots are
  distinct and in $`R`$: $`e_i = \prod_{j \ne i} (a - r_j)/(r_i - r_j)`$. From
  $`\mathcal U^2 = 1`$ this gives $`\tfrac12(1 \pm \mathcal U)`$; from $`\mathcal D^2 = s\mathcal D`$
  it gives $`\mathcal D/s`$;
- **conjugation** by an invertible (or unipotent) element and **inverses** from the minimal
  polynomial ($`\mathcal U^{-1} = \mathcal U/s`$);
- **loops**: products of idempotents round a cycle, with the scalar factor separated from the
  corner element (OI3: three $`\cosh(r/2)`$ and the Thomas–Wigner rotation);
- **observer constructions**: from $`(x, \xi)`$, the triple $`\mathcal D`$, $`\mathcal M`$,
  $`e = \tfrac12(1 + \mathcal U)`$ with $`\mathcal U = \mathrm{ev}_x + \mathrm{cr}_\xi`$, and the
  rank-one $`x \otimes \xi`$.

## 4. Requirements

Each requirement has an identifier FS-R*n* and acceptance tests from §6.

**FS-R1, scalars and side conditions.** Scalars are a polynomial (or rational-function) ring
over $`\mathbb Z`$ in named atoms: pairings $`\xi x`$, form values, metric values $`g(x, y)`$,
derivatives $`x f`$, the dimension symbol $`N`$, and user symbols. Side conditions are a list of
polynomial equations; the package keeps a Gröbner basis (FriCAS's `GroebnerPackage`) and
reduces modulo it on request. A result reports which side conditions it used.

**FS-R2, generators and pairings.** Declaring a generator gives it a kind and a parity;
pairings between covector and vector generators are atoms unless defined. Linear relations
are definitions ($`\gamma = \alpha + f\beta`$) expanded into generators; generators stay free.

**FS-R3, Grassmann algebras.** $`\Lambda`$ over the covector generators (forms) and over the
vector generators (multivectors): wedge product, grade, reversion, grade involution, interior
product of a form by a multivector and of a multivector by a form (first slot,
$`\iota_{x \wedge y} = \iota_y \iota_x`$), and the Grassmann coalgebra (calculus ch. 7) as
coproduct. No top degree: products of more one-forms than any rank still exist, and a
declared rank $`n`$ adds the relations only on request.

**FS-R4, operator algebra.** The algebra generated by $`\mathrm{cr}_\xi`$, $`\mathrm{ev}_x`$ and
scalars, in Wick normal form (§3.2); its action on $`\Lambda V^*`$ (and dually on
$`\Lambda V`$); graded commutators with Koszul signs; operators defined by their values on
generators and extended as derivations, antiderivations or algebra maps; tests of those
properties. The relations applied are a parameter, a list of named relation groups checked for
admissibility when the type is formed, as in fricas-symbolic (§10.4). An expression keeps the
form the user wrote next to its normal form, so that a statement can be tested as printed.

**FS-R5, Clifford algebras.** $`Cl(W, B)`$ for a symbolic bilinear form, symmetric or not, with
dynamic generator sets; Oziewicz's $`\gamma_v = e_v + \iota_{\varphi v}`$; the gauge
$`\Phi_{g + \omega} = \exp(\iota_\omega) \circ \Phi_g`$ (S2 of
[`cartan_calculus_in_sympy.md`](cartan_calculus_in_sympy.md) §13.5, there in Sage, ranks 3 and
4); exponentials of nilpotent elements; contractions; the change of form.

**FS-R6, idempotents.** Everything in §3.6.

**FS-R7, endomorphisms and tensors.** Rank-one operators, composition, trace with the symbol
$`N`$, $`(1,1)`$ tensors as endomorphisms, their extensions to forms, metrics as symbolic maps,
intertwining tests, and $`L_X`$ of a $`(1,1)`$ tensor
($`L_T(\tau \otimes T) = (L_T \tau) \otimes T + \tau \otimes [T, T]`$).

**FS-R8, Cartan's calculus.** $`d`$, $`L_X`$, brackets of vector fields, the Schouten bracket on
multivectors, and $`\mathrm{div}`$ as an operator of order two (*Magnetismo* fig. 5.2),
on the model of §3.4; Cartan's identities as theorems of the package, each with its test.
On multivectors, $`\mathrm{div}`$ generates the Schouten bracket in the sense of a
Batalin–Vilkovisky algebra (Koszul 1985; Huebschmann 1998, for Lie–Rinehart algebras), which
is the structure fig. 5.2 shows.

**FS-R9, equality.** `=` returns `true`, `false` or "not decided", and says in which layer
and under which side conditions; `normalForm` displays the canonical form; `explain`
(wish list) shows the rewriting steps.

**FS-R10, equations.** In order of difficulty:
(a) linear equations for unknown scalar coefficients in an ansatz over normal-form words
(as in [`analysis/heat_and_helicity.md`](../analysis/heat_and_helicity.md), parts K–M);
(b) the side conditions under which an identity holds (the ideal of its normal-form
coefficients);
(c) splittings by an observer: given $`(T, \tau)`$, the components of any element
($`\alpha = \tau \wedge \iota_T \alpha + \iota_T(\tau \wedge \alpha)`$);
(d) linear operator equations $`a\, x = b`$ for $`x`$ in a finite free model;
(e) quadratic ones, such as all idempotents of a given shape, by Gröbner bases.
Differential equations (Frobenius, $`d\tau = \tau \wedge \beta`$) are on the wish list.

**FS-R11, representations.** A coordinate model is not a separate algebra but a target of
evaluation by the universal property (FS-T1, fricas-symbolic decision 0011): `eval(w, φ)`
sends a word to any FriCAS algebra $`D`$ in which the images $`\varphi(s)`$ of the generators
satisfy the relations, such as `CliffordAlgebra(n, K, B)`, matrices, or operators on
`DeRhamComplex`; `eval` refuses a $`D`$ without the category the relations need. Also: sweeps
over $`n`$, and export of normal forms in the dictionary format of the project's Python
scripts for cross-checks with SymPy, Maple and Sage.

**FS-R12, notation.** Input close to the texts: `cr(alpha)`, `ev(X)`, `alpha(X)`, `X(f)`,
`wedge`, `L(X)`, `d`, `bracket(X, Y)`, `gcomm(A, B)` (graded commutator), `tensor(X, alpha)`.
Output as Oziewicz writes it ($`\mathrm{cr}_\alpha`$, $`\mathrm{ev}_X`$, $`\alpha X`$ for the
pairing, $`\circ`$ for composition when asked) and as LaTeX through FriCAS's `latex`.

**FS-R13, tests and records.** A test file per milestone in FriCAS's `Unittest` format with
the corpus of §6, must-fail variants included; random-word tests ($`N(N(w)) = N(w)`$, and
$`\mathrm{eval}(N(w)) = \mathrm{eval}(w)`$ in `CliffordAlgebra` of ranks 1 to 6); recorded runs
as the `fricas` skill describes; CI where the repository can install FriCAS.

**FS-R14, Lean side by side** (decided by Bill Page, 2 December 2026). Each milestone has a
Lean part in the repository's `lean/` project (Lean 4.36.0, Mathlib v4.36.0), with two kinds
of result: *theorems* about the mathematics, the identities of the corpus stated in Mathlib's
`CliffordAlgebra`, `ExteriorAlgebra` and `Module.End` for every module over every commutative
ring; and *theorems about the code*, a Lean mirror of each normaliser checked against the Spad
code by a differential test, with its correctness (N1) and canonicity (N2) proved. FriCAS
computes, explores and solves; Lean proves what the notes rely on. A Lean result counts as
recorded under the rules of the `lean` skill.

**FS-R15, shared foundations** (decided by Bill Page, 2 December 2026). The term, relation-group,
term-order and evaluation layers are shared with fricas-symbolic, extended there to
noncommutative and graded-commutative algebras and to evaluation targets other than
`Expression` (§10.4). This package builds on that layer and adds what is specific to
Oziewicz's calculus.

## 5. Proposed design in Spad

Names and abbreviations were checked against FriCAS 1.4.0 on 2 December 2026 (none exists;
`FCLIF2` the same day). The shared layer of §10.4 is not listed here: its names belong to
fricas-symbolic's own specification.
The design is a proposal for the implementation conversation, not a commitment.

| Constructor (abbreviation) | Kind | Role |
|---|---|---|
| `GeneratorSymbol` (GENSYM) | domain | a symbol with kind (scalar, vector, covector, Clifford) and parity; ordered |
| `ScalarAtom` (SCALAT) | domain | pairings, form values, $`g(x, y)`$, $`x f`$, $`N`$, as kernels or polynomial variables |
| `SideConditions(R)` (SIDECON) | package | Gröbner basis of the side conditions; reduction; reporting |
| `FreeCliffordCategory(R, S)` (FCLIFC) | category | algebras $`Cl(W_S, B)`$: grade, contractions, exponentials of nilpotents, normal form |
| `FreeClifford(R, S, A, B)` (FCLIF) | domain | words in generators modulo the relation groups `A` (§10.4): the free algebra, $`\Lambda`$, or $`Cl(W_S, B)`$ with `B : (S, S) -> R` a function; generators created on demand; keeps the written form |
| `FreeCliffordFunctions2(R, S, A, D)` (FCLIF2) | package | `eval` by the universal property into an algebra `D` (FS-R11); refuses a `D` without the needed category |
| `FockOperators(R)` (FOCKOP) | domain | the operator algebra of FS-R4 as an `FCLIF` with the Wick order, and its action on forms and multivectors |
| `OperatorWord` (OPWORD) | domain | unevaluated words in operators that are not in a free model ($`d`$, $`L_X`$), kept in `XDistributedPolynomial` until reduced |
| `IdempotentPackage(R, A)` (IDEMPK) | package | §3.6 for any `FreeCliffordCategory` or matrix algebra |
| `RankOneAlgebra(R, S)` (ROOALG) | domain | words $`x \otimes \xi`$ with the product and trace of §3.5 |
| `LieRinehartAlgebra(R, S)` (LRALG) | domain | scalars and vector fields of §3.4, with the normal form |
| `CartanPackage(R, S)` (CARTANP) | package | $`d`$, $`L_X`$, Schouten, $`\mathrm{div}`$, evaluation on generic vectors |
| `CoordinateModel(n, R)` (COORDM) | package | targets and maps $`\varphi`$ for `FCLIF2` in rank $`n`$ (`CliffordAlgebra`, matrices, `DeRhamComplex`), and sweeps over $`n`$ |

**The product of `FreeClifford`.** For a generator $`x`$ and a monomial
$`u = y_1 \wedge \cdots \wedge y_k`$ in generator order,

```math
x \cdot u = x \wedge u + \iota^B_x u, \qquad
\iota^B_x (y_1 \wedge \cdots \wedge y_k) = \sum_{p=1}^{k} (-1)^{p-1} B(x, y_p)\,
y_1 \wedge \cdots \widehat{y_p} \cdots \wedge y_k ,
```

and for a monomial $`x \wedge u`$ on the left, from $`x \wedge u = x \cdot u - \iota^B_x u`$,

```math
(x \wedge u) \cdot v = x \cdot (u \cdot v) - (\iota^B_x u) \cdot v ,
```

a recursion on the degree of the left factor (Chevalley's formula, CLIFFORD's `cmulNUM`).
The wedge $`x \wedge u`$ of generators sorts with the sign of the permutation, as in
[`cartan_calculus_in_sympy.md`](cartan_calculus_in_sympy.md) §3. Terms are kept as a
`FreeModule(R, List S)` or an `IndexedDirectProduct` keyed by sorted generator lists.

**Reuse.** `CliffordAlgebra` (as a reference implementation in tests, and as a coordinate
model), `XDistributedPolynomial` and `FreeMonoid` (operator words before reduction),
`FreeModule`, `LiePolynomial` (Lyndon basis for brackets), `GroebnerPackage`,
`DeRhamComplex` (coordinate model of $`d`$), `Expression` and `BasicOperator` (atoms as
kernels), `Unittest`. **Gaps** found in the survey: no Grassmann domain over a dynamic
generator set; `GradedAlgebra` and `GradedModule` are minimal and carry no Koszul signs; no
derivation category for graded algebras; `ModuleOperator` composes only words in a free
group of basic operators; `NGroebnerPackage` handles solvable skew polynomial rings, not free
algebras; `RewriteRule` and `Ruleset` rewrite only in `FunctionSpace`, not in noncommutative
expressions.

## 6. Test corpus

Sources: **C** = *Calculus without Infinitesimals*, **M** = *Magnetismo* (2020), as numbered
in the translations and their checks; **G** = Oziewicz 1986; other labels are this
repository's. "Free" means the test runs in a free model and so holds in every rank;
"must fail" means the printed form fails and the test is an `xftest`.

| ID | Statement | Source | Layer | Expected |
|----|------------------------------------------|--------------|----------|--------------|
| T1 | $`\mathrm{ev}_x^2 = 0 = \mathrm{cr}_\xi^2`$, $`\{\mathrm{ev}_x, \mathrm{cr}_\xi\} = \xi x`$ | M (4.6.1), (4.7.1); G (16) | free | holds (P1) |
| T2 | $`\mathcal U^2 = \alpha X`$ | M (4.7.5), (4.7.7); G (22) | free | holds (P1) |
| T3 | $`\mathcal D + \mathcal M = s`$, $`\mathcal D^2 = s\mathcal D`$, $`\mathcal M^2 = s\mathcal M`$, $`\mathcal D \mathcal M = 0 = \mathcal M \mathcal D`$ | M (4.8); MG1 | free | holds (P1) |
| T4 | $`\mathrm{cr}\,\mathrm{ev}\,\mathrm{cr} = (\alpha X)\,\mathrm{cr}`$, $`\mathrm{ev}\,\mathrm{cr}\,\mathrm{ev} = (\alpha X)\,\mathrm{ev}`$ | C ch. 10 (Galois relations); M (4.7.8), (4.7.10) | free | holds (P1) |
| T5 | $`\mathcal U \mathcal D \mathcal U = s \mathcal M`$ | GB2 | free | holds (P1) |
| T6 | $`\mathcal D`$ an even derivation; $`\mathcal M`$ an algebra map when $`s = 1`$ | M (4.8), (7.4.1) | free + induction | holds on generators (P2) |
| T7 | $`\mathrm{ev}_x(\beta \wedge \gamma) = \mathrm{ev}_x \beta \wedge \gamma + (-1)^r \beta \wedge \mathrm{ev}_x \gamma`$ | M (4.7.1), (5.2.1) | free | holds |
| T8 | $`i_T e_\alpha - (-1)^p e_\alpha i_T = e_{i_T \alpha}`$; the printed form of Theorem 7.6 | C Thm 7.6, query 99 | free | holds; printed form must fail |
| T9 | $`i_{v \wedge w} = i_w i_v`$; with $`i_v i_w`$ | C Task 7.5; G (12) | free | holds; reversed must fail |
| T10 | $`(e_\tau i_T)^2 = e_\tau i_T`$, $`(i_T e_\tau)^2 = i_T e_\tau`$ when $`\tau T = 1`$ | C ch. 10 | free + side condition | holds |
| T11 | $`\alpha = \tau \wedge i_T \alpha + i_T(\tau \wedge \alpha)`$ when $`\tau T = 1`$ | C ch. 10 | free | holds |
| T12 | (5.2.9)–(5.2.10) as printed ($`\mathrm{cr}_\alpha \mathcal M = 0`$, ...) | M (5.2.9)–(5.2.10) | free | all five must fail; with $`\mathcal D`$, $`\mathcal M`$ exchanged hold |
| T13 | (7.4.2), (7.4.5) as printed | M (7.4.2), (7.4.5) | free | must fail |
| T14 | $`e_X Y e_X = c_{XY}\, e_X`$ | OI1 | free (Clifford) | holds (P3) |
| T15 | $`e_X e_Z e_Y e_X = \tfrac18(1 + XZ)(1 + ZY)(1 + YX)\, e_X`$; opposite orientation | OI3 | free (Clifford) | holds (P3); opposite must fail |
| T16 | $`\gamma_v = e_v + \iota_{\varphi v}`$: $`\{\gamma_v, \gamma_w\} = \varphi(v, w) + \varphi(w, v)`$ | G (23.2); CT-G1 | free | holds |
| T17 | $`\Phi_{g + \omega} = \exp(\iota_\omega) \Phi_g`$; $`\exp(-\iota_\omega)`$, $`\exp(\iota_{\omega/2})`$, reversed order | §13.5 of the tutorial (L3) | free | holds; three variants must fail |
| T18 | $`(x \otimes \xi)^2 = (\xi x)(x \otimes \xi)`$; $`X \otimes \mathrm{clock}_X`$ idempotent | MC6; C ch. 10 ($`\kappa`$) | rank-one | holds |
| T19 | $`g \circ \mathcal U = \mathcal U' \circ g`$ needs $`\alpha = gX`$ | M (7.11.4) | free + metric | holds with $`\alpha = gX`$; with (7.11.2) and $`g(X,X) = -1`$ must fail |
| T20 | $`[X, Y]`$ is a derivation; $`X \circ Y`$ is not; $`[fX, Y] = f[X, Y] - (Yf) X`$ | M (3.5.1)–(3.5.4) | Lie–Rinehart | holds; $`X \circ Y`$ must fail |
| T21 | $`d^2 = 0`$; $`d`$ a derivation of degree 1 | C (7.6); M (5.4.6) | Cartan | holds |
| T22 | $`L_X = [d, \mathrm{ev}_X] = (d + \mathrm{ev}_X)^2`$; $`(d + \mathrm{cr}_\alpha)^2 = \mathrm{cr}_{d\alpha}`$ | M (5.1.7), (6.9.1) | Cartan | holds |
| T23 | $`[L_X, L_Y] = L_{[X, Y]}`$, $`[L_X, \mathrm{ev}_Y] = \mathrm{ev}_{[X, Y]}`$ | M (5.1.7), (5.5.7) | Cartan | holds; with $`-[X,Y]`$ must fail |
| T24 | $`\mathrm{div}(X \wedge Y) = (\mathrm{div} X) Y - (\mathrm{div} Y) X + [X, Y]`$ | M fig. 5.2 | Cartan | holds |
| T25 | $`d\alpha = \iota_T(\tau \wedge d\alpha) + \tau \wedge \iota_T d\alpha`$ when $`d\,\iota_T \alpha = 0`$, $`\tau T = 1`$ | C ch. 10 | Cartan | holds |
| T26 | $`(\mathcal M d \mathcal D)\, S = \iota_L(S \wedge dS) = dS - S \wedge L_L S`$ | M (7.8.5) | Cartan | holds |
| T27 | $`da = \alpha \wedge L_X a + L_X \Omega`$ for $`a = \iota_X d\alpha`$, $`\Omega = d\alpha - \alpha \wedge a`$ | HH2 | Cartan | holds |
| T28 | centre $`C[\zeta](\tau) = (\tau P - \mathrm{ev}_\zeta L)/\zeta(P)`$; spin $`P \wedge L`$ independent of origin | CS1, CS2 | free (multivectors) | holds |
| T29 | $`P \wedge w = A \wedge B`$ for coplanar $`P`$ | TV1 | free (multivectors) | holds |
| T30 | $`(g h)^* = h^* g^*`$; $`g^* d = d g^*`$ | C ch. 8 | representation | holds in coordinate models (wish list W9) |

## 7. Milestones

| Milestone | FriCAS | Lean | Acceptance |
|---|---|---|---|
| M0 | Conventions document; test harness; coordinate targets (`CliffordAlgebra`, `DeRhamComplex`, matrices) | `lean/` project; `Oziewicz.Observers` (§10.3) | T1–T5 pass in rank 4 and agree with the project's scripts; `lean_build` status `ok` |
| M1 | the shared rungs of §10.4 in fricas-symbolic; `GeneratorSymbol`, `ScalarAtom`, `SideConditions`, `FreeClifford`, `FreeCliffordFunctions2` | mirror of the Chevalley product; `eval` into Mathlib's `CliffordAlgebra` a homomorphism (N1); differential test; T1–T5, T14–T17 as theorems | T1–T5, T14–T17 in the free model; P1–P3 without `CliffordAlgebra`; random-word tests |
| M2 | `FockOperators`, action on forms and multivectors, graded commutators, operators defined on generators, `IdempotentPackage` | induction over generators (W4): derivation and algebra-map properties for all forms; T6–T13 as theorems | T6–T13 |
| M3 | `RankOneAlgebra`, metrics, intertwiners, trace with $`N`$ | trace and rank-one maps in `Module.End` of a free module of rank $`N`$ | T18, T19, T28, T29 |
| M4 | `LieRinehartAlgebra`, `CartanPackage` | assessment of Mathlib's `Derivation` and Kähler differentials for T20–T27 | T20–T27 |
| M5 | Equations (FS-R10 (a)–(e)), export, documentation | solutions found in FriCAS stated and proved as theorems | worked examples from steps 3, 6 and 7 of the ladder |

## 8. Wish list

Features that would make this work easier. Some exist in other systems; most do not exist
in FriCAS.

- **W1. Noncommutative Gröbner bases** over polynomial coefficient rings, for algebras
  presented by relations (idempotents, Galois relations, $`e_X^2 = e_X`$ with nothing else
  known), with ideal membership and normal forms. FriCAS has only `NGroebnerPackage` for
  solvable skew polynomial rings; Singular's Letterplace and Bergman are models.
- **W2. Super-commutative polynomial rings** as a first-class domain, with exterior Gröbner
  bases, so that equations in forms (all $`\beta`$ with $`d\tau = \tau \wedge \beta`$, Pfaff
  class) can be solved.
- **W3. A graded-algebra hierarchy with Koszul signs**: categories for $`\mathbb Z`$- and
  $`\mathbb Z_2`$-graded algebras, graded derivations and graded commutators, so that signs are
  computed by the type system rather than by hand.
- **W4. Structural induction over generators**: prove that an operator is a derivation or an
  algebra map from its values on degree-1 generators (the missing step of P2).
- **W5. Rewriting of noncommutative expressions** with user rules and pattern variables,
  beyond `RewriteRule`, so that a reader's statement can be tested in the form it is printed.
- **W6. Proof traces** (`explain`): the sequence of steps behind an equality, for the
  reader. For formal checking, a Lean mirror of the normaliser with a differential test and
  theorems about it, as in fricas-symbolic, is the better route (§10.3); Mathlib's
  `CliffordAlgebra`, `contractLeft` and `changeForm` correspond to FS-R4 and FS-R5.
- **W7. A dimension symbol** handled consistently: $`\mathrm{tr} 1 = N`$, top-degree
  statements conditional on $`N`$, and a sweep over $`N = 1, 2, \dots`$ in coordinate models.
- **W8. Faithfulness certificates** for FS-Q1: for a failing identity, a coordinate model of
  explicit rank in which it fails.
- **W9. Categories and functors**: pull-back and push-forward as functors
  ($`(g h)^* = h^* g^*`$), the groupoid of bodies and its velocities, and chains with boundary
  and a pairing obeying Stokes, for chapters 8 and 9 of *Calculus*.
- **W10. Literate tests**: running a test file from a markdown or notebook source (jFriCAS),
  so that a note and its checks share one source.
- **W11. Interoperability**: export of normal forms to SymPy, Maple and Sage, and import of
  their results, for routine cross-checks.
- **W12. Typeset output in the texts' notation**, including both $`\mathrm{cr}/\mathrm{ev}`$ and
  $`e/i`$ conventions, and the `% ES:` labels of the translation where a test cites an
  equation.

## 9. Open questions for the implementation conversation

1. **Earlier work.** Bill Page's 2012 FriCAS wiki pages *SandBoxObserverAsIdempotent*
   (with Oziewicz, on the centre and unit of the observer algebra) could not be read from
   this session. What did they establish, and should the package reproduce them?
2. **Where the code lives**: the shared layer in fricas-symbolic (FS-R15); the rest in a new
   repository, Bill's `fricas-dev` (`dev` branch), or this repository's `src/`? The licences
   differ (FriCAS is BSD, this repository's code AGPL).
3. **Scalars**: `Polynomial Integer` in atoms (decidable, Gröbner-friendly) or `Expression
   Integer` (kernels, functions such as $`\sqrt{\ }`$ and $`\cosh`$ for OI3)? Possibly both, by a
   parameter.
4. **FS-Q1**: is the free model of the operators faithful on $`\Lambda V^*`$ for rank at least
   $`|S|`$? A short proof would let a failure in the free model count as a counterexample.
5. **How much of Cartan's calculus** must be decided (M4) before the package is useful, and
   how much can stay as evidence in coordinate models?
6. **Spad or Aldor**, and whether categories such as `FreeCliffordCategory` should be offered
   upstream to FriCAS.
7. ~~Shared foundations with fricas-symbolic~~ Decided (Bill Page, 2 December 2026): share
   foundational code, factoring out noncommutative and anticommutative expressions and
   algebras other than `Expression` (FS-R15, §10.4). Open: the order of the work in the two
   repositories, and the decision records fricas-symbolic needs first.
8. ~~A `lean/` project in this repository~~ Decided (Bill Page, 2 December 2026): FriCAS and
   Lean side by side (FS-R14). The project is `lean/`, its first module
   `Oziewicz.Observers` (§10.3).

## 10. Foundations from fricas-symbolic, and Lean

Added 2 December 2026 at Bill Page's request, after a reading of
[billpage/fricas-symbolic](https://github.com/billpage/fricas-symbolic) at commit `73bb9b7`:
its specification `docs/spec/sexpr-spec.md`, decisions 0008, 0009, 0011 and 0014, the Lean
plan `docs/plans/lean-presentation-axioms.md`, `src/algebra/symterm.spad` and the `lean/`
project. Statements about that repository are a reading of those files at that commit.

### 10.1 What it does

fricas-symbolic builds unevaluated expressions in FriCAS on one idea: **a term modulo a set of
axioms $`A`$ is an element of the free algebra of $`A`$**, so equality is decided by building
that free algebra's canonical form, not by rewriting. Its pieces:

- **Terms and axiom groups.** Terms are trees (`InputForm`). The constructor
  `SymbolicTerm(R, A)` takes $`A`$ as a list of named groups (`identities`, `commutativity`,
  `linear`, `powers`, `ring`, …), each with stated requirements; an inadmissible list is
  rejected when the type is formed (decision 0009).
- **The ladder of normalisers** (decision 0008). Each admissible $`A`$ has a normaliser
  $`N_A`$ that is correct, $`N_A(t) =_A t`$ (N1), and canonical,
  $`s =_A t \Rightarrow N_A(s) = N_A(t)`$ (N2). The rungs are free algebras with FriCAS
  containers: term algebra (`InputForm`), free semigroup (`List`), free vector space
  (`FreeModule`), free commutative monoid, polynomials, reduced fractions. No completion
  modulo AC is needed, because the canonical forms of free algebras are known.
- **A structural total order** $`\prec`$ on terms sorts atoms; it affects only the display
  (spec §3.5, Proposition 4).
- **Two equalities, two constructors.** `SymbolicTerm(R, A)` has syntactic equality $`=_A`$;
  `GeneralSymbolicExpression(R, A)` keeps the written form together with its value in
  `Expression R` and compares values. One relation cannot serve both, because a `Ring` with
  syntactic equality would have to expand every product (spec §3.1).
- **The bridge by evaluation** (decision 0011). Since $`T/{=_A}`$ is free, every map of the
  symbols into an algebra $`D`$ that satisfies $`A`$ extends to exactly one homomorphism
  $`\mathrm{eval}_\varphi`$; `SymbolicTermFunctions2(R, A, D)` implements it and refuses a
  `D` that lacks the category asserting the axioms. FriCAS 1.4.0 cannot export categories
  that depend on the value of $`A`$ (`System error: formatInfo`), so computation happens by
  crossing to a domain that has the algebra.
- **Partiality** (decision 0014). Equality is generated by steps between *defined* terms; with
  steps through $`0^{-1}`$ the sound rules of `quotients` prove $`0 = 1`$ (Lean `M5_collapse`).
- **Tests.** FriCAS's `Unittest`, test cases named after spec labels, must-fail tests, and a
  verification plan V1–V5: invariant, rules, algorithms, random-term properties, formal proof.

### 10.2 What transfers

The operator calculus of this specification is the rung that fricas-symbolic leaves out: its
spec §4.2 rejects anticommutativity as unsound for `Expression`, and its §3.2 allows such an
$`A`$ in design (II) only with a different target $`D`$. Here $`D`$ is
$`\mathrm{End}(\Lambda V^*)`$, a Clifford algebra or a matrix algebra.

| fricas-symbolic | This package | Change to §§3–7 |
|---|---|---|
| terms over a commutative signature, `InputForm` | words in generators, `XDistributedPolynomial` (`OperatorWord`) | none |
| axiom groups, `List Symbol`, admissibility | relation groups for `FreeClifford(R, S, A, B)` that select the rungs of §10.4: the free algebra $`R\langle S\rangle`$, the graded-commutative algebra, or $`Cl(W_S, B)`$ with $`B`$ as data; requirements as in decision 0009 | FS-R4; §5 |
| ladder of free algebras, (N1), (N2) | $`R\langle S\rangle`$ (words), $`Cl(W_S, B)`$ (Chevalley/Wick basis, §3.2), $`\Lambda`$; each a free algebra with a known basis, so canonical forms need no completion | (N1) and (N2) become acceptance criteria of M1 |
| beyond the ladder: rewriting with (T), (CR) modulo $`B`$ | relations that give no known free algebra (idempotents declared $`e^2 = e`$, Galois relations as axioms) need noncommutative completion; its proof obligations are those of fricas-symbolic §2.4 | W1, W5 |
| term order $`\prec`$, display only | an order on generators (all $`\mathrm{cr}`$ before $`\mathrm{ev}`$ for Wick order) and on words | `GeneratorSymbol` exports it, with a totality test |
| two constructors | the free model (decided, rank-free) and a coordinate model (rank $`n`$); with fricas-symbolic's pair (form, value), a word keeps the form Oziewicz printed next to its normal form, which is what the must-fail tests "as printed" need | `OperatorWord` keeps the written form |
| eval by the universal property | FS-T1 *is* this bridge: $`\mathrm{eval}_\varphi : Cl(W_S, B) \to D`$ for any $`R`$-algebra $`D`$ whose images satisfy the relations; `CoordinateModel` becomes a choice of $`D`$ and $`\varphi`$ (`CliffordAlgebra(n, K, B)`, matrices, operators on `DeRhamComplex`) rather than a separate algebra | §5: `CoordinateModel` is an `eval` target |
| partiality, equality on defined terms | $`e = \mathcal D / s`$ needs $`s`$ invertible: work in $`R[s^{-1}]`$ with $`s`$ a side condition (FS-R1), never with total division | FS-R1 |
| `Unittest`, spec labels, must-fail, V4 random terms | random words: $`N(N(w)) = N(w)`$, and $`\mathrm{eval}(N(w)) = \mathrm{eval}(w)`$ in `CliffordAlgebra` of ranks 1 to 6, a differential test of `FreeClifford` against FriCAS's own domain | M1 acceptance |

Two implementation notes from that repository apply here too: categories cannot depend on
the value of a parameter in FriCAS 1.4.0 (so `if` $`B = 0`$ `then` a graded-commutative
category is not available), and a library loaded with `)lib )dir` must be loaded twice when a
constructor's argument is typed by a category from the same library (skill `fricas`).

### 10.3 Lean

**What fricas-symbolic did.** Its `lean/` project (Lean 4.36.0, Mathlib v4.36.0) proves the
specification's claims about the normalisers, in four routes: a rewriting system whose
`Step` is written from the specification, not from the code, with termination, normal forms
and confluence (L1–L9); the term order is a strict total order; each rung is the free algebra
it claims to be, by Mathlib's objects (`Multiset`, `Finsupp`, `MvPolynomial σ ℚ`, fractions)
and their universal properties (`MvPolynomial.aeval` for the Ring rung); and soundness of
every axiom group for partial evaluation. A Lean mirror of each Spad normaliser is checked
against FriCAS by a differential test: both generate the same pseudo-random terms from one
generator and compare checksums of the normal forms (9,800 terms for $`A_P`$). The plan was
prompted by a critical pair missed in a hand proof of confluence, which needed the completion
rule (AN). The Lean work then found three errors in the specification or the code: a
counterexample to Theorem 3 for `identities` without `numerals` (L10, repaired by
$`-0 \to 0`$); the collapse $`0 = 1`$ through undefined terms (`M5_collapse`, repaired by
decision 0014); and a failure of (N2) for nested sums (`z*(2*x+2*y)` against `2*z*(x+y)`,
repaired by decision 0015).

**What Lean offers here.** Mathlib already has the objects of this package, for *any* module
over *any* commutative ring: `CliffordAlgebra Q` with its universal property `lift` (FS-T1),
`ExteriorAlgebra`, the contraction `contractLeft` by a functional, `changeForm` for a
bilinear form that need not be symmetric (Oziewicz's 1986 construction, and FS-R5), and
`equivExterior` when 2 is invertible (Wieser and Song). So operator identities can be proved
directly in every rank, with no free model and no faithfulness question.
[`lean/Oziewicz/Observers.lean`](../lean/Oziewicz/Observers.lean) does this for the identities of
§3.3. Forms are the Clifford algebra of the zero quadratic form on a module $`M`$ (the 1-forms),
$`\mathrm{cr}_a`$ is left multiplication by $`a \in M`$, and $`\mathrm{ev}`$ is `contractLeft d`
for $`d \in M^*`$; for $`d = \mathrm{ev}_X`$ these are Oziewicz's operators and $`d(a) = s`$.
Mathlib's convention $`v^2 = Q(v)`$ does not enter, since $`Q = 0`$.

| Theorem | Statement, for all forms $`x`$ | Source |
|---|---|---|
| `car` | $`\mathrm{ev}\,\mathrm{cr} + \mathrm{cr}\,\mathrm{ev} = s`$ | 1986 eq. (16); M (4.7.1) |
| `U_sq`, `D_add_M` | $`\mathcal U^2 = s`$, $`\mathcal D + \mathcal M = s`$ | M (4.7.5), (4.8) |
| `D_sq`, `M_sq`, `D_M`, `M_D`, `UDU` | $`\mathcal D^2 = s \mathcal D`$, $`\mathcal M^2 = s\mathcal M`$, $`\mathcal D\mathcal M = 0 = \mathcal M \mathcal D`$, $`\mathcal U \mathcal D \mathcal U = s \mathcal M`$ | MG1, FS P1 |
| `D_cr` | $`\mathcal D\, \mathrm{cr}_b - \mathrm{cr}_b\, \mathcal D = \beta\, \mathrm{cr}_a`$, $`\beta = d(b)`$, for a 1-form $`b`$ | FS P2 |
| `galois` | $`s\, \mathcal M\, \mathrm{cr}_b = (s\, \mathrm{cr}_b - \beta\, \mathrm{cr}_a)\, \mathcal M`$ | FS P2 |
| `OI1` | in any $`R`$-algebra with $`\tfrac12 \in R`$: $`X^2 = 1`$, $`XY + YX = 2c`$ $`\Rightarrow`$ $`e_X^2 = e_X`$, $`e_X Y e_X = c\, e_X`$ | OI1, FS P3 |

**Recorded result.** `lean_build("oziewicz", "main")` of commit `57dcabb` (the merge of
pull request #56), Lean 4.36.0 with Mathlib v4.36.0, 2 December 2026, build log
`lean-work/host-runs/20261202-203247-build-oziewicz/build.out` on Bill Page's server: status
`ok`, no errors and no `sorry`; the only warnings are Mathlib's advice to use the module
system. [`lean/Axioms.lean`](../lean/Axioms.lean), run with `run_lean` in project `oziewicz`
(`…-203426-oziewicz_axioms`), gives for each theorem in the table:

```text
'Observers.car' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.U_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.D_add_M' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.D_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.M_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.D_M' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.M_D' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.UDU' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.D_cr' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.galois' depends on axioms: [propext, Classical.choice, Quot.sound]
'Observers.OI1' depends on axioms: [propext, Quot.sound]
```

Earlier scratch runs of the same proofs: `…-142212-verify_observers` and
`…-145313-observers_module_check`. CI does not build Lean.

**What the Lean statements say.** Each theorem holds for every commutative ring $`R`$, every
$`R`$-module $`M`$ (the 1-forms), every $`a, b \in M`$, every $`d \in M^*`$ and every form
$`x`$, with $`s = d(a)`$ and $`\beta = d(b)`$. Oziewicz's case is $`M = V^*`$ and
$`d = \mathrm{ev}_X`$; the theorems do not need $`M^{**} = M`$, a basis or a dimension. `OI1`
holds in every $`R`$-algebra in which 2 is invertible. That these are the statements of
*Magnetismo* and of the ladder notes is a reading of those texts, as in the Source column.
These proofs share no code with the FriCAS run of §3.3 or with the Sage checks of
[`cartan_calculus_in_sympy.md`](cartan_calculus_in_sympy.md) §13.6.

**Routes for the package**, in the order of fricas-symbolic's plan:

1. **Mirror and differential test.** A Lean mirror of the `FreeClifford` product of §5,
   evaluated into Mathlib's `CliffordAlgebra` by `lift`, with the theorem that evaluation is a
   homomorphism (N1); canonicity (N2) needs a basis theorem for Clifford algebras of free
   modules, whose state in Mathlib should be checked first. The same pseudo-random words are
   normalised by Spad and Lean and compared by checksum.
2. **Induction over generators** (W4). `CliffordAlgebra.induction` reduces a statement about
   all forms to scalars, generators, products and sums; it is the step from `D_cr` (a 1-form
   $`b`$) to the derivation property for every form, which FriCAS cannot take.
3. **Faithfulness** (FS-Q1), for a free module of finite rank.
4. **Cartan's calculus** (M4), where Mathlib's support (Kähler differentials, derivations)
   is weakest; to be assessed, not promised.

**What Lean cannot settle**, as in fricas-symbolic: the display, the parser and FriCAS's own
behaviour, which stay with the FriCAS tests; and the match between a Lean statement and
Oziewicz's text, which is an interpretation and is said in words next to each theorem.

The wish W6 changes accordingly: fricas-symbolic's experience is that a mirror with a
differential test, and theorems about the normaliser, catch more than exporting proof traces
would.

### 10.4 The shared layer (proposal)

Bill Page decided on 2 December 2026 to share foundational code with fricas-symbolic, and to
factor out noncommutative and anticommutative expressions and algebras other than
`Expression`. This section proposes what that layer contains. fricas-symbolic's rule is
specification first, so each item becomes a decision record there before any code.

**What is already general.** Terms as `InputForm` trees, the term order $`\prec`$, the
admissibility check of a group list, the read-back from `InputForm`, `Unittest` practice, and
`InputFormEvaluation(D)` for any `D : Ring`. Its Lean theorem E4 already shows that
evaluation into a noncommutative ring respects the groups that do not assume commutativity,
and that $`x y \to y x`$ fails for 2×2 matrices.

**What is to be factored out.**

1. **Groups per operator.** fricas-symbolic's `commutativity` and `associativity` act on
   $`+`$ and $`\cdot`$ together. A noncommutative algebra needs them separately: $`+`$
   commutative, $`\cdot`$ associative but not commutative.
2. **Three new rungs**, each a free algebra with a known basis, so each normaliser builds a
   canonical form, as decision 0008 requires:

   | Rung | Relations on the product | Free algebra | FriCAS container | Mathlib |
   |----|----------|-------|------------|----------|
   | NC | associative, distributive, scalars central | $`K\langle X\rangle`$ | `XDistributedPolynomial` | `FreeAlgebra` |
   | Graded | atoms with a parity; odd atoms anticommute and square to zero | free graded-commutative algebra | none (W2) | `ExteriorAlgebra` with `MvPolynomial` coefficients |
   | Clifford | odd atoms with $`x y + y x = B(x, y) + B(y, x)`$, $`B`$ as data | $`Cl(W_X, B)`$, Chevalley basis | `CliffordAlgebra` (fixed rank only) | `CliffordAlgebra`, `changeForm` |

   The Clifford rung with $`B = 0`$ is the Graded rung without even atoms; the graded rung over
   even atoms alone is fricas-symbolic's Ring rung.
3. **Targets other than `Expression`.** `eval` in the style of `SymbolicTermFunctions2(R, A, D)`,
   with the category check extended: `D : Ring` and `Algebra R` for NC; for the graded and
   Clifford rungs FriCAS has no category asserting the relations (W3), so `eval` accepts
   `D : Algebra R` and checks the relations on the images of the generators when it is called.
4. **Lean.** The same pattern as fricas-symbolic's R4 and E2, with Mathlib's `FreeAlgebra`,
   `ExteriorAlgebra` and `CliffordAlgebra` and their `lift` in place of `MvPolynomial` and
   `aeval`.

**What stays in this package**: generator kinds (vector, covector, Clifford), pairings and
side conditions, the operator algebra and its action on forms, idempotents, rank-one maps and
traces, Lie–Rinehart algebras and Cartan's calculus.

**A later rung**, beyond the free algebras listed: the universal enveloping algebra of a
Lie–Rinehart pair, words in vector fields and scalars modulo $`X f - f X = X(f)`$, which is
where operators such as $`L_X`$ live (§3.4). Its normal form (Rinehart's
Poincaré–Birkhoff–Witt theorem, for a projective module of vector fields) would make it a
rung too, but it needs the bracket of the generators as data.

## References

- Z. Oziewicz, "From Grassmann to Clifford", in J. S. R. Chisholm and A. K. Common (eds.),
  *Clifford Algebras and Their Applications in Mathematical Physics*, NATO ASI Series C 183
  (Reidel, 1986), pp. 245–255, <https://doi.org/10.1007/978-94-009-4728-3_20>; as read in
  [`grassmann_to_clifford.md`](grassmann_to_clifford.md).
- Z. Oziewicz, *Cálculo sin infinitesimales* (draft, March 2005) and *Magnetismo e
  Electricidad* (version of 18 July 2020); English translations by Bill Page (2026), private
  repository; see [`magnetismo.md`](magnetismo.md) for a public summary of the latter.
- C. Chevalley, *The Algebraic Theory of Spinors* (Columbia University Press, 1954).
- G. S. Rinehart, "Differential forms on general commutative algebras", *Trans. Amer. Math.
  Soc.* 108 (1963) 195–222, <https://doi.org/10.1090/S0002-9947-1963-0154906-3>.
- J.-L. Koszul, "Crochet de Schouten–Nijenhuis et cohomologie", *Astérisque*, numéro hors
  série (1985) 257–271.
- J. Huebschmann, "Lie–Rinehart algebras, Gerstenhaber algebras and Batalin–Vilkovisky
  algebras", *Ann. Inst. Fourier* 48 (1998) 425–440,
  [arXiv:dg-ga/9704005](https://arxiv.org/abs/dg-ga/9704005).
- R. Abłamowicz and B. Fauser, "Mathematics of CLIFFORD: a Maple package for Clifford and
  Grassmann algebras", *Adv. Appl. Clifford Algebras* 15 (2005) 157–181,
  [arXiv:math-ph/0212031](https://arxiv.org/abs/math-ph/0212031).
- FriCAS, <https://fricas.github.io>; API documentation of `CliffordAlgebra`,
  `XDistributedPolynomial`, `LiePolynomial`, `GroebnerPackage`, `Unittest` at
  <https://fricas.github.io/api/>.
- E. Wieser and U. Song, "Formalizing geometric algebra in Lean", *Adv. Appl. Clifford
  Algebras* 32 (2022), [arXiv:2110.03551](https://arxiv.org/abs/2110.03551).
- B. Page and Claude, fricas-symbolic, <https://github.com/billpage/fricas-symbolic>, commit
  `73bb9b7` (specification `docs/spec/sexpr-spec.md`, decisions 0008–0015, Lean plan
  `docs/plans/lean-presentation-axioms.md`).
- F. Baader and T. Nipkow, *Term Rewriting and All That* (Cambridge University Press, 1998).
- The Mathlib Community, "The Lean mathematical library", *CPP 2020*,
  <https://doi.org/10.1145/3372885.3373824>; `Mathlib.LinearAlgebra.CliffordAlgebra`.
- [`cartan_calculus_in_sympy.md`](cartan_calculus_in_sympy.md) (the project's methods and
  their cross-checks with Maple and SageMath).
