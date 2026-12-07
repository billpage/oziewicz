# Cislo, Oziewicz and Page, *Exponential of endomorphism with minimal polynomial* (2014–2023)

> A summary, verification and extension of the last joint paper of Jerzy Cisło, Zbigniew Oziewicz and Bill Page, begun in September 2014 and published in 2023 as Chapter 5 of the memorial volume *Scientific Legacy of Professor Zbigniew Oziewicz*. The paper writes $`\exp X`$ for an endomorphism with minimal polynomial of degree $`n`$ as a polynomial $`\sum_{i<n} g_i X^i`$ and gives the $`g_i`$ as functions of the roots, up to degree four, with multiple roots, and applies them to isometries and the Lorentz factor. Its Main Result is Lagrange interpolation of $`e^x`$ at the roots, and its multiple-root formulas are the confluent (Hermite) case (EE1). 109 exact checks confirm the formulas with three misprints: a sign in (28), a sign in $`g_0`$ of (79), and a sign that runs through (94), (95) and (97), where $`(b \wedge b)^2 = +4\det(b \circ g)`$ (EE3, EE5, EE9). Two statements need a hypothesis: the companion-matrix basis of Corollary 2.1 needs $`\deg m_X = \mathrm{rank}\, E`$, and Observation 2.1 (the degree of $`m_{\exp X}`$ is that of $`m_X`$) fails when two roots differ by a non-zero multiple of $`2\pi i`$, for example a rotation by $`\pi`$ (EE2, EE4). The extensions answer what the paper and its correspondence left open. The paper's rescaled endomorphisms are $`\sinh X`$, which answers Problem 6.2, and Problem 6.3 is realised by a rotation of $`\mathbb{R}^4`$ through $`\pi`$ and $`2\pi`$ (EE6). Oziewicz's question of June 2016, why some group polynomials have quadratic relations and others do not, has the answer that the relations exist exactly when the roots are symmetric under $`r \mapsto -r`$, which holds for every isometry generator. The relations are then the equations of the whole commutative group of isometries that are polynomials in $`X`$, of dimension $`\lfloor n/2 \rfloor`$, not of the curve $`\exp(tX)`$ (EE7, EE8, Lean). In dimension 4 with a Lorentz metric the minimal polynomials of generators are four, including $`x^3`$ (EE10). The second candidate in (98) for the Lorentz factor is right when $`b`$ is the bivector of $`\sinh X`$ (EE11). Oziewicz and Lounesto, who disagreed in 2014 about confluent limits, were both right (EE12).

**Status.** Supplement (summary, verification and extension of a published paper; not a ladder
step). Labels use the prefix **EE**. Companion files: SymPy
[`src/verify_exponential_endomorphism.py`](../src/verify_exponential_endomorphism.py), Lean
[`lean/Oziewicz/ExponentialEndomorphism.lean`](../lean/Oziewicz/ExponentialEndomorphism.lean),
FriCAS [`src/verify_exponential_endomorphism.input`](../src/verify_exponential_endomorphism.input),
the 2014 FriCAS script [`src/sandbox_exp_of_end.input`](../src/sandbox_exp_of_end.input) and
[`src/compare_fricas_exponential.py`](../src/compare_fricas_exponential.py) (§9a).
Requested by Bill Page, 6 December 2026. **Bill Page is a co-author of the paper.** The text read
is the LaTeX source `CisloOziewiczPage2022R3.tex` that Bill Page sent to J. Cruz Guzmán on 14 July
2022, the last revision before acceptance, found as an attachment in Bill Page's mail. Bill Page's
computer was not linked to this session, and a search of his Google Drive for the title found
nothing, so no later local copy was compared. The mathematics of R3 agrees with the publisher's
proofs of 15 May 2023 (pp. 85–106), whose equation and theorem numbers are used here. The printed
chapter itself was not seen. In June 2023 the authors agreed to drop the references that the text
does not cite (Bill Page's reply to the publisher's query, 14 June 2023), so its reference list
is shorter than that of the proofs. The chapter is © World Scientific and is not committed; nor
is the LaTeX. **Every statement of what the paper says is a reading.** The correspondence was
read in Bill Page's mail, for background only. Drafted with Claude (Anthropic) and subject to
review.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/exponential_endomorphism.pdf)

**Notation.** $`F`$ is a commutative ring (the paper: an integral domain), $`E`$ an $`F`$-module and
$`X \in \mathrm{End}_F E`$ with minimal polynomial

```math
m_X(x) = \prod_{j=1}^{n} (x - r_j) = x^n - k_{n-1} x^{n-1} - \dots - k_1 x - k_0 . \qquad (3)
```

The group polynomial is $`\exp X = \sum_{i=0}^{n-1} g_i X^i`$ (8); $`e_k`$ is the $`k`$-th
elementary symmetric polynomial, and $`E_j = e^{r_j}`$. Whenever $`\exp`$ appears, $`F`$ is
$`\mathbb{R}`$ or $`\mathbb{C}`$ (or any setting where the series converges); the purely
algebraic statements (EE3, EE6, EE7, EE8) hold over any commutative ring and are proved so in
Lean. For an isometry, $`g : E \to E^*`$ is a symmetric isomorphism and $`X`$ is $`g`$-antisymmetric,
$`X^{\mathsf T} g + g X = 0`$, the paper's $`X^* \circ g + g \circ X = 0`$ (Corollary 9.1).

---

## 0. What this supplement inherits and retracts

**Inherits.** Nothing from the ladder. The metric $`g`$ and the language of isometries are those of
[`isometry_trivector.md`](isometry_trivector.md); the link problem of §10 of the paper, (106)–(107),
is the boost-link of [`bodies_first.md`](bodies_first.md) (RV3) and of IT13.

**Retracts.** Nothing.

---

## 1. The paper and its history

Published: J. Cisło, Z. Oziewicz and W. S. Page, "Exponential of Endomorphism with Minimal
Polynomial", Chapter 5 of *Scientific Legacy of Professor Zbigniew Oziewicz: Selected Papers from
the International Conference "Applied Category Theory Graph-Operad-Logic"*, Series on Knots and
Everything, World Scientific 2023, pp. 85 ff.,
[doi:10.1142/9789811271151_0005](https://doi.org/10.1142/9789811271151_0005).

The record in Bill Page's mail:

| Date | Event |
|---|---|
| 11–24 Sep 2014 | The formulas are computed with Bill Page's FriCAS program on the wiki page [`SandBoxExpOfEnd`](https://wiki.fricas.org/SandBoxExpOfEnd) (cited as ref. Page 2014 at its old address; 18 revisions, §9a). Discussion of whether a degree-4 polynomial with roots $`r, ir, -r, -ir`$ has distinct roots (it has), of isoclinic rotations, and of Lounesto's remark on the limit of coinciding roots (§9). |
| 24 Sep – 5 Oct 2014 | Oziewicz answers an invitation from the *Journal of Generalized Lie Theory and Applications* (OMICS) and submits; a manuscript number is assigned. |
| 28 Jun – 2 Jul 2016 | Revision R2. Oziewicz asks why the general cubic (then (3.1)) has no quadratic relation like that of Example (then) 3.1, and why the inverse of $`\exp X`$ seems not to be $`\exp(-X)`$; after Cisło recalls that it must be, he finds the slip himself on 2 July: the $`g_i`$ for $`-X`$ are other functions because $`-X`$ has the roots $`-r_j`$. His wish for the quadratic relation of every group polynomial stays open (§6). |
| 3–5 Jul 2016 | J. Kocik asks whether every endomorphism has Bourbaki's companion matrix (then (2.4)); Oziewicz adds an explanation from Bourbaki (§3, EE2). |
| 6–7 Jul 2016 | The journal's publication and withdrawal charges. Oziewicz writes that almost all the formulas were already in Yamaleev's papers of 2005 and that Yamaleev preferred to be cited rather than be a co-author. The paper is not published there. |
| Jun 2021 | R. Yamaleev proposes publication in the proceedings of the Oziewicz memorial conference (GOL 2021). |
| Jun – Jul 2022 | Review (submission 23): one report recommends publication and asks for a shorter abstract that mentions the history, and no table of contents. Revisions R1 (24 Jun), R2 (11 Jul, macros removed), R3 (14 Jul, World Scientific theorem environments; "Example" becomes "Problem"); accepted 15 Jul. Cisło, as first author, agreed that Bill Page carry this out (14 Jun). |
| May – Jun 2023 | Proofs; the uncited references are dropped. |

## 2. What the paper claims (a reading)

§1 introduces the group polynomial (Euler polynomial) and Yamaleev's multi-gonometry. §2 defines
the minimal polynomial (1)–(3), Bourbaki's companion matrix $`U(k)`$ (5)–(7) (Corollary 2.1),
Observation 2.1, that $`m_{\exp X}`$ has the roots $`e^{r_j}`$ and the same degree (9), and the
**Main Result**: for distinct roots

```math
g_i = (-1)^{i+n+1} \sum_{j=1}^{n} \frac{e^{r_j}}{\prod_{m \ne j} (r_j - r_m)}\, f_{ij}, \qquad
f_{ij} = e_{n-i-1}(r_m : m \ne j) , \qquad (10)\text{–}(11)
```

with a proof through the system $`\dot g = U(k)\, g`$, $`g(0) = (1, 0, \dots, 0)`$ (13)–(18), and
Kauffman's reading of $`m_X(X) = 0`$ as a fixed point $`R_X(X) = X`$ (21)–(24). §§3–5 list the
$`g_i`$ for degrees 2, 3 and 4, with the quadratic relations from $`(\exp X)(\exp -X) = \mathrm{id}`$
for $`x^2 - r^2`$ (29) and $`x^3 - r^2 x`$ (35)–(36), and the rescaled endomorphism
$`\bar X = (\sinh r / r) X`$ with $`\exp X = \mathrm{id} + \bar X + \bar X^2/(1 + \gamma)`$
(39)–(41). §6 treats $`(x^2 - r_1^2)(x^2 - r_2^2)`$: the relations (56), the coefficients (57),
Hanson's decomposition $`X = Y_1 + Y_2`$ (59)–(60), and Problems 6.2 and 6.3. §§7–8 treat multiple
roots. §9 restricts to $`g`$-isometries (85)–(92), parametrises them by a Clifford bivector $`b`$
with $`X = b \circ g`$ (93)–(97), and proposes a Lorentz factor in terms of $`b`$ (98). §10 argues
that the root $`r`$ becomes a relative speed, $`\tanh r = v/c`$, only after the link problem is
solved (106)–(107).

## 3. The Main Result is interpolation (EE1, EE2)

**EE1 (Lagrange–Hermite).** Let $`p`$ be the polynomial of degree $`< n`$ with
$`p^{(k)}(r_j) = e^{r_j}`$ for $`k`$ below the multiplicity of $`r_j`$. Then $`\exp X = p(X)`$, and
for distinct roots

```math
\exp X = \sum_{j=1}^{n} e^{r_j} \prod_{m \ne j} \frac{X - r_m}{r_j - r_m} . \qquad \text{(EE1)}
```

Expanding $`\prod_{m \ne j}(x - r_m) = \sum_i (-1)^{n-1-i} e_{n-1-i}(r_m : m \ne j)\, x^i`$ gives
(10)–(11), since $`(-1)^{i+n+1} = (-1)^{n-1-i}`$. Why $`p(X) = \exp X`$: $`e^x - p(x)`$ vanishes at
each root to its multiplicity, so $`e^x - p(x) = m_X(x)\, q(x)`$ with $`q`$ entire, and
$`m_X(X) = 0`$ (checks A1, for $`n`$ from 2 to 6, with $`E_j`$ free symbols). Every multiple-root
formula of the paper is this Hermite polynomial (Part E), so they can all be written down for any
degree; the paper's sentence that its FriCAS program can go beyond degree four is right (the recorded FriCAS check goes to five roots, §9a), and
needs no program. The paper's second route, the system (14)–(15) with
$`g(t) = \exp(tU)\,c`$, is also right (A3–A6), as is Corollary 2.2, $`m_X(d/dt)\, g_i = 0`$ (A5).
Oziewicz's later remark that the formulas are in Yamaleev (2005) was not checked here; the
interpolation form is the classical Lagrange–Sylvester formula for a function of a matrix.

**EE2 (Corollary 2.1 needs a cyclic module).** The vectors $`v, vX, \dots, vX^{n-1}`$ with
$`v \wedge vX \wedge \dots \ne 0`$ (4) are a basis of the cyclic submodule $`F[X]v`$; they are a
basis of $`E`$, so that $`X`$ has the matrix $`U(k)`$ (7), only when $`n = \mathrm{rank}\, E`$.
The paper's own §9 has the counterexample: a boost generator in dimension 4 has
$`m_X = x(x^2 - r^2)`$ of degree 3 (A11). This is J. Kocik's question of July 2016. Nothing else
in the paper uses the basis: the ODE needs only $`m_X(X) = 0`$ and the minimality of $`m_X`$. Two
smaller points: (2) needs $`F[x]`$ to be a principal ideal domain, so $`F`$ a field (pass to the
fraction field of an integral domain), and Kauffman's $`R_X`$ (22) has the powers $`x^{-1}, \dots`$,
so $`R_X(X) = X`$ (23) needs $`k_0 \ne 0`$, that is $`X`$ invertible.

**EE4 (Observation 2.1 needs a hypothesis).** The roots of $`m_{\exp X}`$ are the $`e^{r_j}`$
(spectral mapping), but the degree is kept only if no two distinct roots have the same
exponential. In general

```math
m_{\exp X}(x) = \prod_{\mu} (x - \mu)^{d_\mu}, \qquad
d_\mu = \max \{\, \text{multiplicity of } r \text{ in } m_X : e^{r} = \mu \,\},
```

because $`\exp`$ of a Jordan block $`J(r, k)`$ is $`e^r`$ times a unipotent block of the same size
($`\exp' = \exp \ne 0`$; A10), and blocks whose roots differ by $`2\pi i \mathbb{Z}`$ merge. Two
exact counterexamples: $`X = \pi J`$ with $`J^2 = -\mathrm{id}`$ in the plane has roots $`\pm i\pi`$
and $`\exp X = -\mathrm{id}`$, so $`m_{\exp X} = x + 1`$ (A7); the rotation of $`\mathbb{R}^4`$ by
$`\pi`$ and $`2\pi`$ has $`\deg m_X = 4`$ and $`\exp X = \mathrm{diag}(-1, -1, 1, 1)`$, so
$`m_{\exp X} = x^2 - 1`$ (A8, A9). For a Lorentz generator with roots $`\pm a, \pm i\beta`$ the
degree drops exactly when $`\beta \in \pi\mathbb{Z} \setminus \{0\}`$; for boosts (real roots) it
never does. The same caveat applies to (38), (58) and (103).

## 4. Degrees 2, 3 and 4: the formulas checked

All with SymPy 1.14.0 (run of 6 December 2026); "free" means with $`E_j = e^{r_j}`$ as independent
symbols.

| Paper | Content | Check | Result |
|---|---|---|---|
| (25)–(27) | degree 2 | B1 | holds |
| (28) first line | $`\exp(tX)\exp(-tX) = \mathrm{id}`$ | B2, B3 | **sign misprint** (EE3) |
| (28) second line | the $`X`$ part | B4 | holds |
| (29)–(31) | $`x^2 - r^2`$ | B5 | holds |
| (32)–(34) and next display | three distinct roots | C1, C2 | holds (free) |
| (35)–(38) | $`x^3 - r^2 x`$ | C3–C5 | holds; (38) subject to EE4 |
| (39)–(41) | rescaled $`\bar X`$ | C6–C8 | holds |
| (42)–(43) | $`(x - r_1)(x - r_2)^2`$ | C9–C11 | holds (free) |
| (44)–(50) | four distinct roots | D1, D2 | holds (free); the sums in (45) are over unordered pairs and triples |
| (51)–(54) | $`(x^2 - r_1^2)(x^2 - r_2^2)`$ | D3, D4 | holds; "$`4k)`$" in (53) is $`4k_0`$ |
| (56) | quadratic relations | D6, D7; Lean `quad_rel_deg4` | holds |
| (57) | the four $`g_i`$ | D5 | holds (free) |
| (59)–(60) | Hanson's $`Y_i`$ | D8–D10; Lean `hanson_*` | holds |
| (61)–(63) | rescaling | D11, D12 | holds |
| (66)–(70) | $`(x - r_1)(x - r_2)(x - r_3)^2`$ | E1 | holds (free) |
| (71)–(72) | $`x^2(x^2 - r^2)`$, two ways | E2–E4 | holds, also as the limit $`r_2 \to 0`$ of (57) |
| (73)–(76) | $`(x - r_1)^2 (x - r_2)^2`$ | E5 | holds (free) |
| (77)–(79) | $`(x - r_1)(x - r_2)^3`$ | E6 | $`g_1, g_2, g_3`$ hold; **$`g_0`$ sign misprint** (EE5) |
| (80)–(84) | $`(x - r)^n`$, $`n = 2, 3, 4`$ | E7, E8 | holds |

**EE3 (degree 2).** The identity part of $`\exp(tX)\exp(-tX) = \mathrm{id}`$ is

```math
g_0(t)\, g_0(-t) + t^2 r_1 r_2\; g_1(t)\, g_1(-t) = 1 ,
```

with $`+`$, not the printed $`-`$: for $`r_1 = -r_2 = r`$ the printed form gives
$`\cosh^2 + \sinh^2`$ (B3), while the corrected one gives (29). The algebra is Lean
`inverse_deg2`: if $`X^2 = sX - p`$ then
$`(a_0 + a_1 X)(b_0 - b_1 X) = (a_0 b_0 + p\, a_1 b_1) + (a_1 b_0 - a_0 b_1 - s\, a_1 b_1) X`$ in any
commutative ring.

**EE5 (triple root).** With $`R`$ of (78), the first line of (79) should read

```math
-g_0 = \frac{r_2^3\, e^{r_1}}{(r_1 - r_2)^3} - \Big(1 - r_2 + \tfrac12 r_2^2 - R\, r_2^3\Big)\, e^{r_2} ,
```

with $`- R\, r_2^3`$ where the print has $`+`$ (E6.0 fails as printed, E6.0c holds). The 2014
FriCAS script computes the corrected $`g_0`$ by limits, and so does its rerun with FriCAS 1.4.0
(§9a): the error entered when the result was rewritten in terms of $`R`$.

## 5. Hanson's decomposition, the rescaled endomorphism, Problems 6.2 and 6.3 (EE6)

For $`m_X = (x^2 - r_1^2)(x^2 - r_2^2)`$, $`r_1^2 \ne r_2^2`$, Definition 6.1 sets
$`Y_1 = (X^3 - r_2^2 X)/(r_1^2 - r_2^2)`$ and $`Y_2 = (X^3 - r_1^2 X)/(r_2^2 - r_1^2)`$.
$`Y_i`$ is $`X`$ on the plane of the roots $`\pm r_i`$ and $`0`$ on the other (D10). In Lean, scaled
by $`d = r_1^2 - r_2^2`$ so that no division occurs, for any element $`X`$ of any commutative ring
with $`X^4 - (a + b)X^2 + ab = 0`$: $`Z_1 + Z_2 = dX`$ (`hanson_sum`), $`Z_1 Z_2 = 0`$
(`hanson_orth`) and $`Z_1^3 = a\, d^2 Z_1`$ (`hanson_cube`), with $`Z_1 = X^3 - bX`$,
$`Z_2 = aX - X^3`$, $`a = r_1^2`$, $`b = r_2^2`$: Problem 6.1 (60).

**EE6.** *The rescaled endomorphisms are $`\sinh X`$.* The odd part of $`\exp X`$ is
$`g_1 X + g_3 X^3`$, and by (57)

```math
\bar X \equiv \sum_{i=1,2} \frac{\sinh r_i}{r_i}\, Y_i = g_1 X + g_3 X^3 = \sinh X , \qquad
g_0 + g_2 X^2 = \cosh X \qquad \text{(D14, D15, D19)} .
```

The same holds for Observation 4.1: $`(\sinh r / r) X = \sinh X`$ when $`m_X = x^3 - r^2 x`$, and
(41) is $`\cosh X = \mathrm{id} + \sinh^2 X / (1 + \cosh r)`$. Hence:

- **Problem 6.2.** $`m_{\bar X}(x) = (x^2 - \sinh^2 r_1)(x^2 - \sinh^2 r_2)`$ when
  $`\sinh^2 r_1 \ne \sinh^2 r_2`$ (the roots of $`\sinh X`$ are $`\pm \sinh r_i`$, D13, and $`X`$ is
  semisimple); otherwise the degree drops as in EE4. For a Lorentz generator,
  $`r_1 = a`$, $`r_2 = i\beta`$: $`m_{\bar X} = (x^2 - \sinh^2 a)(x^2 + \sin^2 \beta)`$.
- **Problem 6.3.** If $`\sinh r_1 / r_1 = \sinh r_2 / r_2 = s`$ with $`r_1^2 \ne r_2^2`$, then by
  (57) $`g_3 = 0`$ and $`g_1 = s`$: the group polynomial has degree 2 although $`m_X`$ has degree 4,
  and $`\sinh X = sX`$ (D16). This cannot happen for a Lorentz generator, since
  $`\sinh a / a > 1 > \sin\beta / \beta`$ for real $`a, \beta \ne 0`$ (D18). It happens for rotations
  of $`\mathbb{R}^4`$, whose roots $`i\varphi, i\psi`$ need $`\sin\varphi/\varphi = \sin\psi/\psi`$.
  The simplest case is $`\varphi = \pi`$, $`\psi = 2\pi`$, $`s = 0`$:
  $`\exp X = -\tfrac53\,\mathrm{id} - \tfrac{2}{3\pi^2} X^2 = \mathrm{diag}(-1, -1, 1, 1)`$ (D17), the
  example of EE4.

## 6. The inverse and the quadratic relations (EE7, EE8)

On 30 June 2016 Oziewicz asked why the cubic with three distinct roots has no quadratic relation
like (35)–(36), and on 2 July found that $`\exp(-X) = \sum_i g_i(-r)\,(-X)^i`$, with the
coefficient functions evaluated at the roots of $`-X`$. What remained was his wish that every
minimal polynomial give its own quadratic relations. The answer:

**EE7.** Write $`P(x) = \sum_{i<n} g_i(r)\, x^i`$, so $`P(X) = \exp X`$.

1. In general the inverse is $`\exp(-X) = \sum_i (-1)^i g_i(-r_1, \dots, -r_n)\, X^i`$ (G1), and
   $`\sum_i (-1)^i g_i(r) X^i`$ is not the inverse (G2). The condition
   $`\exp X \exp(-X) = \mathrm{id}`$ is then *bilinear* in $`g(r)`$ and $`g(-r)`$, as in (28); there is
   no relation in the $`g_i(r)`$ alone.
2. If the roots are symmetric, $`\{r_j\} = \{-r_j\}`$ with multiplicities, that is
   $`m_X(-x) = (-1)^n m_X(x)`$, then $`g_i(-r) = g_i(r)`$ and $`\exp(-X) = P(-X)`$ (G3). The remainder
   of $`P(x)P(-x) - 1`$ modulo $`m_X`$ is even, so its odd coefficients vanish identically and
   there are $`\lceil n/2 \rceil`$ quadratic relations (G4): one for $`x^2 - r^2`$ (29), two for
   $`x^3 - r^2 x`$ (35)–(36), two for (56). Lean `quad_rel_deg3` and `quad_rel_deg4` prove, in any
   commutative ring, that $`P(X)P(-X) - 1`$ reduces to exactly those relations, and
   `inverse_of_rel_deg4` that they imply $`P(-X)P(X) = 1`$.
3. Every $`g`$-isometry generator has symmetric roots, because $`X^{\mathsf T} = -gXg^{-1}`$ makes
   $`X`$ similar to $`-X`$. That is the reason the paper's examples have quadratic relations and the
   general cubic has none.

**EE8 (what the relations describe).** If $`X^{\mathsf T} g = -gX`$ then
$`p(X)^{\mathsf T} g = g\, p(-X)`$ for every polynomial $`p`$, and for invertible $`g`$

```math
p(X)^{\mathsf T} g\, p(X) = g \iff p(-X)\, p(X) = 1 .
```

This is Lean `transpose_pow_mul`, `transpose_aeval_mul` and `isometry_iff`, for square matrices
over any commutative ring. So the quadratic relations are the equations of the group of
$`g`$-isometries that are polynomials in $`X`$, not of the one-parameter group $`\exp(tX)`$. For
(56) that group contains $`\exp(sY_1 + tY_2)`$ for independent $`s, t`$ (G5): it is two-dimensional,
one parameter for each plane, and in general $`n - \lceil n/2 \rceil = \lfloor n/2 \rfloor`$.
This bears on Observation 9.1. The Hodge dual $`{\star}X`$ of a non-simple generator commutes with
$`X`$ (F21), so it lies in the same commutative algebra, and $`X \pm {\star}X`$ parametrise the same
group. Whether Ivanitskaja's relations (26.11) are (56) in other coordinates is therefore a
question about coordinates, not about two different groups (EE-SP2).

## 7. Isometry and the bivector (EE9, EE10)

Corollary 9.1, $`\mathrm{tr} X^{\text{odd}} = 0`$ (87): Lean `two_mul_trace_odd` proves
$`2\mathrm{tr}(X^{2k+1}) = 0`$ over any commutative ring with $`g`$ invertible, and
`trace_odd` divides by 2 when 2 is invertible. (88) needs 2 invertible as well. The Cauchy
polynomial (89) is the characteristic polynomial of a $`g`$-antisymmetric $`X`$ of rank 4 (F3, F4),
as in Hanson's Lemmas 3.4–3.5.

**EE9 (the sign of $`(b \wedge b)^2`$).** With the Clifford product $`e_i^2 = g_{ii}`$, $`b`$ a
bivector, $`X = b \circ g`$, $`\langle b^2 \rangle_0`$ the scalar part of $`b^2`$ and $`b \wedge b`$
its grade-4 part:

```math
2\langle b^2 \rangle_0 = \mathrm{tr} X^2 , \qquad (b \wedge b)^2 = +4 \det X , \qquad
m_{b \circ g}(x) = x^4 - \langle b^2 \rangle_0\, x^2 + \tfrac14 (b \wedge b)^2 ,
```

checked with all six components of $`b`$ and the diagonal of $`g`$ symbolic (F5–F9). The print has
$`-4`$ in (94) and $`-\tfrac14`$ in (95); the two are consistent with each other, so (97) is
consistent with them, but not with the Clifford product. Three independent signs fix it: the case
statement in (94) itself says that $`(b \wedge b)^2`$ has the sign of $`\det g`$, which is true with
$`+4`$; the constant term of the characteristic polynomial is $`\det X`$, positive for
$`b = \alpha e_{01} + \beta e_{23}`$ in Euclidean signature and $`-a^2 \beta^2`$ in Lorentzian (F10,
F11); and Hanson's Lemma 3.4 has $`+\det L`$. The same holds with the Grassmann convention
$`(X_1 \wedge \dots \wedge X_4)^2 = +\det G`$ of [`isometry_trivector.md`](isometry_trivector.md).
Corrected, (97) reads

```math
g_0^2 - \tfrac14 (b \wedge b)^2 \big(g_2^2 - 2 g_1 g_3 - b^2 g_3^2\big) = 1 , \qquad
2 g_0 g_2 - g_1^2 + b^2 \big(g_2^2 - 2 g_1 g_3\big) = \big(b^4 - \tfrac14 (b \wedge b)^2\big)\, g_3^2 .
```

**EE10 (minimal polynomials in dimension 4, Lorentz signature).** A non-zero $`g`$-antisymmetric
$`X`$ has one of four minimal polynomials: $`(x^2 - a^2)(x^2 + \beta^2)`$ with $`a, \beta > 0`$ when
$`b \wedge b \ne 0`$ (F11); $`x(x^2 - a^2)`$ for a simple bivector in a time-like plane (F12);
$`x(x^2 + \beta^2)`$ in a space-like plane; and $`x^3`$ for a null plane (F13), whose group
polynomial is Problem 8.2 with $`r = 0`$, $`\exp X = \mathrm{id} + X + X^2/2`$ (F14). The list (91)
names the first two shapes (rotations as imaginary roots) and misses $`x^3`$. Two consequences:
$`x^2(x^2 - r^2)`$ is never the minimal polynomial of a $`g`$-antisymmetric $`X`$ in dimension 4,
since $`\det X = 0`$ makes the antisymmetric $`b`$ of rank at most 2 ($`\det b = \mathrm{Pf}(b)^2`$,
F15), so the root 0 occurs in $`m_X`$ only to the first power; Solution 7.1 (71)–(72) is therefore a check of the algebra, not
an isometry. And item 1 after (91), degree 2 "if and only if" $`\mathrm{tr}(\mathrm{id}) = 2`$,
holds in Lorentz signature but not in Euclidean, where an isoclinic rotation of $`\mathbb{R}^4`$ has
$`m_X = x^2 + \alpha^2`$.

**Problem 9.1 (part).** The minimal polynomial of the dual: with $`{\star}b = \langle b\, e_{0123}
\rangle_2`$, $`m_{{\star}X}(x) = m_X(ix)`$ in signature $`(1, 3)`$, that is $`k_2 \mapsto -k_2`$ with
$`k_0`$ fixed, and $`m_{{\star}X} = m_X`$ in Euclidean signature (F22). The re-derivation of
Lounesto's isoclinic exponential (p. 89) is not attempted (EE-SP1).

## 8. The Lorentz factor (EE11)

The paper suggests two definitions of $`\gamma`$ in terms of $`b`$ (98), against
$`\gamma_i = \cosh r_i`$ (92). For a Lorentz generator with roots $`\pm a, \pm i\beta`$ and the
paper's sign of $`(b \wedge b)^2`$:

**EE11.** For $`b`$ itself the first candidate is $`1 + a^2 + \beta^2`$ and the second $`1 + a^2`$
(F19); neither is $`\cosh^2 a`$. For the bivector $`\bar b`$ of $`\bar X = \sinh X`$ (EE6), whose
roots are $`\pm \sinh a`$, $`\pm i \sin\beta`$ (F16), the second candidate is exact:

```math
\gamma^2 = 1 + \tfrac12\Big(\bar b^2 + \sqrt{\bar b^4 + (\bar b \wedge \bar b)^2}\Big) = 1 + \sinh^2 a = \cosh^2 a
\qquad \text{(F17)},
```

and the first is $`\cosh^2 a + \sin^2 \beta`$ (F18), right only for a pure boost. (With the sign of
EE9 the square root is $`\sqrt{\bar b^4 - (\bar b \wedge \bar b)^2}`$.) In words: the boost root of
$`\sinh X`$ is $`\sinh a = \gamma v / c`$, the proper velocity, and the paper's formula is
$`\gamma = \sqrt{1 + u^2}`$ for it. The rescaling that makes (41) and (62) work is the one that
makes (98) work. This does not touch the paper's point in §10 that $`a`$ is a speed only after the
link problem is solved ((107); [`bodies_first.md`](bodies_first.md), IT13).

## 9. Confluent limits: Oziewicz and Lounesto (EE12)

In September 2014 Oziewicz held that formulas for multiple roots are best got as limits, and that
Lounesto (2001, p. 84) was wrong to say that the minimal polynomial drops in the limit; Bill Page
replied that Lounesto's remark rests on his assumptions about antisymmetric matrices.

**EE12.** Both were right, about different things. The limit $`r_2 \to r_1`$ of (57) exists and is
the Hermite polynomial of $`(x^2 - r_1^2)^2`$ (H1): formulas pass to the limit, which is EE1's
confluent case. For a semisimple $`X`$ (a real antisymmetric matrix, Lounesto's setting) with
coinciding $`r_1^2 = r_2^2`$, $`X^2 = r^2\,\mathrm{id}`$ and the minimal polynomial does drop to
degree 2; the limit polynomial still gives $`\exp X`$ but is not the only polynomial that does
(H2, H3). For a non-semisimple $`X`$ with $`m_X = (x^2 - r^2)^2`$ the limit polynomial is the only
one (H4). In Lorentz signature the case does not arise ($`a^2 \ne -\beta^2`$).

## 9a. The FriCAS page of 2014

The page [`SandBoxExpOfEnd`](https://wiki.fricas.org/SandBoxExpOfEnd) on the FriCAS wiki (Bill
Page, 18 revisions, 11–24 September 2014) is cited by the paper at its former address
`fricas-wiki.math.uni.wroc.pl`, which no longer answers. Its source
([`/src`](https://wiki.fricas.org/SandBoxExpOfEnd/src), fetched 6 December 2026) was read in full,
and its FriCAS blocks are kept verbatim, in order, as
[`src/sandbox_exp_of_end.input`](../src/sandbox_exp_of_end.input). It checks the paper's version of
12 September 2014, whose numbering differs (its Exercises 4.3, 6.3, 7.1, 7.3, 7.4, 8.1–8.3 are the
printed Problems 4.1, 6.1, 7.1, 7.2, 7.3, 8.1–8.3; its "Main Result 2.3" is (10)–(11)). What it does:

- It implements the Main Result as stated: `choose(a, n)` lists the $`n`$-element sublists,
  `f(i, j)` sums their products over the roots other than $`r_j`$ taken $`n - i - 1`$ at a time
  (the $`e_{n-i-1}`$ of EE1), and `groupPolyCoeff(i)` is (10). It covers degrees 1 to 4 only. (An
  earlier reading of the page through a summariser, in this note's first version, said degree 6;
  that was wrong.)
- It checks Example 4.1 and Observation 4.1, the four $`g_i`$ of (57) with `htrigs`, Problem 6.1
  and (61)–(62), each with a test that returns `true`.
- It gets every multiple-root case by `limit` of the distinct-root formula: degree 3 with
  $`r_3 = r_2`$, degree 4 with $`r_4 = r_3`$, with $`r_3 = r_1, r_4 = r_2`$ (nested limits) and with
  $`r_3 = r_4 = r_2`$, and the parabolic cases. This is Oziewicz's method of September 2014 and
  EE12's confluent limit.

**Run of 6 December 2026** (FriCAS 1.4.0, `run_fricas`, release build). The script reproduces
to the triple-root case, where summing the collected terms of $`g_0`$ stops with the library error
`"failed" of mode Union(...) cannot be coerced`, as on the page in 2014 (run
`20261206-161310-sandbox-exp-of-end`). The rest, $`g_1, g_2, g_3`$ of the triple root and §8, ran
separately (`20261206-161334-sandbox-exp-of-end-rest`). All 24 coefficients that FriCAS obtains by
limits (degree 3 with a double root, the three degree-4 multiple-root cases, and $`(x - r)^n`$ for
$`n = 2, 3, 4`$) equal the Hermite polynomial that SymPy computes from its conditions
([`src/compare_fricas_exponential.py`](../src/compare_fricas_exponential.py): `CHECKS 24`,
`FAILURES []`). The two routes share no code. In particular FriCAS's triple-root $`g_0`$ is

```math
g_0 = \frac{\big(-r_1 r_2^4 + (2r_1^2 + 4r_1) r_2^3 - (r_1^3 + 6r_1^2 + 6r_1) r_2^2 + (2r_1^3 + 6r_1^2) r_2 - 2r_1^3\big)\, e^{r_2} + 2 r_2^3\, e^{r_1}}{2 (r_2 - r_1)^3} ,
```

which is the corrected (79) and not the printed one (EE5). So the computation of 2014 was right.
The form with $`R`$ in (78)–(79) was assembled after the script's own summation failed, and the
sign was lost there.

**The library error, diagnosed and fixed** (6 December 2026). The error is not in the script's
`collector`. Its helper `collect` returned a `Fraction(Factored(SMP))`, and the interpreter's
coercion of such a value to `Expression Integer` is faulty: it rewrites the type as
`Fraction(Polynomial(Factored(Integer)))` (seen with `)set message bottomup on`) and then
retracts every coefficient to `Integer` without checking, so it fails whenever the fraction has a
non-integral rational constant. The triple root is the only case whose collected terms keep such
a constant, the 2 of $`2(r_2 - r_1)^3`$. A minimal case, without exponentials, fails in FriCAS 1.4.0
and in the trunk build of 23 December 2025:

```
(factor(x::Polynomial Integer)/factor(2::Polynomial Integer))::Expression Integer
```

while `::Fraction Polynomial Integer` works. The fix in `src/sandbox_exp_of_end.input`: `collect`
returns the `Expression` it computes, and a function `fmt` factors numerator and denominator for
display only (the 2014 lines are kept as comments). The whole script then runs without error
(run `20261206-162517-sandbox-exp-of-end-fixed`), and the triple-root $`g_0`$ prints as

```math
g_0 = \frac{r_2^3 e^{r_1}}{(r_2 - r_1)^3} + e^{r_2}\Big(\frac{r_2^2 - 2r_2 + 2}{2} - \frac{r_2^3}{2(r_2 - r_1)} + \frac{r_2^3}{(r_2 - r_1)^2} - \frac{r_2^3}{(r_2 - r_1)^3}\Big),
```

whose bracket is $`1 - r_2 + \tfrac12 r_2^2 - R\, r_2^3`$ with $`R`$ of (78): the R-form of the paper,
with the corrected sign (EE5). Had the summation not failed in 2014, the script would have printed
this line.

**Recorded check.** [`src/verify_exponential_endomorphism.input`](../src/verify_exponential_endomorphism.input)
uses FriCAS's unit-test package and the 2014 definitions. It tests that the Main Result
interpolates $`e^x`$ at four and at five distinct roots (EE1, so beyond degree four), the
corrected (28) (EE3), the Hermite conditions for the corrected (79) and the limit of 2014 against
it (EE5). Must-fail variants: a wrong root, the printed (28), and the printed (79) twice. Run
`20261206-161534-verify_exponential_endomorphism`, FriCAS 1.4.0, 6 December 2026: 18 tests,
`unexpected failures: 0`, `expected failures: 4`, `unexpected passes: 0`.

## 9b. Applications to the analysis ladder

Added 7 December 2026. The paper's Observation 4.1 and EE6 apply to the boosts of the ladder.

- **The boost of a pair is a polynomial in the pair's bivector** (OI6 in
  [`observer_idempotents.md`](../analysis/observer_idempotents.md#4-two-bodies)). For bodies
  $`X, Y`$ with $`\gamma = -g(X, Y)`$, the bivector $`X \wedge Y`$ acting on vectors,
  $`\bar X(v) = X\, g(Y, v) - Y\, g(X, v)`$, has $`\bar X^3 = (\gamma^2 - 1) \bar X = \sinh^2 r\, \bar X`$,
  the case $`m_X = x^3 - r^2 x`$ of Observation 4.1 with $`\bar X = \sinh X`$ (EE6), and (41)
  becomes $`L_{YX} = \mathrm{id} + \bar X + \bar X^2/(1 + \gamma)`$, the boost of MC1. It has no
  square root, so a boost between bodies with rational components is a rational matrix.
  Proved in Lean over any commutative ring (`lean/Oziewicz/BoostPolynomial.lean`).
- **The composite of two boosts** (step 9,
  [`composite_boosts.md`](../analysis/composite_boosts.md)). The paper's machinery gives the
  composite $`C = L_{ZY} L_{YX}`$ in the same form: its rescaled generator
  $`\bar X_C = (C - C^{-1})/2`$ is a rational multiple of $`X \wedge Y + Y \wedge Z + X \wedge Z`$,
  $`\bar X_C^3 = \sinh^2 a\, \bar X_C`$, and $`C = \mathrm{id} + \bar X_C + \bar X_C^2/(1 + \cosh a)`$.
  The minimal polynomial of $`\bar X_C`$ is therefore the degree-3 case, never the degree-4 case
  with roots $`\pm \sinh a, \pm i \sin\beta`$ (Problem 6.2 in EE6; EE10): the composite of two boosts is a pure boost
  along an axis through the two equal-mass centres, with no rotation of its own. An earlier
  proposal in the conversation that led to step 9 expected $`\beta \ne 0`$; the checks showed
  $`\beta = 0`$ always. The Wigner rotation belongs to the composite together with an observer
  (CB4).
- **Step 8.** The reduced momentum of body $`i`$ relative to the centre $`Z`$ of MD1 is
  $`k_i = m_i \bar X_{Z X_i}(Z)`$ (with $`c = 1`$): the pair's bivector applied to the centre.

## 10. Open items

- **EE-SP1.** Problem 9.1: re-derive Lounesto's exponential of an isoclinic generator
  $`Y_i \pm {\star}Y_i`$ (Lounesto 2001, p. 89) from EE1 and F22. Not attempted; the book was not
  read for this note.
- **EE-SP2.** Ivanitskaja (1979, §26, (26.11)) against (56): by EE8 both should be equations of
  the same commutative group. Her books were not available.
- **EE-SP3.** Lean: EE1 with Mathlib's `Lagrange.interpolate` and `Matrix.exp`, and EE4. The Lean
  file now proves only the polynomial identities and the metric statements.
- **EE-SP4.** EE8 defines the group of the relations without $`\exp`$, over any commutative ring:
  $`\{p(X) : p(-X)p(X) = 1\}`$. Is this the manifold-free "group polynomial" the paper's §10 asks
  for, and is its dimension $`\lfloor n/2 \rfloor`$ over any field?
- **EE-SP5.** Done (§9a): the 2014 FriCAS script is in `src/` and was rerun, and a recorded
  FriCAS check covers EE1, EE3 and EE5.

## 11. Checks

| What | Tool | Result |
|---|---|---|
| §§3–9 (Parts A–H) | SymPy 1.14.0, Python 3.13 | run of 6 December 2026: `CHECKS 109`, `FAILURES []` |
| §9a, the 2014 script | FriCAS 1.4.0 (release) and SymPy 1.14.0 | runs `20261206-161310-sandbox-exp-of-end` and `20261206-161334-sandbox-exp-of-end-rest`, 6 December 2026; comparison `CHECKS 24`, `FAILURES []` |
| EE1, EE3, EE5 | FriCAS 1.4.0 (release), unit-test package | run `20261206-161534-verify_exponential_endomorphism`, 6 December 2026: 18 tests, unexpected failures 0, expected failures 4, unexpected passes 0 |
| §9b (OI6, CB1, CB2, CB5, CB6) | Lean 4.36.0 with Mathlib v4.36.0 | `lean_build` of commits `474ea57` and `53f8353`, 7 December 2026 (`20261207-104414-build-oziewicz`, `20261207-111820-build-oziewicz`): ok; axioms at most `propext`, `Classical.choice`, `Quot.sound` (`20261207-104455-axioms-boost-polynomial`); see [`composite_boosts.md`](../analysis/composite_boosts.md) §13.1 |
| EE3, EE6, EE7, EE8, (87) | Lean 4.36.0 with Mathlib v4.36.0 | `lean_build` of commit `9f05071` on the owner's server, 6 December 2026 (build log `20261206-154325-build-oziewicz`): ok; axioms (`20261206-154349-axioms-exponential-endomorphism`) `propext`, `Quot.sound` for the polynomial identities and `propext`, `Classical.choice`, `Quot.sound` for the matrix statements |

The SymPy script has eight parts, keyed to the paper's sections. Coefficients are compared with
the Hermite polynomial, with $`e^{r_j}`$ (and $`e^{-r_j}`$) as independent symbols, so each identity
holds for all roots; exponentials appear as functions only in B, D16–D18, F16–F20, G5 and H. The
misprints are recorded as checks that must fail as printed and hold when corrected (B3, E6.0,
F8). The bivector checks use a small exact Clifford product on bitmask blades for a diagonal metric
with symbolic entries ([`cartan_calculus_in_sympy.md`](cartan_calculus_in_sympy.md) explains the
method). The counterexamples of EE2 and EE4 are exact matrices.

The Lean file `lean/Oziewicz/ExponentialEndomorphism.lean` has twelve theorems: `inverse_deg2`,
`quad_rel_deg3`, `quad_rel_deg4`, `inverse_of_rel_deg4`, `hanson_sum`, `hanson_orth`,
`hanson_cube` (an element `X` of any commutative ring, with its minimal-polynomial relation as a
hypothesis; this is the algebra $`F[X]`$, which is commutative), and `transpose_pow_mul`,
`transpose_aeval_mul`, `isometry_iff`, `two_mul_trace_odd`, `trace_odd` (square matrices over any
commutative ring). What they say in words is given with EE3, EE6, EE7, EE8 and §7.

What the checks found in the paper: three sign misprints, (28) first line, (79) $`g_0`$, and
(94)–(95) with (97); the typo "$`4k)`$" in (53); two statements that need a hypothesis (Corollary
2.1, Observation 2.1); and the missing case $`x^3`$ in (91). Everything else that was checked holds
as printed.

## References

- J. Cisło, Z. Oziewicz and W. S. Page, "Exponential of Endomorphism with Minimal Polynomial", in
  *Scientific Legacy of Professor Zbigniew Oziewicz*, World Scientific 2023, Chapter 5,
  [DOI](https://doi.org/10.1142/9789811271151_0005). Read from the LaTeX source of 14 July 2022 and
  the proofs of 15 May 2023; the printed chapter not seen.
- J. Hanson, "Orthogonal decomposition of Lorentz transformations",
  [arXiv:1103.1072](https://arxiv.org/abs/1103.1072) (v2, 26 November 2012),
  [DOI](https://doi.org/10.1007/s10714-012-1489-2). Lemmas 3.4–3.5, Corollary 3.1 and Theorems 3–4
  read through a summariser, 6 December 2026.
- R. M. Yamaleev, "Complex algebras on $`N`$-order polynomials and generalizations of trigonometry,
  oscillator model and Hamilton dynamics", *Adv. Appl. Clifford Alg.* 15 (2005) 123–150. As cited
  by the paper; not read.
- P. Lounesto, *Clifford Algebras and Spinors*, 2nd ed., Cambridge University Press 2001, §6.5 and
  §9.6. As cited by the paper; not read for this note.
- W. S. Page, [`SandBoxExpOfEnd`](https://wiki.fricas.org/SandBoxExpOfEnd), FriCAS wiki,
  September 2014 (formerly at `fricas-wiki.math.uni.wroc.pl`). Source read in full and rerun,
  6 December 2026 (§9a).
- O. S. Ivanitskaja, *Lorentz basis and gravitational effects in Einstein's theory of gravity*,
  Minsk 1979, Chapter VI. As cited by the paper; not available.
