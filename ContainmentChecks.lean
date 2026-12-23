import Init
namespace ContainmentChecks

def P (a b c m s : Int) : Int :=
  a*(1+s)*(1+s) + b*(1-s)*(1-s) + m*c*(1-s*s)

theorem firstTest : P (-1) 7 11 22 1 = -4 := by decide
theorem secondTest : P 8 (-2) 12 26 (-1) = -8 := by decide
theorem thirdTest : P 9 9 (-1) 20 0 = -2 := by decide
theorem positiveAtWitnesses :
    [(-1 : Int), 0, 1].all (fun s => decide (2 ≤ P 1 1 1 2 s)) = true := by decide

def fs : List Int := [-3,-2,-1,1,2,3]

theorem finiteSignedWitnesses :
    (fs.all (fun a => fs.all (fun b => fs.all (fun c =>
      if a < 0 then decide (P a b c 8 1 ≤ -4)
      else if b < 0 then decide (P a b c 8 (-1) ≤ -4)
      else if c < 0 then decide (P a b c 8 0 ≤ -2)
      else true)))) = true := by decide

-- Cayley rotation numerator identity, including negative angle arguments.
theorem finiteCayleyNorm :
    ([-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,9,10] :
      List Int).all (fun z => decide
      ((1-z*z)*(1-z*z)+(2*z)*(2*z) = (1+z*z)*(1+z*z))) = true := by decide

#print axioms firstTest
#print axioms secondTest
#print axioms thirdTest
#print axioms positiveAtWitnesses
#print axioms finiteSignedWitnesses
#print axioms finiteCayleyNorm


-- Arbitrary integer rank increments at the three separating directions.
theorem witnessOne (a b c m : Int) (ha : a < 0) :
    P a b c m 1 ≤ -4 := by
  simp [P]
  omega

theorem witnessTwo (a b c m : Int) (hb : b < 0) :
    P a b c m (-1) ≤ -4 := by
  simp [P]
  omega

theorem witnessThree (a b c n : Int) (hn : 0 ≤ n)
    (ha : a ≤ n-1) (hb : b ≤ n-1) (hc : c < 0) :
    P a b c (2*n) 0 ≤ -2 := by
  have h := Int.mul_le_mul_of_nonneg_left (show c ≤ -1 by omega)
    (show 0 ≤ 2*n by omega)
  simp [P]
  simp at h
  omega

#print axioms witnessOne
#print axioms witnessTwo
#print axioms witnessThree

-- For q > 0 and rational s = p/q, multiply the gap polynomial by q^2.
theorem positiveGap (a b c m p q : Int)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) (hm : 2 ≤ m)
    (lo : -q ≤ p) (hi : p ≤ q) :
    4*(q*q) ≤ a*((q+p)*(q+p)) + b*((q-p)*(q-p)) + m*c*((q+p)*(q-p)) := by
  have h₁ : 0 ≤ q+p := by omega
  have h₂ : 0 ≤ q-p := by omega
  have A := Int.mul_le_mul_of_nonneg_right ha (Int.mul_nonneg h₁ h₁)
  have B := Int.mul_le_mul_of_nonneg_right hb (Int.mul_nonneg h₂ h₂)
  have M := Int.mul_le_mul_of_nonneg_left hc (show 0 ≤ m by omega)
  have C := Int.mul_le_mul_of_nonneg_right (show 2 ≤ m*c by omega)
    (Int.mul_nonneg h₁ h₂)
  have eq : (q+p)*(q+p)+(q-p)*(q-p)+2*((q+p)*(q-p)) = 4*(q*q) := by
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub, Int.mul_comm p q]
    omega
  simp only [Int.one_mul] at A B
  omega

#print axioms positiveGap
end ContainmentChecks
