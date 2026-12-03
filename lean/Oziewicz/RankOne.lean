/-
  Oziewicz/RankOne.lean: rank-one maps `x ⊗ ξ` as the operators `cr_x ev_ξ`.

  Companion of supplement/fricas_package_review_response.md, section 4. Here `M` plays the
  part of the vectors and `ξ : Module.Dual R M` of the covectors, so `L R M` is the algebra of
  multivectors and `cr_x ev_ξ` restricted to degree 1 is `y ↦ ξ(y) x`, the map `x ⊗ ξ`.
  The commutator of two such operators is the bracket of `gl(M)` exactly (`rank_one_comm`);
  their product is not the composite `(ξ y) x ⊗ η` (`rank_one_mul`): a two-body term survives,
  which vanishes only in degree 1. Holds for every module over every commutative ring.

  Copyright (C) 2026 Bill Page. AGPL-3.0-or-later.
-/
import Oziewicz.Observers

namespace Observers

variable {R M : Type*} [CommRing R] [AddCommGroup M] [Module R M]
variable (x y : M) (ξ η : Module.Dual R M)

theorem ev_anti (z : L R M) : ev ξ (ev η z) = - ev η (ev ξ z) := by
  simp only [ev]
  rw [CliffordAlgebra.contractLeft_comm]

theorem cr_neg (a : M) (w : L R M) : cr a (-w) = - cr a w := by simp [cr]

/-- Product of rank-one operators: `(x⊗ξ)(y⊗η) = (ξ y) x⊗η` plus a two-body term. -/
theorem rank_one_mul (z : L R M) :
    cr x (ev ξ (cr y (ev η z))) = ξ y • cr x (ev η z) - cr x (cr y (ev ξ (ev η z))) := by
  rw [ev_cr, cr_sub, cr_smul]

/-- Commutator of rank-one operators: `[x⊗ξ, y⊗η] = (ξ y) x⊗η − (η x) y⊗ξ`, as in `gl(M)`. -/
theorem rank_one_comm (z : L R M) :
    cr x (ev ξ (cr y (ev η z))) - cr y (ev η (cr x (ev ξ z)))
      = ξ y • cr x (ev η z) - η x • cr y (ev ξ z) := by
  rw [ev_cr, ev_cr, cr_sub, cr_sub, cr_smul, cr_smul, ev_anti ξ η, cr_neg, cr_neg, cr_anti x y]
  abel

end Observers
