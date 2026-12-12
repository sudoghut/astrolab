/-
Ledger entry z00.solids_age: worked example X1 of the zero-assumption framework (Z00 README 2.8).

The oldest solids of the Solar System formed at least 4500 Myr ago, or the uranium decay rates were
not constant over that time, or the U-Pb system of the dated solids was not closed. The disjunction
is forced by C1: the half-lives are laboratory measurements over decades, so their constancy over
billions of years is an extrapolation, and closed-system behaviour of the dated inclusions is a
model; unit Z13 is to resolve both. The number is computed in run.py (interval arithmetic, conservative end).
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

/-- The atoms of entry z00.solids_age. -/
structure Vocab where
  /-- Lower end, in Myr, of the age at which the measured CAI lead ratio sits under the nominal laboratory decay constants (the published age at its 5 sigma lower end). -/
  ratio_age_lower_myr : Nat
  /-- Largest downward shift, in Myr, of that age when the U-238 and U-235 half-lives move to their 5 sigma ends. -/
  decay_shift_myr : Nat
  /-- The uranium decay rates have been those measured in the laboratory since the solids formed. -/
  RatesConstant : Prop
  /-- The U-Pb system of the dated inclusions stayed closed since they formed, with initial lead correctly removed. -/
  Closed : Prop
  /-- The oldest solids of the Solar System formed at least 4500 Myr ago. -/
  SolidsOlder4500 : Prop

/-- The premises of entry z00.solids_age. -/
inductive Field where
  /-- OBS Pb isotope ratios of CAIs (Connelly et al. 2012), published as the Pb-Pb age 4567.30 Myr with uncertainty 0.16 Myr, taken at its 5 sigma lower end NUM[results/examples.json:x1.ratio_age_lower_myr >= 4566] -/
  | obs_ratio
  /-- LAW[K04] U-238 and U-235 half-lives measured in the laboratory (Jaffey et al. 1971) at their 5 sigma ends move the age down by at most this much, worst of four corners of the Pb-Pb age equation NUM[results/examples.json:x1.decay_shift_myr <= 28] -/
  | law_decay
  /-- MATH with constant decay rates and a closed system the true age is at least the ratio age minus the decay shift minus the 10 Myr floor, and 4566 - 28 - 10 = 4528 is at least 4500 -/
  | math_age
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_ratio => .obs
  | .law_decay => .law
  | .math_age => .math

def prem : Field → Vocab → Prop
  | .obs_ratio, v => v.ratio_age_lower_myr ≥ 4566
  | .law_decay, v => v.decay_shift_myr ≤ 28
  | .math_age, v => v.RatesConstant → v.Closed → v.ratio_age_lower_myr ≥ 4566 → v.decay_shift_myr ≤ 28 → v.SolidsOlder4500

/-- The oldest solids formed at least 4500 Myr ago, or the decay rates were not constant, or the system was not closed. -/
def Conclusion (v : Vocab) : Prop := v.SolidsOlder4500 ∨ ¬ v.RatesConstant ∨ ¬ v.Closed

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (Classical.em v.RatesConstant).elim
    (fun hr => (Classical.em v.Closed).elim
      (fun hc => Or.inl (p .math_age hr hc (p .obs_ratio) (p .law_decay)))
      (fun hc => Or.inr (Or.inr hc)))
    (fun hr => Or.inr (Or.inl hr))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨4566, 28, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨4566, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 100, True, True, False⟩ (by simp [prem])

theorem obs_ratio_needed : ¬ ∀ v, Without .obs_ratio v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_decay_needed : ¬ ∀ v, Without .law_decay v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨4566, 100, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_age_needed : ¬ ∀ v, Without .math_age v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨4566, 0, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => (Classical.em v.RatesConstant).elim
    (fun hr => (Classical.em v.Closed).elim
      (fun hc => Or.inl (p .math_age (by decide) (by decide) hr hc
        (p .obs_ratio (by decide) (by decide)) (p .law_decay (by decide) (by decide))))
      (fun hc => Or.inr (Or.inr hc)))
    (fun hr => Or.inr (Or.inl hr))

end Ledger
