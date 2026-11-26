import Init

namespace CramerBlockDivision

/-- The outer list descends in b. Within a layer the powers of e and j ascend. -/
abbrev Polynomial := List (List (List Int))

def digitBits : Nat := 1280
def jStride : Nat := 32

def packDigits (bits : Nat) (coeffs : List Int) : Int :=
  coeffs.foldr (fun x acc => x + acc.shiftLeft bits) 0

def packLayer (layer : List (List Int)) : Int :=
  packDigits (digitBits * jStride) (layer.map (packDigits digitBits))

def subtractMultiple (q : Int) : List Int → List Int → List Int
  | [], rest => rest
  | _ :: _, [] => []
  | d :: ds, n :: ns => (n - q*d) :: subtractMultiple q ds ns

/-- Long division in b. Each leading division must be exact. Check every
    remaining coefficient when the expected quotient degree is exhausted. -/
def divideSteps (lead : Int) (lower : List Int) : Nat → List Int → Option (List Int)
  | 0, rest => if rest.all (fun x => decide (x = 0)) then some [] else none
  | _+1, [] => none
  | fuel+1, n :: ns => do
    let q := n / lead
    if q*lead ≠ n then none else
      let qs ← divideSteps lead lower fuel (subtractMultiple q lower ns)
      return q :: qs

def divide (d n : Polynomial) : Option (List Int) := do
  let lead :: lower := d.map packLayer | none
  if lead = 0 ∨ n.length < d.length then none else
    divideSteps lead lower (n.length + 1 - d.length) (n.map packLayer)

def absSum (p : Polynomial) : Nat :=
  p.foldl (fun t layer => layer.foldl (fun s row => row.foldl (fun x c => x+c.natAbs) s) t) 0

def maxAbs (p : Polynomial) : Nat :=
  p.foldl (fun t layer => layer.foldl (fun s row => row.foldl (fun x c => max x c.natAbs) s) t) 0

def jLength (p : Polynomial) : Nat :=
  p.foldl (fun t layer => layer.foldl (fun s (row : List Int) => max s row.length) t) 0

def eLength (p : Polynomial) : Nat :=
  p.foldl (fun t layer => max t layer.length) 0

/-- Split signed radix digits, rejecting any residual outside the requested shape. -/
def splitDigits (bits : Nat) (bias : Int) : Nat → Int → Option (List Int)
  | 0, x => if x = 0 then some [] else none
  | fuel+1, x => do
    let next := (x + bias).shiftRight bits
    let tail ← splitDigits bits bias fuel next
    return (x - next.shiftLeft bits) :: tail

def trimRight {α : Type} [DecidableEq α] (zero : α) (row : List α) : List α :=
  (row.reverse.dropWhile (fun c => decide (c = zero))).reverse

def unpackLayer (es js : Nat) (x : Int) : Option (List (List Int)) := do
  let rowBits := digitBits * jStride
  let rows ← splitDigits rowBits ((1 : Int).shiftLeft (rowBits-1)) es x
  let coeffs ← rows.mapM (fun row => do
    let cs ← splitDigits digitBits ((1 : Int).shiftLeft (digitBits-1)) js row
    return trimRight 0 cs)
  return trimRight [] coeffs

/-- Return all the actual b,e,j coefficients. Derive the degree limits from
    the operands, using additivity of the degree in each indeterminate. -/
def recover (d n : Polynomial) : Option Polynomial := do
  let packed ← divide d n
  let es := eLength n + 1 - eLength d
  let js := jLength n + 1 - jLength d
  packed.mapM (unpackLayer es js)

/-- These bounds make equality of packed residuals imply equality of every
    integer coefficient. The magnitude bound is on the difference D*Q-N. -/
def faithful (d n q : Polynomial) : Bool :=
  jLength d + jLength q ≤ jStride + 1 && jLength n ≤ jStride &&
    maxAbs d * absSum q + maxAbs n < (1 <<< digitBits)

end CramerBlockDivision

namespace CramerBlockDivision

/-- A zero signed radix expansion with bounded digits has only zero coefficients. -/
theorem coeffs_eq_zero_of_packDigits_eq_zero (bits : Nat) (cs : List Int)
    (bound : ∀ c ∈ cs, c.natAbs < 2^bits) (zero : packDigits bits cs = 0) :
    ∀ c ∈ cs, c = 0 := by
  induction cs with
  | nil => simp
  | cons a t ih =>
    let B := 2^bits
    have hmul : a + packDigits bits t * (B : Int) = 0 := by
      change a + (packDigits bits t <<< bits) = 0 at zero
      simpa [Int.shiftLeft_eq', B] using zero
    have div : (B : Int) ∣ a := by
      refine ⟨-packDigits bits t, ?_⟩
      rw [Int.mul_neg, Int.mul_comm]
      omega
    have ha : a = 0 := by
      by_cases h : a = 0
      · exact h
      have pos := Int.natAbs_pos.mpr h
      have d : B ∣ a.natAbs := by
        simpa using (Int.natAbs_dvd_natAbs).mpr div
      have le := Nat.le_of_dvd pos d
      exact False.elim ((Nat.not_lt_of_ge le) (bound a (by simp)))
    have pb : 0 < B := Nat.pow_pos (by decide)
    have bn : (B : Int) ≠ 0 := by omega
    have tailzero : packDigits bits t = 0 := by
      rw [ha, Int.zero_add, Int.mul_eq_zero] at hmul
      exact hmul.resolve_right bn
    have tz := ih (fun c hc => bound c (by simp [hc])) tailzero
    intro c hc
    rcases List.mem_cons.mp hc with rfl | ht
    · exact ha
    · exact tz c ht

theorem packDigits_natAbs_lt (bits : Nat) (cs : List Int)
    (bounds : ∀ c ∈ cs, c.natAbs < 2^bits) :
    (packDigits bits cs).natAbs < (2^bits)^cs.length := by
  induction cs with
  | nil => simp [packDigits]
  | cons a t ih =>
    let B := 2^bits
    have ha : a.natAbs < B := bounds a (by simp)
    have ht : (packDigits bits t).natAbs + 1 ≤ B^t.length :=
      ih (fun c hc => bounds c (by simp [hc]))
    have step := Nat.mul_le_mul_right B ht
    rw [Nat.add_mul, Nat.one_mul] at step
    have hsum := Int.natAbs_add_le a (packDigits bits t * (B : Int))
    rw [Int.natAbs_mul, Int.natAbs_natCast] at hsum
    change (a + (packDigits bits t <<< bits)).natAbs < B^(t.length+1)
    rw [Int.shiftLeft_eq', Nat.pow_succ]
    change (a + packDigits bits t * (B : Int)).natAbs < B^t.length * B
    omega

/-- With each j row inside its allotted stride, a zero packed layer certifies
    that every coefficient of its formal e,j residual is zero. -/
theorem coeffs_eq_zero_of_packLayer_eq_zero (layer : List (List Int))
    (lengths : ∀ row ∈ layer, row.length ≤ jStride)
    (bounds : ∀ row ∈ layer, ∀ c ∈ row, c.natAbs < 2^digitBits)
    (zero : packLayer layer = 0) : ∀ row ∈ layer, ∀ c ∈ row, c = 0 := by
  have rb : ∀ x ∈ layer.map (packDigits digitBits), x.natAbs < 2^(digitBits * jStride) := by
    intro x hx
    obtain ⟨r, hr, rfl⟩ := List.mem_map.mp hx
    have h := packDigits_natAbs_lt digitBits r (bounds r hr)
    rw [Nat.pow_mul]
    exact Nat.lt_of_lt_of_le h (Nat.pow_le_pow_right (Nat.pow_pos (by decide : 0 < 2)) (lengths r hr))
  intro row hr
  apply coeffs_eq_zero_of_packDigits_eq_zero digitBits row (bounds row hr)
  exact coeffs_eq_zero_of_packDigits_eq_zero (digitBits * jStride) _ rb zero _ (List.mem_map.mpr ⟨row, hr, rfl⟩)

private theorem subtract_length (q : Int) (ds ns : List Int) :
    (subtractMultiple q ds ns).length = ns.length := by
  induction ds generalizing ns with
  | nil => rfl
  | cons d ds ih => cases ns <;> simp [subtractMultiple, ih]

private theorem undo_subtract (q : Int) (ds ns : List Int) :
    subtractMultiple (-q) ds (subtractMultiple q ds ns) = ns := by
  induction ds generalizing ns with
  | nil => rfl
  | cons d ds ih =>
    cases ns with
    | nil => rfl
    | cons n ns =>
      simp only [subtractMultiple, Int.neg_mul, Int.sub_neg, Int.sub_add_cancel, ih]

/-- Schoolbook product of a nonempty divisor and the quotient, both descending
    coefficient lists. Preserve the terminal zero padding for the empty quotient. -/
def packedProduct (lead : Int) (lower : List Int) : List Int → List Int
  | [] => List.replicate lower.length 0
  | q :: qs => (q*lead) :: subtractMultiple (-q) lower (packedProduct lead lower qs)

theorem divideSteps_product (lead : Int) (lower : List Int) (fuel : Nat) (n q : List Int)
    (shape : n.length = fuel + lower.length) (ok : divideSteps lead lower fuel n = some q) :
    packedProduct lead lower q = n := by
  induction fuel generalizing n q with
  | zero =>
    simp only [divideSteps] at ok
    split at ok
    next h =>
      cases ok
      exact (List.eq_replicate_iff.mpr ⟨by simpa using shape, fun x hx => by
        simpa using (List.all_eq_true.mp h) x hx⟩).symm
    next => contradiction
  | succ k ih =>
    cases n with
    | nil => simp [divideSteps] at ok
    | cons a ns =>
      simp only [divideSteps] at ok
      split at ok
      next => contradiction
      next heq =>
        cases hc : divideSteps lead lower k (subtractMultiple (a/lead) lower ns) with
        | none => simp [hc] at ok
        | some qs =>
          simp [hc] at ok
          subst q
          have hlen : (subtractMultiple (a/lead) lower ns).length = k + lower.length := by
            rw [subtract_length]
            simp only [List.length_cons] at shape
            omega
          simp [packedProduct, ih _ _ hlen hc, undo_subtract]
          omega

theorem divide_product {d n : Polynomial} {q : List Int} {lead : Int} {lower : List Int}
    (hd : d.map packLayer = lead :: lower) (ok : divide d n = some q) :
    packedProduct lead lower q = n.map packLayer := by
  simp only [divide, hd] at ok
  split at ok
  next => contradiction
  next h =>
    apply divideSteps_product _ _ _ _ _ _ ok
    have len := congrArg List.length hd
    simp only [List.length_map, List.length_cons] at len
    simp only [List.length_map]
    omega

end CramerBlockDivision
