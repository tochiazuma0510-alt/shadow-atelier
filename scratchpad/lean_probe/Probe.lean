-- probe: what does plain Lean 4 core provide for Fin n arithmetic (n variable)?
variable (n : Nat) [NeZero n]

#check (inferInstance : Add (Fin n))
#check (inferInstance : Sub (Fin n))
#check (inferInstance : Neg (Fin n))
#check (inferInstance : OfNat (Fin n) 0)
#check (inferInstance : OfNat (Fin n) 1)

example (a b : Fin n) : Fin n := a + b
example (a b : Fin n) : Fin n := a - b
example (a : Fin n) : Fin n := -a

-- decidable equality on Fin n should hold generically
example (a b : Fin n) : Decidable (a = b) := inferInstance
