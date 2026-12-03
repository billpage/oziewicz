/-
  Oziewicz/Acceleration.lean: Oziewicz's relative acceleration L_X v_XY as a Lie bracket of
  derivations, for any commutative algebra A over any commutative ring R (no manifold, no
  metric, no coordinates), as in the long version of *Many-body mass-centre* (revised
  11 April 2017), §1.8.

  Companion of supplement/lie_acceleration.md. Built with `lean_build` (skill `lean`);
  `lean/Axioms.lean` lists the axioms of each theorem. CI does not run Lean.

  Copyright (C) 2026 Bill Page. AGPL-3.0-or-later.

  Model. A material body is a derivation X of A (Oziewicz's "time-like derivation"). The
  scalar u : A stands for 1/γ, where γ is the groupoid factor of the pair; Oziewicz takes it
  symmetric (1.4.13), so the same u serves for (X, Y) and (Y, X). The binary velocity
  (1.4.7) is v_XY = u • Y - X, and his acceleration (Definition 1.8.1) is the Lie derivative
  L_X v_XY = ⁅X, v_XY⁆. Nothing here says that X is time-like or that u is 1/γ; the
  identities hold for every pair of derivations and every u.
-/
import Mathlib.RingTheory.Derivation.Lie

namespace Acceleration

variable {R A : Type*} [CommRing R] [CommRing A] [Algebra R A]

local notation "𝔛" => Derivation R A A

/-- Oziewicz's binary velocity (1.4.7), with `u` for `1/γ`. -/
def relVel (X Y : 𝔛) (u : A) : 𝔛 := u • Y - X

/-- The Leibniz rule for the bracket: `⁅X, u • Y⁆ = u • ⁅X, Y⁆ + (X u) • Y`. -/
theorem bracket_smul_right (X Y : 𝔛) (u : A) :
    ⁅X, u • Y⁆ = u • ⁅X, Y⁆ + X u • Y := by
  ext a
  simp only [Derivation.commutator_apply, smul_apply, smul_eq_mul, add_apply,
    Derivation.leibniz]
  ring

/-- (1.8.9): `L_X v_XY = ⁅X, Y/γ⁆ = (1/γ)⁅X, Y⁆ + X(1/γ) Y`. -/
theorem accel_eq (X Y : 𝔛) (u : A) :
    ⁅X, relVel X Y u⁆ = u • ⁅X, Y⁆ + X u • Y := by
  rw [relVel, lie_sub, lie_self, sub_zero, bracket_smul_right]

/-- The same acceleration is the Lie derivative along the body `U = Y/γ = X + v_XY`. -/
theorem accel_along_body (X Y : 𝔛) (u : A) :
    ⁅X, relVel X Y u⁆ = ⁅u • Y, relVel X Y u⁆ := by
  simp only [relVel, lie_sub, lie_self, sub_zero, zero_sub]
  rw [← lie_skew]

/-- One of the "strange" accelerations of (1.8.20): `L_Y v_XY = Y(1/γ) Y + ⁅X, Y⁆`. -/
theorem strange_accel (X Y : 𝔛) (u : A) :
    ⁅Y, relVel X Y u⁆ = Y u • Y + ⁅X, Y⁆ := by
  rw [relVel, lie_sub, bracket_smul_right, lie_self, smul_zero, zero_add, ← lie_skew,
    sub_neg_eq_add]

/-- Non-reciprocity of mutual accelerations (1.8.18)-(1.8.19), exactly:
`L_X v_XY + L_Y v_YX = X(1/γ) Y + Y(1/γ) X`, for a symmetric factor `γ`. -/
theorem mutual_sum (X Y : 𝔛) (u : A) :
    ⁅X, relVel X Y u⁆ + ⁅Y, relVel Y X u⁆ = X u • Y + Y u • X := by
  rw [accel_eq, accel_eq, ← lie_skew Y X, smul_neg]
  abel

/-- Newtonian composition (`γ = 1`, velocities `Q - P` etc.): accelerations add up to the
bracket of the two relative velocities, `a_PS = a_PQ + a_QS - ⁅v_PQ, v_QS⁆`. -/
theorem compose_newtonian (P Q S : 𝔛) :
    ⁅P, S - P⁆ = ⁅P, Q - P⁆ + ⁅Q, S - Q⁆ - ⁅Q - P, S - Q⁆ := by
  simp only [lie_sub, sub_lie, lie_self]
  abel

/-- The Lie derivative of a one-form `α` (an `A`-linear function of derivations) along `X`. -/
def lieForm (X : 𝔛) (α : 𝔛 →ₗ[A] A) (Z : 𝔛) : A := X (α Z) - α ⁅X, Z⁆

/-- The time-like part of the acceleration (MF10, part 4): if `α v = 0` then
`α (L_X v) = -(L_X α) v`. -/
theorem clock_of_accel (X v : 𝔛) (α : 𝔛 →ₗ[A] A) (hv : α v = 0) :
    α ⁅X, v⁆ = -lieForm X α v := by
  simp [lieForm, hv]

/-- Lie against covariant: for any torsion-free derivative `∇` (additive in both slots,
`∇_a b - ∇_b a = ⁅a, b⁆`), the derivative of `v` along the body `U = X + v` is the Lie
derivative along the reference plus a convective term:
`∇_U v = L_X v + ∇_v U`. -/
theorem material_eq_lie_add (nabla : 𝔛 → 𝔛 → 𝔛)
    (hadd₁ : ∀ a b c, nabla (a + b) c = nabla a c + nabla b c)
    (hadd₂ : ∀ a b c, nabla a (b + c) = nabla a b + nabla a c)
    (htor : ∀ a b, nabla a b - nabla b a = ⁅a, b⁆) (X v : 𝔛) :
    nabla (X + v) v = ⁅X, v⁆ + nabla v (X + v) := by
  rw [hadd₁, hadd₂, ← htor]
  abel

end Acceleration
