/-
  verify_observers.lean: the observer identities of Oziewicz's *Magnetismo* in Lean 4 and
  Mathlib, for every module over every commutative ring (no basis, no dimension).

  Companion of supplement/fricas_package_spec.md, section 10.3. Checked with
  `run_lean` (project `scratch`, Lean 4.36.0, Mathlib v4.36.0) on Bill Page's server;
  this repository has no `lean/` project yet, so this is a scratch-run check, not a
  recorded result in the sense of the `lean` skill. CI does not run Lean.

  Copyright (C) 2026 Bill Page. AGPL-3.0-or-later.

  Model. `M` plays the part of the 1-forms `V*`. Forms are the Clifford algebra of the zero
  quadratic form on `M`, i.e. the exterior algebra of `M`. `cr a` is left multiplication by
  the 1-form `a : M`; `ev d` is `CliffordAlgebra.contractLeft d` for a functional
  `d : Module.Dual R M`. For `d = ev_X`, the evaluation of 1-forms at a vector `X`, these are
  Oziewicz's creation and evaluation operators, and `d a = α(X) = s`. Nothing requires `M`
  to be free or finitely generated, so the theorems hold in every rank.
-/
import Mathlib.LinearAlgebra.CliffordAlgebra.Contraction
import Mathlib.Algebra.Ring.Invertible
import Mathlib.Tactic.Module
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.LinearCombination

open CliffordAlgebra

namespace Observers

variable {R M : Type*} [CommRing R] [AddCommGroup M] [Module R M]

/-- Forms: the exterior algebra of `M`, as the Clifford algebra of `Q = 0`. -/
abbrev L (R M : Type*) [CommRing R] [AddCommGroup M] [Module R M] :=
  CliffordAlgebra (0 : QuadraticForm R M)

/-- Creation operator: `cr a x = a ∧ x`. -/
def cr (a : M) (x : L R M) : L R M := ι (0 : QuadraticForm R M) a * x
/-- Evaluation operator: contraction by the functional `d`. -/
def ev (d : Module.Dual R M) (x : L R M) : L R M := contractLeft d x
/-- `𝒰 = ev + cr`. -/
def U (a : M) (d : Module.Dual R M) (x : L R M) : L R M := ev d x + cr a x
/-- `𝒟 = cr ev`. -/
def D (a : M) (d : Module.Dual R M) (x : L R M) : L R M := cr a (ev d x)
/-- `𝓜 = ev cr`. -/
def Mo (a : M) (d : Module.Dual R M) (x : L R M) : L R M := ev d (cr a x)

variable (a b : M) (d : Module.Dual R M)

/-! ### The canonical anticommutation relations (1986, eq. (16); *Magnetismo* (4.7.1)) -/

theorem car (x : L R M) : ev d (cr a x) + cr a (ev d x) = d a • x := by
  simp [ev, cr, contractLeft_ι_mul]
theorem ev_ev (x : L R M) : ev d (ev d x) = 0 := by simp [ev, contractLeft_contractLeft]
theorem cr_cr (x : L R M) : cr a (cr a x) = 0 := by simp [cr, ← mul_assoc, ι_sq_scalar]
theorem cr_anti (x : L R M) : cr a (cr b x) = - cr b (cr a x) := by
  have h := ι_mul_ι_add_swap (Q := (0 : QuadraticForm R M)) a b
  simp only [QuadraticMap.polar, zero_apply, sub_zero, map_zero] at h
  simp only [cr, ← mul_assoc, ← neg_mul, eq_neg_of_add_eq_zero_left h]

/-! ### Linearity -/

theorem ev_add (x y : L R M) : ev d (x + y) = ev d x + ev d y := by simp [ev]
theorem cr_add (x y : L R M) : cr a (x + y) = cr a x + cr a y := by simp [cr, mul_add]
theorem ev_sub (x y : L R M) : ev d (x - y) = ev d x - ev d y := by simp [ev]
theorem cr_sub (x y : L R M) : cr a (x - y) = cr a x - cr a y := by simp [cr, mul_sub]
theorem ev_smul (r : R) (x : L R M) : ev d (r • x) = r • ev d x := by simp [ev]
theorem cr_smul (r : R) (x : L R M) : cr a (r • x) = r • cr a x := by simp [cr]
theorem cr_zero : cr a (0 : L R M) = 0 := by simp [cr]
theorem ev_zero : ev d (0 : L R M) = 0 := by simp [ev]
theorem ev_cr (x : L R M) : ev d (cr a x) = d a • x - cr a (ev d x) := by
  rw [← car a d x]; abel

/-! ### MG1 (*Magnetismo* (4.7.5), (4.8)); FS P1 -/

theorem U_sq (x : L R M) : U a d (U a d x) = d a • x := by
  simp only [U, ev_add, cr_add, ev_ev, cr_cr]; rw [← car a d x]; abel
theorem D_add_M (x : L R M) : D a d x + Mo a d x = d a • x := by
  simp only [D, Mo]; rw [← car a d x]; abel
theorem D_sq (x : L R M) : D a d (D a d x) = d a • D a d x := by
  simp only [D, ev_cr, ev_ev, cr_zero, sub_zero, cr_smul]
theorem M_sq (x : L R M) : Mo a d (Mo a d x) = d a • Mo a d x := by
  simp only [Mo]; rw [ev_cr a d (ev d (cr a x)), ev_ev, cr_zero, sub_zero]
theorem D_M (x : L R M) : D a d (Mo a d x) = 0 := by simp [D, Mo, ev_ev, cr_zero]
theorem M_D (x : L R M) : Mo a d (D a d x) = 0 := by simp [D, Mo, cr_cr, ev_zero]
theorem UDU (x : L R M) : U a d (D a d (U a d x)) = d a • Mo a d x := by
  simp only [U, D, Mo, ev_add, ev_ev, cr_cr, zero_add, add_zero, ev_cr, cr_sub, ev_smul,
    cr_smul, smul_sub, smul_zero, sub_zero]

/-! ### FS P2, for a 1-form `b`; `β = d b` -/

/-- `𝒟` is a derivation along `cr`: `𝒟 cr_b − cr_b 𝒟 = β cr_a`. -/
theorem D_cr (x : L R M) : D a d (cr b x) - cr b (D a d x) = d b • cr a x := by
  simp only [D, ev_cr, cr_sub, cr_smul]
  rw [cr_anti a b]; abel

/-- Galois relation: `s 𝓜 cr_b = (s cr_b − β cr_a) 𝓜`. -/
theorem galois (x : L R M) :
    d a • Mo a d (cr b x) = d a • cr b (Mo a d x) - d b • cr a (Mo a d x) := by
  simp only [Mo, ev_cr, cr_sub, cr_smul, cr_cr, smul_sub]
  rw [cr_anti b a]
  simp only [smul_neg]
  module

end Observers

/-! ### OI1 of analysis/observer_idempotents.md; FS P3, first identity

In any `R`-algebra (a Clifford algebra of any form, any rank), a body `X` with `X² = 1` and
`XY + YX = 2c` gives the idempotent `e = ½(1 + X)` with `e Y e = c e`. -/

theorem OI1 {R A : Type*} [CommRing R] [Ring A] [Algebra R A] [Invertible (2 : R)]
    (X Y : A) (c : R) (hX : X * X = 1) (hXY : X * Y + Y * X = (2 * c) • (1 : A)) :
    let e : A := (⅟2 : R) • (1 + X)
    e * e = e ∧ e * Y * e = c • e := by
  intro e
  have hYXX : X * Y * X = (2 * c) • X - Y := by
    have : X * Y * X = (X * Y + Y * X) * X - Y * (X * X) := by noncomm_ring
    rw [this, hXY, hX]; simp
  have h2 : (⅟2 : R) * 2 = 1 := invOf_mul_self 2
  constructor
  · simp only [e, smul_mul_smul_comm, add_mul, mul_add, one_mul, mul_one, hX]
    rw [show (1 : A) + X + (X + 1) = (2 : R) • (1 + X) by
      rw [two_smul]; abel, smul_smul, mul_assoc, h2, mul_one]
  · simp only [e, smul_mul_assoc, mul_smul_comm, smul_smul, add_mul, mul_add, one_mul,
      mul_one, hYXX]
    rw [← smul_add, smul_smul,
      show Y + X * Y + (Y * X + ((2 * c) • X - Y)) = (X * Y + Y * X) + (2 * c) • X by abel,
      hXY, ← smul_add, smul_smul]
    congr 1
    linear_combination (⅟2 * c) * h2

#print axioms Observers.U_sq
#print axioms Observers.D_add_M
#print axioms Observers.D_sq
#print axioms Observers.M_sq
#print axioms Observers.D_M
#print axioms Observers.M_D
#print axioms Observers.UDU
#print axioms Observers.D_cr
#print axioms Observers.galois
#print axioms OI1
