/-
  Oziewicz/BoostPolynomial.lean: the boost of a pair of bodies as a polynomial in the pair's
  bivector, and the two-boost composite as a product of two space inversions.

  Companion of analysis/observer_idempotents.md (OI6) and analysis/composite_boosts.md (step 9,
  prefix CB). Setting: any module `V` over any commutative ring `R` with a symmetric bilinear
  form `B` (the metric `g` of signature (-,+,+,+), c = 1). A body is a vector `X` with
  `B X X = -1`; for two bodies `γ = -B X Y`, and `c` is any scalar with `c (1 + γ) = 1`.

  * `gen B X Y v = B Y v • X - B X v • Y` is the pair's bivector `X ∧ Y` acting on vectors
    (the rescaled generator of Cislo, Oziewicz and Page, Observation 4.1).
  * `gen_cube`: `gen³ = (γ² - 1) gen` (their (39)); `gen_self`: `gen X = Y - γ X`.
  * `boost` is their (41), `v + gen v + c • gen (gen v)`; `boost_X`, `boost_Y`, `boost_isometry`:
    it carries `X` to `Y` and `Y` to `2γY - X` and preserves `B` (MC1's boost).
  * `par u k v = -v - (k B u v) • u` with `k B u u = -2` is the space inversion of the observer
    along `u` (it fixes `u` and reverses its rest space); `par_par`: it is an involution;
    `par_mid_swap`: the space inversion at `m = X + Y` exchanges `X` and `Y`.
  * `boost_eq_par_mid`, `boost_eq_mid_par`: the boost is `P_Y P_m = P_m P_X`, with `m = X + Y`
    the mass centre of two equal masses (CB1).
  * `composite_eq_par_par`: `L_ZY L_YX = P_{Y+Z} P_{X+Y}` (CB2).
  * `rotor_product`: in any ring, if `Y * Y = 1` then `(1 + ZY)(1 + YX) = (Y + Z)(X + Y)`; in the
    spacetime algebra `Cl(V, -g)` this makes the rotor of the composite a product of two
    vectors (CB5); `rotor_product3`, `rotor_product4`: three and four boosts, whose rotors are
    `(X₃ + X₄) X₃ (X₂ + X₃)(X₁ + X₂)` and `(X₄ + X₅)(X₃ + X₄)(X₂ + X₃)(X₁ + X₂)` (CB6).

  Copyright (C) 2026 Bill Page. AGPL-3.0-or-later.
-/
import Mathlib

namespace BoostPolynomial

variable {R V : Type*} [CommRing R] [AddCommGroup V] [Module R V]
variable (B : LinearMap.BilinForm R V)

/-- The bivector `X ∧ Y` of a pair, acting on vectors. -/
def gen (X Y : V) (v : V) : V := B Y v • X - B X v • Y

/-- The paper's (41): `id + gen + c gen²`. -/
def boost (X Y : V) (c : R) (v : V) : V := v + gen B X Y v + c • gen B X Y (gen B X Y v)

/-- Space inversion of the observer along `u`; `k` normalizes, `k B u u = -2`. -/
def par (u : V) (k : R) (v : V) : V := -v - (k * B u v) • u

section
variable (hsym : ∀ u v : V, B u v = B v u)
include hsym

omit hsym in
lemma gen_apply (X Y v : V) : gen B X Y v = B Y v • X - B X v • Y := rfl

/-- `gen X = Y - γ X`: the pair's bivector applied to `X` is `γ` times the velocity of `Y`
relative to `X`. -/
theorem gen_self (X Y : V) (hXX : B X X = -1) :
    gen B X Y X = Y - (-B X Y) • X := by
  simp only [gen, hXX, hsym Y X]
  module

/-- `gen³ = (γ² - 1) gen`, the paper's (39) with `sinh² r = γ² - 1`. -/
theorem gen_cube (X Y v : V) (hXX : B X X = -1) (hYY : B Y Y = -1) :
    gen B X Y (gen B X Y (gen B X Y v)) = ((B X Y) ^ 2 - 1) • gen B X Y v := by
  simp only [gen, map_sub, map_smul, smul_eq_mul, hXX, hYY, hsym Y X]
  module

theorem boost_X (X Y : V) (c : R) (hXX : B X X = -1) (hYY : B Y Y = -1)
    (hc : c * (1 + -B X Y) = 1) : boost B X Y c X = Y := by
  simp only [boost, gen, map_sub, map_smul, smul_eq_mul, hXX, hYY, hsym Y X]
  match_scalars <;> first | ring1 | linear_combination (-(1 + B X Y)) * hc

theorem boost_Y (X Y : V) (c : R) (hXX : B X X = -1) (hYY : B Y Y = -1)
    (hc : c * (1 + -B X Y) = 1) : boost B X Y c Y = (2 * -B X Y) • Y - X := by
  simp only [boost, gen, map_sub, map_smul, smul_eq_mul, hXX, hYY, hsym Y X]
  match_scalars <;> first | ring1 | linear_combination (-(1 + B X Y)) * hc

omit hsym in
/-- `gen` commutes with scalars. -/
lemma gen_smul (X Y w : V) (a : R) : gen B X Y (a • w) = a • gen B X Y w := by
  simp only [gen, map_smul, smul_eq_mul, smul_sub, smul_smul]

/-- The pair's bivector is antisymmetric for `B`. -/
theorem gen_antisymm (X Y u v : V) : B (gen B X Y u) v = -B u (gen B X Y v) := by
  simp only [gen, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul,
    hsym Y u, hsym X u]
  ring

/-- The boost preserves `B`. -/
theorem boost_isometry (X Y u v : V) (c : R) (hXX : B X X = -1) (hYY : B Y Y = -1)
    (hc : c * (1 + -B X Y) = 1) : B (boost B X Y c u) (boost B X Y c v) = B u v := by
  have h3 := gen_cube B hsym X Y v hXX hYY
  have a := gen_antisymm B hsym X Y
  simp only [boost, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul,
    a, h3, gen_smul]
  linear_combination (B u (gen B X Y (gen B X Y v)) * (1 - c * (1 + B X Y))) * hc

omit hsym in
/-- The space inversion is an involution. -/
theorem par_par (u : V) (k : R) (hk : k * B u u = -2) (v : V) : par B u k (par B u k v) = v := by
  simp only [par, map_neg, map_sub, map_smul, smul_eq_mul]
  match_scalars <;> first | ring1 | linear_combination (k * B u v) * hk

/-- The space inversion at the mass centre of two equal masses exchanges the two bodies. -/
theorem par_mid_swap (X Y : V) (c : R) (hXX : B X X = -1) (hc : c * (1 + -B X Y) = 1) :
    par B (X + Y) c X = Y := by
  simp only [par, map_add, LinearMap.add_apply, hXX, hsym Y X]
  match_scalars <;> linear_combination hc

/-- **CB1.** The boost is the space inversion at `Y` after the space inversion at the mass
centre of two equal masses, `m = X + Y`: `L_YX = P_Y P_m`. -/
theorem boost_eq_par_mid (X Y : V) (c : R) (hXX : B X X = -1) (hYY : B Y Y = -1)
    (hc : c * (1 + -B X Y) = 1) (v : V) :
    boost B X Y c v = par B Y 2 (par B (X + Y) c v) := by
  simp only [boost, par, gen, map_add, map_neg, map_sub, map_smul, LinearMap.add_apply,
    smul_eq_mul, hXX, hYY, hsym Y X]
  match_scalars <;> first | ring1 | linear_combination (-(B Y v)) * hc | linear_combination (B X v + 2 * B Y v) * hc

/-- The other factorization: `L_YX = P_m P_X`. -/
theorem boost_eq_mid_par (X Y : V) (c : R) (hXX : B X X = -1) (hYY : B Y Y = -1)
    (hc : c * (1 + -B X Y) = 1) (v : V) :
    boost B X Y c v = par B (X + Y) c (par B X 2 v) := by
  simp only [boost, par, gen, map_add, map_neg, map_sub, map_smul, LinearMap.add_apply,
    smul_eq_mul, hXX, hYY, hsym Y X]
  match_scalars <;> first | ring1 | linear_combination (-(B Y v)) * hc | linear_combination (B X v + 2 * B Y v) * hc | linear_combination (2 * B X v - B Y v) * hc | linear_combination (B X v) * hc

/-- **CB2.** Two successive boosts `X → Y → Z` are the product of the space inversions at the
two mass centres: `L_ZY L_YX = P_{Y+Z} P_{X+Y}`. -/
theorem composite_eq_par_par (X Y Z : V) (c₁ c₂ : R) (hXX : B X X = -1) (hYY : B Y Y = -1)
    (hZZ : B Z Z = -1) (hc₁ : c₁ * (1 + -B X Y) = 1) (hc₂ : c₂ * (1 + -B Y Z) = 1) (v : V) :
    boost B Y Z c₂ (boost B X Y c₁ v) = par B (Y + Z) c₂ (par B (X + Y) c₁ v) := by
  rw [boost_eq_mid_par B hsym Y Z c₂ hYY hZZ hc₂, boost_eq_par_mid B hsym X Y c₁ hXX hYY hc₁,
    par_par B Y 2 (by rw [hYY]; ring)]

end

/-- **CB5.** In any ring, if `Y² = 1` then `(1 + ZY)(1 + YX) = (Y + Z)(X + Y)`. -/
theorem rotor_product {A : Type*} [Ring A] (X Y Z : A) (hY : Y * Y = 1) :
    (1 + Z * Y) * (1 + Y * X) = (Y + Z) * (X + Y) := by
  have h : Z * Y * (Y * X) = Z * X := by rw [mul_assoc, ← mul_assoc Y Y X, hY, one_mul]
  calc (1 + Z * Y) * (1 + Y * X) = 1 + Y * X + Z * Y + Z * Y * (Y * X) := by noncomm_ring
    _ = Y * X + Y * Y + Z * X + Z * Y := by rw [h, hY]; abel
    _ = (Y + Z) * (X + Y) := by noncomm_ring

/-- **CB6.** Three boosts: if `X₂² = X₃² = 1` then
`(1 + X₄X₃)(1 + X₃X₂)(1 + X₂X₁) = (X₃ + X₄) X₃ (X₂ + X₃)(X₁ + X₂)`, a product of four vectors. -/
theorem rotor_product3 {A : Type*} [Ring A] (X₁ X₂ X₃ X₄ : A) (h₂ : X₂ * X₂ = 1)
    (h₃ : X₃ * X₃ = 1) :
    (1 + X₄ * X₃) * (1 + X₃ * X₂) * (1 + X₂ * X₁) = (X₃ + X₄) * X₃ * (X₂ + X₃) * (X₁ + X₂) := by
  have e : 1 + X₄ * X₃ = (X₃ + X₄) * X₃ := by rw [add_mul, h₃]
  rw [mul_assoc, rotor_product X₁ X₂ X₃ h₂, e]
  simp only [mul_assoc]

/-- **CB6.** Four boosts: if `X₂² = X₄² = 1` the rotor is the product of the four midpoints. -/
theorem rotor_product4 {A : Type*} [Ring A] (X₁ X₂ X₃ X₄ X₅ : A) (h₂ : X₂ * X₂ = 1)
    (h₄ : X₄ * X₄ = 1) :
    (1 + X₅ * X₄) * (1 + X₄ * X₃) * (1 + X₃ * X₂) * (1 + X₂ * X₁) =
      (X₄ + X₅) * (X₃ + X₄) * (X₂ + X₃) * (X₁ + X₂) := by
  calc (1 + X₅ * X₄) * (1 + X₄ * X₃) * (1 + X₃ * X₂) * (1 + X₂ * X₁)
        = ((1 + X₅ * X₄) * (1 + X₄ * X₃)) * ((1 + X₃ * X₂) * (1 + X₂ * X₁)) := by
          simp only [mul_assoc]
    _ = ((X₄ + X₅) * (X₃ + X₄)) * ((X₂ + X₃) * (X₁ + X₂)) := by
          rw [rotor_product X₁ X₂ X₃ h₂, rotor_product X₃ X₄ X₅ h₄]
    _ = (X₄ + X₅) * (X₃ + X₄) * (X₂ + X₃) * (X₁ + X₂) := by simp only [mul_assoc]

end BoostPolynomial
