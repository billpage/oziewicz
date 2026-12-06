# Oziewicz and Page, *Isometry from Trivector* (draft, 2009–2010)

> A summary of an unpublished joint draft by Zbigniew Oziewicz and Bill Page (13 pages, last version 7 January 2010), with its correspondence of August 2009 to February 2010. The draft writes an isometry as $`L = \mathrm{id} - \sum_i X_i \otimes \alpha^i`$ and solves for the covectors: with $`G`$ the Gram matrix of the $`n`$ vectors and $`c`$ any skew matrix, $`\alpha = 2 (G + c)^{-1} g X`$. That this is an isometry is proved here in Lean for any module over any commutative ring (IT1); on the span $`W`$ of the vectors $`L`$ is minus the Cayley transform of $`c`$ and on $`W^\perp`$ it is the identity (IT2, IT3). The draft's equations for one, two and three vectors check exactly, with four misprints in and around its determinant formulas and one sign convention to fix (IT7, IT8). The questions it left open have answers: the isometry from a trivector $`t = P \wedge Q \wedge R`$ is the reflection in the vector $`v`$ of (57) composed with the isometry (41) of the bivector $`i_{gv} t`$ with constant $`c = v^2`$; its minimal polynomial is $`(L - 1)(L + 1)(L^2 - 2\gamma_t L + 1)`$ with $`\gamma_t = (v^2 + t^2)/(v^2 - t^2)`$, and it is always improper (IT9, IT10). The product of reflections in $`X_1, \dots, X_n`$ is the isometry from $`X_1 \wedge \dots \wedge X_n`$ with $`c_{ij} = X_i \cdot X_j`$ for $`i < j`$, which makes the draft's Challenge 17 exact (IT12). The construction is Wall's parametrization of the orthogonal group (1963, §1.1) in coordinates: the multivector fixes only the moved space $`W`$, and $`c`$ is the skew part of the Wall form (IT6). The link problem $`LV = W'`$ is linear in $`c`$: with $`X_1 = V - W'`$ it fixes the first column, $`c_{j1} = (V + W') \cdot X_j`$, and leaves the rest free (IT13, Lean). A bivector gives one link for each plane through $`V - W'`$, which is Oziewicz's eagle-dependent boost-link; a trivector gives a one-parameter family of improper links, the binary boost followed by a reflection of one direction of the rest space, so the extra parameter is an orientation, not a velocity.

**Status.** Supplement (summary of an unpublished draft, not a ladder step). Labels use the
prefix **IT**. Companion files: Lean
[`lean/Oziewicz/IsometryMultivector.lean`](../lean/Oziewicz/IsometryMultivector.lean) and
Sage [`src/verify_isometry_trivector.sage`](../src/verify_isometry_trivector.sage) and
[`src/verify_isometry_link.sage`](../src/verify_isometry_link.sage) (IT13). Requested
by Bill Page, 6 December 2026. The draft is `oziewiczpage2.pdf`, "Isometry from Trivector",
Zbigniew Oziewicz and William S. Page, typeset in the *Advances in Applied Clifford Algebras*
style, 13 pages, compiled 7 January 2010, with the note "Received: Beginning October 2, 2009.
In progress in January 2010". It was read in full as page images. **Bill Page is its
co-author**; it was never submitted, is not public, and is not committed here. Its LaTeX source
was not found in Bill Page's mail, on his computer or on his Drive (searched 6 December 2026);
the source apparently stayed with Oziewicz. The correspondence cited in §1 was read in Bill Page's
mail. **Every statement of what the draft says is a reading.** Equation, lemma and section
numbers are those of the 7 January 2010 version. Drafted with Claude (Anthropic) and subject to
review.
[PDF](https://github.com/billpage/oziewicz/releases/latest/download/isometry_trivector.pdf)

**Notation.** $`K`$ is a commutative ring, $`E`$ a $`K`$-module of vectors, $`E^*`$ its dual,
$`g : E \to E^*`$ a symmetric metric and $`X \cdot Y = (gX)(Y)`$. For a family
$`X_1, \dots, X_n \in E`$, $`W = \mathrm{span}(X_i)`$, $`G_{ij} = X_i \cdot X_j`$ is the Gram
matrix, $`c`$ an $`n \times n`$ skew matrix of constants and $`M = G + c`$. A reflection is
$`R_X = \mathrm{id} - 2 X \otimes gX / X^2`$. The draft's own conventions are in §2; its
squares of multivectors carry signs, $`(X_1 \wedge \dots \wedge X_m)^2 = (-1)^{m(m-1)/2} \det G`$,
so for example $`(P \wedge Q)^2 = (P \cdot Q)^2 - P^2 Q^2`$.

---

## 0. What this supplement inherits and retracts

**Inherits.** Nothing from the ladder. The draft's interior product is the left derivation of
Oziewicz 1986 ([`grassmann_to_clifford.md`](grassmann_to_clifford.md)). The bivector isometry of
§5 is the one behind the boost-link and the ternary velocity of step 2
([`ternary_mass_centre.md`](../analysis/ternary_mass_centre.md)) and of
[`bodies_first.md`](bodies_first.md); IT13 uses the boost-link of `bodies_first.md` §3 (RV3) as a
check and compares with TV5.

**Retracts.** Nothing.

---

## 1. The draft and its history

The draft grew out of Oziewicz's published paper *Isometry from reflections versus isometry from
bivector* (*Adv. Appl. Clifford Alg.* 19 (2009) 793–817), which constructs two isometries from a
simple bivector. To its proof version of 31 August 2009 Oziewicz had added, in his words as a joke,
isometry from a trivector as a challenge; whether the printed version keeps it was not checked.
The record in Bill Page's mail:

| Date | Event |
|---|---|
| 24–25 Aug 2009 | Oziewicz asks Bill Page for English corrections to the bivector paper (`oziewiczToulouse2.pdf`), due at the journal by 30 August. |
| 31 Aug 2009 | Oziewicz adds (88)–(91) for a trivector and asks for the inverse of a $`3 \times 3`$ matrix. Bill Page sends it (`inverse88-91.pdf`) and guesses that "isometry from trivector is more like reflection". |
| 5–7 Sep 2009 | A first computation with the scalar products as commuting symbols gives a wrong determinant; the dot product has to be treated as a symmetric product of vectors. Bill Page sends a corrected Maple computation (`main-theorem-29.pdf`). |
| 8–9 Sep 2009 | Oziewicz: "almost we got"; a transposition in Bill Page's matrix is caught. Oziewicz confirms the guess that the result generalises a reflection and lists the remaining jobs on page 11. |
| 12 Sep 2009 | Bill Page's Axiom page `SandBoxGrassmannIsometry` (MathAction wiki): the inverse for a bivector and the adjugate and determinant for a trivector. |
| 8–17 Sep 2009 | Drafts `oziewiczpage.pdf` (several versions): notation for a tetravector, a new page 6, and expressions that suggest an inverse for any number of vectors. Oziewicz sets out a programme: find all isometries, solve the link problem for each, compute the relative velocities. |
| 13–16 Dec 2009 | Bill Page asks whether there is a new isometry in three dimensions and whether handedness can change continuously. |
| 7 Jan 2010 | `oziewiczpage2.pdf`, the version summarised here, is compiled. The same day Oziewicz writes to E. Celakoska, copying Bill Page, about her paper on the isometry link. |
| 21 Jan – 2 Feb 2010 | After Celakoska's paper Oziewicz asks whether all isometries come from reflections and "what to do now with our paper on trivectors". Bill Page proposes to account for the three-dimensional case first (left and right shoes, chiral molecules). Correspondence on the paper ends here. |

## 2. Conventions (draft §2–3)

The pairing of multiforms with multivectors is fixed by an interior product $`i`$ that is a left
derivation, $`i_{\alpha \wedge \beta} = i_\alpha \circ i_\beta`$, so that

```math
(\alpha \wedge \beta)(X \wedge Y) = (\beta X)(\alpha Y) - (\alpha X)(\beta Y), \qquad
(P \wedge Q) \cdot (R \wedge S) = (Q \cdot R)(P \cdot S) - (Q \cdot S)(P \cdot R) . \quad (4), (6)
```

A $`k`$-form on a $`k`$-vector is then $`(-1)^{k(k-1)/2}\det(\alpha_i X_j)`$, and an $`m`$-vector
squares to $`(-1)^{m(m-1)/2}`$ times its Gram determinant (5). For a bivector $`b`$ and a trivector
$`t`$ the draft uses the maps from vectors to bivectors and to vectors

```math
\widetilde{g}\, b : Y \mapsto i_{gY}\, b, \qquad \widetilde{g}(P \wedge Q) : Y \mapsto (P \cdot Y) Q - (Q \cdot Y) P ;
```

```math
\widetilde{g}\, t : Y \mapsto (Q \wedge R)(P \cdot Y) + (R \wedge P)(Q \cdot Y) + (P \wedge Q)(R \cdot Y) = i_{gY}\, t . \quad (55)
```

With these conventions $`(\widetilde g b)^3 = b^2\, \widetilde g b`$ (31), checked.

## 3. The ansatz and its general solution (draft §4)

Definition 12 and Proposition 13 write an isometry as a sum of simple endomorphisms,

```math
L = \mathrm{id}_E - \sum_{i=1}^{n} X_i \otimes \alpha^i , \qquad X_i \in E, \quad \alpha^i \in E^* , \quad (24)
```

and reduce $`L^* \circ g \circ L = g`$, for $`\alpha^i`$ in the span of the $`gX_j`$, to the matrix
relation (28): $`2\, gX_i = \sum_j (X_i \cdot X_j + c_{ij})\, \alpha^j`$ with $`c`$ skew. With
$`N = M^{-1}`$ the solution is

```math
L\,Y = Y - 2 \sum_{i,j} N_{ij}\, (X_j \cdot Y)\, X_i . \qquad \text{(IT0)}
```

**IT1 (isometry; Lean `isometry`, `hN_of_inverse`).** If $`M N = 1`$ and $`M + M^{T} = 2G`$, then
$`(LY) \cdot (LZ) = Y \cdot Z`$ for all $`Y, Z`$. This holds for any module over any commutative ring
and any finite family; the $`X_i`$ need not be independent and $`G`$ need not be invertible, only
$`M`$. The proof: with $`y = (X_i \cdot Y)_i`$ and $`z = (X_i \cdot Z)_i`$,
$`(LY) \cdot (LZ) - Y \cdot Z = y^{T}\big(4 N^{T} G N - 2(N + N^{T})\big) z`$, and
$`N^{T}(M + M^{T}) N = N^{T} + N`$.

**IT2 (Lean `L_of_orthogonal`).** $`L`$ is the identity on every vector orthogonal to all $`X_i`$.

**IT3 (Lean `L_span`).** On $`W`$, $`L(\sum_i a_i X_i) = -\sum_i \big(M^{-1} M^{T} a\big)_i X_i`$. In the
basis $`X_i`$, $`L|_W = -(G + c)^{-1}(G - c)`$: minus the Cayley transform of $`c`$ with respect to
$`G`$. When the $`X_i`$ are independent and $`G`$ is invertible, $`E = W \oplus W^\perp`$ and
$`\det L = (-1)^n \det M^{T} / \det M = (-1)^n`$.

**IT4 (Lean `L_neg`).** If $`c\,a = 0`$ then $`L(\sum_i a_i X_i) = -\sum_i a_i X_i`$. A skew matrix of
odd size is singular, so over a field every isometry from an odd number of vectors reverses a
vector of $`W`$: for $`n = 1`$ the reflection, for $`n = 3`$ the vector $`v`$ of (57).

**IT5 (Lean `L_involutive`).** If $`c = 0`$ then $`L \circ L = \mathrm{id}`$: $`L = -\mathrm{id}`$ on
$`W`$ and $`\mathrm{id}`$ on $`W^\perp`$. This is the draft's "reflection from a multivector",
(33) for a bivector and $`v = 0`$ for a trivector.

**What the multivector determines.** Replacing the family $`X`$ by $`XA`$ for an invertible matrix
$`A`$ gives the same $`L`$ when $`c`$ is replaced by $`A^{T} c A`$, since then
$`M \mapsto A^{T} M A`$ and $`X M^{-1} X^{T}`$ is unchanged. So $`L`$ depends on the simple
multivector $`X_1 \wedge \dots \wedge X_n`$ only through the subspace $`W`$, not through its
magnitude, and on $`c`$ as a skew bilinear form on $`W`$. "Isometry from a trivector" is an isometry
from a 3-plane together with a skew form on it.

**IT6 (Wall's parametrization; read in Wall 1963, §1).** Wall writes an isometry as
$`X = I - T`$, calls $`V_X = \mathrm{im}\, T`$ its space (the moved space) and defines its form on
$`V_X`$ by $`(xT, v) = x \cdot v`$ for $`v \in V_X`$ (his (1.1.2)). For a symmetric form, the orthogonal
case in characteristic not 2, his (1.1.3) reads $`(u, v) + (v, u) = u \cdot v`$. His Lemma 1.1.2 says
that $`X`$ is determined by its space and its form; his Theorems 1.1.1 and 1.1.2 say that every
non-degenerate form on a finite-dimensional subspace $`W`$ satisfying (1.1.3) is the form of exactly
one isometry, which in a basis $`e_i`$ of $`W`$ is

```math
x \mapsto x - \sum_{i,j} (x \cdot e_i)\, \Theta_{ij}\, e_j , \qquad \Theta = \Omega^{-1}, \quad
\Omega_{ij} = (e_i, e_j), \qquad \Omega + \Omega^{T} = (e_i \cdot e_j) . \quad (1.1.5), (1.1.6)
```

With $`e_i = X_i`$, (IT0) gives the coefficient of $`X_k`$ in $`LY`$ as $`\sum_j (Y \cdot X_j)\, 2 N_{kj}`$, so
$`\Theta = 2 N^{T}`$ and (by hand)

```math
\Omega_{ij} = \chi_L(X_i, X_j) = \tfrac12 M_{ji} = \tfrac12 \big(X_i \cdot X_j - c_{ij}\big) ,
```

and Wall's (1.1.6) is the draft's $`M + M^{T} = 2G`$, that is (28). So $`c`$ is minus twice the skew
part of Wall's form, $`\Omega`$ is invertible exactly when $`M`$ is, and the draft's ansatz with $`n`$
independent vectors gives every isometry whose space is $`W`$, once for each choice of basis. The
first step of Oziewicz's programme of 13 September 2009, "find all isometries", is Wall's
Theorem 1.1.1. (The step $`(\mathrm{id} - L)\, w = u`$ for $`w = \tfrac12 G^{-1} M u`$ on $`W`$ is also
checked in Sage for $`n = 3, 4`$ with general Gram entries.)

Wall's §1 contains four more points used in this supplement. The example after his
Theorem 1.1.2 notes that for $`W = V`$ Euclidean the parametrization is the Cayley parametrization
$`X = (S - I)(S + I)^{-1}`$, $`S`$ skew; IT3 is this, with signs. The corollary of his Lemma 1.1.1 says
that the fixed space of $`X`$ is $`V_X^\perp`$ (IT2). Corollary 2 of his Lemma 1.3.1 says that two
isometries whose spaces are perpendicular commute, which is why $`R_v`$ and $`L_\Pi`$ commute in IT10
($`v \perp \Pi`$). His Theorem 1.3.1 adds that two isometries are conjugate if and only if their forms
are equivalent (under a side condition that is empty in characteristic not 2), so the
conjugacy class of an isometry from a multivector is the equivalence class of
$`\tfrac12 (G - c)`$ on $`W`$.

Scope. Wall takes a non-degenerate Hermitian or skew-Hermitian form on a vector space of any
dimension over a division ring with involution; the orthogonal groups in characteristic 2 are
treated separately in his §1.5. IT1 (Lean) needs neither a field nor a non-degenerate form on
$`E`$; Wall's converse needs both. McCammond and Paolini (2021, Theorem 1.6) restate the
parametrization, and their Lemma 1.7(5), the form is symmetric if and only if the isometry is an
involution, is IT5 with its converse (read through a summariser). Note that $`W`$ itself may be
degenerate; only the form must not be. A null plane ($`b^2 = 0`$) with $`c \neq 0`$ gives
$`\det M = -c^2 \neq 0`$ in (43), and by (47)–(48) then $`\gamma = 1`$ and $`(L - 1)^3 = 0`$, the null
rotations of Minkowski space (this special case was not checked separately).

## 4. The determinant of (28) and Table 1 (IT7)

Table 1 and (30) give $`\det M`$ as a sum of squares of multivectors built from the $`X_i`$ and
$`c`$. Let $`V = X_1 \wedge \dots \wedge X_n`$ and $`Y_k`$ the $`(n - 2k)`$-vector obtained by
contracting $`V`$ with the $`k`$-th exterior power of $`c`$ (as a 2-form on the coefficients). In the
draft's sign convention for squares,

```math
\det(G + c) = \sum_{k} (-1)^{m_k(m_k - 1)/2}\, Y_k^2 , \qquad m_k = n - 2k ,
```

so that with positive Gram norms every term enters with a plus sign; in a positive definite metric
$`\det(G + c) \geq \det G > 0`$. Checked exactly (Sage, Gram entries and constants as independent
symbols) for $`n = 2, 3, 4, 5`$:

| $`n`$ | Draft | Checked |
|---|---|---|
| 2 | $`-b^2 + \det c`$ | agrees; for (42), whose sign conventions differ, $`\det = b^2 - c^2`$ |
| 3 | $`-t^2 + v^2`$ (59) | agrees |
| 4 | $`f^2 + b^2 + \det c`$ (Table 1, (77), (78)) | $`f^2 - b^2 + \det c`$, with $`b`$ of (76) summed over $`i<j`$, $`k<l`$; the full sum of (76) is four times larger, and neither sign matches with it |
| 5 | $`p^2 + t^2 + v^2`$ | $`p^2 - t^2 + v^2`$ |

Two further points. In (72) $`am - bl + ck`$ is the Pfaffian of $`c`$, not its permanent; with that
reading (74), $`\det c = (am - bl + ck)^2`$, holds. In (10), the expansion of
$`(P \wedge Q \wedge R \wedge S)^2`$ by bivector products, the term
$`[(P \wedge Q) \cdot (Q \wedge R)][(R \wedge S) \cdot (S \wedge P)]`$ has the wrong sign; with
$`P \wedge S`$ in place of $`S \wedge P`$ it is the Laplace expansion of the Gram determinant along
the rows of $`P`$ and $`Q`$.

## 5. The isometry from a bivector (draft §§5–6) (IT8)

For $`b = P \wedge Q`$ the draft takes $`L = \mathrm{id} + P \otimes \alpha - Q \otimes \beta`$ (40), so
(28) becomes (42), $`\det = b^2 - c^2`$, and the printed inverse (44),
$`2/(c^2 - b^2)`$ times the matrix shown, is $`2M^{-1}`$. Checked (Sage, at fixed vectors in two
metrics, $`c`$ symbolic): (31), (32), (33), (36)–(38), (44)–(49) and (50) hold as printed. One sign
depends on the reading: with $`\widetilde g b`$ as in §2, (41) holds as

```math
L_c = \mathrm{id} + \frac{2}{c^2 - b^2}\Big( -c\, \widetilde g b + (\widetilde g b)^2 \Big),
\qquad \mathrm{tr}\, L_c = \dim E + \frac{4 b^2}{c^2 - b^2} ,
```

that is with $`c \to -c`$, or equally with $`\widetilde g b \to -\widetilde g b`$. Since $`c`$ is a free
parameter nothing else changes; (36) is (40) at $`c = -(\gamma + 1)`$ under this reading.

Theorem 14 says there are "exactly two" isometries from a simple bivector. The reading that makes
this true: the reflection (33) at $`c = 0`$, and the one-parameter family (41), which is (36) for the
rescaled bivector $`b' = 2c\, b/(c^2 - b^2)`$. Indeed (41) is
$`\mathrm{id} + \lambda\, \widetilde g b + \mu\, (\widetilde g b)^2`$ with
$`\lambda = 2c/(c^2 - b^2)`$ and $`\mu = 2/(c^2 - b^2)`$, and (36) for $`b'`$ needs
$`\lambda^2/(\gamma' + 1) = \mu`$ with $`\gamma'^2 = 1 + \lambda^2 b^2`$; both hold with
$`\gamma' = (c^2 + b^2)/(c^2 - b^2)`$, the $`\gamma`$ of (47), because
$`(c^2 + b^2)^2 = (c^2 - b^2)^2 + 4 c^2 b^2`$ (by hand). This is the content of (50).

## 6. The isometry from a trivector (draft §7) (IT9–IT10)

For $`t = P \wedge Q \wedge R`$ the draft takes $`L = \mathrm{id} - P \otimes \alpha - Q \otimes \beta - R \otimes \gamma`$
(52), with (28) in the form (56): $`c_{12} = -a`$, $`c_{13} = -b`$, $`c_{23} = -c`$. The vector

```math
v = aR - bQ + cP \qquad (57)
```

spans the kernel of $`c`$, and $`v \wedge t = 0`$. Checked: (56), (58), (59) $`\det M = v^2 - t^2`$,
(60), (61), (63) and (64), all as printed (Sage; (56)–(61) for general Gram entries, (63)–(64) at
fixed vectors). In particular the matrix of (60) is the adjugate of (56), not its transpose; the
transposition caught on 9 September 2009 was in an earlier matrix entered in the wrong order, and
the operator form

```math
L_{v,t} = \mathrm{id}_E - \frac{2}{v^2 - t^2}\Big( v \otimes gv + i_{gv} \circ \widetilde g t
 - g^{-1} \circ (\widetilde g t)^* \circ g^{\wedge} \circ \widetilde g t \Big) \qquad (63)
```

reproduces (52) with every sign as printed.

**IT9 (the jobs left open on pages 10–11).** With $`\gamma_t = (v^2 + t^2)/(v^2 - t^2)`$:

Job 1: $`\mathrm{tr}\big(g^{-1} \circ (\widetilde g t)^* \circ g^{\wedge} \circ \widetilde g t\big) = 3 t^2`$.
Job 2, the nine compositions, is not needed for what follows. Jobs 3 and 4: the minimal polynomial is

```math
(L - 1)(L + 1)(L^2 - 2\gamma_t L + 1) = 0, \qquad \mathrm{tr}\, L = \dim E - 4 + 2\gamma_t, \qquad \det L = -1 .
```

On $`W`$ alone $`(L + 1)(L^2 - 2\gamma_t L + 1) = 0`$ for general Gram entries, and the factor
$`L + 1`$ cannot be dropped. Item 1 and the statements on $`E`$ were checked at fixed vectors.

**IT10 (trivector-deformed reflection).** Let $`b_\Pi = i_{gv}\, t = (v \cdot P)\, Q \wedge R + (v \cdot Q)\, R \wedge P + (v \cdot R)\, P \wedge Q`$,
a bivector in $`W`$ orthogonal to $`v`$, with $`b_\Pi^2 = v^2 t^2`$. If $`v^2 \neq 0`$,

```math
L_{v,t} = R_v \circ L_\Pi = L_\Pi \circ R_v , \qquad
L_\Pi = \mathrm{id} + \frac{2}{v^2 (v^2 - t^2)}\Big( v^2\, \widetilde g b_\Pi + (\widetilde g b_\Pi)^2 \Big),
```

and $`L_\Pi`$ is the bivector isometry (41), as printed, of $`b_\Pi`$ with $`c = v^2`$, whose $`\gamma`$ by
(47) is $`(v^4 + v^2 t^2)/(v^4 - v^2 t^2) = \gamma_t`$. Checked on $`W`$ for general Gram entries
(Sage), together with $`b_\Pi^2 = v^2 t^2`$ and $`b_\Pi \perp v`$; with IT2 it holds on $`E`$ when $`G`$
is invertible. So the isometry from a trivector is a reflection in the vector $`v`$ composed with a
rotation or boost in the plane $`\Pi = W \cap v^\perp`$, the two commuting. At $`v = 0`$ it is
$`-\mathrm{id}_W`$ (IT5), the draft's "$`t`$-reflection"; when $`v^2 = 0 \neq t^2`$ the
decomposition fails and only IT3 applies.

Two consequences answer questions in the correspondence. First, the trivector adds no
kinematics to the bivector: what a boost or relative velocity it carries is that of $`L_\Pi`$ (an
interpretation; the draft hoped for a "4-ary relative velocity"). Second, Bill Page's question of
December 2009 about handedness: every isometry from a trivector has $`\det L = -1`$, in three
dimensions (where $`W = E`$) and in four. It is never connected to the identity through isometries
of this kind, consistent with left and right shoes being congruent but not deformable into each
other.

## 7. The tetravector (draft §8) and Challenge 17 (IT11–IT12)

**IT11.** For $`n = 4`$, IT3 gives $`L|_W = -(G + c)^{-1}(G - c)`$ with $`\det L = +1`$. When the
Pfaffian $`am - bl + ck`$ is non-zero, $`c`$ is invertible and no vector of $`W`$ is reversed
(IT4 has nothing to act on). The draft's closing guess, that the isometry is a deformation of the
bivector isometry (36) by $`\det c`$ and $`f`$, is consistent with this but was not pursued.

**IT12 (Challenge 17 made exact).** The draft asks how compositions of reflections relate to
isometries from multivectors, (66): $`L_{X_1} \circ L_{X_2} \circ \dots \simeq L_{X_1 \wedge X_2 \wedge \dots}`$.
For non-null $`X_i`$,

```math
R_{X_1} \circ R_{X_2} \circ \dots \circ R_{X_n} = L \ \text{of (IT0) with}\quad
c_{ij} = X_i \cdot X_j \ (i < j), \qquad c_{ij} = -X_i \cdot X_j \ (i > j),
```

that is $`M`$ upper triangular with diagonal $`X_i^2`$ and $`2 X_i \cdot X_j`$ above it. Checked on $`W`$
for general Gram entries, $`n = 2, 3, 4`$ (Sage); on $`W^\perp`$ both sides are the identity. Changing
the order of the reflections changes $`c`$. Every isometry from a multivector is a product of
reflections (Cartan–Dieudonné), and by IT12 every product of reflections in independent non-null
vectors is an isometry from their multivector. The reflections need an ordered set of non-null
vectors; the multivector needs only the subspace and a skew form on it. This also answers Oziewicz's
question of 21 January 2010, whether all isometries come from reflections "avoiding our complicated
algebra": they do, and each such product is one of the draft's isometries.

## 8. The link problem (IT13)

The second step of Oziewicz's programme of September 2009 (§1) is the link problem: given $`V`$
and $`W'`$ with $`V^2 = W'^2`$, find the isometries with $`LV = W'`$. Oziewicz posed it for boosts
in *The Lorentz boost-link is not unique* (2006), where a third, privileged vector picks the
solution (read from the abstract). Write

```math
u = V - W' , \qquad s = V + W' , \qquad u \cdot s = V^2 - W'^2 = 0 .
```

**IT13 (link criterion; Lean `L_link`, `L_link_iff`, `L_link_first`).** For the isometry (IT0)
with $`M = G + c`$ invertible, $`L V = V - \sum_i a_i X_i`$ whenever $`M a = 2\,(X_j \cdot V)_j`$, and
conversely when the $`X_i`$ are linearly independent. In Wall's terms (IT6) $`L V = W'`$ holds exactly
when $`u \in W`$ and $`\chi_L(u, w) = V \cdot w`$ for every $`w \in W`$. Take $`u`$ as the first vector,
$`X_1 = u`$. Then the condition fixes the first column of $`c`$ and nothing else:

```math
c_{j1} = s \cdot X_j \qquad (j = 1, \dots, n) ,
```

and the entries $`c_{ij}`$ with $`2 \le i < j \le n`$ are free, subject to $`\det M \neq 0`$. The
equation for $`j = 1`$ reads $`0 = s \cdot u`$, that is $`V^2 = W'^2`$. The Lean statements hold for any
module over any commutative ring; `L_link_first` does not even need $`c`$ to be skew (skewness is
what makes $`L`$ an isometry, IT1).

Every link is of this form. The moved space of a link contains $`u = V - LV`$, and by Wall's
Lemma 1.1.2 an isometry is fixed by its moved space and its form, so a link with moved space $`W`$
is the one of IT13 for some admissible $`c`$ (over a field of characteristic not 2, with a
non-degenerate metric, as in IT6). For a given $`W`$ the links form a family with $`(n - 1)(n - 2)/2`$ parameters:
$`0, 0, 1, 3`$ for $`n = 1, 2, 3, 4`$. That is the dimension of the rotation group of
$`W \cap V^\perp`$, as it must be, since two links in $`W`$ differ by an isometry of $`W`$ that
fixes $`V`$. The sign of $`\det L = (-1)^n`$ (IT3) does not depend on $`c`$.

| $`n`$ | links with moved space $`W`$ | $`\det L`$ | example in $`1 + 3`$ dimensions |
|---|---|---|---|
| 1 | one, $`W = \mathrm{span}(u)`$ | $`-1`$ | the reflection $`R_u`$ |
| 2 | one for each plane through $`u`$ | $`+1`$ | the binary boost; Oziewicz's boost-links |
| 3 | one-parameter family for each 3-space through $`u`$ | $`-1`$ | the binary boost times a reflection |
| 4 | three-parameter family | $`+1`$ | the binary boost times a rotation of the rest space |

**Bivector.** In the plane $`\mathrm{span}(V, W')`$ ($`X_2 = s`$, $`c_{21} = s^2`$) the link is the
binary boost $`B = R_{W'} \circ R_s`$. In the plane $`\mathrm{span}(u, E)`$ of an eagle $`E`$ it is
Oziewicz's boost-link $`L_{E \wedge w}`$ of *Concepts*
([`bodies_first.md`](bodies_first.md) §3). Checked at the example of RV3 there (Sage, exact
rationals in $`1 + 2`$ dimensions): the IT13 link in $`\mathrm{span}(u, E)`$ equals $`L_{E \wedge w}`$,
and it differs from the binary boost by the rotation of the street's rest space with
$`\cos t = 1081/1369`$ recorded in RV3. So Oziewicz's "boost-link is not unique" is the choice of a
plane through $`u`$, and the eagle is a way of choosing it.

**Trivector.** Let $`V, W'`$ be unit future timelike in signature $`(-,+,+,+)`$ with
$`\gamma = -V \cdot W'`$, and $`z`$ a unit spacelike vector orthogonal to both. Take
$`W = \mathrm{span}(V, W', z)`$ with the basis $`X = (u, s, z)`$, which is orthogonal. IT13 gives
$`c_{21} = s^2`$, $`c_{31} = 0`$, and $`c_{32} = \tau`$ free. Checked in Sage, for all $`\tau`$ (a
rational function field), at $`\gamma = 5/3`$ and again with the rapidity symbolic:

- $`L V = W'`$, $`\det L = -1`$, and $`L = B \circ R_n`$ with $`n`$ a spacelike vector in the rest space
  of $`V`$ inside $`W`$. In the rest frame of $`V`$ with the boost along $`e_1`$ and $`z = e_2`$,
  $`n \propto \tau (k - 1)\, e_1 + 2 (k + 1)\, e_2`$, where $`k = e^{\rho}`$ and $`\rho`$ is the rapidity.
  At $`\tau = 0`$, $`n = z`$ and $`L = B \circ R_z = R_z \circ B`$. As $`\tau \to \infty`$, $`n`$ turns
  to the boost direction and $`L`$ tends to $`R_u`$ (by hand from the formula for $`n`$).
- The vector (57) is $`v = s^2 z + \tau u`$, with $`L v = -v`$. The bivector factor $`L_\Pi`$ of IT10
  has, with $`\theta`$ the angle between $`n`$ and $`z`$ in the rest space of $`V`$,

```math
\gamma_t - 1 = (\gamma - 1) \cos^2 \theta .
```

- Two members of the family differ by a rotation of the rest space of $`V`$ in the plane
  $`W \cap V^\perp`$.

**What the extra parameter means (an interpretation).** All links in a given $`W`$ carry $`V`$ to
$`W'`$; they differ only by isometries that fix $`V`$, so the free parameters are orientations of
the rest space of $`V`$, not velocities. For a bivector that freedom sits in the choice of plane
(Oziewicz's eagle, the Thomas–Wigner rotation of RV3); for a trivector it is the choice of a 3-space
together with the angle $`\theta`$. Three things follow.

1. The trivector adds no velocity. Every trivector link is the binary boost followed by the
   reflection $`R_n`$ of one direction of the rest space of $`V`$; $`\theta`$ says which direction.
   This sharpens the remark after IT10.
2. Every trivector link is improper, though orthochronous ($`B`$ and $`R_n`$ with $`n`$ spacelike keep
   the time orientation). As a change of observer it turns a left shoe into a right one, which is
   Bill Page's handedness question of December 2009 in another form.
3. A velocity read off the trivector link through its bivector factor (IT10) is slower than the
   binary one, $`\gamma_t \le \gamma`$, with equality only at $`\theta = 0`$. The eagle links do the
   same, $`\gamma_{AB} - 1 = \cosh^2 r\,(\gamma_{\text{ternary}} - 1)`$ (TV5 of
   [`ternary_mass_centre.md`](../analysis/ternary_mass_centre.md)). In both cases a link that is not
   the binary boost carries a smaller boost parameter. Whether the two formulas are one is not
   checked.

The draft hoped for a "4-ary relative velocity". IT13 suggests what that could mean: a trivector
link is fixed by $`V`$, $`W'`$, a third vector that chooses $`W`$, and the angle $`\theta`$, which a
fourth vector could fix (for example $`n`$ along the projection of a fourth observer into the rest
space of $`V`$). This is a question, not a reading of the draft (IT-SP4).

## 9. Open items

- **IT-SP1.** The link problem for a trivector. Answered by IT13 (§8).
- **IT-SP2.** IT12 for all $`n`$, and IT10, proved in Lean (both are exact checks in Sage only).
- **IT-SP3.** The draft's LaTeX source. Not found; Oziewicz's files, or J. Cruz Guzmán, who
  received the draft of 17 September 2009, may have it.
- **IT-SP4.** Is $`\gamma_t - 1 = (\gamma - 1)\cos^2\theta`$ of IT13 the same formula as TV5 for the
  eagle links? And does a fourth observer fix the angle $`\theta`$ of a trivector link in a natural
  way, giving the "4-ary" velocity the draft hoped for?

## 10. Checks

| What | Tool | Result |
|---|---|---|
| IT1–IT5 | Lean 4.36.0 with Mathlib v4.36.0 | build of commit `3598c90`, 6 December 2026: ok; axioms `propext`, `Classical.choice`, `Quot.sound` only |
| §§2–7 | SageMath 10.10 | run of 6 December 2026: `CHECKS 289`, `FAILURES []` |
| IT13 (`L_link`, `L_link_iff`, `L_link_first`) | Lean 4.36.0 with Mathlib v4.36.0 | build of commit `3bf304b`, 6 December 2026: ok; axioms `propext`, `Classical.choice`, `Quot.sound` only |
| §8 | SageMath 10.10 | run of 6 December 2026: `CHECKS 108`, `FAILURES []` |

The Lean file is `lean/Oziewicz/IsometryMultivector.lean`, with the theorems `isometry`,
`hN_of_inverse`, `L_of_orthogonal`, `L_span`, `L_neg` and `L_involutive`, built with `lean_build`
on the branch `claude/isometry-trivector`. The Sage script is `src/verify_isometry_trivector.sage`,
saved run `20261206-110746-verify_isometry_trivector`.

The Sage script has three parts. Part A works with the Gram entries and the constants as
independent symbols, so its identities hold for all vectors and metrics: (5), (7), (9), (10),
(56)–(61), (71)–(78), Table 1 for $`n = 2`$ to $`5`$, IT6, IT9 on $`W`$, IT10 and IT12. Parts B and C build
the operators on $`\mathbb{Q}^5`$ at fixed rational vectors (three seeds) in two metrics,
$`\mathrm{diag}(-1, 1, 1, 1, 1)`$ and a random symmetric one, with $`a, b, c`$ symbolic: exact at those
points, a spot check in the vectors. Misprints and conventions are recorded as checks that must
fail as printed and hold when corrected. CI cannot run Sage or build Lean.

The three link theorems of IT13 were built on the branch `claude/isometry-link` (build log
`20261206-131406-build-oziewicz`). The Sage script for §8 is `src/verify_isometry_link.sage`, saved
run `20261206-131629-verify_isometry_link`, identical to the committed file. Its Part A checks the
recipe on $`\mathbb{Q}^5`$ for $`n = 2, 3, 4`$ (two metrics, two seeds, free entries of $`c`$
symbolic, with must-fail variants: the wrong sign of the fixed column, and $`u \notin W`$); Part B
the bivector case against RV3; Parts C and D the trivector family in $`1 + 3`$ dimensions, at
$`\gamma = 5/3`$ and with the rapidity symbolic.

What the checks found in the draft: (10) one sign; (41) the sign of $`c`$ relative to the reading
of $`\widetilde g b`$; Table 1, (77) and (78) the sign of $`b^2`$ for $`n = 4`$ and of $`t^2`$ for
$`n = 5`$; (72) "permanent" for Pfaffian. The reference list cites Urbantke as "Ubantke".
Everything else that was checked holds as printed.

## References

- Z. Oziewicz and W. S. Page, "Isometry from Trivector", draft, 7 January 2010 (13 pp.; earlier
  versions 8–17 September 2009). Not public, not committed.
- Z. Oziewicz, "Isometry from reflections versus isometry from bivector", *Adv. Appl. Clifford
  Alg.* 19 (2009) 793–817, [DOI](https://doi.org/10.1007/s00006-009-0194-z).
- Z. Oziewicz, "The Lorentz boost-link is not unique", [arXiv:math-ph/0608062](https://arxiv.org/abs/math-ph/0608062).
- J. McCammond and G. Paolini, "Factoring isometries of quadratic spaces into reflections",
  [arXiv:2103.02507](https://arxiv.org/abs/2103.02507) (2021): Theorem 1.6 and Lemma 1.7, read
  through a summariser, 6 December 2026.
- G. E. Wall, "On the conjugacy classes in the unitary, symplectic and orthogonal groups",
  *J. Austral. Math. Soc.* 3 (1963) 1–63, [DOI](https://doi.org/10.1017/S1446788700027622):
  §§1.1–1.3 read in a copy supplied by Bill Page, 6 December 2026. Wall cites for the
  parametrization his "The structure of a unitary factor group", *Publ. Math. IHÉS* 1 (1959)
  (not read).
- H. K. Urbantke, "Lorentz transformations from reflections: some applications",
  [arXiv:math-ph/0212038](https://arxiv.org/abs/math-ph/0212038) (cited by the draft; not read for this note).
