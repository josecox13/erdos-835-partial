import Std

/-!
The transposition identity (1) and the main divisibility theorem in submission 8n2wrv.
The first two bits are x and y. No prior complement theorem is required.
Checked with Lean 4.19.0 and Std.
-/

namespace Steiner835

def Word : Nat → Type
  | 0 => Unit
  | n+1 => Bool × Word n

abbrev Vec (n : Nat) := Word n → Int

def wt : (n : Nat) → Word n → Int
  | 0, _ => 0
  | n+1, (b,w) => wt n w + if b then 1 else 0

def level (n : Nat) (r : Int) : Vec n := fun w => if wt n w = r then 1 else 0

def On (n : Nat) (f : Vec n) (r : Int) : Prop :=
  ∀ w, wt n w ≠ r → f w = 0

def part {n : Nat} (f : Vec (n+1)) (b : Bool) : Vec n := fun w => f (b,w)

def dot : (n : Nat) → Vec n → Vec n → Int
  | 0, f, g => f () * g ()
  | n+1, f, g => dot n (part f false) (part g false) +
                   dot n (part f true) (part g true)

-- Sum over extensions by one point, and over deletions of one point.
def dn : (n : Nat) → Vec n → Vec n
  | 0, _, _ => 0
  | n+1, f, (false,w) => dn n (part f false) w + f (true,w)
  | n+1, f, (true,w) => dn n (part f true) w

def up : (n : Nat) → Vec n → Vec n
  | 0, _, _ => 0
  | n+1, f, (false,w) => up n (part f false) w
  | n+1, f, (true,w) => up n (part f true) w + f (false,w)

variable {n : Nat}

theorem pt (f : Vec (n+1)) (b : Bool) : part f b = fun w => f (b,w) := rfl

theorem symmDot (n : Nat) (f g : Vec n) : dot n f g = dot n g f := by
  induction n with
  | zero => exact Int.mul_comm _ _
  | succ n ih => rw [dot, dot, ih (part f false), ih (part f true)]

theorem addDot (n : Nat) (f g h : Vec n) :
    dot n (fun w => f w + g w) h = dot n f h + dot n g h := by
  induction n with
  | zero => exact Int.add_mul _ _ _
  | succ n ih =>
    simp only [dot, pt, ih]
    omega

theorem subDot (n : Nat) (f g h : Vec n) :
    dot n (fun w => f w - g w) h = dot n f h - dot n g h := by
  have he : (fun w => f w - g w + g w) = f := by funext w; omega
  have h1 := addDot n (fun w => f w - g w) g h
  rw [he] at h1
  omega

theorem dotAdd (n : Nat) (f g h : Vec n) :
    dot n f (fun w => g w + h w) = dot n f g + dot n f h := by
  rw [symmDot, addDot, symmDot n g, symmDot n h]

theorem dotSub (n : Nat) (f g h : Vec n) :
    dot n f (fun w => g w - h w) = dot n f g - dot n f h := by
  rw [symmDot, subDot, symmDot n g, symmDot n h]

theorem dotMul (n : Nat) (f g : Vec n) (a : Int) :
    dot n f (fun w => a * g w) = a * dot n f g := by
  induction n with
  | zero => simp [dot, Int.mul_left_comm a]
  | succ n ih => simp only [dot, pt, ih, Int.mul_add]

theorem dotZero (n : Nat) (f : Vec n) : dot n f (fun _ => 0) = 0 := by
  induction n with
  | zero => simp [dot]
  | succ n ih => simp [dot, pt, ih]

theorem posDot (n : Nat) (f : Vec n) :
    0 ≤ dot n f f ∧ (dot n f f = 0 → ∀ w, f w = 0) := by
  induction n with
  | zero =>
    simp only [dot]
    exact ⟨by
      by_cases hp : 0 ≤ f ()
      · exact Int.mul_nonneg hp hp
      · have ht := Int.mul_nonneg (show 0 ≤ -f () by omega) (show 0 ≤ -f () by omega)
        simpa [Int.neg_mul, Int.mul_neg] using ht, fun h _ => (Int.mul_eq_zero.mp h).elim id id⟩
  | succ n ih =>
    obtain ⟨a,b⟩ := ih (part f false)
    obtain ⟨c,d⟩ := ih (part f true)
    rw [dot]
    refine ⟨by omega, ?_⟩
    intro h w
    obtain ⟨flag,w⟩ := w
    cases flag
    · exact b (by omega) w
    · exact d (by omega) w

theorem up0 (f : Vec (n+1)) :
    part (up (n+1) f) false = up n (part f false) := by funext; rfl
theorem up1 (f : Vec (n+1)) :
    part (up (n+1) f) true = fun w => up n (part f true) w + part f false w := by funext; rfl
theorem dn0 (f : Vec (n+1)) :
    part (dn (n+1) f) false = fun w => dn n (part f false) w + part f true w := by funext; rfl
theorem dn1 (f : Vec (n+1)) :
    part (dn (n+1) f) true = dn n (part f true) := by funext; rfl

theorem adj (n : Nat) (f g : Vec n) :
    dot n (up n f) g = dot n f (dn n g) := by
  induction n with
  | zero => simp [dot, up, dn]
  | succ n ih =>
    simp only [dot, up0, up1, dn0, dn1, addDot, dotAdd, ih]
    omega

theorem energy (n : Nat) (r : Int) (f : Vec n) (h : On n f r) :
    dot n (up n f) (up n f) - dot n (dn n f) (dn n f) =
    ((n : Int) - 2*r) * dot n f f := by
  induction n generalizing r with
  | zero =>
    by_cases hr : r = 0
    · simp [dot, up, dn, hr]
    · simp [dot, up, dn, h () (by simp [wt]; omega)]
  | succ n ih =>
    have h0 := ih r (part f false) (fun w hw => h (false,w) (by simp [wt,hw]))
    have h1 := ih (r-1) (part f true) (fun w hw => h (true,w) (by simp [wt]; omega))
    have cross := adj n (part f true) (part f false)
    have c0 := symmDot n (part f false) (up n (part f true))
    have c1 := symmDot n (dn n (part f false)) (part f true)
    simp only [dot, up0, up1, dn0, dn1, addDot, dotAdd, Int.ofNat_succ,
               Int.mul_add, Int.mul_sub, Int.sub_mul, Int.add_mul,
               Int.mul_one, Int.one_mul] at h0 h1 cross c0 c1 ⊢
    omega

theorem downLevel (n : Nat) (r : Int) :
    dn n (level n r) = fun w => ((n : Int) - r + 1) * level n (r-1) w := by
  induction n generalizing r with
  | zero =>
    funext w
    simp [dn, level, wt]
    split <;> simp_all <;> omega
  | succ n ih =>
    have lo : part (level (n+1) r) false = level n r := by funext w; simp [part, level, wt]
    have hi : part (level (n+1) r) true = level n (r-1) := by
      funext w; simp [part, level, wt, show wt n w + 1 = r ↔ wt n w = r-1 by omega]
    funext w
    obtain ⟨b,w⟩ := w
    cases b <;> simp only [dn, lo, hi, ih, level, wt, Int.ofNat_succ] <;>
      simp <;> split <;> split <;> simp_all <;> omega

theorem upLevel (n : Nat) (r : Int) :
    up n (level n r) = fun w => (r+1) * level n (r+1) w := by
  induction n generalizing r with
  | zero =>
    funext w
    simp [up, level, wt]
    split <;> simp_all <;> omega
  | succ n ih =>
    have lo : part (level (n+1) r) false = level n r := by funext w; simp [part, level, wt]
    have hi : part (level (n+1) r) true = level n (r-1) := by
      funext w; simp [part, level, wt, show wt n w + 1 = r ↔ wt n w = r-1 by omega]
    funext w
    obtain ⟨b,w⟩ := w
    cases b <;> simp only [up, lo, hi, ih, level, wt] <;>
      simp <;> split <;> simp_all <;> omega

theorem lin (n : Nat) (a : Int) (f g : Vec n) :
    dn n (fun w => a * f w - g w) = (fun w => a * dn n f w - dn n g w) ∧
    up n (fun w => a * f w - g w) = (fun w => a * up n f w - up n g w) := by
  induction n with
  | zero => constructor <;> funext w <;> simp [dn, up]
  | succ n ih =>
    constructor <;> funext w <;> obtain ⟨b,w⟩ := w <;> cases b <;>
      simp only [dn, up, pt, (ih _ _).1, (ih _ _).2, Int.mul_add] <;> omega

-- A system is represented by its block vector and the Steiner equations.
structure System (n : Nat) (k : Int) where
  blocks : Vec n
  layer : On n blocks k
  covers : dn n blocks = level n (k-1)

theorem upper (k : Int) (a : System n k) (size : (n : Int) = 2*k) :
    up n a.blocks = level n (k+1) := by
  let g : Vec n := fun w => (k+1) * a.blocks w - level n k w
  have supp : On n g k := by
    intro w hw
    simp [g, a.layer w hw, level, hw]
  have zero : dn n g = fun _ => 0 := by
    unfold g
    rw [(lin n _ _ _).1, a.covers, downLevel, show (n : Int) - k + 1 = k + 1 by omega]
    funext w; simp
  have norm := energy n k g supp
  rw [zero, dotZero, size, Int.sub_self, Int.zero_mul] at norm
  have hu := (posDot n (up n g)).2 (by omega)
  unfold g at hu
  rw [(lin n _ _ _).2, upLevel] at hu
  funext w
  apply Int.eq_of_mul_eq_mul_left (show k+1 ≠ 0 by omega)
  specialize hu w
  simpa only [Int.sub_eq_zero] using hu

variable {k : Int}

theorem dnAdd (m : Nat) (f g : Vec m) :
    dn m (fun w => f w + g w) = fun w => dn m f w + dn m g w := by
  induction m with
  | zero => funext w; simp [dn]
  | succ m ih =>
    funext w; obtain ⟨b,w⟩ := w
    cases b <;> simp only [dn, pt, ih] <;> omega

theorem upAdd (m : Nat) (f g : Vec m) :
    up m (fun w => f w + g w) = fun w => up m f w + up m g w := by
  induction m with
  | zero => funext w; simp [up]
  | succ m ih =>
    funext w; obtain ⟨b,w⟩ := w
    cases b <;> simp only [up, pt, ih] <;> omega

abbrev Design (n : Nat) (k : Int) := System (n+2) k

def neither (a : Design n k) : Vec n := part (part a.blocks false) false
def both (a : Design n k) : Vec n := part (part a.blocks true) true
def mixed (a : Design n k) : Vec n :=
  fun w => a.blocks (false,true,w) + a.blocks (true,false,w)

def swap (f : Vec (n+2)) : Vec (n+2) :=
  fun w => f (w.2.1, w.1, w.2.2)

-- The four incidence equations at the two distinguished points.
theorem slices (a : Design n k) (sz : (n : Int) = 2*k-2) :
    mixed a = (fun w => level n (k-1) w - up n (both a) w) ∧
    mixed a = (fun w => level n (k-1) w - dn n (neither a) w) ∧
    dn n (mixed a) = (fun w => 2 * level n (k-2) w - 2 * both a w) ∧
    up n (mixed a) = (fun w => 2 * level n k w - 2 * neither a w) := by
  have high := upper k a (by omega)
  have low := a.covers
  refine ⟨?_, ?_, ?_, ?_⟩
  · funext w
    have hh := congrFun high (true,true,w)
    simp only [up, level, wt, ↓reduceIte, pt,
      show wt n w + 1 + 1 = k + 1 ↔ wt n w = k - 1 by omega] at hh
    simp only [mixed, both, pt, level]
    omega
  · funext w
    have hh := congrFun low (false,false,w)
    simp [dn, level, wt, pt] at hh
    simp only [mixed, neither, pt, level]
    omega
  · funext w
    have h := congrFun low (true,false,w)
    have j := congrFun low (false,true,w)
    simp [dn, level, wt, pt,
      show wt n w + 1 = k - 1 ↔ wt n w = k - 2 by omega] at h j
    unfold mixed
    simp only [dnAdd, both, pt, level]
    omega
  · funext w
    have h := congrFun high (true,false,w)
    have j := congrFun high (false,true,w)
    simp [up, level, wt, pt] at h j
    unfold mixed
    simp only [upAdd, neither, pt, level]
    omega

def card (a : Design n k) := dot (n+2) (level (n+2) k) a.blocks
def t (a : Design n k) := dot n (level n (k-2)) (both a)
def u (a : Design n k) := dot n (level n k) (neither a)
def m (a : Design n k) := dot n (level n (k-1)) (mixed a)

theorem splitCard (a : Design n k) : card a = u a + m a + t a := by
  have L (p : Nat) (r : Int) :
      part (level (p+1) r) false = level p r := by funext w; simp [part, level, wt]
  have H (p : Nat) (r : Int) :
      part (level (p+1) r) true = level p (r-1) := by
    funext w; simp [part, level, wt, show wt p w + 1 = r ↔ wt p w = r-1 by omega]
  unfold card u m t mixed
  simp only [dot, L, H, show k-1-1 = k-2 by omega, u, t, m, mixed,
             both, neither, dotAdd, pt]
  omega

theorem counts (a : Design n k) (sz : (n : Int) = 2*k-2) :
    m a + k * t a = dot n (level n (k-1)) (level n (k-1)) ∧
    m a + k * u a = dot n (level n (k-1)) (level n (k-1)) ∧
    (k-1) * m a + 2 * t a = 2 * dot n (level n (k-2)) (level n (k-2)) ∧
    (k-1) * dot n (level n (k-1)) (level n (k-1)) =
    k * dot n (level n (k-2)) (level n (k-2)) := by
  obtain ⟨ha,hb,hc,_⟩ := slices a sz
  have mid : dn n (level n (k-1)) = fun w => k * level n (k-2) w := by
    rw [downLevel, show (n : Int) - (k-1) + 1 = k by omega, show k-1-1 = k-2 by omega]
  have short : up n (level n (k-2)) = fun w => (k-1) * level n (k-1) w := by
    rw [upLevel, show k-2+1 = k-1 by omega]
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold m t
    rw [ha, dotSub, symmDot n _ (up _ _), adj, mid, dotMul, symmDot n (both a)]
    omega
  · unfold m u
    rw [hb, dotSub, ← adj, upLevel, show k-1+1 = k by omega,
        symmDot n _ (neither a), dotMul, symmDot n (neither a)]
    omega
  · have eq := adj n (level n (k-2)) (mixed a)
    rw [short, hc, symmDot n _ (mixed a), dotMul, symmDot n (mixed a),
        dotSub, dotMul, dotMul] at eq
    unfold m t
    omega
  · have eq := adj n (level n (k-2)) (level n (k-1))
    rw [short, mid, symmDot n _ (level n (k-1)), dotMul, dotMul] at eq
    exact eq

theorem twice (z : Int) : 2 * z = z + z := by omega

theorem margins (a : Design n k) (sz : (n : Int) = 2*k-2) (hk : k > 2) :
    u a = t a ∧ (k-1) * m a = 2 * (k * t a) ∧
    (k+1) * (k * t a) = (k-1) * dot n (level n (k-1)) (level n (k-1)) := by
  obtain ⟨p,q,r,s⟩ := counts a sz
  have v := congrArg (fun z => (k-1) * z) p
  have w := congrArg (fun z => k * z) r
  have h : (k-1) * m a = 2 * (k * t a) := by
    apply Int.eq_of_mul_eq_mul_left (show k-2 ≠ 0 by omega)
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.one_mul, Int.mul_one,
               twice] at v w s ⊢
    omega
  refine ⟨Int.eq_of_mul_eq_mul_left (show k ≠ 0 by omega) (by omega), h, ?_⟩
  simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.one_mul] at v h ⊢
  omega

def common (a b : Design n k) := dot (n+2) a.blocks b.blocks
def transposed (a b : Design n k) := dot (n+2) a.blocks (swap b.blocks)
def through (a b : Design n k) := dot n (both a) (both b)
def avoiding (a b : Design n k) := dot n (neither a) (neither b)

theorem splitCommon (a b : Design n k) :
    common a b + transposed a b =
    2 * avoiding a b + 2 * through a b + dot n (mixed a) (mixed b) := by
  unfold common transposed avoiding through mixed
  simp only [dot, pt, swap, both, neither, addDot, dotAdd]
  omega

theorem middle (a b : Design n k) (sz : (n : Int) = 2*k-2) :
    dot n (mixed a) (mixed b) = m b - 2 * t a + 2 * through a b ∧
    dot n (mixed a) (mixed b) = m b - 2 * u a + 2 * avoiding a b := by
  obtain ⟨ha,hb,_,_⟩ := slices a sz
  obtain ⟨_,_,hd,hu⟩ := slices b sz
  constructor
  · rw [ha, subDot, adj, hd, dotSub, dotMul, dotMul, symmDot n (both a) (level _ _)]
    unfold m t through
    omega
  · rw [hb, subDot, symmDot n _ (mixed b), symmDot n (dn _ _) (mixed b),
        ← adj, symmDot n _ (neither a), hu, dotSub, dotMul, dotMul,
        symmDot n (neither a) (level _ _), symmDot n (mixed b) (level _ _)]
    unfold m u avoiding
    omega

/-- Equation (1) with x and y the first two bits. The hypothesis on n
says there are 2k points in all. The dot products count common blocks
for the usual zero-one vectors. -/
theorem transposition_exact (a b : Design n k) (sz : (n : Int) = 2*k-2)
    (hk : k > 2) :
    (common a b + transposed a b - 6 * through a b) * (2*k-1) = card a := by
  obtain ⟨ua,ha,ca⟩ := margins a sz hk
  obtain ⟨_,_,cb⟩ := margins b sz hk
  have tEq : t a = t b := Int.eq_of_mul_eq_mul_left (show k ≠ 0 by omega)
    (Int.eq_of_mul_eq_mul_left (show k+1 ≠ 0 by omega) (ca.trans cb.symm))
  have mEq : m a = m b := by
    have ax := (counts a sz).1
    have bx := (counts b sz).1
    rw [tEq] at ax
    omega
  have const : card a = (m a - 2*t a) * (2*k-1) := by
    rw [splitCard, ua, Int.mul_comm]
    simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, twice, Int.add_mul, Int.mul_add] at ha ⊢
    omega
  obtain ⟨p,q⟩ := middle a b sz
  rw [splitCommon, const]
  congr 1
  omega

theorem transposition_identity (a b : Design n k) (sz : (n : Int) = 2*k-2)
    (hk : k > 2) :
    common a b + transposed a b = card a / (2*k-1) + 6 * through a b := by
  rw [← transposition_exact a b sz hk, Int.mul_ediv_cancel _ (by omega)]
  omega

#print axioms transposition_exact
#print axioms transposition_identity
-- A bilinear descent for integer vectors with zero extension and deletion sums.
def Null (n : Nat) (f : Vec n) : Prop :=
  dn n f = (fun _ => 0) ∧ up n f = (fun _ => 0)

def plus (f : Vec (n+2)) : Vec n := fun w => f (false,true,w) + f (true,false,w)
def delta (f : Vec (n+2)) : Vec n := fun w => f (false,true,w) - f (true,false,w)
def hi (f : Vec (n+2)) : Vec n := fun w => f (true,true,w)
def lo (f : Vec (n+2)) : Vec n := fun w => f (false,false,w)

theorem subOp (n : Nat) (f g : Vec n) :
    dn n (fun w => f w - g w) = (fun w => dn n f w - dn n g w) ∧
    up n (fun w => f w - g w) = (fun w => up n f w - up n g w) := by
  simpa only [Int.one_mul] using lin n 1 f g

theorem descend (f : Vec (n+2)) (h : Null (n+2) f) :
    Null n (delta f) ∧
    plus f = (fun w => 0 - up n (hi f) w) ∧
    plus f = (fun w => 0 - dn n (lo f) w) ∧
    dn n (plus f) = (fun w => 0 - (hi f w + hi f w)) ∧
    up n (plus f) = (fun w => 0 - (lo f w + lo f w)) := by
  have E (w : Word n) :
      dn n (fun z => f (false,true,z)) w + hi f w = 0 ∧
      dn n (fun z => f (true,false,z)) w + hi f w = 0 ∧
      up n (fun z => f (false,true,z)) w + lo f w = 0 ∧
      up n (fun z => f (true,false,z)) w + lo f w = 0 := by
    refine ⟨?_,?_,?_,?_⟩
    · exact congrFun h.1 (false,true,w)
    · exact congrFun h.1 (true,false,w)
    · exact congrFun h.2 (false,true,w)
    · exact congrFun h.2 (true,false,w)
  refine ⟨⟨?_,?_⟩,?_,?_,?_,?_⟩
  · unfold delta
    rw [(subOp _ _ _).1]
    funext w
    have := E w
    omega
  · unfold delta
    rw [(subOp _ _ _).2]
    funext w
    have := E w
    omega
  · funext w
    have e := congrFun h.2 (true,true,w)
    simp only [up,pt] at e
    unfold plus hi
    omega
  · funext w
    have e := congrFun h.1 (false,false,w)
    simp only [dn,pt] at e
    unfold plus lo
    omega
  · unfold plus
    rw [dnAdd]
    funext w
    have := E w
    omega
  · unfold plus
    rw [upAdd]
    funext w
    have := E w
    omega

theorem descent_identity (f g : Vec (n+2)) (hf : Null (n+2) f) (hg : Null (n+2) g) :
    dot n (delta f) (delta g) = 2 * dot (n+2) f g - 6 * dot n (hi f) (hi g) := by
  obtain ⟨_,u,v,_,_⟩ := descend f hf
  obtain ⟨_,_,_,x,y⟩ := descend g hg
  have a : dot n (plus f) (plus g) = 2 * dot n (hi f) (hi g) := by
    rw [u, subDot, symmDot n _ (plus g), dotZero, adj, x, dotSub, dotZero, dotAdd]
    omega
  have b : dot n (plus f) (plus g) = 2 * dot n (lo f) (lo g) := by
    rw [v, subDot, symmDot n _ (plus g), dotZero, symmDot n (dn _ _) (plus g),
        ← adj, symmDot n _ (lo f), y, dotSub, dotZero, dotAdd]
    omega
  unfold plus hi lo at *
  unfold delta
  simp only [dot, pt, addDot, dotAdd, subDot, dotSub] at a b ⊢
  omega

theorem orthogonal (n : Nat) (f g : Vec n) (hf : Null n f) (hg : Null n g)
    (h : dot n f f % 3 = 0) : dot n f g % 3 = 0 := by
  match n with
  | 0 =>
    simp only [dot] at h ⊢
    rw [Int.mul_emod] at h ⊢
    have e : f () % 3 = 0 := by
      have t : f () % 3 = 0 ∨ f () % 3 = 1 ∨ f () % 3 = 2 := by omega
      rcases t with ht|ht|ht <;> simp [ht] at h ⊢
    simp [e]
  | 1 =>
    have u := congrFun hf.1 (false,())
    have v := congrFun hf.2 (true,())
    simp [up,dn] at u v
    simp [dot,pt,u,v]
  | n+2 =>
    have a := descent_identity f f hf hf
    have b := descent_identity f g hf hg
    have j := orthogonal n (delta f) (delta g) (descend f hf).1 (descend g hg).1
      (by omega)
    omega

-- Three successive extensions count each unordered triple six times.
theorem third (n : Nat) (f : Vec n) (w : Word n) :
    dn n (dn n (dn n f)) w % 3 = 0 := by
  induction n with
  | zero => simp [dn]
  | succ n ih =>
    obtain ⟨b,w⟩ := w
    cases b
    · change part (dn (n+1) (dn (n+1) (dn (n+1) f))) false w % 3 = 0
      simp only [dn0, dn1, dnAdd]
      have h := ih (part f false) w
      omega
    · exact ih (part f true) w

theorem hasWeight (n : Nat) (r : Int) (hr : 0 ≤ r) (hrn : r ≤ (n : Int)) :
    ∃ w, wt n w = r := by
  induction n generalizing r with
  | zero => exact ⟨(), by simp [wt]; omega⟩
  | succ n ih =>
    by_cases h : r = 0
    · obtain ⟨w,hw⟩ := ih 0 (by omega) (by omega)
      exact ⟨(false,w), by simp [wt,h,hw]⟩
    · obtain ⟨w,hw⟩ := ih (r-1) (by omega) (by omega)
      exact ⟨(true,w), by simp [wt,hw]⟩

theorem dnScale (n : Nat) (f : Vec n) (a : Int) :
    dn n (fun w => a * f w) = fun w => a * dn n f w := by
  induction n with
  | zero => funext w; simp [dn]
  | succ n ih =>
    funext w
    obtain ⟨b,w⟩ := w
    cases b <;> simp only [dn, pt, ih, Int.mul_add]

theorem modThree (a : System n k) (sz : (n : Int) = 2*k) (hk : k > 2) :
    (k+1) % 3 ≠ 0 := by
  obtain ⟨w,hw⟩ := hasWeight n (k-3) (by omega) (by omega)
  have e := third n a.blocks w
  rw [a.covers, downLevel, dnScale, downLevel] at e
  have hw' : wt n w = k - 1 - 1 - 1 := by omega
  simp only [level, hw', ↓reduceIte, Int.mul_one] at e
  rw [Int.mul_emod] at e
  intro h
  have p : ((n : Int) - (k-1) + 1) % 3 = 1 := by omega
  have q : ((n : Int) - (k-1-1) + 1) % 3 = 2 := by omega
  rw [p,q] at e
  omega

def size (a : System n k) := dot n (level n k) a.blocks
def mass (n : Nat) (k : Int) := dot n (level n k) (level n k)

theorem sizes (a : System n k) :
    k * size a = mass n (k-1) := by
  have e := adj n (level n (k-1)) a.blocks
  rw [a.covers, upLevel, show k-1+1 = k by omega, symmDot n _ a.blocks, dotMul,
      symmDot n a.blocks] at e
  exact e

theorem blocksFormula (a : System n k) (sz : (n : Int) = 2*k) (hk : k > 2) :
    (k+1) * size a = mass n k := by
  have e := adj n (level n (k-1)) (level n k)
  rw [upLevel, downLevel, show k-1+1 = k by omega,
      show (n : Int)-k+1 = k+1 by omega, symmDot n _ (level n k), dotMul, dotMul] at e
  change k * mass n k = (k+1) * mass n (k-1) at e
  rw [← sizes a, Int.mul_left_comm (k+1)] at e
  exact Int.eq_of_mul_eq_mul_left (by omega) e.symm

-- Pascal recurrence, with zero outside the layer range.
def binom : Nat → Int → Int
  | 0, r => if r = 0 then 1 else 0
  | n+1, r => binom n r + binom n (r-1)

theorem massBinom (n : Nat) (r : Int) : mass n r = binom n r := by
  induction n generalizing r with
  | zero =>
    by_cases h : r = 0 <;> simp [mass, dot, level, wt, binom, h, Ne.symm]
  | succ n ih =>
    have L : part (level (n+1) r) false = level n r := by funext w; simp [part,level,wt]
    have H : part (level (n+1) r) true = level n (r-1) := by
      funext w; simp [part,level,wt, show wt n w + 1 = r ↔ wt n w = r-1 by omega]
    rw [binom, ← ih, ← ih]
    unfold mass
    rw [dot, L, H]

def Binary (a : System n k) : Prop := ∀ w, a.blocks w = 0 ∨ a.blocks w = 1

def Disjoint (a b : System n k) : Prop := ∀ w, a.blocks w = 0 ∨ b.blocks w = 0

theorem pointwise (n : Nat) (f g h : Vec n) (e : ∀ w, f w * h w = g w * h w) :
    dot n f h = dot n g h := by
  induction n with
  | zero => exact e ()
  | succ n ih =>
    rw [dot, dot, ih (part f false) (part g false) (part h false) (fun w => e (false,w)),
        ih (part f true) (part g true) (part h true) (fun w => e (true,w))]

theorem self (a : System n k) (ha : Binary a) : dot n a.blocks a.blocks = size a := by
  apply pointwise
  intro w
  rcases ha w with h|h
  · simp [h]
  · have t : wt n w = k := by
      apply Classical.byContradiction
      intro ht
      have := a.layer w ht
      omega
    simp [h, level, t]

theorem separate (a b : System n k) (h : Disjoint a b) : dot n a.blocks b.blocks = 0 := by
  rw [← dotZero n b.blocks, symmDot n b.blocks (fun _ => 0)]
  apply pointwise
  intro w
  rcases h w with h|h <;> simp [h]

theorem nullDiff (a b : System n k) (sz : (n : Int) = 2*k) :
    Null n (fun w => a.blocks w - b.blocks w) := by
  constructor
  · rw [(subOp _ _ _).1, a.covers, b.covers]
    funext w; simp
  · rw [(subOp _ _ _).2, upper k a sz, upper k b sz]
    funext w; simp

/-- Three disjoint Steiner systems imply that the Catalan number is divisible
by three. Here n is the total number of points. -/
theorem ternary (a b c : System n k) (sz : (n : Int) = 2*k) (hk : k > 2)
    (ha : Binary a) (hb : Binary b) (hc : Binary c)
    (hab : Disjoint a b) (hac : Disjoint a c) (hbc : Disjoint b c) :
    (binom n k / (k+1)) % 3 = 0 := by
  have ab := separate a b hab
  have ac := separate a c hac
  have bc := separate b c hbc
  have ba : dot n b.blocks a.blocks = 0 := by rw [symmDot, ab]
  have ca : dot n c.blocks a.blocks = 0 := by rw [symmDot, ac]
  have cb : dot n c.blocks b.blocks = 0 := by rw [symmDot, bc]
  have sb : size b = size a :=
    Int.eq_of_mul_eq_mul_left (show k ≠ 0 by omega) ((sizes b).trans (sizes a).symm)
  have sc : size c = size a :=
    Int.eq_of_mul_eq_mul_left (show k ≠ 0 by omega) ((sizes c).trans (sizes a).symm)
  let f : Vec n := fun w => (a.blocks w - c.blocks w) + (b.blocks w - c.blocks w)
  let g : Vec n := fun w => (k+1) * a.blocks w - level n k w
  have u := nullDiff a c sz
  have v := nullDiff b c sz
  have hf : Null n f := by
    unfold f
    constructor
    · rw [dnAdd, u.1, v.1]; funext w; simp
    · rw [upAdd, u.2, v.2]; funext w; simp
  have hg : Null n g := by
    unfold g
    constructor
    · rw [(lin n _ _ _).1, a.covers, downLevel, show (n : Int)-k+1 = k+1 by omega]
      funext w; simp
    · rw [(lin n _ _ _).2, upper k a sz, upLevel]
      funext w; simp
  have hff : dot n f f = 6 * size a := by
    unfold f
    simp only [addDot, dotAdd, subDot, dotSub, self a ha, self b hb, self c hc,
               ab, ac, bc, ba, ca, cb, sb, sc]
    omega
  have hfa : dot n f a.blocks = size a := by
    unfold f
    simp [addDot, subDot, self a ha, ba, ca]
  have hfL : dot n f (level n k) = 0 := by
    rw [symmDot]
    unfold f
    unfold size at sb sc
    rw [dotAdd, dotSub, dotSub, sb, sc]
    omega
  have p := orthogonal n f g hf hg (by omega)
  unfold g at p
  rw [dotSub, dotMul, hfa, hfL, Int.sub_zero, Int.mul_emod] at p
  rw [← massBinom, ← blocksFormula a sz hk, Int.mul_comm (k+1), Int.mul_ediv_cancel _ (by omega)]
  have q := modThree a sz hk
  have h1 : (k + 1) % 3 = 1 ∨ (k + 1) % 3 = 2 := by omega
  rcases h1 with h|h <;> rw [h] at p <;> omega

#print axioms ternary
end Steiner835
