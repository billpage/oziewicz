/-
  Cartan's form of mechanics: supplement/cartan_mechanics.md (prefix CM).

  Setting, as in `Oziewicz.Acceleration`: `A` is any commutative algebra over any commutative
  ring `R`, and the vector fields are the derivations `𝔛 = Derivation R A A`, with their
  commutator as bracket. A one-form is a function `θ : 𝔛 → A` and a two-form a function
  `ω : 𝔛 → 𝔛 → A`, given by their values on derivations; linearity is assumed only where a
  proof needs it (additivity, for d ∘ d = 0). The exterior derivatives, interior products and
  Lie derivatives are the invariant formulas:

    dθ(X, Y)      = X(θY) - Y(θX) - θ[X, Y]                                   (`d1`)
    (L_Z θ)(Y)    = Z(θY) - θ[Z, Y]                                           (`lie1`)
    (L_X ω)(Y, Z) = X(ω(Y, Z)) - ω([X, Y], Z) - ω(Y, [X, Z])                  (`lie2`)
    dω(X, Y, Z)   = X ω(Y,Z) - Y ω(X,Z) + Z ω(X,Y)
                    - ω([X,Y],Z) + ω([X,Z],Y) - ω([Y,Z],X)                    (`d2`)

  and (ι_X ω)(W) = ω(X, W) is written `fun W => ω X W`.

  Results:
  * `cartan_one`: Cartan's formula on one-forms, L_X θ = ι_X dθ + d(θX) (§2), for any θ.
  * `motion_iff`: ι_X dθ = 0 if and only if L_X θ = d(θX) (§3).
  * `cartan_two`: Cartan's formula on antisymmetric two-forms, L_X ω = ι_X dω + d(ι_X ω).
  * `dd_zero`: d(dθ) = 0 for additive θ (the commutator rule and the Jacobi identity).
  * `kelvin`: L_X dθ = d(ι_X dθ) for additive θ (§§6, 9), and `kelvin_of_motion`: if
    ι_X dθ = 0 then L_X dθ = 0, the integral invariant (Poincaré–Cartan, Kelvin).
  * `clock_accel`, `accel_self`, `accel_multiple_clock` (CM-SP1): for a clock α with
    α(X) = 1, L_X α = ι_X dα; for additive α this acceleration form vanishes on X, and if it
    is a multiple f α of the clock then it is zero.

  The wedge-product step of CM-SP1, L_X(α ∧ β) = a ∧ β + α ∧ L_X β, is not formalised.
-/
import Oziewicz.Acceleration
import Oziewicz.DeGroot
import Mathlib.Tactic.LinearCombination

namespace CartanMechanics

variable {R A : Type*} [CommRing R] [CommRing A] [Algebra R A]

local notation "𝔛" => Derivation R A A

/-- The exterior derivative of a one-form, on two derivations. -/
def d1 (θ : 𝔛 → A) (X Y : 𝔛) : A := X (θ Y) - Y (θ X) - θ ⁅X, Y⁆

/-- The Lie derivative of a one-form along `Z`. -/
def lie1 (Z : 𝔛) (θ : 𝔛 → A) (Y : 𝔛) : A := Z (θ Y) - θ ⁅Z, Y⁆

/-- The Lie derivative of a two-form along `X`. -/
def lie2 (X : 𝔛) (ω : 𝔛 → 𝔛 → A) (Y Z : 𝔛) : A := X (ω Y Z) - ω ⁅X, Y⁆ Z - ω Y ⁅X, Z⁆

/-- The exterior derivative of a two-form, on three derivations. -/
def d2 (ω : 𝔛 → 𝔛 → A) (X Y Z : 𝔛) : A :=
  X (ω Y Z) - Y (ω X Z) + Z (ω X Y) - ω ⁅X, Y⁆ Z + ω ⁅X, Z⁆ Y - ω ⁅Y, Z⁆ X

/-- For a linear one-form, `lie1` is `Acceleration.lieForm`. -/
theorem lie1_eq_lieForm (X : 𝔛) (θ : 𝔛 →ₗ[A] A) (Y : 𝔛) :
    lie1 X θ Y = Acceleration.lieForm X θ Y := rfl

/-- For a linear one-form, `d1` is `DeGroot.dForm`. -/
theorem d1_eq_dForm (θ : 𝔛 →ₗ[A] A) (X Y : 𝔛) : d1 θ X Y = DeGroot.dForm θ X Y := rfl

/-- Cartan's formula on one-forms: `(L_X θ)(Y) = dθ(X, Y) + Y(θX)`, for any function `θ`. -/
theorem cartan_one (θ : 𝔛 → A) (X Y : 𝔛) : lie1 X θ Y = d1 θ X Y + Y (θ X) := by
  unfold lie1 d1; ring

/-- The equation of motion: `ι_X dθ = 0` if and only if `L_X θ = d(θX)`. -/
theorem motion_iff (θ : 𝔛 → A) (X : 𝔛) :
    (∀ Y, d1 θ X Y = 0) ↔ ∀ Y, lie1 X θ Y = Y (θ X) := by
  refine ⟨fun h Y => by rw [cartan_one, h Y, zero_add], fun h Y => ?_⟩
  have := cartan_one θ X Y
  rw [h Y] at this
  linear_combination -this

/-- Cartan's formula on two-forms: `L_X ω = ι_X dω + d(ι_X ω)` for antisymmetric `ω`. -/
theorem cartan_two (ω : 𝔛 → 𝔛 → A) (hω : ∀ U V, ω U V = - ω V U) (X Y Z : 𝔛) :
    lie2 X ω Y Z = d2 ω X Y Z + d1 (fun W => ω X W) Y Z := by
  unfold lie2 d2 d1
  rw [hω ⁅X, Z⁆ Y, hω ⁅Y, Z⁆ X]; ring

/-- `dθ` is antisymmetric for additive `θ`. -/
theorem d1_skew (θ : 𝔛 →+ A) (X Y : 𝔛) : d1 θ X Y = - d1 θ Y X := by
  unfold d1; rw [← lie_skew Y X, map_neg]; ring

/-- `d ∘ d = 0` on additive one-forms. -/
theorem dd_zero (θ : 𝔛 →+ A) (X Y Z : 𝔛) : d2 (d1 θ) X Y Z = 0 := by
  unfold d2 d1
  have h1 := Derivation.commutator_apply (D1 := X) (D2 := Y) (θ Z)
  have h2 := Derivation.commutator_apply (D1 := X) (D2 := Z) (θ Y)
  have h3 := Derivation.commutator_apply (D1 := Y) (D2 := Z) (θ X)
  have hJ : θ ⁅X, ⁅Y, Z⁆⁆ + θ ⁅Y, ⁅Z, X⁆⁆ + θ ⁅Z, ⁅X, Y⁆⁆ = 0 := by
    rw [← map_add, ← map_add, lie_jacobi, map_zero]
  have s1 : ⁅⁅X, Y⁆, Z⁆ = -⁅Z, ⁅X, Y⁆⁆ := (lie_skew _ _).symm
  have s2 : ⁅⁅X, Z⁆, Y⁆ = ⁅Y, ⁅Z, X⁆⁆ := by
    rw [← lie_skew ⁅X, Z⁆ Y, ← lie_neg, lie_skew Z X]
  have s3 : ⁅⁅Y, Z⁆, X⁆ = -⁅X, ⁅Y, Z⁆⁆ := (lie_skew _ _).symm
  simp only [map_sub, s1, s2, s3, map_neg]
  linear_combination -h1 + h2 - h3 - hJ

/-- Kelvin's identity: `L_X dθ = d(ι_X dθ)` for additive `θ`. -/
theorem kelvin (θ : 𝔛 →+ A) (X Y Z : 𝔛) :
    lie2 X (d1 θ) Y Z = d1 (fun W => d1 θ X W) Y Z := by
  rw [cartan_two (d1 θ) (d1_skew θ), dd_zero, zero_add]

/-- The integral invariant: if `ι_X dθ = 0`, then `L_X dθ = 0`. -/
theorem kelvin_of_motion (θ : 𝔛 →+ A) (X : 𝔛) (hX : ∀ W, d1 θ X W = 0) (Y Z : 𝔛) :
    lie2 X (d1 θ) Y Z = 0 := by
  have h0 : (fun W => d1 (⇑θ) X W) = fun _ => 0 := funext hX
  rw [kelvin, h0]
  unfold d1
  simp only [map_zero, sub_zero]

/-- CM-SP1, first step: for a clock with `α X = 1`, `L_X α = ι_X dα`. -/
theorem clock_accel (α : 𝔛 → A) (X : 𝔛) (hα : α X = 1) (Y : 𝔛) :
    lie1 X α Y = d1 α X Y := by
  rw [cartan_one, hα, Derivation.map_one_eq_zero, add_zero]

/-- The acceleration form `ι_X dα` of an additive clock vanishes on `X`. -/
theorem accel_self (α : 𝔛 →+ A) (X : 𝔛) : d1 α X X = 0 := by
  unfold d1; rw [lie_self, map_zero]; ring

/-- CM-SP1: if the acceleration form `L_X α` of a clock with `α X = 1` is a multiple `f α`
of the clock, it is zero. -/
theorem accel_multiple_clock (α : 𝔛 →+ A) (X : 𝔛) (hα : α X = 1) (f : A)
    (h : ∀ Y, lie1 X α Y = f * α Y) (Y : 𝔛) : lie1 X α Y = 0 := by
  have hf : f = 0 := by
    have := h X
    rw [clock_accel (⇑α) X hα, accel_self, hα, mul_one] at this
    exact this.symm
  rw [h Y, hf, zero_mul]

end CartanMechanics
