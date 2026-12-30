/-
Ledger entry z21.finite_distances.

Of 260141 sources in a fixed random sample of Gaia DR4 (every source in 2000 HEALPix level-10 cells drawn at random, five- and six-parameter solutions, RUWE < 1.4), 19878 have an interval of true parallax wholly above zero and 17 one wholly below zero, which geometry forbids (each a failure of the interval). So at least 19861 sources of the sample are at finite distances, and their fitted yearly displacement follows the observers position, unless the intervals fail on the positive side for more than 17 sources, or Gaias bias correction b errs by more than 0.020 mas (delta_c) for sources brighter than G = 15.5, where neither population measures c. The counts are computed in run.py (results/lean.json).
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

/-- The atoms of entry z21.finite_distances. -/
structure Vocab where
  /-- Number of sample sources whose parallax interval, computed with the upper bound on c, lies above zero. -/
  n_pos : Nat
  /-- The offset c left in Gaia DR4 parallaxes after the tentative bias is at most +30.4 microarcsec. -/
  OffsetAtMost : Prop
  /-- At most 17 intervals of the sample fail on the positive side (no more than the 17 that visibly fail on the negative side). -/
  FailuresBounded : Prop
  /-- For sources brighter than G = 15.5, where neither population measures c, Gaias bias correction b errs by at most 0.020 mas (delta_c). -/
  BiasBright : Prop
  /-- At least 19861 sources of the sample have a positive true parallax, so a finite distance. -/
  FiniteAsStated : Prop

/-- The premises of entry z21.finite_distances. -/
inductive Field where
  /-- OBS Gaia DR4 gaia_source random sample, intervals parallax - b - c_hi -+ (5 u sigma + delta_c) NUM[results/lean.json:n_pos >= 19878] -/
  | obs_npos
  /-- DER[z21.offset_upper] the offset c is at most +30.4 microarcsec -/
  | der_upper
  /-- MATH the lower end parallax - b - c_hi - 5 u sigma - delta_c bounds the true parallax from below (Spine Z21.true_parallax_bounds) unless the interval fails (or b errs beyond delta_c for bright sources); removing at most 17 failures leaves 19861 -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_npos => .obs
  | .der_upper => .der
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_npos, v => v.n_pos ≥ 19878
  | .der_upper, v => v.OffsetAtMost
  | .math_step, v => v.n_pos ≥ 19878 → v.OffsetAtMost → v.FailuresBounded → v.BiasBright → v.FiniteAsStated

/-- At least 19861 sample sources are at finite distances, unless more than 17 intervals fail on the positive side, or b errs beyond delta_c for sources brighter than G = 15.5. -/
def Conclusion (v : Vocab) : Prop := v.FiniteAsStated ∨ ¬ v.FailuresBounded ∨ ¬ v.BiasBright

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.FailuresBounded).elim
    (fun hf => (Classical.em v.BiasBright).elim
      (fun hb => Or.inl (p .math_step (p .obs_npos) (p .der_upper) hf hb))
      (fun hb => Or.inr (Or.inr hb)))
    (fun hf => Or.inr (Or.inl hf))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, False, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨19878, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨19878, False, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, False, True, True, False⟩ (by simp [prem])

theorem obs_npos_needed : ¬ ∀ v, Without .obs_npos v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨19877, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_upper_needed : ¬ ∀ v, Without .der_upper v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨19878, False, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨19878, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
