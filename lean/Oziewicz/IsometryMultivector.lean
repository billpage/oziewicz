/-
  Oziewicz/IsometryMultivector.lean: isometries from simple multivectors.

  Companion of supplement/isometry_trivector.md, a summary of Oziewicz and Page,
  "Isometry from Trivector" (draft, 7 January 2010, not committed). The draft writes an
  isometry as `L = id - Σ X_i ⊗ α^i` (its (24), (39), (51)) and reduces `L* g L = g` to the
  matrix relation (28): `2 g X_i = Σ_j (X_i · X_j + c_ij) α^j` with `c` skew-symmetric. In
  the notation here `M = G + c` with `G` the Gram matrix of the vectors `X_i`, so the
  hypothesis on `M` is `M + Mᵀ = 2 G`, and the solution is `α = 2 M⁻¹ (g X)`, that is
  `L Y = Y - 2 Σ_ij N_ij (X_j · Y) X_i` with `N = M⁻¹`.

  What is proved, for any module `E` over any commutative ring, any symmetric bilinear form
  `B` on `E` and any finite family of vectors `X : ι → E` (no basis, no dimension, the
  vectors need not be independent):
  * `isometry`: if `N + Nᵀ = 2 Nᵀ G N` then `L` preserves `B`;
  * `hN_of_inverse`: that hypothesis holds when `N` is the inverse of a matrix `M` with
    `M + Mᵀ = 2 G` (the draft's (28) with any skew `c`);
  * `L_of_orthogonal`: `L` is the identity on vectors orthogonal to every `X_i`;
  * `L_span`: on the span, `L (Σ a_i X_i) = -Σ ((N Mᵀ) a)_i X_i`, the Cayley transform of
    `c` with a sign;
  * `L_neg`: `L w = -w` for `w = Σ a_i X_i` with `c a = 0` (for a trivector, `a` gives the
    draft's vector `v` of (57));
  * `L_involutive`: if `c = 0` (`M = G`) then `L ∘ L = id`, the "reflection from a
    multivector" (the draft's (33) for a bivector, the case `v = 0` for a trivector).

  Copyright (C) 2026 Bill Page. AGPL-3.0-or-later.
-/
import Mathlib

open Matrix

namespace IsometryMultivector

variable {R E ι : Type*} [CommRing R] [AddCommGroup E] [Module R E] [Fintype ι]

/-- `S a = Σ_i a_i X_i`. -/
noncomputable def S (X : ι → E) : (ι → R) →ₗ[R] E := Fintype.linearCombination R X

/-- `T Y = (X_i · Y)_i`, the components of `g Y` on the family. -/
def T (B : LinearMap.BilinForm R E) (X : ι → E) (Y : E) : ι → R := fun i => B (X i) Y

/-- The Gram matrix `G_ij = X_i · X_j`. -/
def gram (B : LinearMap.BilinForm R E) (X : ι → E) : Matrix ι ι R :=
  Matrix.of fun i j => B (X i) (X j)

/-- The ansatz `L = id - Σ X_i ⊗ α^i` with `α = 2 N (g X)`. -/
noncomputable def L (B : LinearMap.BilinForm R E) (X : ι → E) (N : Matrix ι ι R) (Y : E) : E :=
  Y - (2 : R) • S X (N *ᵥ T B X Y)

lemma B_S_left (B : LinearMap.BilinForm R E) (X : ι → E) (a : ι → R) (Y : E) :
    B (S X a) Y = a ⬝ᵥ T B X Y := by
  simp [S, Fintype.linearCombination_apply, map_sum, T, dotProduct]

lemma T_S (B : LinearMap.BilinForm R E) (X : ι → E) (a : ι → R) :
    T B X (S X a) = gram B X *ᵥ a := by
  funext i
  simp [S, Fintype.linearCombination_apply, map_sum, T, gram, mulVec, dotProduct, mul_comm]

/-- The ansatz is a `B`-isometry whenever `N + Nᵀ = 2 Nᵀ G N`. -/
theorem isometry (B : LinearMap.BilinForm R E) (hB : ∀ x y, B x y = B y x)
    (X : ι → E) (N : Matrix ι ι R)
    (hN : N + Nᵀ = (2 : R) • (Nᵀ * gram B X * N)) (Y Z : E) :
    B (L B X N Y) (L B X N Z) = B Y Z := by
  set y := T B X Y
  set z := T B X Z
  have e1 : B (S X (N *ᵥ y)) Z = y ⬝ᵥ (Nᵀ *ᵥ z) := by
    rw [B_S_left, ← vecMul_transpose, ← dotProduct_mulVec]
  have e2 : B Y (S X (N *ᵥ z)) = y ⬝ᵥ (N *ᵥ z) := by
    rw [hB, B_S_left, dotProduct_comm]
  have e3 : B (S X (N *ᵥ y)) (S X (N *ᵥ z)) = y ⬝ᵥ ((Nᵀ * gram B X * N) *ᵥ z) := by
    rw [B_S_left, T_S, ← vecMul_transpose, ← dotProduct_mulVec]
    simp only [mulVec_mulVec, Matrix.mul_assoc]
  have hv : (2 : R) • ((Nᵀ * gram B X * N) *ᵥ z) = N *ᵥ z + Nᵀ *ᵥ z := by
    have := congrArg (fun M => M *ᵥ z) hN
    simp only [add_mulVec] at this
    rw [this, smul_mulVec]
  have hs : (2 : R) * (y ⬝ᵥ ((Nᵀ * gram B X * N) *ᵥ z))
      = y ⬝ᵥ (N *ᵥ z) + y ⬝ᵥ (Nᵀ *ᵥ z) := by
    rw [← smul_eq_mul, ← dotProduct_smul, hv, dotProduct_add]
  simp only [L, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul]
  rw [e1, e2, e3]
  linear_combination 2 * hs

/-- If `M N = 1` and `M + Mᵀ = 2 G` (the draft's (28): `M = G + c`, `c` skew), then
`N + Nᵀ = 2 Nᵀ G N`. -/
theorem hN_of_inverse [DecidableEq ι] (G M N : Matrix ι ι R) (hMN : M * N = 1)
    (hS : M + Mᵀ = (2 : R) • G) : N + Nᵀ = (2 : R) • (Nᵀ * G * N) := by
  have h1 : Nᵀ * M * N = Nᵀ := by rw [Matrix.mul_assoc, hMN, Matrix.mul_one]
  have h2 : Nᵀ * Mᵀ * N = N := by
    rw [← transpose_mul, hMN, transpose_one, Matrix.one_mul]
  calc N + Nᵀ = Nᵀ * (M + Mᵀ) * N := by
          rw [Matrix.mul_add, Matrix.add_mul, h1, h2, add_comm]
    _ = (2 : R) • (Nᵀ * G * N) := by
          rw [hS, Matrix.mul_smul, Matrix.smul_mul]

/-- `L` is the identity on vectors orthogonal to every `X_i`. -/
theorem L_of_orthogonal (B : LinearMap.BilinForm R E) (X : ι → E) (N : Matrix ι ι R) (Y : E)
    (hY : ∀ i, B (X i) Y = 0) : L B X N Y = Y := by
  have : T B X Y = 0 := funext hY
  simp [L, this]

/-- On the span of the family, `L (Σ a_i X_i) = -Σ ((N Mᵀ) a)_i X_i`. -/
theorem L_span [DecidableEq ι] (B : LinearMap.BilinForm R E) (X : ι → E) (M N : Matrix ι ι R)
    (hNM : N * M = 1) (hS : M + Mᵀ = (2 : R) • gram B X) (a : ι → R) :
    L B X N (S X a) = - S X ((N * Mᵀ) *ᵥ a) := by
  have key : a - (2 : R) • (N *ᵥ (gram B X *ᵥ a)) = - ((N * Mᵀ) *ᵥ a) := by
    have h2G : (2 : R) • (N *ᵥ (gram B X *ᵥ a)) = (N * M) *ᵥ a + (N * Mᵀ) *ᵥ a := by
      rw [← Matrix.mulVec_smul, ← smul_mulVec, ← hS, add_mulVec,
        Matrix.mulVec_add, mulVec_mulVec, mulVec_mulVec]
    rw [h2G, hNM, one_mulVec]
    abel
  rw [L, T_S, ← map_smul, ← map_sub, key, map_neg]

/-- A vector `w = Σ a_i X_i` with `c a = 0` (that is `Mᵀ a = M a`) is reversed: `L w = -w`. -/
theorem L_neg [DecidableEq ι] (B : LinearMap.BilinForm R E) (X : ι → E) (M N : Matrix ι ι R)
    (hNM : N * M = 1) (hS : M + Mᵀ = (2 : R) • gram B X) (a : ι → R)
    (ha : Mᵀ *ᵥ a = M *ᵥ a) : L B X N (S X a) = - S X a := by
  rw [L_span B X M N hNM hS, ← mulVec_mulVec, ha, mulVec_mulVec, hNM, one_mulVec]

/-- With `c = 0` (`M = G`) the isometry is an involution: a reflection from the
multivector `X_1 ∧ X_2 ∧ ...`. -/
theorem L_involutive [DecidableEq ι] (B : LinearMap.BilinForm R E) (X : ι → E) (N : Matrix ι ι R)
    (hGN : gram B X * N = 1) (Y : E) : L B X N (L B X N Y) = Y := by
  have hT : T B X (L B X N Y) = - T B X Y := by
    have hlin : T B X (L B X N Y)
        = T B X Y - (2 : R) • T B X (S X (N *ᵥ T B X Y)) := by
      funext i
      simp [T, L, map_sub, map_smul]
    rw [hlin, T_S, mulVec_mulVec, hGN, one_mulVec, two_smul]
    abel
  conv_lhs => rw [L, hT, Matrix.mulVec_neg, map_neg, smul_neg, sub_neg_eq_add]
  simp [L]

end IsometryMultivector
