/-
Ledger entry z00.sun_age: worked example X2 of the zero-assumption framework (Z00 README 2.8).

The Sun is at least 4500 Myr old. From X1 this needs two extrapolations and a model: the uranium
decay rates were constant, the U-Pb system of the dated inclusions stayed closed, and the Sun
formed no later than the oldest solids. certain_insufficient is the
machine evidence that the statement lies beyond the inference frontier.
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

/-- The atoms of entry z00.sun_age. -/
structure Vocab where
  /-- The uranium decay rates have been those measured in the laboratory since the solids formed. -/
  RatesConstant : Prop
  /-- The U-Pb system of the dated inclusions stayed closed since they formed, with initial lead correctly removed. -/
  Closed : Prop
  /-- The oldest solids of the Solar System formed at least 4500 Myr ago. -/
  SolidsOlder4500 : Prop
  /-- The Sun is at least 4500 Myr old. -/
  SunOlder4500 : Prop

/-- The premises of entry z00.sun_age. -/
inductive Field where
  /-- DER[z00.solids_age] the oldest solids formed at least 4500 Myr ago, or the decay rates were not constant, or the system was not closed -/
  | der_solids
  /-- EXTRAP the uranium decay rates were constant over 4.5 Gyr, laboratory half-lives used outside their tested domain -/
  | extrap_rates
  /-- HYPO closed-system behaviour of the dated inclusions, with initial lead removed by the isochron model -/
  | hypo_closed
  /-- EXTRAP the Sun formed no later than the oldest solids of the Solar System -/
  | extrap_sun
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_solids => .der
  | .extrap_rates => .extrap
  | .hypo_closed => .hypo
  | .extrap_sun => .extrap

def prem : Field → Vocab → Prop
  | .der_solids, v => v.SolidsOlder4500 ∨ ¬ v.RatesConstant ∨ ¬ v.Closed
  | .extrap_rates, v => v.RatesConstant
  | .hypo_closed, v => v.Closed
  | .extrap_sun, v => v.SolidsOlder4500 → v.SunOlder4500

/-- The Sun is at least 4500 Myr old. -/
def Conclusion (v : Vocab) : Prop := v.SunOlder4500

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .extrap_sun ((p .der_solids).resolve_right
    (fun h => h.elim (fun hr => hr (p .extrap_rates)) (fun hc => hc (p .hypo_closed))))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v :=
  fun h => h ⟨True, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · exact h ⟨False, False, False, False⟩ (by simp [prem])
  · exact h ⟨True, False, False, False⟩ (by simp [prem])
  · exact h ⟨False, True, False, False⟩ (by simp [prem])
  · exact h ⟨False, False, False, False⟩ (by simp [prem])

theorem der_solids_needed : ¬ ∀ v, Without .der_solids v → Conclusion v := fun h =>
  h ⟨True, True, False, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem extrap_rates_needed : ¬ ∀ v, Without .extrap_rates v → Conclusion v := fun h =>
  h ⟨False, True, False, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem hypo_closed_needed : ¬ ∀ v, Without .hypo_closed v → Conclusion v := fun h =>
  h ⟨True, False, False, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem extrap_sun_needed : ¬ ∀ v, Without .extrap_sun v → Conclusion v := fun h =>
  h ⟨True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Beyond the frontier: without the EXTRAP and HYPO premises the conclusion does not follow. -/
theorem certain_insufficient : ¬ ∀ v, Certain v → Conclusion v := fun h =>
  h ⟨False, False, False, False⟩ (by intro f h1 h2; cases f <;> simp_all [prem, cls])

end Ledger
