/-
  Souriau, *Structure of Dynamical Systems* (1997 translation of the 1970 book):
  supplement/souriau.md (prefix SO).

  Setting and definitions as in `Oziewicz.CartanMechanics`: derivations of any commutative
  algebra `A` over any commutative ring, with one-forms and two-forms given by their values
  on derivations, `d1` the exterior derivative of a one-form.

  Results (SO2):
  * `kernel_sub`: the kernel of `dθ` is closed under subtraction (it is also closed under
    multiplication by elements of `A`, since `dθ` is `A`-linear in its first slot for an
    `A`-linear `θ`; that step is not needed here).
  * `kernel_bracket`: the kernel of `dθ` is closed under the bracket. This is Souriau's (5.24)
    for the closed two-form `dθ`: its kernel is involutive, so on a manifold it integrates to
    the characteristic foliation whose leaves are the motions.
  * `char_foliation_one`: Souriau's (5.24) for a one-form `φ`: `ker φ ∩ ker dφ` is closed under
    the bracket.
  * `motion_unique`: with a clock `α`, if no nonzero element of the kernel of `dθ` is
    annihilated by `α`, there is at most one `X` in the kernel with `α X = 1`.
-/
import Oziewicz.CartanMechanics

namespace Souriau

open CartanMechanics

variable {R A : Type*} [CommRing R] [CommRing A] [Algebra R A]

local notation "𝔛" => Derivation R A A

/-- The kernel of `dθ` is closed under subtraction. -/
theorem kernel_sub (θ : 𝔛 →+ A) (X Y W : 𝔛) :
    d1 θ (X - Y) W = d1 θ X W - d1 θ Y W := by
  unfold d1
  simp only [map_sub, sub_lie, sub_apply]
  ring

/-- Souriau (5.24) for `dθ`: the kernel of `dθ` is closed under the bracket. -/
theorem kernel_bracket (θ : 𝔛 →+ A) (X Y : 𝔛)
    (hX : ∀ W, d1 θ X W = 0) (hY : ∀ W, d1 θ Y W = 0) (Z : 𝔛) :
    d1 θ ⁅X, Y⁆ Z = 0 := by
  have h := kelvin_of_motion θ X hX Y Z
  unfold lie2 at h
  rw [hY, hY, map_zero] at h
  linear_combination -h

/-- Souriau (5.24) for a one-form `φ`: `ker φ ∩ ker dφ` is closed under the bracket. -/
theorem char_foliation_one (φ : 𝔛 →+ A) (X Y : 𝔛)
    (hX0 : φ X = 0) (hY0 : φ Y = 0) (hX : ∀ W, d1 φ X W = 0) (hY : ∀ W, d1 φ Y W = 0) :
    φ ⁅X, Y⁆ = 0 ∧ ∀ Z, d1 φ ⁅X, Y⁆ Z = 0 := by
  refine ⟨?_, kernel_bracket φ X Y hX hY⟩
  have h := hX Y
  unfold d1 at h
  rw [hY0, hX0, map_zero, map_zero] at h
  linear_combination -h

/-- With a clock: at most one motion `X` with `α X = 1`, if no nonzero motion is invisible
to the clock. -/
theorem motion_unique (θ α : 𝔛 →+ A) (X X' : 𝔛)
    (hX : ∀ W, d1 θ X W = 0) (hX' : ∀ W, d1 θ X' W = 0) (h1 : α X = 1) (h1' : α X' = 1)
    (hK : ∀ Y : 𝔛, (∀ W, d1 θ Y W = 0) → α Y = 0 → Y = 0) : X = X' := by
  have := hK (X - X') (fun W => by rw [kernel_sub, hX, hX', sub_zero])
    (by rw [map_sub, h1, h1', sub_self])
  exact sub_eq_zero.mp this

end Souriau
