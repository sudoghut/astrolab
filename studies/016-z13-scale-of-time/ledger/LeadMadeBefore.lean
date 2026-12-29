/-
Ledger entry z13.lead_made_before (Z13 README 2.1 S4).

Some of the lead in Erg Chech 002 was made by uranium decay at least 3104.8 Myr ago, or the uranium decay rates were not constant, or the uranium that made that lead had a 238U/235U today more than 0.69 percent below the rock's measured value (amendment 1, README 4.9). This needs no closure: the intercept cannot exceed the production ratio at the time the lead began to grow. The numbers are computed in run.py (results/lean.json), in tenths of a Myr.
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

/-- The atoms of entry z13.lead_made_before. -/
structure Vocab where
  /-- The Erg Chech 002 residues lie on one line whose intercept lies in the stated interval. -/
  LineAsStated : Prop
  /-- Lower end, in 0.1 Myr, of s star under nominal decay constants: intercept and U at their 5 sigma low ends, intercept lowered by the 0.69 percent floor, minus the largest variant shift. -/
  age_lower_dmyr : Nat
  /-- Largest downward shift, in 0.1 Myr, of that bound when the two half-lives move to their 5 sigma ends. -/
  decay_shift_dmyr : Nat
  /-- The uranium decay rates have been those measured in the laboratory over that time. -/
  RatesConstant : Prop
  /-- The uranium that made the lead had today's 238U/235U no more than 0.69 percent below the value measured in the rock. -/
  SameUranium : Prop
  /-- Some of the lead in Erg Chech 002 was made by uranium decay at least 3104.8 Myr ago. -/
  Result : Prop

/-- The premises of entry z13.lead_made_before. -/
inductive Field where
  /-- DER[z13.ec002_line] the 22 residues lie on one line (MSWD at most 1.50, gate 2.26) with intercept between 0.624425 and 0.624797 -/
  | der_line
  /-- OBS Krestianinov et al. 2023 U isotope ratio of Erg Chech 002 (238U/235U = 137.8288 +- 0.0027) with the line intercept: the s star bound under nominal decay constants NUM[results/lean.json:free.lower_nominal_dmyr >= 31264] -/
  | obs_bound
  /-- LAW[K04] U-238 and U-235 half-lives measured in the laboratory (Jaffey et al. 1971) at their 5 sigma ends lower the bound by at most this much, worst of four corners NUM[results/lean.json:free.decay_shift_dmyr <= 216] -/
  | law_decay
  /-- MATH any lead grown from uranium between times s and now has 207Pb/206Pb at most the production ratio p(s), so the intercept r gives s at least s star = ln(r U l238 / l235)/(l235 - l238) (spine/Spine/Z13.lean); 31264 - 216 = 31048 tenths of a Myr -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_line => .der
  | .obs_bound => .obs
  | .law_decay => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_line, v => v.LineAsStated
  | .obs_bound, v => v.age_lower_dmyr ≥ 31264
  | .law_decay, v => v.decay_shift_dmyr ≤ 216
  | .math_step, v => v.LineAsStated → v.RatesConstant → v.SameUranium → v.age_lower_dmyr ≥ 31264 → v.decay_shift_dmyr ≤ 216 → v.Result

/-- Some of the lead in Erg Chech 002 was made by uranium decay at least 3104.8 Myr ago. -/
def Conclusion (v : Vocab) : Prop := v.Result ∨ ¬ v.RatesConstant ∨ ¬ v.SameUranium

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.RatesConstant).elim
    (fun hr => (Classical.em v.SameUranium).elim
      (fun hu => Or.inl (p .math_step (p .der_line) hr hu (p .obs_bound) (p .law_decay)))
      (fun hu => Or.inr (Or.inr hu)))
    (fun hr => Or.inr (Or.inl hr))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, 0, 0, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, 31264, 216, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, 31264, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, 0, 0, True, True, False⟩ (by simp [prem])

theorem der_line_needed : ¬ ∀ v, Without .der_line v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, 31264, 216, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_bound_needed : ¬ ∀ v, Without .obs_bound v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, 0, 216, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_decay_needed : ¬ ∀ v, Without .law_decay v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, 31264, 1000, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, 31264, 216, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v := fun v p =>
  (Classical.em v.RatesConstant).elim
    (fun hr => (Classical.em v.SameUranium).elim
      (fun hu => Or.inl (p .math_step (by decide) (by decide) (p .der_line (by decide) (by decide)) hr hu
        (p .obs_bound (by decide) (by decide)) (p .law_decay (by decide) (by decide))))
      (fun hu => Or.inr (Or.inr hu)))
    (fun hr => Or.inr (Or.inl hr))

end Ledger
