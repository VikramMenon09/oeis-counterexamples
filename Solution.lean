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

theorem A071069_weak_conjecture_false :
    ¬ ∀ n : Nat, 1 ≤ n → ∀ k : Nat, n ^ 3 < k → k < (n + 1) ^ 3 →
      ∀ x : Nat, k ^ 2 ≤ x ^ 3 → n < x ^ 3 - k ^ 2 := by
  intro h
  have := h 606 (by decide) 223063347 (by decide) (by decide) 367806 (by decide)
  exact absurd this (by decide)

theorem pow_red (q r : Nat) : 3 ^ (930 * q + r) % 961 = 3 ^ r % 961 := by
  have h1 : (3 ^ 930) ^ q % 961 = 1 := by
    rw [Nat.pow_mod]
    have : 3 ^ 930 % 961 = 1 := by decide +kernel
    rw [this, Nat.one_pow]
  rw [Nat.pow_add, Nat.pow_mul, Nat.mul_mod, h1, Nat.one_mul, Nat.mod_mod]

theorem dvd_of_exp (e : Nat) (he : e = 930 * 416581 + 159) : 31 * 31 ∣ 3 ^ e + 2 := by
  have h : 3 ^ e % 961 = 959 := by
    rw [he, pow_red]
  apply Nat.dvd_of_mod_eq_zero
  show (3 ^ e + 2) % 961 = 0
  omega

theorem A083020_conjecture_false : ¬ ∀ n : Nat, Squarefree (3 ^ 3 ^ n + 2) := by
  intro h
  exact absurd (h 18 31 (dvd_of_exp (3 ^ 18) (by decide))) (by decide)

/-! near-perfect -/
theorem sorted_ext : ∀ {l m : List Nat}, l.Pairwise (· < ·) → m.Pairwise (· < ·) →
    (∀ x, x ∈ l ↔ x ∈ m) → l = m
  | [], [], _, _, _ => rfl
  | [], b :: m, _, _, h => absurd ((h b).2 (by simp)) (by simp)
  | a :: l, [], _, _, h => absurd ((h a).1 (by simp)) (by simp)
  | a :: l, b :: m, hl, hm, h => by
    rw [List.pairwise_cons] at hl hm
    have hab : a = b := by
      have h1 := (h a).1 (by simp)
      have h2 := (h b).2 (by simp)
      simp only [List.mem_cons] at h1 h2
      rcases h1 with h1 | h1
      · exact h1
      · rcases h2 with h2 | h2
        · exact h2.symm
        · have := hm.1 a h1; have := hl.1 b h2; omega
    subst hab
    congr 1
    apply sorted_ext hl.2 hm.2
    intro x
    have hx := h x
    simp only [List.mem_cons] at hx
    constructor
    · intro hxl; have := hl.1 x hxl; rcases hx.1 (Or.inr hxl) with e | e
      · omega
      · exact e
    · intro hxm; have := hm.1 x hxm; rcases hx.2 (Or.inr hxm) with e | e
      · omega
      · exact e

theorem divisorSum_eq (n : Nat) (hn : 0 < n) (L : List Nat) (hs : L.Pairwise (· < ·))
    (hd : ∀ d ∈ L, 0 < d ∧ d ∣ n) (hc : ∀ d, d ∣ n → d ∈ L) : divisorSum n = L.sum := by
  unfold divisorSum
  congr 1
  apply sorted_ext _ hs
  · intro x
    simp only [List.mem_filter, List.mem_range, decide_eq_true_eq]
    constructor
    · intro h; exact hc x h.2.2
    · intro h; have := hd x h; exact ⟨Nat.lt_succ_of_le (Nat.le_of_dvd hn this.2), this⟩
  · exact List.Pairwise.filter _ List.pairwise_lt_range

def Irred (p : Nat) : Prop := ∀ g, g ∣ p → g = 1 ∨ g = p

/-- no divisor among `lo, …, lo+len-1` -/
def noDiv (p : Nat) : Nat → Nat → Bool
  | _, 0 => true
  | lo, len + 1 => p % lo != 0 && noDiv p (lo + 1) len

theorem noDiv_sound (p : Nat) : ∀ len lo, noDiv p lo len = true →
    ∀ g, lo ≤ g → g < lo + len → ¬ g ∣ p
  | 0, _, _, _, h1, h2 => by omega
  | len + 1, lo, h, g, h1, h2 => by
    simp only [noDiv, Bool.and_eq_true, bne_iff_ne, ne_eq] at h
    by_cases e : g = lo
    · subst e; intro hd; exact h.1 (Nat.mod_eq_zero_of_dvd hd)
    · exact noDiv_sound p len (lo + 1) h.2 g (by omega) (by omega)

theorem irred_of_noDiv (p s : Nat) (hp : 0 < p) (hs : p < (s + 2) * (s + 2))
    (h : noDiv p 2 s = true) : Irred p := by
  intro g hg
  have key : ∀ g, g ∣ p → g < s + 2 → g = 1 := by
    intro g hg hlt
    have h0 : 0 < g := Nat.pos_of_dvd_of_pos hg hp
    by_cases h1 : g = 1
    · exact h1
    · exact absurd hg (noDiv_sound p s 2 h g (by omega) (by omega))
  by_cases hlt : g < s + 2
  · exact Or.inl (key g hg hlt)
  · right
    obtain ⟨c, hc⟩ := hg
    have : c < s + 2 := by
      apply Nat.lt_of_not_le; intro hle
      have := Nat.mul_le_mul (Nat.le_of_not_lt hlt) hle
      omega
    have := key c ⟨g, by rw [hc, Nat.mul_comm]⟩ this
    rw [hc, this, Nat.mul_one]

theorem complete_mul (p m : Nat) (hp : Irred p) (L : List Nat) (h : ∀ d, d ∣ m → d ∈ L) :
    ∀ d, d ∣ p * m → d ∈ L ++ L.map (p * ·) := by
  intro d hd
  rw [List.mem_append]
  rcases hp (Nat.gcd d p) (Nat.gcd_dvd_right d p) with e | e
  · exact Or.inl (h d (Nat.Coprime.dvd_of_dvd_mul_left e hd))
  · right
    obtain ⟨c, hc⟩ : p ∣ d := e ▸ Nat.gcd_dvd_left d p
    rw [List.mem_map]
    by_cases hp0 : p = 0
    · subst hp0; exact ⟨m, h m (Nat.dvd_refl m), by simp [hc]⟩
    · refine ⟨c, h c ?_, hc.symm⟩
      rw [hc] at hd
      exact Nat.dvd_of_mul_dvd_mul_left (Nat.pos_of_ne_zero hp0) hd

def ext (L : List Nat) (p : Nat) : List Nat := L ++ L.map (p * ·)

theorem irr2 : Irred 2 := irred_of_noDiv 2 0 (by decide) (by decide) (by decide)
theorem irr17 : Irred 17 := irred_of_noDiv 17 3 (by decide) (by decide) (by decide)
theorem irr67 : Irred 67 := irred_of_noDiv 67 7 (by decide) (by decide) (by decide)
theorem irr137 : Irred 137 := irred_of_noDiv 137 10 (by decide) (by decide) (by decide)
theorem irr9281 : Irred 9281 := irred_of_noDiv 9281 95 (by decide) (by decide) (by decide +kernel)

theorem complete_one : ∀ d, d ∣ 1 → d ∈ [1] := by
  intro d h; simp [Nat.dvd_one.1 h]

theorem c136 : ∀ d, d ∣ 2 * (2 * (2 * (17 * 1))) → d ∈ ext (ext (ext (ext [1] 17) 2) 2) 2 :=
  complete_mul 2 _ irr2 _ (complete_mul 2 _ irr2 _ (complete_mul 2 _ irr2 _
    (complete_mul 17 _ irr17 _ complete_one)))

def L1 : List Nat := [1,2,4,8,17,34,67,68,134,136,268,536,1139,2278,4556,9112]
def L2 : List Nat := [1,2,4,8,17,34,68,136,137,274,548,1096,2329,4658,9281,9316,18562,18632,
  37124,74248,157777,315554,631108,1262216,1271497,2542994,5085988,10171976,21615449,43230898,
  86461796,172923592]

theorem sum1 : divisorSum 9112 = 18360 :=
  divisorSum_eq 9112 (by decide) L1 (by decide) (by decide) (fun d hd =>
    (by decide +kernel : ∀ x ∈ ext (ext (ext (ext (ext [1] 17) 2) 2) 2) 67, x ∈ L1) d
      (complete_mul 67 _ irr67 _ c136 d hd))

theorem sum2 : divisorSum 172923592 = 345847320 :=
  divisorSum_eq 172923592 (by decide) L2 (by decide) (by decide) (fun d hd =>
    (by decide +kernel : ∀ x ∈ ext (ext (ext (ext (ext (ext [1] 17) 2) 2) 2) 137) 9281, x ∈ L2) d
      (complete_mul 9281 _ irr9281 _ (complete_mul 137 _ irr137 _ c136) d hd))

theorem not_pow : ¬ ∃ k, 136 = 2 ^ k := by
  rintro ⟨k, hk⟩
  by_cases h : k < 8
  · exact absurd hk ((by decide : ∀ k < 8, 136 ≠ 2 ^ k) k h)
  · have := Nat.pow_le_pow_right (n := 2) (by decide) (Nat.le_of_not_lt h)
    have e : 2 ^ 8 = 256 := by decide
    omega

theorem A181595_conjecture3_false :
    ¬ ∀ d : Nat, (¬ ∃ k, d = 2 ^ k) →
      ∀ m n : Nat, IsNearPerfect m d → IsNearPerfect n d → m = n := by
  intro h
  exact absurd (h 136 not_pow 9112 172923592
    ⟨by decide, by decide, by decide, sum1⟩ ⟨by decide, by decide, by decide, sum2⟩) (by decide)

/-! ## A051924 -/
/-- `prod f n = f 0 * f 1 * ⋯ * f (n-1)` -/
def prod (f : Nat → Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => prod f n * f n

theorem prod_congr {f g : Nat → Nat} : ∀ n, (∀ i, i < n → f i = g i) → prod f n = prod g n
  | 0, _ => rfl
  | n + 1, h => by
    show prod f n * f n = prod g n * g n
    rw [prod_congr n (fun i hi => h i (by omega)), h n (by omega)]

theorem prod_mul (f g : Nat → Nat) : ∀ n, prod (fun i => f i * g i) n = prod f n * prod g n
  | 0 => rfl
  | n + 1 => by
    show prod _ n * (f n * g n) = prod f n * f n * (prod g n * g n)
    rw [prod_mul f g n]; ac_rfl

theorem prod_const (c : Nat) : ∀ n, prod (fun _ => c) n = c ^ n
  | 0 => rfl
  | n + 1 => by show prod _ n * c = _; rw [prod_const c n, Nat.pow_succ]

theorem prod_add (f : Nat → Nat) (m : Nat) : ∀ n, prod f (m + n) = prod f m * prod (fun i => f (m + i)) n
  | 0 => by simp [prod]
  | n + 1 => by
    show prod f (m + n) * f (m + n) = prod f m * (prod _ n * f (m + n))
    rw [prod_add f m n, Nat.mul_assoc]

theorem prod_succ_left (f : Nat → Nat) (n : Nat) : prod f (n + 1) = f 0 * prod (fun i => f (i + 1)) n := by
  rw [Nat.add_comm n 1, prod_add]
  show 1 * f 0 * _ = _
  rw [Nat.one_mul]; congr 1; exact prod_congr n (fun i _ => by rw [Nat.add_comm])

theorem prod_pos {f : Nat → Nat} : ∀ n, (∀ i, i < n → 0 < f i) → 0 < prod f n
  | 0, _ => Nat.one_pos
  | n + 1, h => Nat.mul_pos (prod_pos n (fun i hi => h i (by omega))) (h n (by omega))

theorem prod_mod {f g : Nat → Nat} (M : Nat) : ∀ n, (∀ i, i < n → f i % M = g i % M) →
    prod f n % M = prod g n % M
  | 0, _ => rfl
  | n + 1, h => by
    show prod f n * f n % M = prod g n * g n % M
    rw [Nat.mul_mod, prod_mod M n (fun i hi => h i (by omega)), h n (by omega), ← Nat.mul_mod]

theorem prod_coprime {f : Nat → Nat} (M : Nat) : ∀ n, (∀ i, i < n → Nat.Coprime (f i) M) →
    Nat.Coprime (prod f n) M
  | 0, _ => Nat.coprime_one_left M
  | n + 1, h => Nat.Coprime.mul_left (prod_coprime M n (fun i hi => h i (by omega))) (h n (by omega))

theorem prod_reverse (f : Nat → Nat) : ∀ n, prod (fun i => f (n - 1 - i)) n = prod f n
  | 0 => rfl
  | n + 1 => by
    rw [prod_succ_left]
    show f n * _ = prod f n * f n
    rw [Nat.mul_comm (prod f n), ← prod_reverse f n]
    congr 1
    exact prod_congr n (fun i hi => by congr 1; omega)

/-- pair the factors `i` and `2h-1-i` -/
theorem prod_pair (f : Nat → Nat) (h : Nat) :
    prod f (h + h) = prod (fun i => f i * f (h + h - 1 - i)) h := by
  rw [prod_add, prod_mul]
  congr 1
  rw [← prod_reverse (fun i => f (h + i)) h]
  exact prod_congr h (fun i hi => by congr 1; omega)

theorem prod_blocks (f : Nat → Nat) (p : Nat) : ∀ m,
    prod f (p * m) = prod (fun j => prod (fun i => f (p * j + i)) p) m
  | 0 => rfl
  | m + 1 => by
    show prod f (p * m + p) = _ * _
    rw [prod_add, prod_blocks f p m]

/-- `k` ranges over `1..n`; replace multiples of `p` by `1` -/
def unitPart (p : Nat) (g : Nat → Nat) (i : Nat) : Nat := if p ∣ i + 1 then 1 else g (i + 1)

theorem split_multiples (q : Nat) (g : Nat → Nat) (m : Nat) :
    prod (fun i => g (i + 1)) ((q + 1) * m) =
      prod (unitPart (q + 1) g) ((q + 1) * m) * prod (fun j => g ((q + 1) * (j + 1))) m := by
  rw [prod_blocks, prod_blocks (unitPart (q + 1) g), ← prod_mul]
  apply prod_congr
  intro j _
  have e : (q + 1) * (j + 1) = (q + 1) * j + q + 1 := by rw [Nat.mul_add, Nat.mul_one]; omega
  have hlast : unitPart (q + 1) g ((q + 1) * j + q) = 1 := by
    unfold unitPart; rw [ite_eq_left]; exact ⟨j + 1, e.symm⟩
  show prod _ q * g ((q + 1) * j + q + 1) = prod _ q * unitPart (q + 1) g ((q + 1) * j + q) * _
  rw [hlast, Nat.mul_one, ← e]
  congr 1
  apply prod_congr
  intro i hi
  show _ = unitPart (q + 1) g ((q + 1) * j + i)
  unfold unitPart; rw [ite_eq_right]
  intro hd
  have h2 : (q + 1) ∣ i + 1 := by
    have : (q + 1) * j + i + 1 = (q + 1) * j + (i + 1) := by omega
    rw [this] at hd
    exact (Nat.dvd_add_right (Nat.dvd_mul_right _ _)).1 hd
  have := Nat.le_of_dvd (by omega) h2
  omega

def fact (n : Nat) : Nat := prod (fun i => i + 1) n

theorem fact_succ (n : Nat) : fact (n + 1) = fact n * (n + 1) := rfl
theorem fact_pos (n : Nat) : 0 < fact n := prod_pos n (fun i _ => Nat.succ_pos i)

theorem binom_fact : ∀ s n k, n + k = s → binom (n + k) k * (fact n * fact k) = fact (n + k)
  | _, n, 0, _ => by
    have : binom (n + 0) 0 = 1 := by cases n <;> rfl
    rw [this]; show 1 * (fact n * 1) = fact n; omega
  | _, 0, k + 1, _ => by
    have h : ∀ k, binom k k = 1 ∧ ∀ j, k < j → binom k j = 0 := by
      intro k
      induction k with
      | zero => exact ⟨rfl, fun j hj => by cases j with | zero => omega | succ j => rfl⟩
      | succ k ih =>
        refine ⟨?_, ?_⟩
        · show binom k k + binom k (k + 1) = 1
          rw [ih.1, ih.2 (k + 1) (by omega)]
        · intro j hj
          cases j with
          | zero => omega
          | succ j => show binom k j + binom k (j + 1) = 0; rw [ih.2 j (by omega), ih.2 (j + 1) (by omega)]
    rw [Nat.zero_add, (h (k + 1)).1]; show 1 * (1 * _) = _; omega
  | s + 1, n + 1, k + 1, hs => by
    have h1 := binom_fact s (n + 1) k (by omega)
    have h2 := binom_fact s n (k + 1) (by omega)
    have e1 : n + 1 + (k + 1) = (n + 1 + k) + 1 := by omega
    have e2 : n + (k + 1) = n + 1 + k := by omega
    rw [e2] at h2
    rw [e1]
    show (binom (n + 1 + k) k + binom (n + 1 + k) (k + 1)) * _ = _
    rw [fact_succ (n + 1 + k), Nat.add_mul]
    have a1 : binom (n + 1 + k) k * (fact (n + 1) * fact (k + 1)) = fact (n + 1 + k) * (k + 1) := by
      rw [fact_succ k, ← h1]; ac_rfl
    have a2 : binom (n + 1 + k) (k + 1) * (fact (n + 1) * fact (k + 1)) = fact (n + 1 + k) * (n + 1) := by
      rw [fact_succ n, ← h2]; ac_rfl
    rw [a1, a2, ← Nat.mul_add]; congr 1; omega

/-- `C(2n,n) · n! = (n+1)(n+2)⋯(2n)` -/
theorem central (n : Nat) : binom (n + n) n * fact n = prod (fun i => n + (i + 1)) n := by
  have h := binom_fact _ n n rfl
  have h2 : fact (n + n) = fact n * prod (fun i => n + (i + 1)) n := by
    unfold fact; rw [prod_add]; congr 1
  rw [h2] at h
  apply Nat.eq_of_mul_eq_mul_left (fact_pos n)
  rw [← h]; ac_rfl

section lift
variable (q : Nat)
local notation "p" => q + 1

def P : Nat := prod (unitPart p (fun k => p * p + k)) (p * p)
def Q : Nat := prod (unitPart p (fun k => k)) (p * p)

/-- exact identity behind `C(2p²,p²) ≡ C(2p,p)` -/
theorem lift_exact : binom (p * p + p * p) (p * p) * Q q = binom (p + p) p * P q := by
  have hA := central (p * p)
  have hB := central (p)
  have sN := split_multiples q (fun k => p * p + k) p
  have sD := split_multiples q (fun k => k) p
  have mN : prod (fun j => p * p + p * (j + 1)) p = p ^ p * prod (fun j => p + (j + 1)) p := by
    rw [← prod_const, ← prod_mul]; exact prod_congr _ (fun j _ => by rw [← Nat.mul_add])
  have mD : prod (fun j => p * (j + 1)) p = p ^ p * fact p := by
    unfold fact; rw [← prod_const, ← prod_mul]
  have hA' : binom (p * p + p * p) (p * p) * (Q q * (p ^ p * fact p)) =
      P q * (p ^ p * prod (fun j => p + (j + 1)) p) := by
    rw [← mD, ← mN]; unfold P Q; rw [← sN, ← sD]; exact hA
  rw [← hB] at hA'
  have hpos : 0 < p ^ p * fact p := Nat.mul_pos (Nat.pow_pos (Nat.succ_pos q)) (fact_pos _)
  apply Nat.eq_of_mul_eq_mul_right hpos
  calc _ = binom (p * p + p * p) (p * p) * (Q q * (p ^ p * fact p)) := by ac_rfl
    _ = _ := hA'
    _ = _ := by ac_rfl

/-- `P ≡ Q (mod p⁴)` for odd `p`, by pairing `k` with `p² - k` -/
theorem P_mod_Q (h : Nat) (hh : p * p = h + h + 1) : P q % (p * p * (p * p)) = Q q % (p * p * (p * p)) := by
  have last : ∀ g : Nat → Nat, prod (unitPart p g) (p * p) = prod (unitPart p g) (h + h) := by
    intro g
    rw [hh]; show _ * unitPart p g (h + h) = _
    have : unitPart p g (h + h) = 1 := by
      unfold unitPart; rw [ite_eq_left]; exact ⟨p, hh.symm⟩
    rw [this, Nat.mul_one]
  unfold P Q
  rw [last, last, prod_pair, prod_pair]
  apply prod_mod
  intro i hi
  have hd : (p ∣ i + 1) ↔ (p ∣ h + h - 1 - i + 1) := by
    have e : p * p = (i + 1) + (h + h - 1 - i + 1) := by omega
    have hdvd : p ∣ (i + 1) + (h + h - 1 - i + 1) := e ▸ Nat.dvd_mul_right _ _
    exact ⟨fun x => (Nat.dvd_add_right x).1 hdvd, fun x => (Nat.dvd_add_left x).1 hdvd⟩
  unfold unitPart
  by_cases c : p ∣ i + 1
  · rw [ite_eq_left c, ite_eq_left (hd.1 c), ite_eq_left c, ite_eq_left (hd.1 c)]
  · rw [ite_eq_right c, ite_eq_right (fun x => c (hd.2 x)), ite_eq_right c, ite_eq_right (fun x => c (hd.2 x))]
    show (p * p + (i + 1)) * (p * p + (h + h - 1 - i + 1)) % _ = _
    generalize hk : i + 1 = k
    generalize hl : h + h - 1 - i + 1 = l
    have e : p * p = k + l := by omega
    generalize p * p = N at e
    have : (N + k) * (N + l) = k * l + N * N * 2 := by
      have : (N + k) * (N + l) = N * N + N * (k + l) + k * l := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_comm k N]; omega
      rw [this, ← e]; omega
    rw [this, Nat.add_mul_mod_self_left]

end lift

theorem cancel_mod {a b c M : Nat} (hc : Nat.Coprime c M) (h : a * c % M = b * c % M) : a % M = b % M := by
  have main : ∀ {a b : Nat}, a ≤ b → a * c % M = b * c % M → a % M = b % M := by
    intro a b hab h
    have h1 : M ∣ b * c - a * c := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq h.symm)
    rw [← Nat.sub_mul] at h1
    obtain ⟨k, hk⟩ := Nat.Coprime.dvd_of_dvd_mul_right hc.symm h1
    have : b = a + M * k := by omega
    rw [this, Nat.add_mul_mod_self_left]
  rcases Nat.le_total a b with x | x
  · exact main x h
  · exact (main x h.symm).symm

theorem coprime_of_irred {p k : Nat} (hp : ∀ g, g ∣ p → g = 1 ∨ g = p) (h : ¬ p ∣ k) : Nat.Coprime k p := by
  rcases hp (Nat.gcd k p) (Nat.gcd_dvd_right k p) with e | e
  · exact e
  · exact absurd (e ▸ Nat.gcd_dvd_left k p) h

theorem central_lift (q h : Nat) (hp : ∀ g, g ∣ q + 1 → g = 1 ∨ g = q + 1)
    (hh : (q + 1) * (q + 1) = h + h + 1) :
    binom ((q + 1) * (q + 1) + (q + 1) * (q + 1)) ((q + 1) * (q + 1)) % ((q + 1) * (q + 1) * ((q + 1) * (q + 1)))
      = binom (q + 1 + (q + 1)) (q + 1) % ((q + 1) * (q + 1) * ((q + 1) * (q + 1))) := by
  have hQ : Nat.Coprime (Q q) (q + 1) := by
    apply prod_coprime
    intro i _
    unfold unitPart
    by_cases c : (q + 1) ∣ i + 1
    · rw [ite_eq_left c]; exact Nat.coprime_one_left _
    · rw [ite_eq_right c]; exact coprime_of_irred hp c
  have hQ2 := Nat.Coprime.mul_right hQ hQ
  apply cancel_mod (Nat.Coprime.mul_right hQ2 hQ2)
  rw [lift_exact, Nat.mul_mod, P_mod_Q q h hh, ← Nat.mul_mod]

/-- `n·C(2n,n) = 2(2n-1)·C(2n-2,n-1)` with `n = m+1` -/
theorem central_step (m : Nat) :
    binom (m + 1 + (m + 1)) (m + 1) * (m + 1) = 2 * (2 * m + 1) * binom (m + m) m := by
  have h1 := binom_fact _ (m + 1) (m + 1) rfl
  have h2 := binom_fact _ m m rfl
  have e : m + 1 + (m + 1) = m + m + 1 + 1 := by omega
  have h3 : fact (m + 1 + (m + 1)) = fact (m + m) * (2 * m + 1) * (2 * (m + 1)) := by
    rw [e, fact_succ, fact_succ, show m + m + 1 = 2 * m + 1 by omega, show 2 * m + 1 + 1 = 2 * (m + 1) by omega]
  rw [h3, ← h2, fact_succ] at h1
  have hpos : 0 < fact m * fact m * (m + 1) :=
    Nat.mul_pos (Nat.mul_pos (fact_pos m) (fact_pos m)) (Nat.succ_pos m)
  apply Nat.eq_of_mul_eq_mul_right hpos
  calc _ = binom (m + 1 + (m + 1)) (m + 1) * (fact m * (m + 1) * (fact m * (m + 1))) := by ac_rfl
    _ = _ := h1
    _ = _ := by ac_rfl

/-- if `C(2n,n) ≡ 2 (mod n²)` and `n` is odd then `a(n) ≡ n + 2 (mod n²)` -/
theorem a_of_central (m h : Nat) (hodd : m + 1 = h + h + 1) (hm : 1 < m)
    (hA : binom (m + 1 + (m + 1)) (m + 1) % ((m + 1) * (m + 1)) = 2) :
    a051924 (m + 1) % ((m + 1) * (m + 1)) = m + 1 + 2 := by
  have hs := central_step m
  have ha : a051924 (m + 1) = binom (m + 1 + (m + 1)) (m + 1) - binom (m + m) m := by
    unfold a051924
    have e1 : 2 * (m + 1) = m + 1 + (m + 1) := by omega
    have e2 : 2 * (m + 1) - 2 = m + m := by omega
    rw [e2, e1]; rfl
  rw [ha]
  generalize binom (m + 1 + (m + 1)) (m + 1) = A at *
  generalize binom (m + m) m = D at *
  have hle : D ≤ A := by
    apply Nat.le_of_mul_le_mul_right (c := m + 1) _ (Nat.succ_pos m)
    rw [hs, Nat.mul_comm D]
    exact Nat.mul_le_mul_right D (by omega)
  obtain ⟨t, ht⟩ : ∃ t, A = (m + 1) * (m + 1) * t + 2 :=
    ⟨A / ((m + 1) * (m + 1)), by have := Nat.div_add_mod A ((m + 1) * (m + 1)); omega⟩
  have hcop : Nat.Coprime (2 * (2 * m + 1)) (m + 1) := by
    apply Nat.Coprime.mul_left
    · rw [hodd]; show Nat.gcd 2 (h + h + 1) = 1
      rw [Nat.gcd_rec, show (h + h + 1) % 2 = 1 by omega]; rfl
    · show Nat.gcd (2 * m + 1) (m + 1) = 1
      apply Nat.dvd_one.1
      have d1 := Nat.gcd_dvd_left (2 * m + 1) (m + 1)
      have d2 := Nat.dvd_mul_left_of_dvd (Nat.gcd_dvd_right (2 * m + 1) (m + 1)) 2
      have := Nat.dvd_sub d2 d1
      rwa [show 2 * (m + 1) - (2 * m + 1) = 1 by omega] at this
  have hdvd : (m + 1) * (m + 1) ∣ D + (m + 1) := by
    apply Nat.Coprime.dvd_of_dvd_mul_left (Nat.Coprime.mul_right hcop hcop).symm
    refine ⟨(m + 1) * t + 4, ?_⟩
    rw [Nat.mul_add, ← hs, ht]
    grind
  obtain ⟨s, hs2⟩ := hdvd
  have hlt : m + 1 + 2 < (m + 1) * (m + 1) := by
    have := Nat.mul_le_mul (show 3 ≤ m + 1 by omega) (Nat.le_refl (m + 1)); omega
  have key : A - D + (m + 1) * (m + 1) * s = m + 1 + 2 + (m + 1) * (m + 1) * t := by omega
  have := congrArg (· % ((m + 1) * (m + 1))) key
  simp only [Nat.add_mul_mod_self_left] at this
  rw [this, Nat.mod_eq_of_lt hlt]

/-! fast modular products, for the kernel -/
def ptree (f : Nat → Nat) (M : Nat) : Nat → Nat → Nat
  | 0, lo => f lo % M
  | d + 1, lo => ptree f M d lo * ptree f M d (lo + 2 ^ d) % M

theorem ptree_eq (f : Nat → Nat) (M : Nat) : ∀ d lo,
    ptree f M d lo % M = prod (fun i => f (lo + i)) (2 ^ d) % M
  | 0, lo => by show f lo % M % M = 1 * f (lo + 0) % M; rw [Nat.mod_mod, Nat.one_mul]; rfl
  | d + 1, lo => by
    show _ * _ % M % M = _
    rw [Nat.mod_mod, Nat.mul_mod, ptree_eq f M d lo, ptree_eq f M d (lo + 2 ^ d), ← Nat.mul_mod,
      Nat.pow_succ, Nat.mul_two, prod_add]
    simp only [Nat.add_assoc]

def chunks (f : Nat → Nat) (M : Nat) : List Nat → Nat → Nat
  | [], _ => 1
  | d :: ds, lo => ptree f M d lo * chunks f M ds (lo + 2 ^ d) % M

def total : List Nat → Nat
  | [] => 0
  | d :: ds => 2 ^ d + total ds

theorem chunks_eq (f : Nat → Nat) (M : Nat) : ∀ ds lo,
    chunks f M ds lo % M = prod (fun i => f (lo + i)) (total ds) % M
  | [], _ => rfl
  | d :: ds, lo => by
    show _ * _ % M % M = prod _ (2 ^ d + total ds) % M
    rw [Nat.mod_mod, Nat.mul_mod, ptree_eq, chunks_eq f M ds, ← Nat.mul_mod, prod_add]
    simp only [Nat.add_assoc]

/-- `C(2p,p)·(p-1)! = 2·(p+1)⋯(2p-1)` -/
theorem central_reduced (q : Nat) : binom (q + 1 + (q + 1)) (q + 1) * fact q =
    2 * prod (fun i => q + 1 + (i + 1)) q := by
  have h := central (q + 1)
  rw [fact_succ] at h
  have h' : prod (fun i => q + 1 + (i + 1)) (q + 1) =
    prod (fun i => q + 1 + (i + 1)) q * (q + 1 + (q + 1)) := rfl
  rw [h'] at h
  apply Nat.eq_of_mul_eq_mul_right (Nat.succ_pos q)
  rw [Nat.mul_assoc, h]; grind

theorem central_two (q M : Nat) (ds : List Nat) (hq : total ds = q) (hM : 2 < M)
    (hc : Nat.gcd (chunks (fun i => i + 1) M ds 0 % M) M = 1)
    (he : chunks (fun i => q + 1 + (i + 1)) M ds 0 % M = chunks (fun i => i + 1) M ds 0 % M) :
    binom (q + 1 + (q + 1)) (q + 1) % M = 2 := by
  rw [chunks_eq, hq] at hc he
  rw [chunks_eq, hq] at he
  simp only [Nat.zero_add] at hc he
  have hcop : Nat.Coprime (fact q) M := by
    show Nat.gcd (fact q) M = 1
    rw [Nat.gcd_comm, Nat.gcd_rec]; exact hc
  have : binom (q + 1 + (q + 1)) (q + 1) % M = 2 % M := by
    apply cancel_mod hcop
    rw [central_reduced, Nat.mul_mod, he, ← Nat.mul_mod]; rfl
  rw [this, Nat.mod_eq_of_lt hM]

theorem small_div_irred (p B : Nat) (hp : 0 < p) (hB : p < B * B)
    (h : ∀ g, 2 ≤ g → g < B → ¬ g ∣ p) : ∀ g, g ∣ p → g = 1 ∨ g = p := by
  have key : ∀ g, g ∣ p → g < B → g = 1 := by
    intro g hg hlt
    have h0 : 0 < g := Nat.pos_of_dvd_of_pos hg hp
    by_cases h1 : g = 1
    · exact h1
    · exact absurd hg (h g (by omega) hlt)
  intro g hg
  by_cases hlt : g < B
  · exact Or.inl (key g hg hlt)
  · right
    obtain ⟨c, hc⟩ := hg
    have : c < B := by
      apply Nat.lt_of_not_le; intro hle
      have := Nat.mul_le_mul (Nat.le_of_not_lt hlt) hle
      omega
    have := key c ⟨g, by rw [hc, Nat.mul_comm]⟩ this
    rw [hc, this, Nat.mul_one]

theorem irr16843 : ∀ g, g ∣ 16842 + 1 → g = 1 ∨ g = 16842 + 1 :=
  small_div_irred _ 130 (by decide) (by decide)
    (fun g h1 h2 => noDiv_sound _ 128 2 (by decide +kernel) g h1 h2)

theorem wolstenholme : binom (16842 + 1 + (16842 + 1)) (16842 + 1) %
    ((16842 + 1) * (16842 + 1) * ((16842 + 1) * (16842 + 1))) = 2 :=
  central_two 16842 _ [14, 8, 7, 6, 3, 1] (by decide) (by decide) (by decide +kernel) (by decide +kernel)

theorem a_general (q n h : Nat) (hn : (q + 1) * (q + 1) = n)
    (hp : ∀ g, g ∣ q + 1 → g = 1 ∨ g = q + 1) (hh : n = h + h + 1) (h1 : 2 < n)
    (hw : binom (q + 1 + (q + 1)) (q + 1) % ((q + 1) * (q + 1) * ((q + 1) * (q + 1))) = 2) :
    a051924 n % n ^ 2 = n + 2 := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have := central_lift q h hp (hn.trans hh)
  rw [hw, hn] at this
  rw [Nat.pow_two]
  exact a_of_central m h hh (by omega) this

theorem A051924_conjecture_false :
    ¬ ∀ n : Nat, 0 < n → (a051924 n % n ^ 2 = n + 2 ↔ IsPrime n ∧ n ≠ 2) := by
  intro h
  have hv := a_general 16842 283686649 141843324 (by decide) irr16843 (by decide) (by decide) wolstenholme
  have := ((h 283686649 (by decide)).1 hv).1.2 16843 ⟨16843, by decide⟩
  omega
end OEISDisproofs
