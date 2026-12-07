# Lean proofs

Lean 4.36.0 with Mathlib v4.36.0, pinned in `lean-toolchain`, `lakefile.toml` and
`lake-manifest.json` (the same pins as billpage/fricas-symbolic; never run `lake update`).
Used side by side with FriCAS, as
[`supplement/fricas_package_spec.md`](../supplement/fricas_package_spec.md) FS-R14 and §10.3
describe.

| Module | Contents |
|---|---|
| `Oziewicz/Observers.lean` | the operators cr and ev on forms over any module and any commutative ring; MG1 of *Magnetismo*, the derivation property of 𝒟 along a 1-form, the Galois relation, and OI1 (spec §10.3) |
| `Oziewicz/RankOne.lean` | rank-one maps `x ⊗ ξ` as `cr_x ev_ξ`: commutators are those of `gl(M)`, products carry a two-body term (review response §4) |
| `Oziewicz/Acceleration.lean` | Oziewicz's relative acceleration $`L_X v_{XY}`$ as a bracket of derivations of any commutative algebra: (1.8.9), mutual and "strange" accelerations, Newtonian composition (two and three steps), the time-like part, Lie against material acceleration, the 2003 projector acceleration (supplement LA) |
| `Oziewicz/DeGroot.lean` | the algebra of de Groot and Suttorp's (118)-(119) and of the Mathisson–Pirani momentum for any covector over any module; $`\det(J^{\mathsf T} g J) = (\det J)^2 \det g`$ and the invariance of its sign (supplement DS) |
| `Oziewicz/ExponentialEndomorphism.lean` | the algebra of Cisło, Oziewicz and Page, *Exponential of endomorphism*: the corrected degree-2 inverse, the quadratic relations (35)–(36) and (56) as reductions modulo the minimal polynomial, Hanson's decomposition, $`p(X)^{\mathsf T} g = g\, p(-X)`$, the isometry criterion $`p(-X)p(X) = 1`$, and odd traces (supplement EE) |
| `Oziewicz/BoostPolynomial.lean` | the boost of a pair as the polynomial `id + gen + c gen²` in the pair's bivector, `gen³ = (γ² - 1) gen`, the isometry (OI6); the space inversion at the equal-mass centre, `L_YX = P_Y P_m = P_m P_X` (CB1), the composite of two boosts as `P_{m'} P_m` (CB2), and `(1 + ZY)(1 + YX) = (Y + Z)(X + Y)` in any ring with `Y² = 1` (CB5), with the rotors of three and four boosts (CB6) |
| `Axioms.lean` | `#print axioms` of the cited theorems (not part of the library) |

**Build.** On the owner's server: `lean_build("oziewicz", ref)` on a pushed branch (skill
`lean`); the repository must be registered there once. Elsewhere: `lake exe cache get &&
lake build` in this folder. No CI job builds Lean.

**Licence.** AGPL-3.0-or-later, as for `src/`.
