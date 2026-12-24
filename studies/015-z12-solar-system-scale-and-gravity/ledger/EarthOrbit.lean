/-
Ledger entry z12.earth_orbit (Z12 README 2.1 S3, 4.6).

The fitted EMB path over 1977-1996: the EMB path stays within 7820 km of one ellipse, sweeps area at a rate constant to 0.0000252, with a_E between 1.00001299 and 1.00001383 U and e_E between 0.016711 and 0.016713.
-/

namespace Ledger

-- FIXED BLOCK A (identical in every ledger module)
inductive Cls where
  | math
  | obs
  | law
  | der
  | extrap
  | hypo
  deriving DecidableEq
-- END FIXED BLOCK A

/-- The atoms of entry z12.earth_orbit. -/
structure Vocab where
  /-- Within the family of pairwise power laws q lies in the stated interval and the fit passes the gates. -/
  IndexAsStated : Prop
  /-- Earth's orbit over 1977-1996 is as stated. -/
  OrbitAsStated : Prop

/-- The premises of entry z12.earth_orbit. -/
inductive Field where
  /-- DER[z12.gravity_index] within the family of pairwise power-law attractions q lies between 1.99999896 and 2.00000104 -/
  | der_indexasstated
  /-- MATH the ellipse with the Sun at a focus fitted to the daily path, the areal rate, the yearly extremes, sigma propagated by finite differences and the variants; computed in s12_orbits.py, not derived in Lean -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_indexasstated => .der
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_indexasstated, v => v.IndexAsStated
  | .math_step, v => v.IndexAsStated → v.OrbitAsStated

/-- Over 1977-1996 the EMB path stays within 7820 km of one ellipse, sweeps area at a rate constant to 0.0000252, with a_E between 1.00001299 and 1.00001383 U and e_E between 0.016711 and 0.016713. -/
def Conclusion (v : Vocab) : Prop := v.OrbitAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => p .math_step (p .der_indexasstated)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False⟩ (by simp [prem])

theorem der_indexasstated_needed : ¬ ∀ v, Without .der_indexasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .der_indexasstated (by decide) (by decide))

end Ledger
