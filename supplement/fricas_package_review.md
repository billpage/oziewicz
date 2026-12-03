# Review of the operator-calculus package specification, from the FriCAS side

> **Provenance.** Written on 2 December 2026 by Claude in a separate conversation (the FriCAS
> implementation side), and added here on 3 December 2026, unchanged except for spaces
> around three slashes that GitHub's math rendering needs.
> The FriCAS runs it names are probes on Bill Page's server, not recorded runs. The response is
> [`fricas_package_review_response.md`](fricas_package_review_response.md).

**Reviewed:** `supplement/fricas_package_spec.md` in `billpage/oziewicz` at commit `8659a1a`
(2 December 2026), with its companion `src/verify_free_clifford.input`, and
`billpage/fricas-symbolic` at `73bb9b7`. Abbreviations below follow the spec: FS-R*n* are its
requirements, FS-T1 its universality statement, FS-Q1 its faithfulness question, T*n* its test
corpus, M*n* its milestones.

**FriCAS runs** (release 1.4.0, 2 December 2026, on STRIX; saved under
`fricas-work/host-runs/`): `20261202-205731-ozpkg-survey`, `20261202-205751-ozpkg-param-probe`,
`20261202-205800-ozpkg-param-probe2`, `20261202-205852-ozpkg-derham-probe`, `20261202-211840-ozpkg-fock-examples`, `20261202-213230-ozpkg-gamma-vacuum`. These are probes,
not recorded runs: nothing here is cited as a test.

## 1. Verdict

The foundation is right and should not change: an operator identity is decided in the
Clifford algebra $`Cl(W_S, B)`$ of the **free** module on the named generators, and by the
universal property (FS-T1) it then holds in every rank over every commutative ring. The
normal form (Chevalley's basis, which for $`\mathrm{cr}`$ / $`\mathrm{ev}`$ generators is Wick
ordering) makes equality decidable without any completion.

What should change is how much is built around it. Several parts of §5 add machinery that
FriCAS either does not support well or that the free model makes unnecessary. Taking them out
makes the first domain smaller, and the one algebra acts on both forms and multivectors
(S3, revised). The suggestions are S1–S12 below; S1–S4 and S12 are the ones that change the design.

## 2. Suggestions

### S1. Make the bilinear form symbolic, not a type parameter

§5 proposes `FreeClifford(R, S, A, B)` with `B : (S, S) -> R` a function. FriCAS does accept
a function as a domain argument (run `…-205800-ozpkg-param-probe2`: a test domain
`FormParamTest(Polynomial Integer, f)` instantiates and calls `f`). But the type is then
identified by the closure: `FormParamTest(P, f)` and `FormParamTest(P, g)`, with `f` and `g`
textually identical, are different domains, the interpreter cannot compare them (`=` on `Type`
is not available), and values cannot pass between them.

The free model does not need $`B`$ as data at all. Let every value $`B(x, y)`$ that the kinds
of $`x`$ and $`y`$ do not force to zero be an **indeterminate** $`b_{xy}`$ of the scalar ring.
That *is* the universal case: any concrete form is a specialisation
$`\psi : R \to F,\ b_{xy} \mapsto \bar b_{xy}`$, and FS-T1 is the statement that
$`\psi`$ extends to the algebra. Side conditions and definitions ($`\alpha X = 1`$,
$`g(X, X) = -1`$, $`\gamma = \alpha + f\beta`$) are then maps on coefficients, which FriCAS
already has (`map : (R -> R, %) -> %` in `FreeModule`). The domain becomes
`FreeClifford(R)` with one parameter.

The **kinds** of generators fix which atoms are zero:

| $`B(\text{left}, \text{right})`$ | covector $`\eta`$ | vector $`y`$ |
|---|---|---|
| covector $`\xi`$ | $`0`$ | $`0`$ |
| vector $`x`$ | $`\eta x`$ (atom) | $`0`$ |

with the generator order "all covectors, then all vectors", each family by name. The
generators are the named covectors and vectors themselves, the span $`W`$ of HH7(1);
$`\mathrm{cr}`$ and $`\mathrm{ev}`$ are how they act on a module (S3). On forms a covector $`\xi`$
acts as $`\mathrm{cr}_\xi`$ and a vector $`x`$ as $`\mathrm{ev}_x`$, and this order is Wick order.
With this table Chevalley's product gives
$`\mathrm{ev}_x \mathrm{cr}_\xi + \mathrm{cr}_\xi \mathrm{ev}_x = \xi x`$, and
$`\mathrm{cr}\,\mathrm{cr}`$ and $`\mathrm{ev}\,\mathrm{ev}`$ anticommuting, exactly the relations of
§3.2. *The first version had a third kind, Clifford generators with atoms $`b_{uv}`$; S12
replaces it by $`\gamma_v = e_v + i_{\phi v}`$, with $`b_{uv} = (\phi u)(v)`$.*

### S2. A generator domain is needed: FriCAS confuses generator symbols with scalar symbols

The spec's `GeneratorSymbol` is justified, and for a reason the spec does not give. In
`XDistributedPolynomial(Symbol, Polynomial Integer)`, the free algebra FriCAS already has,
both generators and scalars are written as symbols, and the interpreter picks either reading
(run `…-205751-ozpkg-param-probe`):

- `'a :: XDistributedPolynomial(Symbol, Polynomial Integer)` became the **scalar** `a`
  (`retractIfCan` to `Polynomial Integer` succeeds);
- with `xa`, `xb` built as generators, `(s*xa*xb - xb*xa)^2` returned
  `b*a*b*a-b*a*s*a*b-s*a*b^2*a+s*a*b*s*a*b`: the scalar `s` became a **generator** in the
  middle of the words.

So generators must be a type of their own, with no coercion from `Symbol`, built by
`covector(alpha)`, `vector(X)` (Clifford generators are defined elements, S12). All generators can be **odd**: an even generator that
commutes with everything is a scalar and belongs in $`R`$.

### S3. Forms and multivectors are two modules of the same algebra

*Revised the same evening, after Bill's question: the first version said "the words with only
$`\mathrm{cr}`$ are the forms and those with only $`\mathrm{ev}`$ are the multivectors". The
first half is right in a precise sense; the second half was wrong for the multivectors the
repository uses; and both halves miss forms and multivectors that are not products of named
1-forms or vectors.*

**The abstract algebra.** Its generators are the named covectors $`\xi, \eta, \dots`$ and
vectors $`x, y, \dots`$ (the span $`W \subset V \oplus V^*`$ of HH7(1)), with
$`\xi \eta = -\eta \xi`$, $`x y = -y x`$ and $`x \xi + \xi x = \xi x \in R`$. It does not yet say
on what it acts.

**On forms** (Oziewicz's operators of (4.7.1)) a covector $`\xi`$ acts as $`\mathrm{cr}_\xi`$ and a
vector $`x`$ as $`\mathrm{ev}_x`$. In the order "covectors left, vectors right" a normal-ordered word
is $`\mathrm{cr}_{\xi_1} \cdots \mathrm{cr}_{\xi_p}\, \mathrm{ev}_{x_1} \cdots \mathrm{ev}_{x_q}`$. The
form module is $`Cl / Cl\,E`$, with $`E`$ the span of the vectors, because
$`\mathrm{ev}_x \triangleright 1 = 0`$; an operator $`a`$ acts on a form $`\omega`$ by

```math
a \triangleright \omega = \pi\big(N(a\,\omega)\big),
```

where $`N`$ is the normal form and $`\pi`$ deletes every word with $`q > 0`$. So a word with
$`q = 0`$ is the operator of left multiplication by the form
$`\xi_1 \wedge \cdots \wedge \xi_p = (\mathrm{cr}_{\xi_1} \cdots \mathrm{cr}_{\xi_p}) \triangleright 1`$.
Example (run `20261202-211840-ozpkg-fock-examples`):
$`\mathrm{ev}_X \mathrm{cr}_\alpha \mathrm{cr}_\beta = (\alpha X)\, \mathrm{cr}_\beta - (\beta X)\, \mathrm{cr}_\alpha + \mathrm{cr}_\alpha \mathrm{cr}_\beta \mathrm{ev}_X`$,
so $`\iota_X(\alpha \wedge \beta) = (\alpha X)\beta - (\beta X)\alpha`$ (T7), and
$`\mathcal D\, \mathrm{cr}_\beta = (\beta X)\, \mathrm{cr}_\alpha - \mathrm{cr}_\alpha \mathrm{cr}_\beta \mathrm{ev}_X`$, so
$`\mathcal D \beta = \beta(X)\,\alpha`$ (magnetismo.md, MG1).

A word with only vectors, $`\mathrm{ev}_Y \mathrm{ev}_X`$, acts on forms as the contraction by a
multivector, $`\iota_{X \wedge Y} = \iota_Y \iota_X`$ (the spec's convention), with scalar part
$`(\alpha X)(\beta Y) - (\beta X)(\alpha Y) = (\alpha \wedge \beta)(X, Y)`$ on $`\alpha \wedge \beta`$
(same run). That is a multivector *as an operator on forms*, not a multivector as an element.

**On multivectors** (*Magnetismo* §4.8, (5.2.5)–(5.2.6), and CS1) the roles swap: a vector
$`x`$ acts as $`\mathrm{cr}_x`$ and a covector $`\xi`$ as $`\mathrm{ev}_\xi`$, and the relation is
again $`\mathrm{ev}_\xi \mathrm{cr}_x + \mathrm{cr}_x \mathrm{ev}_\xi = \xi x`$. The multivector module is
$`Cl / Cl\,C`$ ($`C`$ the span of the covectors), with normal order "vectors left, covectors
right". Example (same run): $`\mathrm{ev}_\zeta \mathrm{cr}_C \mathrm{cr}_P`$ has vector part
$`\zeta(C)\, P - \zeta(P)\, C`$, which is the step $`\mathrm{ev}_\zeta(C \wedge P) = \zeta(C) P - \zeta(P) C`$ in the
proof of CS1 (clock_centre.md). The two normal orders give the same algebra: they differ by the
antisymmetric part of the form, which is Oziewicz's 1986 change of form.

**What words cannot express.** Only forms that are polynomials in the named 1-forms are words
acting on $`1`$. The repository's $`F`$, $`\Omega`$, $`d\alpha`$ and the bivector $`L`$ of CS1 are not.
They need **named elements of higher degree** as further generators of the module: a named
$`k`$-form $`\omega`$, with $`\mathrm{ev}_{x_1} \cdots \mathrm{ev}_{x_j} \omega`$ ($`j < k`$) new forms of degree
$`k - j`$ and the full contraction a scalar atom $`\omega(x_1, \dots, x_k)`$ (sign by the first-slot
convention); dually for a named $`k`$-vector such as $`L`$, where $`\mathrm{ev}_\zeta L`$ is a vector.
CS1, $`\mathrm{ev}_\zeta(L - C \wedge P) = \mathrm{ev}_\zeta L - \zeta(C) P + \zeta(P) C`$, then mixes a named bivector
and a word. Whether that module is free on these elements, with no relations beyond the
anticommutation of the $`\mathrm{ev}`$'s, has to be checked before it is built.

So FS-R3 does not come for free. What comes for free is the operator algebra (FS-R4) and its two
actions on the subalgebras of forms and multivectors generated by named 1-forms and vectors;
`FockOperators` reduces to two `apply` functions. Named higher-degree elements are a second
domain, a module over `FreeClifford`, after step 1.

### S4. Drop the relation-group parameter `A` from the first domain

FS-R4 and §10.2 give `FreeClifford` a list `A` of relation groups with admissibility checks,
as in fricas-symbolic. In fricas-symbolic `A` earns its place because one term language carries
many theories. Here it does not:

- FriCAS 1.4.0 cannot make categories depend on the value of `A` (fricas-symbolic decision
  0011, `System error: formatInfo`), so `A` would not change what the domain exports;
- the three rungs §10.4 lists are already covered: the free algebra $`R\langle S\rangle`$ is
  `XDistributedPolynomial` (it works once generators are not symbols, S2); the Graded rung over
  odd generators is the $`\mathrm{cr}`$-only (or $`B = 0`$) part of `FreeClifford`; the
  Clifford rung is `FreeClifford`. Which relations apply is decided by the generators' kinds.

On sharing (FS-R15): what is general today is fricas-symbolic's *practice*: the evaluation
bridge, the term order, read-back from `InputForm`, `Unittest` with must-fail cases, the Lean
mirror with a differential test. I suggest reversing the order of M1: build `FreeClifford` here
first, then factor out the code that both projects actually share. An abstraction drawn from
two working implementations is safer than one designed in advance for the second.

### S5. `eval` needs two maps, and DeRhamComplex is not a usable target

The universal property sends the atoms as well as the generators: for an $`R`$-algebra
target the atoms must go somewhere. Proposed signature, in `FreeCliffordFunctions2(R, D)`:

```text
eval : (FreeClifford R, R -> D, GeneratorSymbol -> D) -> D      D : Ring
relationsHold? : (List GeneratorSymbol, R -> D, GeneratorSymbol -> D) -> Boolean
```

where the first map $`\psi`$ must land in the centre of `D` (checked on the generators by
`relationsHold?`, since no FriCAS category asserts the Clifford relations, as §10.4 says).

Targets for M0/M1:
- `CliffordAlgebra(n, K, B)`: needs a **field** `K` and a fixed `n` (`)show`, run
  `…-205731-ozpkg-survey`), so the differential test of FS-R13 uses
  `K = Fraction Polynomial Integer`;
- `Matrix K` or `SquareMatrix(2^n, K)` acting on $`\Lambda K^n`$, the coordinate model of
  operators on forms.

`DeRhamComplex` should leave M0: it has no interior product (`)what op interior` finds
nothing), its coefficients are fixed to `Expression(CoefRing)`, and an operator on it is not an
element of any FriCAS domain, so it cannot be an `eval` target (run `…-205852-ozpkg-derham-probe`).
It stays useful later as a check of $`d`$ in coordinates (M4).

### S6. Do not keep the written form in the domain

FS-R4 asks `FreeClifford` to keep the form the user wrote next to its normal form, so that a
statement can be tested "as printed". The test harness already does that: `Unittest`'s
arguments are strings, so `xftestTrue("zero?(cra*M)")` *is* the printed form of
*Magnetismo* (5.2.9). Keeping the written form inside the domain would make `=` either
syntactic (breaking `Algebra R`) or a comparison of a hidden value, the problem that forced
fricas-symbolic into two constructors (decision 0001). The domain should hold normal forms only;
display of Oziewicz's notation (FS-R12) is a matter of `coerce : % -> OutputForm`.

### S7. `=` must return `Boolean`

FS-R9 asks `=` to return true, false or "not decided". In FriCAS `=` is fixed by `BasicType`
as `(%, %) -> Boolean`, and every algebraic category depends on it. In the free model equality
*is* decided, so `=` is just equality of normal forms. A three-valued answer belongs only to
the layers where nothing is decided (Cartan, M4), as a package function such as
`decide : (…) -> Union(Boolean, "undecided")`.

### S8. FS-Q1 has a short answer, with a better rank bound

**Claim (sketch, to be checked).** Let the generators be $`\mathrm{cr}_{\xi_1}, \dots,
\mathrm{cr}_{\xi_k}`$ and $`\mathrm{ev}_{x_1}, \dots, \mathrm{ev}_{x_l}`$, with pairing atoms
$`p_{ij} = \xi_i x_j`$ independent indeterminates over $`\mathbb Z`$, $`R = \mathbb Z[p_{ij}, \dots]`$,
$`K`$ its fraction field, $`r = \min(k, l)`$ and $`n = \max(k, l)`$. Then the free model acts
faithfully on $`\Lambda(K^n)^*`$, and an identity that fails in the free model fails for
operators on forms of rank $`n`$ with numerical covectors and vectors over $`\mathbb Q`$.

The spec expected rank $`|S| = k + l`$; $`\max(k, l)`$ suffices.

*Sketch.*
1. **Change of basis.** $`\mathrm{cr}_\xi`$ is linear in $`\xi`$ and $`\mathrm{ev}_x`$ in
   $`x`$, so $`GL_k(K) \times GL_l(K)`$ acts on the generators preserving the kinds and the
   table of S1, and normal-ordered words in the new generators are again a $`K`$-basis. The
   $`k \times l`$ matrix $`P = (p_{ij})`$ has rank $`r`$ over $`K`$ (its leading
   $`r \times r`$ minor is a nonzero polynomial), so new generators $`c_1, \dots, c_k`$
   (combinations of the $`\mathrm{cr}`$'s) and $`e_1, \dots, e_l`$ (of the $`\mathrm{ev}`$'s)
   can be chosen with $`\{e_j, c_i\} = \delta_{ij}`$ for $`i, j \le r`$ and $`0`$ otherwise.
2. **Realisation.** Let $`\varepsilon_1, \dots, \varepsilon_n`$ be a basis of $`(K^n)^*`$ and
   $`v_1, \dots, v_n`$ the dual basis. Send $`c_i \mapsto \mathrm{cr}_{\varepsilon_i}`$
   ($`i \le k`$), $`e_j \mapsto \mathrm{ev}_{v_j}`$ ($`j \le r`$) and
   $`e_j \mapsto \mathrm{ev}_{v_{k + j - r}}`$ ($`r < j \le l`$; this case occurs only when
   $`l > k`$, and then $`k + j - r \le l = n`$). The pairings are $`\varepsilon_i(v_j)`$, which
   match step 1. Undoing the change of basis gives covectors $`\xi_i`$ and vectors $`x_j`$ in
   $`K^n`$ with $`\xi_i x_j = p_{ij}`$ exactly.
3. **Independence.** Suppose $`\sum_{I, J} c_{IJ}\, \mathrm{cr}_{\varepsilon_I}\, \mathrm{ev}_{v_J} = 0`$
   as an operator, not all $`c_{IJ} = 0`$, where $`I`$ and $`J`$ run over increasing index sets
   and $`\varepsilon_I = \varepsilon_{i_1} \wedge \cdots`$. Pick $`J`$ of least size with some
   $`c_{IJ} \ne 0`$ and apply the operator to $`\varepsilon_J`$. Every term with
   $`|J'| > |J|`$ gives $`0`$, and so does every $`J' \ne J`$ with $`|J'| = |J|`$, because some
   $`v_{j'}`$ then pairs to zero with every factor of $`\varepsilon_J`$. What remains is
   $`\pm\sum_I c_{IJ}\, \varepsilon_I = 0`$, so all $`c_{IJ} = 0`$ for this $`J`$: a
   contradiction.
4. **From $`K`$ to numbers.** The free model over $`R`$ is a free $`R`$-module, so it embeds in
   its extension to $`K`$, which acts faithfully by 3. A nonzero element has a nonzero matrix
   entry, a rational function of the atoms; a rational point that avoids its zeros and the
   denominators of step 1 gives a counterexample over $`\mathbb Q`$.

For Clifford-kind generators the question does not arise: $`Cl(W_S, B)`$ with atomic $`B`$ is
itself the Clifford algebra of a free module of rank $`|S|`$, so a failure in the free model
is already a failure in a concrete algebra. This sketch should be recorded twice before the
notes rely on it: a FriCAS test that a free-model failure (T9 reversed, say) fails in rank
$`\max(k, l)`$ on numerical data, and a Lean proof (route 3 of spec §10.3).

### S9. Scalars (spec open question 3): both, by a parameter

The parameter can be `R : Join(CommutativeRing, RetractableTo Symbol)`, which gives the
`coerce : Symbol -> R` needed to create atoms. `Polynomial Integer`,
`Fraction Polynomial Integer` and `Expression Integer` all qualify (run `…-205731-ozpkg-survey`).
Use `Polynomial Integer` (or `Polynomial Fraction Integer` when $`\tfrac12`$ is needed, as in
P3) for decidable work and Gröbner bases, and `Expression Integer` where OI3 needs
$`\cosh`$. Atoms can be scripted symbols: `subscript('B, [a, X])` displays as `B[a, X]`, is
ordered totally against `B[X, a]` (one of `<`, `>` holds), and goes to `InputForm` as
`(script B …)`. Their display in Oziewicz's notation ($`\alpha X`$) is a question of the
output layer.

### S10. Scope of the first implementation

With S1–S3, M1 shrinks to three constructors (`GeneratorSymbol`, `FreeClifford(R)`,
`FreeCliffordFunctions2(R, D)`) and covers more of the corpus: T1–T5, T7–T15 (with `apply`
from S3 and side conditions as coefficient maps). T28 and T29 need the named bivector $`L`$ and so the module of named elements of S3. T6 needs the induction W4 (Lean),
T16 needs $`\gamma_v`$ as a defined element (easy), T17 exponentials of nilpotents (M2).

For M4 (Cartan), a split would give a usable intermediate step: **M4a**, operators
$`d, \iota_X, L_X, \mathrm{cr}_\xi`$ for named vector fields, with brackets of named fields as
new generators, modulo Cartan's relations $`[d, d] = 0`$, $`[d, \iota_X] = L_X`$,
$`[L_X, \iota_Y] = \iota_{[X, Y]}`$, $`[L_X, L_Y] = L_{[X, Y]}`$ and no function
coefficients (T21–T23); **M4b**, the full Lie–Rinehart layer of §3.4 with functions
(T20, T24–T27).

### S11. Where the code lives (spec open question 2)

The code should be BSD-3-Clause: FriCAS takes only BSD, fricas-symbolic is BSD, and S4 means
code will move between the two. The oziewicz repository is AGPL, so the package needs its own
repository, laid out like fricas-symbolic (`src/algebra`, `src/input`, `docs/decisions`,
`make check` with the release binary in CI, `lean/`). The spec and its readings of Oziewicz's
texts can stay in oziewicz as the requirements document.

### S12. What *From Grassmann to Clifford* changes (added 2 December, after Bill's question)

`supplement/grassmann_to_clifford.md` reads Oziewicz (1986) and its sequel (1997) together with
Jadczyk (2021) and Sobczyk. Its conclusion (§13.1): what is given without any choice is the
**evaluation pairing** of covectors on vectors; the Grassmann algebra is its Fock space; a
metric is a choice of subspace, the graph of $`\phi : \mathcal V^1 \to \Lambda^1`$, of the
doubled space $`\mathcal V^1 \oplus \Lambda^1`$. Four consequences for the design.

**1. The primary domain is the evaluation algebra.** Its generators are named vectors and
covectors, its one relation is the pairing (1986 eq. (16)): the Clifford algebra of the doubled
space with the neutral form $`Q(x, \alpha) = \alpha x`$ (eq. (22); Sobczyk's global duality,
$`G_{n,n}`$). Forms and multivectors are its two Fock modules (S3). This is S1–S3 as revised,
now with its source in Oziewicz's own text.

**2. Clifford generators are not a separate kind.** A Clifford generator is
$`\gamma_v = e_v + i_{\phi v}`$ (eq. (23.2)): a vector $`v`$ together with a named covector
$`\phi v`$, acting on multivectors. The atoms $`b_{uv}`$ of the first S1 are the evaluations
$`(\phi u)(v)`$. The relations follow from (16):
$`\gamma_u \gamma_v + \gamma_v \gamma_u = (\phi u)(v) + (\phi v)(u)`$ and $`\gamma_u^2 = (\phi u)(u)`$
(eqs. (21)–(22)). The Clifford product of multivectors is $`u \cdot w = \gamma_u w`$ (eq. (23)),
i.e. the vacuum image of a $`\gamma`$-word. Checked (run
`20261202-213230-ozpkg-gamma-vacuum`): in the evaluation algebra with generators
$`\mathrm{cr}_u, \mathrm{cr}_v, \mathrm{cr}_w`$ and $`\mathrm{ev}_{\phi u}, \mathrm{ev}_{\phi v}, \mathrm{ev}_{\phi w}`$,
the words without $`\mathrm{ev}`$ in $`\gamma_u \gamma_v \gamma_w`$ have coefficients
$`[0, (\phi v)(w), -(\phi u)(w), (\phi u)(v), 0, 0, 0, 1]`$ on $`1, u, v, w, u \wedge v, u \wedge w, v \wedge w, u \wedge v \wedge w`$,
equal to those of $`e_1 e_2 e_3`$ in FriCAS's `CliffordAlgebra(3, K, P)` with $`P_{ab} = (\phi a)(b)`$,
and different from those with $`P^T`$. So question Q3 is answered: a Clifford generator neither
anticommutes with $`\mathrm{cr}`$ / $`\mathrm{ev}`$ nor pairs through new atoms; it is a defined element. The
spec's Clifford algebras (P3, T14–T17) become "the vectors $`v`$ with $`\phi = g + \omega`$ given",
and the bodies $`X, Y, Z`$ of OI1–OI3 are vectors with $`g(X, X) = 1`$.

For speed, the subalgebra generated by the $`\gamma_v`$ can still have its own domain: the
Grassmann algebra of the named vectors with Chevalley's product for $`B = \phi`$ (the
"Clifford algebra of multivectors" of 1997), $`2^k`$ words for $`k`$ vectors instead of $`4^k`$.
It shares the product code with the evaluation algebra, and $`\gamma`$ embeds it (the map is
injective, HH7(1)).

**3. The antisymmetric part of $`\phi`$ is a gauge, and so is the choice of normal order.** By
§10.3–§10.4 and §12.3, the algebra depends only on $`g`$; $`\omega`$ changes which elements are called
$`k`$-vectors, through the isomorphism $`e^{i_\omega}`$. The S1 table is itself a triangular $`\phi`$ on
the doubled space, which §12.3 identifies with normal ordering, and the two normal orders of S3
(forms, multivectors) are two such triangular forms with the same symmetric part. Consequences:
normal forms, and the canonicity property (N2), are relative to a fixed $`\phi`$; two results
computed with different $`\omega`$ must be compared through $`e^{i_\omega}`$, not by their normal forms; and
`gauge(omega)` (FS-R5, T17; Mathlib's `changeForm`) should be an exported isomorphism with
tests, not only a test case.

**4. Operators of every degree are Oziewicz's, and give tests.** The 1986 paper defines $`e_x`$ and
$`i_x`$ for $`x`$ of any degree, the pairing by determinants (3), $`i_{x \wedge y} = i_y \circ i_x`$ (12),
the antiderivation rule (13) and the composite-pair commutator (17). These are the operations
the named higher-degree elements of S3 need, with the conventions already fixed, and they go
into the corpus: (3) as the vacuum value of a word (§13.3; the run
`20261202-211840-ozpkg-fock-examples` gave $`(\alpha \wedge \beta)(X \wedge Y) = \det[\alpha^i x_j]`$),
(12) with its reversed order as a must-fail, (13) for a named form of degree 2 and 3, (17) for
a named 2-form, and the idempotent family (30)–(31) with its redundant third line as a test of
FS-R10(e). A metric in FS-R7 is then $`\phi`$ extended to the algebra map $`\Lambda\phi`$ from multivectors
to forms (after eq. (25)), which is what T19's intertwining compares.

What does not change: the free model, FS-T1, S4–S11. The thesis that the Grassmann pair is
"primary" is a claim of priority (§13.1, item 3) and has no consequence for the code beyond
choosing which algebra is built first; on that it agrees with this review.

## 3. Questions for Bill before step 1

- **Q1.** Accept S1 (symbolic form, `FreeClifford(R)` with no `B` parameter) and S4 (no `A`
  parameter, `FreeClifford` built here before the shared layer)? Both depart from FS-R4 and
  the M1 order of FS-R15.
- **Q2.** A new BSD repository for the package (S11)? Name, for example
  `billpage/fricas-oziewicz` or `billpage/fricas-operators`.
- **Q3.** ~~Should Clifford-kind generators pair with $`\mathrm{cr}`$ / $`\mathrm{ev}`$ through atoms,
  or anticommute with them?~~ Answered by S12: neither; $`\gamma_v = e_v + i_{\phi v}`$ is a defined
  element.

## 4. Proposed step 1

1. `GeneratorSymbol`: kind (`covector`, `vector`) and name, the total order of S1;
   no coercion from `Symbol`.
2. `FreeClifford(R)`: `Rep := FreeModule(R, List GeneratorSymbol)` keyed by increasing
   generator lists (`List` of an ordered set is ordered, run `…-205731`); Chevalley's product
   (spec §5) with the atoms of S1; `Algebra R`; the two `apply` functions of S3 (forms and
   multivectors); `map` on coefficients for side conditions; `gamma(v, phiv)` for
   $`\gamma_v = e_v + i_{\phi v}`$ (S12).
3. Tests in `Unittest` form: P1–P3 of `verify_free_clifford.input` restated without
   `CliffordAlgebra` (P3 through $`\gamma`$ with $`\phi`$ symmetric), with the same four must-fail
   cases; the vacuum identity of S12 for $`\phi`$ and its must-fail with $`\phi^T`$; the relations of the table of S1 with
   must-fail variants (wrong sign, wrong order); and the random-word differential test against
   `CliffordAlgebra(n, Fraction Polynomial Integer, B)` for $`n = 1, \dots, 6`$ through `eval`.
