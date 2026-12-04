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
import Mathlib.Tactic.Module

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

/-- LA7, three steps: with `Q = P + v₁`, `R = Q + v₂`, `S = R + v₃` and `γ = 1`, the
acceleration `[P, v₁ + v₂ + v₃]` of `S` relative to `P` is the sum of the three one-step
accelerations minus the three brackets of the velocities. Either grouping of the
two-step law gives this, so the law is associative. -/
theorem compose_three (P v₁ v₂ v₃ : 𝔛) :
    ⁅P, v₁ + v₂ + v₃⁆ = ⁅P, v₁⁆ + ⁅P + v₁, v₂⁆ + ⁅P + v₁ + v₂, v₃⁆
      - ⁅v₁, v₂⁆ - ⁅v₁, v₃⁆ - ⁅v₂, v₃⁆ := by
  simp only [lie_add, add_lie]
  abel

/-- The projector `p = τ ⊗ P` of a body `P` with clock `τ` (Cruz Guzmán and Oziewicz
2003), as a map of derivations, `p Z = (τ Z) P`. -/
def proj (τ : 𝔛 →ₗ[A] A) (P : 𝔛) (Z : 𝔛) : 𝔛 := τ Z • P

/-- The Lie derivative along `Q` of a map `f` of derivations, `(L_Q f) Z = [Q, f Z] - f [Q, Z]`. -/
def lieEnd (Q : 𝔛) (f : 𝔛 → 𝔛) (Z : 𝔛) : 𝔛 := ⁅Q, f Z⁆ - f ⁅Q, Z⁆

/-- LA10: `L_Q p = (L_Q τ) ⊗ P + τ ⊗ [Q, P]`. -/
theorem lie_proj (Q P : 𝔛) (τ : 𝔛 →ₗ[A] A) (Z : 𝔛) :
    lieEnd Q (proj τ P) Z = lieForm Q τ Z • P + τ Z • ⁅Q, P⁆ := by
  simp only [lieEnd, proj, lieForm, bracket_smul_right, sub_smul]
  abel

/-- LA10 on the body itself: if `τ P = 1`, then `(L_Q p) P = [Q, P] - τ [Q, P] P`, the
bracket of the two bodies projected along `P` into the kernel of `τ`. -/
theorem lie_proj_body (Q P : 𝔛) (τ : 𝔛 →ₗ[A] A) (h : τ P = 1) :
    lieEnd Q (proj τ P) P = ⁅Q, P⁆ - τ ⁅Q, P⁆ • P := by
  rw [lie_proj, lieForm, h, Derivation.map_one_eq_zero, one_smul, zero_sub, neg_smul]
  abel

/-- LA10, relation to Definition 1.8.1: if `τ Y = 1`, the 2017 acceleration `L_X v_XY`,
projected along `Y` into the kernel of `τ`, is `u` times the 2003 acceleration
`(L_X p) Y` of the body's projector. With `u = 1/γ`: `(L_X p) Y = γ (id - p)(L_X v_XY)`. -/
theorem proj_accel (X Y : 𝔛) (τ : 𝔛 →ₗ[A] A) (u : A) (h : τ Y = 1) :
    ⁅X, relVel X Y u⁆ - proj τ Y ⁅X, relVel X Y u⁆ = u • lieEnd X (proj τ Y) Y := by
  rw [lie_proj_body X Y τ h, accel_eq, proj]
  simp only [map_add, map_smul, h, smul_eq_mul, mul_one]
  module

end Acceleration
