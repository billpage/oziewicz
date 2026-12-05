/-
  Dynamics relative to the mass centre: analysis/mass_centre_dynamics.md (step 8, prefix MD).

  Results:
  * `deriv_pair_self` (MD3.1): for a derivation `D` of a commutative algebra `A` and a matrix `g`
    over `A` that is symmetric with `D`-constant entries, `D (g(p, p)) = 2 g(p, D p)`. With `D` the
    derivative along the motion and `f = D p` the force, the mass `g(p, p)` is constant exactly when
    `g(p, f) = 0`, if `2` is invertible (`mass_const_iff`). No metric signature, dimension or
    field is assumed.
  * `forces_sum_zero` (MD3.2): if `V` on configurations `ι → E` (any real normed space `E`) is
    invariant under the common translation of all bodies and has derivative `V'` at `r`, then
    `V'` vanishes on every common displacement: the forces `-∂_i V` sum to zero.
  * `balance_energy`, `mass_of_bodies` (MD2): for a bilinear form `B` over a field, if
    `G + E • Z = S` with `G = (-V) • Z` and `B Z Z = d ≠ 0`, then `B Z G / d = -V` and
    `B S S = (E - V)^2 * B Z Z`.
-/
import Mathlib

namespace MassCentreDynamics

open Finset

section Mass

variable {R A : Type*} [CommRing R] [CommRing A] [Algebra R A]
variable {ι : Type*} [Fintype ι]

/-- `g(p, q) = Σ_a Σ_b g a b * p a * q b`. -/
def pair (g : Matrix ι ι A) (p q : ι → A) : A := ∑ a, ∑ b, g a b * p a * q b

/-- MD3.1: `D (g(p, p)) = 2 g(p, D p)` for symmetric `g` with constant entries. -/
theorem deriv_pair_self (D : Derivation R A A) (g : Matrix ι ι A) (hg : g.IsSymm)
    (hD : ∀ a b, D (g a b) = 0) (p : ι → A) :
    D (pair g p p) = 2 * pair g p (fun b => D (p b)) := by
  have hterm : ∀ a b, D (g a b * p a * p b) = g a b * p a * D (p b) + g a b * p b * D (p a) := by
    intro a b
    simp only [Derivation.leibniz, hD, smul_eq_mul]
    ring
  have hswap : ∑ a, ∑ b, g a b * p b * D (p a) = ∑ a, ∑ b, g a b * p a * D (p b) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
    rw [hg.apply a b]
  unfold pair
  simp only [map_sum, hterm, Finset.sum_add_distrib, hswap]
  ring

/-- MD3.1, corollary: with `2` invertible, the mass is constant iff `g(p, D p) = 0`. -/
theorem mass_const_iff [Invertible (2 : A)] (D : Derivation R A A) (g : Matrix ι ι A)
    (hg : g.IsSymm) (hD : ∀ a b, D (g a b) = 0) (p : ι → A) :
    D (pair g p p) = 0 ↔ pair g p (fun b => D (p b)) = 0 := by
  rw [deriv_pair_self D g hg hD p]
  constructor
  · intro h
    calc pair g p (fun b => D (p b))
        = ⅟(2 : A) * (2 * pair g p (fun b => D (p b))) := (invOf_mul_cancel_left _ _).symm
      _ = 0 := by rw [h, mul_zero]
  · intro h
    rw [h, mul_zero]

end Mass

section Forces

/-- MD3.2: a potential invariant under a common translation of all bodies has derivative zero
along every common displacement, so the forces `-∂_i V` sum to zero. -/
theorem forces_sum_zero {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {ι : Type*} [Fintype ι] (V : (ι → E) → ℝ)
    (hV : ∀ (a : E) (r : ι → E), V (r + fun _ => a) = V r)
    (r : ι → E) (V' : (ι → E) →L[ℝ] ℝ) (h : HasFDerivAt V V' r) (a : E) :
    V' (fun _ => a) = 0 := by
  set line : ℝ → (ι → E) := fun t => r + t • (fun _ : ι => a) with hline_def
  have hline : HasDerivAt line (fun _ : ι => a) 0 := by
    have h1 := ((hasDerivAt_id (0 : ℝ)).smul_const (fun _ : ι => a)).const_add r
    simpa [hline_def] using h1
  have h0 : HasFDerivAt V V' (line 0) := by simpa [hline_def] using h
  have hcomp : HasDerivAt (V ∘ line) (V' (fun _ => a)) 0 := h0.comp_hasDerivAt 0 hline
  have hc : V ∘ line = fun _ => V r := by
    funext t
    have hs : (t • fun _ : ι => a) = fun _ => t • a := by
      funext i
      simp
    simp only [Function.comp, hline_def, hs, hV]
  rw [hc] at hcomp
  exact hcomp.unique (hasDerivAt_const 0 (V r))

end Forces

section Balance

variable {K M : Type*} [Field K] [AddCommGroup M] [Module K M]

/-- MD2: with `G = -V Z` and `B Z Z = d ≠ 0`, Schrödinger's energy of `G` relative to `Z` is
`-V`. -/
theorem balance_energy (B : LinearMap.BilinForm K M) (Z : M) (d V : K) (hZ : B Z Z = d)
    (hd : d ≠ 0) : B Z ((-V) • Z) / d = -V := by
  rw [map_smul, smul_eq_mul, hZ]
  field_simp

/-- MD2: if `G + E Z = S` (Oziewicz's balance (2.1.4), with `S = Σ E_ii X_i`) and `G = -V Z`,
then `B S S = (E - V)^2 B Z Z`: the bodies alone have the invariant mass `M - V/c^2`. -/
theorem mass_of_bodies (B : LinearMap.BilinForm K M) (Z G S : M) (E V : K)
    (hbal : G + E • Z = S) (hG : G = (-V) • Z) : B S S = (E - V) ^ 2 * B Z Z := by
  have hS : S = (E - V) • Z := by
    rw [← hbal, hG, ← add_smul]
    congr 1
    ring
  rw [hS]
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  ring

end Balance

end MassCentreDynamics
