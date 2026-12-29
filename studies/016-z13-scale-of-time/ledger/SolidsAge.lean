/-
Ledger entry z13.solids_age (Z13 README 2.1 S5).

The achondrite Erg Chech 002 formed (its U-Pb system closed) at least 4519.1 Myr ago, or the uranium decay rates were not constant over that time, or its U-Pb system was not closed. The numbers are computed in run.py (results/lean.json), in tenths of a Myr.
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

/-- The atoms of entry z13.solids_age. -/
structure Vocab where
  /-- The Erg Chech 002 residues lie on one line whose intercept lies in the stated interval. -/
  LineAsStated : Prop
  /-- Lower end, in 0.1 Myr, of the age from the intercept under nominal decay constants: intercept and U at their 5 sigma low ends, intercept lowered by the 0.69 percent floor, minus the largest variant shift. -/
  age_lower_dmyr : Nat
  /-- Largest downward shift, in 0.1 Myr, of that bound when the two half-lives move to their 5 sigma ends. -/
  decay_shift_dmyr : Nat
  /-- The uranium decay rates have been those measured in the laboratory over that time. -/
  RatesConstant : Prop
  /-- The residues stayed closed since the rock formed, apart from the common lead the line removes. -/
  Closed : Prop
  /-- Erg Chech 002 formed at least 4519.1 Myr ago. -/
  Result : Prop

/-- The premises of entry z13.solids_age. -/
inductive Field where
  /-- DER[z13.ec002_line] the 22 residues lie on one line (MSWD 1.50, gate 2.26) with intercept between 0.624425 and 0.624797 -/
  | der_line
  /-- OBS Krestianinov et al. 2023 U isotope ratio of Erg Chech 002 (238U/235U = 137.8288 +- 0.0027) with the line intercept: the age bound under nominal decay constants NUM[results/lean.json:solid.lower_nominal_dmyr >= 45469] -/
  | obs_bound
  /-- LAW[K04] U-238 and U-235 half-lives measured in the laboratory (Jaffey et al. 1971) at their 5 sigma ends lower the bound by at most this much, worst of four corners NUM[results/lean.json:solid.decay_shift_dmyr <= 278] -/
  | law_decay
  /-- MATH with a closed system the intercept is the radiogenic 207Pb/206Pb of the rock and inverts to its age (README 4.2); 45469 - 278 = 45191 tenths of a Myr -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_line => .der
  | .obs_bound => .obs
  | .law_decay => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_line, v => v.LineAsStated
  | .obs_bound, v => v.age_lower_dmyr ≥ 45469
  | .law_decay, v => v.decay_shift_dmyr ≤ 278
  | .math_step, v => v.LineAsStated → v.RatesConstant → v.Closed → v.age_lower_dmyr ≥ 45469 → v.decay_shift_dmyr ≤ 278 → v.Result

/-- Erg Chech 002 formed at least 4519.1 Myr ago. -/
def Conclusion (v : Vocab) : Prop := v.Result ∨ ¬ v.RatesConstant ∨ ¬ v.Closed

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.RatesConstant).elim
    (fun hr => (Classical.em v.Closed).elim
      (fun hc => Or.inl (p .math_step (p .der_line) hr hc (p .obs_bound) (p .law_decay)))
      (fun hc => Or.inr (Or.inr hc)))
    (fun hr => Or.inr (Or.inl hr))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, 0, 0, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, 45469, 278, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, 45469, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, 0, 0, True, True, False⟩ (by simp [prem])

theorem der_line_needed : ¬ ∀ v, Without .der_line v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, 45469, 278, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_bound_needed : ¬ ∀ v, Without .obs_bound v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, 0, 278, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_decay_needed : ¬ ∀ v, Without .law_decay v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, 45469, 1000, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, 45469, 278, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v := fun v p =>
  (Classical.em v.RatesConstant).elim
    (fun hr => (Classical.em v.Closed).elim
      (fun hc => Or.inl (p .math_step (by decide) (by decide) (p .der_line (by decide) (by decide)) hr hc
        (p .obs_bound (by decide) (by decide)) (p .law_decay (by decide) (by decide))))
      (fun hc => Or.inr (Or.inr hc)))
    (fun hr => Or.inr (Or.inl hr))

end Ledger
