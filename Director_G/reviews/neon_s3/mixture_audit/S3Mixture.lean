import Std
namespace S3Mixture
abbrev G := Fin 6
-- 3b+k encodes s^b r^k; s r s=r⁻¹.
def encode (b k : Nat) : G := Fin.ofNat' 6 (3*(b%2)+(k%3))
def mul (x y : G) : G :=
  encode (x.val/3+y.val/3)
    ((if y.val<3 then x.val%3 else 3-x.val%3)+y.val%3)
def inv (x : G) : G := if x.val<3 then encode 0 (3-x.val) else x
def chi (x : G) : Int := if x.val==0 then 2 else if x.val<3 then -1 else 0
set_option maxRecDepth 20000
set_option maxHeartbeats 10000000
def sign (g : G) : Int := if g.val < 3 then 1 else -1
def total (f : G → Int) := ((List.finRange 6).map f).sum
def sq (g : G) := mul g g
theorem absent (k : Int) : total (fun g => sign g * k) = 0 := by
  change 1*k+(1*k+(1*k+((-1)*k+((-1)*k+((-1)*k+0)))))=0
  omega
theorem once : ∀ u v : G, ∀ back : Bool,
    total (fun g => sign g * chi (mul (mul u (if back then inv g else g)) v)) = 0 := by decide
theorem square_moment : ∀ u v : G,
    total (fun g => sign g * chi (mul (mul u (sq g)) v)) = -3 * chi (mul u v) ∧
    total (fun g => chi (mul (mul u (sq g)) v)) = 3 * chi (mul u v) := by decide
inductive Label where | a | b | c deriving DecidableEq
abbrev Letter := Label × Bool
def occ (i : Label) : List Letter → Nat
  | [] => 0
  | (j, _) :: xs => (if i = j then 1 else 0) + occ i xs
theorem count_total (w : List Letter) :
    occ .a w + occ .b w + occ .c w = w.length := by
  induction w with
  | nil => rfl
  | cons l w ih => obtain ⟨i, b⟩ := l; cases i <;> simp [occ] at * <;> omega
theorem scarce (w : List Letter) (h : w.length ≤ 5) :
    occ .a w ≤ 1 ∨ occ .b w ≤ 1 ∨ occ .c w ≤ 1 := by
  have := count_total w
  omega
def sectorSum (sector : Int) (f : G → G → G → Int) : Int :=
  total fun a => total fun b => total fun c =>
    if sign a * sign b * sign c = sector then f a b c else 0
theorem sector_size : sectorSum 1 (fun _ _ _ => 1) = 108 ∧
    sectorSum (-1) (fun _ _ _ => 1) = 108 := by decide
def six (a b c : G) := chi (mul (mul (sq a) (sq b)) (sq c))
theorem separator : sectorSum 1 six = 0 ∧ sectorSum (-1) six = 54 := by decide
end S3Mixture
namespace S3Mixture
set_option maxRecDepth 20000
set_option maxHeartbeats 10000000
def power (back : Bool) (g : G) := if back then inv g else g
def eval (config : Label → G) : List Letter → G
  | [] => 0
  | (i,b) :: w => mul (power b (config i)) (eval config w)
def vary (config : Label → G) (i : Label) (g : G) (j : Label) :=
  if i = j then g else config j
theorem assoc : ∀ a b c : G, mul (mul a b) c = mul a (mul b c) := by decide
theorem unit : ∀ g : G, mul 0 g = g := by decide
theorem absent_eval (i : Label) (config : Label → G) (w : List Letter) (h : occ i w = 0) :
    ∀ g, eval (vary config i g) w = eval config w := by
  induction w with
  | nil => exact fun _ => rfl
  | cons l w ih =>
    obtain ⟨j,b⟩ := l
    by_cases same : i = j
    · simp [occ,same] at h
    · simp [occ,same] at h
      intro g
      simp [eval,vary,same,ih h g]
theorem single_eval (i : Label) (config : Label → G) (w : List Letter) (h : occ i w = 1) :
    ∃ u v b, ∀ g, eval (vary config i g) w = mul (mul u (power b g)) v := by
  induction w with
  | nil => simp [occ] at h
  | cons l w ih =>
    obtain ⟨j,b⟩ := l
    by_cases same : i = j
    · subst j
      have z : occ i w = 0 := by simpa [occ] using h
      refine ⟨0, eval config w, b, ?_⟩
      intro g
      simp [eval,vary,unit,absent_eval i config w z g]
    · simp [occ,same] at h
      obtain ⟨u,v,d,ih⟩ := ih h
      refine ⟨mul (power b (config j)) u,v,d,?_⟩
      intro g
      simp [eval, vary, same, ih g, assoc]
theorem fiber_zero (i : Label) (config : Label → G) (w : List Letter) (h : occ i w ≤ 1) :
    total (fun g => sign g * chi (eval (vary config i g) w)) = 0 := by
  by_cases z : occ i w = 0
  · simpa only [absent_eval i config w z] using absent (chi (eval config w))
  · have o : occ i w = 1 := by omega
    obtain ⟨u,v,b,hb⟩ := single_eval i config w o
    simpa only [hb,power] using once u v b
theorem short_word_fiber (w : List Letter) (h : w.length ≤ 5) :
    ∃ i, ∀ config, total (fun g => sign g * chi (eval (vary config i g) w)) = 0 := by
  rcases scarce w h with a | b | c
  · exact ⟨.a, fun config => fiber_zero .a config w a⟩
  · exact ⟨.b, fun config => fiber_zero .b config w b⟩
  · exact ⟨.c, fun config => fiber_zero .c config w c⟩
end S3Mixture

namespace S3Mixture
set_option maxHeartbeats 10000000
def values (a b c : G) : Label → G
  | .a => a
  | .b => b
  | .c => c
theorem total_eq (f h : G → Int) (e : ∀ g, f g = h g) : total f = total h := by
  rw [funext e]
theorem total_zero : total (fun _ => 0) = 0 := by decide
theorem finite_sum (f : G → Int) : total f = f 0+(f 1+(f 2+(f 3+(f 4+(f 5+0))))) := rfl
theorem swap_total (f : G → G → Int) :
    (total fun a => total fun b => f a b) = (total fun b => total fun a => f a b) := by
  simp only [finite_sum]
  omega
theorem scale_total (k : Int) (f : G → Int) : (total fun g => k*f g) = k*total f := by
  simp [finite_sum,Int.mul_add]
def signedSum (f : G → G → G → Int) :=
  total fun a => total fun b => total fun c => sign a * sign b * sign c * f a b c
theorem swap_inner (f : G → G → G → Int) :
    (total fun a => total fun b => total fun c => f a b c) =
    (total fun a => total fun c => total fun b => f a b c) := by
  apply total_eq; intro a; apply swap_total
theorem sum_fibers (f : G → G → G → Int) (h :
    (∀ b c, total (fun a => sign a * f a b c) = 0) ∨
    (∀ a c, total (fun b => sign b * f a b c) = 0) ∨
    (∀ a b, total (fun c => sign c * f a b c) = 0)) : signedSum f = 0 := by
  unfold signedSum
  rcases h with ha | hb | hc
  · rw [swap_total]
    rw [swap_inner]
    have e (b c : G) : (total fun a => sign a * sign b * sign c * f a b c)
                         = sign b * sign c * total (fun a => sign a * f a b c) := by
      rw [← scale_total]; apply total_eq; intro a; ac_rfl
    simp only [e,ha,Int.mul_zero,total_zero]
  · rw [swap_inner]
    have e (a c : G) : (total fun b => sign a * sign b * sign c * f a b c)
                        = sign a * sign c * total (fun b => sign b * f a b c) := by
      rw [← scale_total]; apply total_eq; intro b; ac_rfl
    simp only [e,hb,Int.mul_zero,total_zero]
  · have e (a b : G) : (total fun c => sign a * sign b * sign c * f a b c)
                        = sign a * sign b * total (fun c => sign c * f a b c) := by
      rw [← scale_total]; apply total_eq; intro c; ac_rfl
    simp only [e,hc,Int.mul_zero,total_zero]
theorem tuple_vary (i : Label) (a b c g : G) :
    vary (values a b c) i g = match i with
      | .a => values g b c | .b => values a g c | .c => values a b g := by
  funext j; cases i <;> cases j <;> rfl
theorem short_signed_sum (w : List Letter) (h : w.length ≤ 5) :
    signedSum (fun a b c => chi (eval (values a b c) w)) = 0 := by
  apply sum_fibers
  obtain ⟨i,hi⟩ := short_word_fiber w h
  cases i with
  | a => left; intro b c; simpa only [tuple_vary] using hi (values 0 b c)
  | b => right; left; intro a c; simpa only [tuple_vary] using hi (values a 0 c)
  | c => right; right; intro a b; simpa only [tuple_vary] using hi (values a b 0)
end S3Mixture

namespace S3Mixture
theorem sub_total (f h : G → Int) : (total fun g => f g - h g) = total f - total h := by
  simp only [finite_sum]; omega
theorem parity_case : ∀ a b c : G, sign a * sign b * sign c = 1 ∨
    sign a * sign b * sign c = -1 := by decide
theorem sector_difference (f : G → G → G → Int) :
    signedSum f = sectorSum 1 f - sectorSum (-1) f := by
  unfold signedSum sectorSum
  simp only [← sub_total]
  apply total_eq; intro a; apply total_eq; intro b; apply total_eq; intro c
  rcases parity_case a b c with e | e <;> simp [e]
theorem same_expectations (w : List Letter) (h : w.length ≤ 5) :
    sectorSum 1 (fun a b c => chi (eval (values a b c) w)) =
    sectorSum (-1) (fun a b c => chi (eval (values a b c) w)) := by
  have z := short_signed_sum w h
  rw [sector_difference] at z
  omega
#print axioms same_expectations
#print axioms separator
end S3Mixture
namespace S3Mixture
def sixWord : List Letter := [(.a,false),(.a,false),(.b,false),(.b,false),(.c,false),(.c,false)]
theorem six_is_word : ∀ a b c, chi (eval (values a b c) sixWord) = six a b c := by decide
theorem first_distinguishing_length :
    (∀ w : List Letter, w.length < 6 →
      sectorSum 1 (fun a b c => chi (eval (values a b c) w)) =
      sectorSum (-1) (fun a b c => chi (eval (values a b c) w))) ∧
    (∃ w : List Letter, w.length = 6 ∧
      sectorSum 1 (fun a b c => chi (eval (values a b c) w)) ≠
      sectorSum (-1) (fun a b c => chi (eval (values a b c) w))) := by
  constructor
  · intro w h; apply same_expectations; omega
  · refine ⟨sixWord, rfl, ?_⟩
    simp only [six_is_word, separator.1, separator.2]
    decide
#print axioms first_distinguishing_length
end S3Mixture
