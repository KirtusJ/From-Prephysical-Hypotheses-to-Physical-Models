import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Complex.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Consequences of the specified Fourier-tritter modulo-zero projector.
The one-particle Fourier transform and its lift to Fock space are physical
inputs. Each index below is a basis state, with unrestricted internal labels. -/

namespace TritterRecords

open scoped BigOperators

@[ext] structure Occupation where
  a : ℕ
  b : ℕ
  c : ℕ
  total : a + b + c = 3
  deriving DecidableEq

def oneEach : Occupation := ⟨1, 1, 1, rfl⟩

def cycle (n : Occupation) : Occupation :=
  ⟨n.c, n.a, n.b, by have := n.total; omega⟩

def SameParity (n m : Occupation) : Prop :=
  n.a % 2 = m.a % 2 ∧ n.b % 2 = m.b % 2 ∧ n.c % 2 = m.c % 2

instance (n m : Occupation) : Decidable (SameParity n m) := by
  unfold SameParity
  infer_instance

theorem parity_self (n : Occupation) : SameParity n n := ⟨rfl, rfl, rfl⟩

/-- Only one photon per port has the parity vector of its cyclic shift. -/
theorem cycle_parity (n : Occupation) (h : SameParity (cycle n) n) : n = oneEach := by
  obtain ⟨a,b,c,hn⟩ := n
  rcases h with ⟨ha,hb,hc⟩
  change c % 2 = a % 2 at ha
  change a % 2 = b % 2 at hb
  change b % 2 = c % 2 at hc
  apply Occupation.ext <;> dsimp [oneEach] <;> omega

theorem cycle2_parity (n : Occupation) (h : SameParity (cycle (cycle n)) n) :
    n = oneEach := by
  obtain ⟨a,b,c,hn⟩ := n
  rcases h with ⟨ha,hb,hc⟩
  change b % 2 = a % 2 at ha
  change c % 2 = b % 2 at hb
  change a % 2 = c % 2 at hc
  apply Occupation.ext <;> dsimp [oneEach] <;> omega

/-- A pi flip multiplies an n-photon amplitude by (-1)^n. -/
def modeSign (flip : Bool) (n : ℕ) : ℂ := if flip && (n % 2 == 1) then -1 else 1

def phase (x y z : Bool) (n : Occupation) : ℂ :=
  modeSign x n.a * modeSign y n.b * modeSign z n.c

noncomputable def average (n m : Occupation) : ℂ :=
  (∑ x : Bool, ∑ y : Bool, ∑ z : Bool, phase x y z n * phase x y z m) / 8

noncomputable def singleAverage (k l : ℕ) : ℂ :=
  (modeSign false k * modeSign false l + modeSign true k * modeSign true l) / 2

private theorem single_filter (k l : ℕ) :
    singleAverage k l = if k % 2 = l % 2 then 1 else 0 := by
  have hk : k % 2 = 0 ∨ k % 2 = 1 := by omega
  have hl : l % 2 = 0 ∨ l % 2 = 1 := by omega
  rcases hk with hk | hk <;> rcases hl with hl | hl <;>
    norm_num [singleAverage, modeSign, hk, hl]

theorem parity_filter (n m : Occupation) :
    average n m = if SameParity n m then 1 else 0 := by
  have factor : average n m =
      singleAverage n.a m.a * singleAverage n.b m.b * singleAverage n.c m.c := by
    simp only [average, Fintype.sum_bool, phase, singleAverage]
    ring
  rw [factor, single_filter, single_filter, single_filter]
  unfold SameParity
  split_ifs <;> simp_all

abbrev Kernel (ι : Type*) := ι → ι → ℂ

def SupportedMap {ι : Type*} (occ : ι → Occupation) (rotate : Occupation → Occupation)
    (op : Kernel ι) : Prop := ∀ i j, occ i ≠ rotate (occ j) → op i j = 0

noncomputable def square {ι : Type*} [Fintype ι] (op : Kernel ι) : Kernel ι :=
  fun i j => ∑ k, op i k * op k j

theorem square_support {ι : Type*} [Fintype ι] {occ : ι → Occupation} {op : Kernel ι}
    (hc : SupportedMap occ cycle op) :
    SupportedMap occ (fun n => cycle (cycle n)) (square op) := by
  intro i j hij
  apply Finset.sum_eq_zero
  intro k _
  by_cases hkj : occ k = cycle (occ j)
  · have hik : occ i ≠ cycle (occ k) := by simpa [hkj] using hij
    simp [hc i k hik]
  · simp [hc k j hkj]

def identity {ι : Type*} [DecidableEq ι] : Kernel ι :=
  fun i j => if i = j then 1 else 0

/-- This is the assumed ideal modulo-zero read (I+C+C²)/3 on the input. -/
noncomputable def moduloZero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (op : Kernel ι) : Kernel ι := fun i j => (identity i j + op i j + square op i j) / 3

noncomputable def read {ι : Type*} [Fintype ι] (rho effect : Kernel ι) : ℂ :=
  ∑ i, ∑ j, rho j i * effect i j

/-- Every matrix element within one wrong occupation is that of I/3. -/
theorem wrong_sector_block {ι : Type*} [Fintype ι] [DecidableEq ι]
    {occ : ι → Occupation} {op : Kernel ι} (hc : SupportedMap occ cycle op)
    {n : Occupation} (wrong : n ≠ oneEach) {i j : ι} (hi : occ i = n) (hj : occ j = n) :
    moduloZero op i j = identity i j / 3 := by
  have distinct (rot : Occupation → Occupation)
      (test : ∀ s, SameParity (rot s) s → s = oneEach) : occ i ≠ rot (occ j) := by
    rw [hi, hj]
    intro h
    exact wrong (test n (by rw [← h]; exact parity_self n))
  rw [moduloZero, hc i j (distinct cycle cycle_parity),
    square_support hc i j (distinct _ cycle2_parity), add_zero, add_zero]

/-- The internal density kernel may be mixed and have arbitrary coherence
within a fixed input occupation. Trace normalization is the only scalar input. -/
theorem wrong_sector_read {ι : Type*} [Fintype ι] [DecidableEq ι]
    {occ : ι → Occupation} {op rho : Kernel ι} (hc : SupportedMap occ cycle op)
    {n : Occupation} (wrong : n ≠ oneEach)
    (support : ∀ i j, occ i ≠ n ∨ occ j ≠ n → rho i j = 0)
    (normalized : ∑ i, rho i i = 1) : read rho (moduloZero op) = 1/3 := by
  have term (i j : ι) : rho j i * moduloZero op i j = rho j i * (identity i j / 3) := by
    by_cases hi : occ i = n
    · by_cases hj : occ j = n
      · rw [wrong_sector_block hc wrong hi hj]
      · simp [support j i (Or.inl hj)]
    · simp [support j i (Or.inr hi)]
  simp_rw [read, term]
  simp [identity, ite_div, mul_ite, ← Finset.sum_mul, normalized, mul_div_assoc']

private theorem filter_shift {ι : Type*} {occ : ι → Occupation} {op : Kernel ι}
    (rot : Occupation → Occupation) (fixes : rot oneEach = oneEach)
    (test : ∀ n, SameParity (rot n) n → n = oneEach)
    (support : SupportedMap occ rot op) (i j : ι) :
    average (occ i) (occ j) * op i j = if occ j = oneEach then op i j else 0 := by
  rw [parity_filter]
  by_cases matched : occ i = rot (occ j)
  · by_cases good : occ j = oneEach
    · have equal : occ i = occ j := by rw [matched, good, fixes]
      simp [good, equal, parity_self]
    · have hp : ¬SameParity (occ i) (occ j) := fun h => good (test _ (matched ▸ h))
      simp [good, hp]
  · simp [support i j matched]

/-- With coherent input errors, independent uniform input pi flips retain the
identity term everywhere and both cyclic terms only within occupation 111. -/
theorem phase_cycled_modulo_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    {occ : ι → Occupation} {op : Kernel ι} (hc : SupportedMap occ cycle op) (i j : ι) :
    average (occ i) (occ j) * moduloZero op i j =
      (identity i j + (if occ j = oneEach then op i j + square op i j else 0)) / 3 := by
  have hid : average (occ i) (occ j) * identity i j = identity i j := by
    by_cases h : i = j
    · subst j
      simp [identity, parity_filter, parity_self]
    · simp [identity, h]
  rw [moduloZero, mul_div_assoc', mul_add, mul_add, hid,
    filter_shift cycle rfl cycle_parity hc,
    filter_shift (fun n => cycle (cycle n)) rfl cycle2_parity (square_support hc)]
  split_ifs <;> simp [add_assoc]

theorem average_comm (n m : Occupation) : average n m = average m n := by
  simp only [average, mul_comm (phase _ _ _ n) (phase _ _ _ m)]

/-- Trace against any coherently contaminated input after the eight settings.
Outside input 111 only I/3 contributes. Inside it the full projector remains. -/
theorem phase_cycled_read {ι : Type*} [Fintype ι] [DecidableEq ι]
    {occ : ι → Occupation} {op : Kernel ι} (hc : SupportedMap occ cycle op) (rho : Kernel ι) :
    read (fun i j => average (occ i) (occ j) * rho i j) (moduloZero op) =
    read rho (fun i j => if occ j = oneEach then moduloZero op i j else identity i j / 3) := by
  unfold read
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  change (average (occ j) (occ i) * rho j i) * moduloZero op i j =
    rho j i * (if occ j = oneEach then moduloZero op i j else identity i j / 3)
  rw [average_comm (occ j) (occ i), mul_comm _ (rho j i), mul_assoc,
    phase_cycled_modulo_zero hc]
  by_cases h : occ j = oneEach <;> simp [h, moduloZero, add_assoc]

/-- Independent sign flips do not dephase all coherences in the input state. -/
theorem retained_wrong_coherence :
    let p : Occupation := ⟨3,0,0,rfl⟩
    let q : Occupation := ⟨1,2,0,rfl⟩
    p ≠ q ∧ average p q = 1 := by
  dsimp only
  constructor
  · decide
  · rw [parity_filter]
    have same : SameParity ⟨3,0,0,rfl⟩ ⟨1,2,0,rfl⟩ := by decide
    simp [same]

def partition {α : Type*} [DecidableEq α] (a b c : α) : Bool × Bool × Bool :=
  (decide (a = b), decide (b = c), decide (c = a))

/-- For arbitrary (including repeated) labels and arbitrary response as a
function of their ordered equality partition, the even and odd sums agree. -/
theorem alternating_partitions {α M : Type*} [DecidableEq α] [AddCommMonoid M]
    (a b c : α) (f : (Bool × Bool × Bool) → M) :
    f (partition a b c) + f (partition b c a) + f (partition c a b) =
      f (partition a c b) + f (partition c b a) + f (partition b a c) := by
  by_cases ab : a = b
  · subst b
    simp only [add_comm, add_left_comm, add_assoc]
  by_cases bc : b = c
  · subst c
    simp only [add_comm, add_left_comm, add_assoc]
  by_cases ca : c = a
  · subst a
    simp only [add_comm, add_left_comm, add_assoc]
  simp [partition, ab, Ne.symm ab, bc, Ne.symm bc, ca, Ne.symm ca]

/-- An ordered-label response can violate the alternating cancellation. -/
theorem label_sensitive_counterexample :
    let f := fun a b c : ℕ => if (a,b,c) = (0,1,2) then 1 else 0
    f 0 1 2 + f 1 2 0 + f 2 0 1 ≠ f 0 2 1 + f 2 1 0 + f 1 0 2 := by decide

#print axioms wrong_sector_read
#print axioms phase_cycled_modulo_zero
#print axioms phase_cycled_read
#print axioms alternating_partitions
end TritterRecords
