/-
  Oziewicz/DeGroot.lean: the algebra behind de Groot and Suttorp's equations (117)-(124)
  (*Foundations of Electrodynamics*, 1972, chapter IV, §3) and the remark on det g, read as
  in supplement/degroot_suttorp.md (prefix DS).

  Companion of supplement/degroot_suttorp.md and src/verify_degroot.py. Built with
  `lean_build` (skill `lean`); `lean/Axioms.lean` lists the axioms of each theorem. CI does
  not run Lean.

  Copyright (C) 2026 Bill Page. AGPL-3.0-or-later.

  Model. V is a module over a commutative ring R; a clock is a covector ζ (an element of
  the dual), with no metric. The contraction of ζ with the bivector p ∧ u is written out,
  ev_ζ (p ∧ u) = ζ(p) u - ζ(u) p, so no exterior algebra is needed. For a free body with
  spin s about its centre and (117) ds/ds = p ∧ u, the derivative of a supplementary
  condition ev_ζ s = 0 along the world line is ev_ζ (p ∧ u) when ζ is constant (DS2), and
  ev_{ζ'} s + ev_ζ (p ∧ u) when ζ moves (DS3, with ζ' = g(a, ·) for Mathisson–Pirani).
  Differentiation along the line is not formalised; the theorems are the algebraic step.

  Section Noether (DS9): for derivations of any commutative algebra A, a one-form θ is an
  A-linear function of derivations, its exterior derivative is given on two derivations by
  dθ(X, Y) = X(θY) - Y(θX) - θ[X, Y], and its Lie derivative is `Acceleration.lieForm`.
  If X solves the equation of motion ι_X dθ = 0 and Z is a symmetry in the sense
  (L_Z θ)(X) = X f, then θZ - f is constant along X. No metric, no tensor, no integral.
-/
import Oziewicz.Acceleration
import Mathlib.LinearAlgebra.Dual.Defs
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

namespace DeGroot

section Clock

variable {R V : Type*} [CommRing R] [AddCommGroup V] [Module R V]

/-- A clock `ζ` contracted with the bivector `p ∧ u`: `ev_ζ (p ∧ u) = ζ(p) u - ζ(u) p`. -/
def evWedge (ζ : Module.Dual R V) (p u : V) : V := ζ p • u - ζ u • p

/-- DS2. If `ev_ζ (p ∧ u) = 0` and `ζ(p)` is a unit, then `u = ζ(p)⁻¹ ζ(u) p`: the velocity
of the centre of a constant clock is along `p`. With `ζ = g(p, ·)` this is de Groot's
(118) ⇒ (119). -/
theorem parallel_of_evWedge (ζ : Module.Dual R V) (p u : V)
    (h : evWedge ζ p u = 0) (hp : IsUnit (ζ p)) :
    u = ((hp.unit⁻¹ : Rˣ) : R) • (ζ u • p) := by
  have h' : ζ p • u = ζ u • p := sub_eq_zero.mp h
  calc u = ((hp.unit⁻¹ : Rˣ) : R) • (ζ p • u) := by
        rw [smul_smul, IsUnit.val_inv_mul, one_smul]
    _ = ((hp.unit⁻¹ : Rˣ) : R) • (ζ u • p) := by rw [h']

/-- DS3. If `ev_ζ (p ∧ u) + w = 0` and `ζ(u)` is a unit, then `p = ζ(u)⁻¹ (ζ(p) u + w)`.
With `ζ = g(u, ·)` and `w = a_α s^{αβ}` (Mathisson–Pirani), this is `p = m u - c⁻² a·s`:
`p` leaves the direction of `u` by exactly `w`. -/
theorem momentum_of_moving_clock (ζ : Module.Dual R V) (p u w : V)
    (h : evWedge ζ p u + w = 0) (hu : IsUnit (ζ u)) :
    p = ((hu.unit⁻¹ : Rˣ) : R) • (ζ p • u + w) := by
  have h' : ζ u • p = ζ p • u + w := by
    unfold evWedge at h
    rw [← sub_eq_zero, ← neg_eq_zero, ← h]; abel
  calc p = ((hu.unit⁻¹ : Rˣ) : R) • (ζ u • p) := by
        rw [smul_smul, IsUnit.val_inv_mul, one_smul]
    _ = ((hu.unit⁻¹ : Rˣ) : R) • (ζ p • u + w) := by rw [h']

end Clock

section Det

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- DS7. Under a change of basis `J`, a bilinear form's Gram matrix goes to `Jᵀ g J`, and
`det g` is multiplied by `(det J)²`: it is a density of weight 2, not a scalar. -/
theorem det_congr {R : Type*} [CommRing R] (J g : Matrix n n R) :
    (J.transpose * g * J).det = J.det ^ 2 * g.det := by
  rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose]; ring

/-- DS7. Over an ordered field, the sign of `det g` is invariant under invertible changes
of basis; so `det g < 0` can be a theorem about a metric, `det g = -c²` cannot. -/
theorem det_congr_neg {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (J g : Matrix n n K) (hJ : J.det ≠ 0) :
    (J.transpose * g * J).det < 0 ↔ g.det < 0 := by
  rw [det_congr]
  have h2 : 0 < J.det ^ 2 := by positivity
  constructor
  · intro h
    by_contra hg
    have hg' : 0 ≤ g.det := not_lt.mp hg
    nlinarith
  · intro h; nlinarith

end Det

section Noether

variable {R A : Type*} [CommRing R] [CommRing A] [Algebra R A]

local notation "𝔛" => Derivation R A A

/-- The exterior derivative of a one-form, evaluated on two derivations:
`dθ(X, Y) = X(θY) - Y(θX) - θ[X, Y]`. -/
def dForm (θ : 𝔛 →ₗ[A] A) (X Y : 𝔛) : A := X (θ Y) - Y (θ X) - θ ⁅X, Y⁆

/-- DS9, the identity: `X(θZ) = (L_Z θ)(X) + dθ(X, Z)` for any one-form `θ` and any two
derivations `X`, `Z`. -/
theorem noether_identity (θ : 𝔛 →ₗ[A] A) (X Z : 𝔛) :
    X (θ Z) = Acceleration.lieForm Z θ X + dForm θ X Z := by
  rw [Acceleration.lieForm, dForm, ← lie_skew X Z, map_neg]
  ring

/-- DS9, Noether's theorem for an action form: if `X` solves `ι_X dθ = 0` and
`(L_Z θ)(X) = X f`, then `θZ - f` is constant along `X`. -/
theorem conserved_of_symmetry (θ : 𝔛 →ₗ[A] A) (X Z : 𝔛) (f : A)
    (hX : ∀ Y, dForm θ X Y = 0) (hZ : Acceleration.lieForm Z θ X = X f) :
    X (θ Z - f) = 0 := by
  rw [map_sub, noether_identity θ X Z, hX Z, hZ]
  ring

end Noether

end DeGroot
