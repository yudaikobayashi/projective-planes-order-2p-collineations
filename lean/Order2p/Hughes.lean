import Order2p.Flag

/-!
# Theorem 1.3 for `p ≡ 5 (mod 8)`, assuming Hughes' condition (H2)

Hughes' necessary condition for a collineation of prime order (Trans. AMS 86 (1957), Theorem 3.2 and (i)),
in the case used in the paper (`n = 2p`, `p + 1` fixed points), says that
`x² = n y² + (-1)^((p-1)/2) p z²` has a non-trivial integral solution. This is **not** proved
here; it enters `semi_elation_of_hughes` as the hypothesis `hHughes`.

* `eq_zero_of_sq_eq`: for `p ≡ 5 (mod 8)`, `x² = 2p y² + p z²` has only the trivial integral
  solution (descent: `-2` is not a square mod `p`). The paper uses Hilbert symbols instead.
* `semi_elation_of_hughes`: **Theorem 1.3**, given `hHughes`.
-/

open Finset
open scoped Classical

namespace Order2p

/-- For a prime `p ≡ 5 (mod 8)`, `x² = 2p y² + p z²` has only the trivial integral solution. -/
theorem eq_zero_of_sq_eq {p : ℕ} [hp : Fact p.Prime] (hp8 : p % 8 = 5) :
    ∀ x y z : ℤ, x ^ 2 = 2 * p * y ^ 2 + p * z ^ 2 → x = 0 ∧ y = 0 ∧ z = 0 := by
  have hp2 : p ≠ 2 := by omega
  have hns : ¬ IsSquare (-2 : ZMod p) := by
    rw [ZMod.exists_sq_eq_neg_two_iff hp2]; omega
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp.out
  have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.out.ne_zero
  have hpge : (2 : ℤ) ≤ p := by exact_mod_cast hp.out.two_le
  suffices H : ∀ N : ℕ, ∀ x y z : ℤ, x.natAbs = N → x ^ 2 = 2 * p * y ^ 2 + p * z ^ 2 →
      x = 0 ∧ y = 0 ∧ z = 0 from fun x y z h => H _ x y z rfl h
  intro N
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    intro x y z hN h
    by_cases hx0 : x = 0
    · subst hx0
      have hy : y = 0 := by nlinarith [sq_nonneg y, sq_nonneg z]
      have hz : z = 0 := by nlinarith [sq_nonneg y, sq_nonneg z]
      exact ⟨rfl, hy, hz⟩
    -- `p ∣ x`
    have hdx : (p : ℤ) ∣ x := by
      apply hpZ.dvd_of_dvd_pow (n := 2)
      exact ⟨2 * y ^ 2 + z ^ 2, by rw [h]; ring⟩
    obtain ⟨x₁, rfl⟩ := hdx
    have h1 : (p : ℤ) * x₁ ^ 2 = 2 * y ^ 2 + z ^ 2 := by
      apply mul_left_cancel₀ hp0
      linear_combination h
    -- `p ∣ y`, `p ∣ z`, since `-2` is not a square mod `p`
    have hmod : ((z : ZMod p)) ^ 2 = -2 * (y : ZMod p) ^ 2 := by
      have := congrArg (fun t : ℤ => (t : ZMod p)) h1
      push_cast at this
      rw [ZMod.natCast_self, zero_mul] at this
      linear_combination -this
    have hy : (y : ZMod p) = 0 := by
      by_contra hy
      apply hns
      refine ⟨(z : ZMod p) / y, ?_⟩
      field_simp
      linear_combination -hmod
    have hz : (z : ZMod p) = 0 := by
      rw [hy] at hmod
      have : (z : ZMod p) ^ 2 = 0 := by rw [hmod]; ring
      exact pow_eq_zero_iff (two_ne_zero) |>.mp this
    obtain ⟨y₁, rfl⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd y p).mp hy
    obtain ⟨z₁, rfl⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd z p).mp hz
    have h2 : x₁ ^ 2 = 2 * p * y₁ ^ 2 + p * z₁ ^ 2 := by
      apply mul_left_cancel₀ hp0
      linear_combination h1
    have hx₁ : x₁ ≠ 0 := fun h0 => hx0 (by rw [h0, mul_zero])
    have hlt : x₁.natAbs < N := by
      rw [← hN, Int.natAbs_mul]
      have : 0 < x₁.natAbs := Int.natAbs_pos.mpr hx₁
      have : 2 ≤ (p : ℤ).natAbs := by rw [Int.natAbs_natCast]; exact hp.out.two_le
      nlinarith
    obtain ⟨hx, -, -⟩ := ih _ hlt x₁ y₁ z₁ rfl h2
    exact absurd hx hx₁

variable {P L : Type*} [Fintype P] [Fintype L] {n : ℕ} {pl : ProjectivePlane P L n}

/-- **Theorem 1.3**, assuming Hughes' condition `hHughes` (see the module docstring). Let
`p ≡ 5 (mod 8)` be prime, `n = 2p`, and `σ` a collineation with `σ ^ p = 1`, `σ ≠ 1`. Then `σ`
fixes exactly one point `c` and exactly one line `a`, and `c ∈ a`. -/
theorem semi_elation_of_hughes {p : ℕ} [hp : Fact p.Prime] (hp8 : p % 8 = 5) (hn : n = 2 * p)
    {σ : Collineation pl} (hσp : σ ^ p = 1) (hσ1 : σ ≠ 1)
    (hHughes : σ.fixedPts.card = p + 1 → ∃ x y z : ℤ, ¬ (x = 0 ∧ y = 0 ∧ z = 0) ∧
      x ^ 2 = (n : ℤ) * y ^ 2 + (-1) ^ ((p - 1) / 2) * p * z ^ 2) :
    ∃ (c : P) (a : L), pl.inc c a ∧ σ.fixedPts = {c} ∧ σ.fixedLines = {a} := by
  have hp3 : 3 ≤ p := by omega
  refine semi_elation_of_card_ne hp3 hn hσp hσ1 fun hk => ?_
  obtain ⟨x, y, z, hne, h⟩ := hHughes hk
  have heven : Even ((p - 1) / 2) := Nat.even_iff.mpr (by omega)
  rw [heven.neg_one_pow, one_mul, hn] at h
  push_cast at h
  exact hne (eq_zero_of_sq_eq hp8 x y z h)

end Order2p
