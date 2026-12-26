/-
Ledger entry z12.sun_gm (Z12 README 2.1 S5).

Over 1977-1996 the Sun's GM lies between 9.423684e+10 and 1.418589e+11 km^3 s^-2.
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

/-- The atoms of entry z12.sun_gm. -/
structure Vocab where
  /-- The astronomical unit lies in the stated interval. -/
  AuAsStated : Prop
  /-- Earth's orbit over 1977-1996 is as stated. -/
  OrbitAsStated : Prop
  /-- Within the family of pairwise power laws q lies in the stated interval and the fit passes the gates. -/
  IndexAsStated : Prop
  /-- The Sun's GM lies in the stated interval. -/
  GmAsStated : Prop

/-- The premises of entry z12.sun_gm. -/
inductive Field where
  /-- DER[z12.au_km] the astronomical unit lies between 133463438 and 152958584 km -/
  | der_auasstated
  /-- DER[z12.earth_orbit] the EMB path stays within 7820 km of one ellipse, sweeps area at a rate constant to 0.0000252, with a_E between 1.00001299 and 1.00001383 U and e_E between 0.016711 and 0.016713 -/
  | der_orbitasstated
  /-- DER[z12.gravity_index] within the family of pairwise power-law attractions q lies between 1.99999896 and 2.00000104 -/
  | der_indexasstated
  /-- MATH GM = mu_Sun a_E^(2 - q) (AU_km / a_E)^3 / 86400^2 at the least favourable ends of AU, a_E and q; computed in run.py -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_auasstated => .der
  | .der_orbitasstated => .der
  | .der_indexasstated => .der
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_auasstated, v => v.AuAsStated
  | .der_orbitasstated, v => v.OrbitAsStated
  | .der_indexasstated, v => v.IndexAsStated
  | .math_step, v => v.AuAsStated → v.OrbitAsStated → v.IndexAsStated → v.GmAsStated

/-- Over 1977-1996 the Sun's GM lies between 9.423684e+10 and 1.418589e+11 km^3 s^-2. -/
def Conclusion (v : Vocab) : Prop := v.GmAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_step (p .der_auasstated) (p .der_orbitasstated) (p .der_indexasstated)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, False, False⟩ (by simp [prem])

theorem der_auasstated_needed : ¬ ∀ v, Without .der_auasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem der_orbitasstated_needed : ¬ ∀ v, Without .der_orbitasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem der_indexasstated_needed : ¬ ∀ v, Without .der_indexasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .der_auasstated (by decide) (by decide)) (p .der_orbitasstated (by decide) (by decide)) (p .der_indexasstated (by decide) (by decide))

end Ledger
