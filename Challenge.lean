module

@[expose] public section

namespace OEISDisproofs

/-- `m` has no square divisor other than 1. -/
def Squarefree (m : Nat) : Prop := ∀ d, d * d ∣ m → d = 1

/-- Sum of all positive divisors of `n`, including `n`. -/
def divisorSum (n : Nat) : Nat :=
  ((List.range (n + 1)).filter (fun d => decide (0 < d ∧ d ∣ n))).sum

/-- `n` is near-perfect with redundant divisor `d`: `d` is a proper divisor and `σ(n) = 2n + d`. -/
def IsNearPerfect (n d : Nat) : Prop :=
  0 < d ∧ d < n ∧ d ∣ n ∧ divisorSum n = 2 * n + d

/-- `p` is a prime number. -/
def IsPrime (p : Nat) : Prop := 2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

/-- Binomial coefficient `C(n, k)` by Pascal's rule. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- OEIS A051924: `C(2n, n) - C(2n-2, n-1)`. -/
def a051924 (n : Nat) : Nat := binom (2 * n) n - binom (2 * n - 2) (n - 1)

/-- OEIS A071069, weak conjecture (Cloitre, 2002): if `n³ < k < (n+1)³` then every cube `x³ ≥ k²` satisfies `x³ - k² > n`. False at `n = 606`. -/
theorem A071069_weak_conjecture_false :
    ¬ ∀ n : Nat, 1 ≤ n → ∀ k : Nat, n ^ 3 < k → k < (n + 1) ^ 3 →
      ∀ x : Nat, k ^ 2 ≤ x ^ 3 → n < x ^ 3 - k ^ 2 := by
  sorry

/-- OEIS A083020 (Hilliard, 2003): `3^(3^n) + 2` is always squarefree. False at `n = 18`, where `31²` divides it. -/
theorem A083020_conjecture_false : ¬ ∀ n : Nat, Squarefree (3 ^ 3 ^ n + 2) := by
  sorry

/-- OEIS A181595, Conjecture 3 (Shevelev, 2010): a redundant divisor `d` that is not a power of 2 belongs to only one near-perfect number. False for `d = 136`. -/
theorem A181595_conjecture3_false :
    ¬ ∀ d : Nat, (¬ ∃ k, d = 2 ^ k) →
      ∀ m n : Nat, IsNearPerfect m d → IsNearPerfect n d → m = n := by
  sorry

/-- OEIS A051924 (Detlefs, 2013): `a(n) mod n² = n + 2` exactly when `n` is an odd prime. False at `n = 16843²`. -/
theorem A051924_conjecture_false :
    ¬ ∀ n : Nat, 0 < n → (a051924 n % n ^ 2 = n + 2 ↔ IsPrime n ∧ n ≠ 2) := by
  sorry

end OEISDisproofs
