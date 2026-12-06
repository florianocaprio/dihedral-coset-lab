import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.Tactic

/-!
# A finite-Fourier core for the DCP parity barrier

This file proves exact identities, not floating-point tests. It deliberately
separates the finite Fourier calculation from circuit light-cone and statistical
bounds, which are not claimed to be formalized here.
-/

open scoped BigOperators
open Finset

namespace DCP
noncomputable section

variable {N : ℕ} [NeZero N]

/-- The canonical complex character of the cyclic group. -/
abbrev phase (a : ZMod N) : ℂ := ZMod.stdAddChar a

/-- Orthogonality, including the zero frequency. -/
theorem phase_sum (t : ZMod N) :
    (∑ s : ZMod N, phase (s * t)) = if t = 0 then (N : ℂ) else 0 := by
  have ht := AddChar.sum_mulShift t (ZMod.isPrimitive_stdAddChar N)
  by_cases h : t = 0 <;> simpa only [h, if_true, if_false, ZMod.card, Nat.cast_zero] using ht

/-- Complex conjugation reverses the character frequency. -/
theorem phase_conj (a : ZMod N) : star (phase a) = phase (-a) := by
  have hchar : 0 < ringChar (ZMod N) := by
    rw [ZMod.ringChar_zmod_n]
    exact NeZero.pos N
  simpa only [AddChar.inv_apply] using
    (AddChar.starComp_apply hchar (φ := ZMod.stdAddChar) a)

/-- The outer-product phase factor is exactly the frequency-difference character. -/
theorem phase_outer (s a b : ZMod N) :
    phase (s * a) * star (phase (s * b)) = phase (s * (a - b)) := by
  rw [phase_conj, ← AddChar.map_add_eq_mul]
  congr 1
  ring

/-- Exact spectral correlation identity underlying the X/Y estimator. -/
theorem spectral_peak (s t : ZMod N) :
    (N : ℂ)⁻¹ * (∑ k : ZMod N, phase (k * s) * star (phase (k * t))) =
      if s = t then 1 else 0 := by
  simp_rw [phase_outer]
  rw [phase_sum]
  simp only [sub_eq_zero]
  split_ifs
  · exact inv_mul_cancel₀ (NeZero.ne (N : ℂ))
  · simp

/-- An order-two frequency has character value minus one. -/
theorem phase_of_nonzero_involution (h : ZMod N) (hn : h ≠ 0)
    (hh : h + h = 0) : phase h = -1 := by
  have hs : phase h * phase h = 1 := by
    rw [← AddChar.map_add_eq_mul, hh, AddChar.map_zero_eq_one]
  have hne : phase h ≠ 1 := by
    intro he
    apply hn
    apply ZMod.injective_stdAddChar
    simpa only [AddChar.map_zero_eq_one] using he
  rcases (mul_self_eq_one_iff).mp hs with hp | hm
  · exact False.elim (hne hp)
  · exact hm

/-- Such a character records the parity of the canonical integer representative. -/
theorem phase_mul_involution (h s : ZMod N) (hn : h ≠ 0)
    (hh : h + h = 0) : phase (s * h) = (-1 : ℂ) ^ s.val := by
  have hs : s * h = s.val • h := by rw [nsmul_eq_mul, ZMod.natCast_zmod_val]
  calc
    phase (s * h) = phase (s.val • h) := congrArg phase hs
    _ = phase h ^ s.val := AddChar.map_nsmul_eq_pow _ _ _
    _ = (-1 : ℂ) ^ s.val := by rw [phase_of_nonzero_involution h hn hh]

/-- The even-sector weight is twice its indicator. -/
theorem even_weight (h s : ZMod N) (hn : h ≠ 0) (hh : h + h = 0) :
    1 + phase (s * h) = if Even s.val then (2 : ℂ) else 0 := by
  rw [phase_mul_involution h s hn hh, neg_one_pow_eq_ite]
  split_ifs <;> norm_num

/-- The odd-sector weight is twice its indicator. -/
theorem odd_weight (h s : ZMod N) (hn : h ≠ 0) (hh : h + h = 0) :
    1 - phase (s * h) = if Even s.val then (0 : ℂ) else 2 := by
  rw [phase_mul_involution h s hn hh, neg_one_pow_eq_ite]
  split_ifs <;> norm_num

/-- Normalized correlation of two cyclic characters. -/
def contrast (h t : ZMod N) : ℂ :=
  (N : ℂ)⁻¹ * ∑ s : ZMod N, phase (s * h) * phase (s * t)

theorem contrast_eq (h t : ZMod N) :
    contrast h t = if h + t = 0 then 1 else 0 := by
  unfold contrast
  simp_rw [← AddChar.map_add_eq_mul, ← mul_add]
  rw [phase_sum]
  split_ifs
  · exact inv_mul_cancel₀ (NeZero.ne (N : ℂ))
  · simp

/-- With an order-two frequency the contrast is supported exactly at that frequency. -/
theorem contrast_involution (h t : ZMod N) (hh : h + h = 0) :
    contrast h t = if t = h then 1 else 0 := by
  rw [contrast_eq]
  have he : h + t = 0 ↔ t = h := by
    constructor
    · intro ht
      exact add_left_cancel (ht.trans hh.symm)
    · intro ht
      simpa only [ht] using hh
  simp only [he]

variable {B : Type*} [Fintype B] [Nonempty B]

/-- The frequency attached to a computational basis index is supplied as `f`. -/
def evenKernel (h : ZMod N) (f : B → ZMod N) (x y : B) : ℂ :=
  ((N : ℂ) * (Fintype.card B : ℂ))⁻¹ *
    ∑ s : ZMod N, (1 + phase (s * h)) * phase (s * (f x - f y))

def oddKernel (h : ZMod N) (f : B → ZMod N) (x y : B) : ℂ :=
  ((N : ℂ) * (Fintype.card B : ℂ))⁻¹ *
    ∑ s : ZMod N, (1 - phase (s * h)) * phase (s * (f x - f y))

omit [Nonempty B] in
/-- The even kernel really is the parity-conditioned phase-projector average.
The outer-product identity is `phase_outer`; the factor is `2 / (N * |B|)`. -/
theorem evenKernel_eq_parity_sum (h : ZMod N) (hn : h ≠ 0) (hh : h + h = 0)
    (f : B → ZMod N) (x y : B) :
    evenKernel h f x y =
      (2 / ((N : ℂ) * (Fintype.card B : ℂ))) *
        ∑ s : ZMod N, if Even s.val then phase (s * (f x - f y)) else 0 := by
  unfold evenKernel
  simp_rw [even_weight h _ hn hh]
  have he (s : ZMod N) :
      (if Even s.val then (2 : ℂ) else 0) * phase (s * (f x - f y)) =
      2 * (if Even s.val then phase (s * (f x - f y)) else 0) := by
    split_ifs <;> simp
  simp_rw [he]
  rw [← Finset.mul_sum]
  ring

omit [Nonempty B] in
/-- The odd kernel is the complementary parity-conditioned average. -/
theorem oddKernel_eq_parity_sum (h : ZMod N) (hn : h ≠ 0) (hh : h + h = 0)
    (f : B → ZMod N) (x y : B) :
    oddKernel h f x y =
      (2 / ((N : ℂ) * (Fintype.card B : ℂ))) *
        ∑ s : ZMod N, if Even s.val then 0 else phase (s * (f x - f y)) := by
  unfold oddKernel
  simp_rw [odd_weight h _ hn hh]
  have he (s : ZMod N) :
      (if Even s.val then (0 : ℂ) else 2) * phase (s * (f x - f y)) =
      2 * (if Even s.val then 0 else phase (s * (f x - f y))) := by
    split_ifs <;> simp
  simp_rw [he]
  rw [← Finset.mul_sum]
  ring

/-- Exact difference of the two Fourier-defined parity kernels. -/
theorem kernel_difference (h : ZMod N) (hh : h + h = 0)
    (f : B → ZMod N) (x y : B) :
    evenKernel h f x y - oddKernel h f x y =
      if f x - f y = h then 2 / (Fintype.card B : ℂ) else 0 := by
  unfold evenKernel oddKernel
  rw [← mul_sub, ← Finset.sum_sub_distrib]
  have hterm (s : ZMod N) :
      (1 + phase (s * h)) * phase (s * (f x - f y)) -
      (1 - phase (s * h)) * phase (s * (f x - f y)) =
      2 * (phase (s * h) * phase (s * (f x - f y))) := by ring
  simp_rw [hterm]
  rw [← Finset.mul_sum]
  have hsum : (∑ s : ZMod N, phase (s * h) * phase (s * (f x - f y))) =
      if f x - f y = h then (N : ℂ) else 0 := by
    simp_rw [← AddChar.map_add_eq_mul, ← mul_add]
    rw [phase_sum]
    have he : h + (f x - f y) = 0 ↔ f x - f y = h := by
      constructor
      · intro ht
        exact add_left_cancel (ht.trans hh.symm)
      · intro ht
        simpa only [ht] using hh
    simp only [he]
  rw [hsum]
  split_ifs
  · have hN : (N : ℂ) ≠ 0 := NeZero.ne _
    have hB : (Fintype.card B : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
    field_simp [hN, hB]
    ring
  · simp

/-- Absence of the signed-difference relation makes the two kernels identical. -/
theorem kernels_equal_of_no_relation (h : ZMod N) (hh : h + h = 0)
    (f : B → ZMod N) (hnorel : ∀ x y, f x - f y ≠ h) :
    evenKernel h f = oddKernel h f := by
  funext x y
  apply sub_eq_zero.mp
  rw [kernel_difference h hh f x y, if_neg (hnorel x y)]

/-- Conversely, unequal parity kernels require an actual frequency-difference witness. -/
theorem relation_of_kernels_ne (h : ZMod N) (hh : h + h = 0)
    (f : B → ZMod N) (hne : evenKernel h f ≠ oddKernel h f) :
    ∃ x y, f x - f y = h := by
  by_contra h
  push_neg at h
  exact hne (kernels_equal_of_no_relation _ hh f h)

/-- A witness gives a nonzero matrix entry; hence the criterion is exact. -/
theorem kernels_ne_of_relation (h : ZMod N) (hh : h + h = 0)
    (f : B → ZMod N) (x y : B) (hxy : f x - f y = h) :
    evenKernel h f ≠ oddKernel h f := by
  intro he
  have hz : evenKernel h f x y - oddKernel h f x y = 0 := by
    rw [he, sub_self]
  rw [kernel_difference h hh f x y, if_pos hxy] at hz
  have hB : (Fintype.card B : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  exact (div_ne_zero (by norm_num : (2 : ℂ) ≠ 0) hB) hz

/-- Exact, existential criterion; it makes no efficient witness-extraction claim. -/
theorem kernels_ne_iff_relation (h : ZMod N) (hh : h + h = 0)
    (f : B → ZMod N) :
    evenKernel h f ≠ oddKernel h f ↔ ∃ x y, f x - f y = h := by
  constructor
  · exact relation_of_kernels_ne h hh f
  · rintro ⟨x, y, hxy⟩
    exact kernels_ne_of_relation h hh f x y hxy

/-- Integer coding of a Boolean basis bit. -/
def bitValue (b : Bool) : ℤ := if b then 1 else 0

/-- The signed witness associated with two Boolean basis strings. -/
def signedDifference {r : ℕ} (x y : Fin r → Bool) (i : Fin r) : ℤ :=
  bitValue (x i) - bitValue (y i)

theorem signedDifference_values {r : ℕ} (x y : Fin r → Bool) (i : Fin r) :
    signedDifference x y i = -1 ∨ signedDifference x y i = 0 ∨
      signedDifference x y i = 1 := by
  cases hx : x i <;> cases hy : y i <;>
    simp [signedDifference, bitValue, hx, hy]

/-- The subset-sum frequency on the Boolean cube. -/
def cubeFrequency {r : ℕ} (k : Fin r → ZMod N) (x : Fin r → Bool) : ZMod N :=
  ∑ i, if x i then k i else 0

omit [NeZero N] in
theorem cubeFrequency_sub {r : ℕ} (k : Fin r → ZMod N) (x y : Fin r → Bool) :
    cubeFrequency k x - cubeFrequency k y =
      ∑ i, (signedDifference x y i : ZMod N) * k i := by
  unfold cubeFrequency
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  cases hx : x i <;> cases hy : y i <;>
    simp [signedDifference, bitValue, hx, hy]

/-- Physical-kernel distinguishability entails existence of a signed modular witness.
This theorem asserts existence only, not a classical polynomial-time algorithm. -/
theorem signed_relation_of_cube_kernels_ne {r : ℕ}
    (h : ZMod N) (hh : h + h = 0) (k : Fin r → ZMod N)
    (hne : evenKernel h (cubeFrequency k) ≠ oddKernel h (cubeFrequency k)) :
    ∃ δ : Fin r → ℤ,
      (∀ i, δ i = -1 ∨ δ i = 0 ∨ δ i = 1) ∧
      (∑ i, (δ i : ZMod N) * k i) = h := by
  obtain ⟨x, y, hxy⟩ := relation_of_kernels_ne h hh (cubeFrequency k) hne
  refine ⟨signedDifference x y, signedDifference_values x y, ?_⟩
  rw [← cubeFrequency_sub]
  exact hxy

/-- Conversely every signed witness is the difference of two Boolean strings.
The resulting exact criterion is existential and gives no running-time bound. -/
theorem cube_kernels_ne_iff_signed_relation {r : ℕ}
    (h : ZMod N) (hh : h + h = 0) (k : Fin r → ZMod N) :
    evenKernel h (cubeFrequency k) ≠ oddKernel h (cubeFrequency k) ↔
    ∃ δ : Fin r → ℤ,
      (∀ i, δ i = -1 ∨ δ i = 0 ∨ δ i = 1) ∧
      (∑ i, (δ i : ZMod N) * k i) = h := by
  constructor
  · exact signed_relation_of_cube_kernels_ne h hh k
  · rintro ⟨δ, hδ, hsum⟩
    let x : Fin r → Bool := fun i => decide (δ i = 1)
    let y : Fin r → Bool := fun i => decide (δ i = -1)
    have hd : signedDifference x y = δ := by
      funext i
      rcases hδ i with hi | hi | hi <;>
        simp [signedDifference, bitValue, x, y, hi]
    apply kernels_ne_of_relation h hh (cubeFrequency k) x y
    rw [cubeFrequency_sub, hd]
    exact hsum

/-- The canonical half-period in an even modulus is an involution. -/
theorem half_add_half (q : ℕ) :
    (q : ZMod (2 * q)) + (q : ZMod (2 * q)) = 0 := by
  rw [← Nat.cast_add]
  have he : q + q = 2 * q := by omega
  rw [he, ZMod.natCast_self]

/-- The half-period is nonzero for positive half-modulus. -/
theorem half_ne_zero (q : ℕ) (hq : 0 < q) :
    (q : ZMod (2 * q)) ≠ 0 := by
  intro he
  have hlt : q < 2 * q := by omega
  have hv := congrArg ZMod.val he
  rw [ZMod.val_natCast_of_lt hlt, ZMod.val_zero] at hv
  omega

#print axioms cube_kernels_ne_iff_signed_relation
#print axioms evenKernel_eq_parity_sum
#print axioms oddKernel_eq_parity_sum
#print axioms phase_conj
#print axioms phase_outer
#print axioms spectral_peak
#print axioms even_weight
#print axioms odd_weight
#print axioms kernels_ne_iff_relation
#print axioms signed_relation_of_cube_kernels_ne
#print axioms half_add_half
#print axioms half_ne_zero
#print axioms phase_sum
#print axioms phase_of_nonzero_involution
#print axioms phase_mul_involution
#print axioms contrast_eq
#print axioms kernel_difference
#print axioms kernels_equal_of_no_relation
#print axioms relation_of_kernels_ne

end
end DCP
