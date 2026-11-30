import Std
namespace CoherentMove
/-- The two controlled XOR layers at one position of a one-hot branch.
The inactive block stays zero, the active block receives the bit. -/
def move (c a b : Bool) : Bool × Bool :=
  let newB := xor b (c && a)
  (xor a (c && newB), newB)
theorem active (a : Bool) : move true a false = (false,a) := by cases a <;> decide
theorem inactive (a : Bool) : move false a false = (a,false) := by cases a <;> decide
theorem undo (c a b : Bool) : let (x,y) := move c a b
                              let oldA := xor x (c && y)
                              (oldA, xor y (c && oldA)) = (a,b) := by
  cases c <;> cases a <;> cases b <;> decide
#print axioms active
#print axioms inactive
#print axioms undo
end CoherentMove
