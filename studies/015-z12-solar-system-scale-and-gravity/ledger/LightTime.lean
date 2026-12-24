/-
Ledger entry z12.light_time (Z12 README 2.1 S4).

Over 1977-1996 the light time across Earth's semi-major axis lies between 445.186 and 510.215 s.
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

/-- The atoms of entry z12.light_time. -/
structure Vocab where
  /-- Within the family of pairwise power laws q lies in the stated interval and the fit passes the gates. -/
  IndexAsStated : Prop
  /-- Earth's orbit over 1977-1996 is as stated. -/
  OrbitAsStated : Prop
  /-- Light travels at one finite speed along every path; c has its SI value. -/
  LightDelay : Prop
  /-- The light time across Earth's semi-major axis lies in the stated interval. -/
  LightTimeAsStated : Prop

/-- The premises of entry z12.light_time. -/
inductive Field where
  /-- DER[z12.gravity_index] within the family of pairwise power-law attractions q lies between 1.99999896 and 2.00000104 -/
  | der_indexasstated
  /-- DER[z12.earth_orbit] the EMB path stays within 7820 km of one ellipse, sweeps area at a rate constant to 0.0000252, with a_E between 1.00001299 and 1.00001383 U and e_E between 0.016711 and 0.016713 -/
  | der_orbitasstated
  /-- LAW[K02] light travels at one finite speed c along every path; c = 299792458 m/s (BIPM SI; earned in Z11) -/
  | law_lightdelay
  /-- MATH T = tau a_E 86400 s with tau and a_E at their interval ends (monotone); computed in run.py, not derived in Lean -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_indexasstated => .der
  | .der_orbitasstated => .der
  | .law_lightdelay => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_indexasstated, v => v.IndexAsStated
  | .der_orbitasstated, v => v.OrbitAsStated
  | .law_lightdelay, v => v.LightDelay
  | .math_step, v => v.IndexAsStated → v.OrbitAsStated → v.LightDelay → v.LightTimeAsStated

/-- Over 1977-1996 the light time across Earth's semi-major axis lies between 445.186 and 510.215 s. -/
def Conclusion (v : Vocab) : Prop := v.LightTimeAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => p .math_step (p .der_indexasstated) (p .der_orbitasstated) (p .law_lightdelay)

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

theorem der_indexasstated_needed : ¬ ∀ v, Without .der_indexasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem der_orbitasstated_needed : ¬ ∀ v, Without .der_orbitasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_lightdelay_needed : ¬ ∀ v, Without .law_lightdelay v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .der_indexasstated (by decide) (by decide)) (p .der_orbitasstated (by decide) (by decide)) (p .law_lightdelay (by decide) (by decide))

end Ledger
