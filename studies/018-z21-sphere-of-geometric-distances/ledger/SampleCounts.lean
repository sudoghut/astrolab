/-
Ledger entry z21.sample_counts.

Of the 260141 sample sources, 5279 have an interval with hi <= 2 lo and 189 one with hi <= 1.1 lo; so at least 5262 have a distance certain within a factor 2 and at least 172 within 10 %, unless the Gaia-CRF4 sources mean true parallax exceeds 0.010 mas in some bin (z21.quasar_parallax fails), or the intervals fail on the positive side for more than 17 sources, or Gaias bias correction b errs by more than 0.020 mas (delta_c) for sources brighter than G = 15.5, where neither population measures c. The counts are computed in run.py (results/lean.json).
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

/-- The atoms of entry z21.sample_counts. -/
structure Vocab where
  /-- Number of sample sources whose parallax interval satisfies hi <= 2 lo with lo > 0. -/
  n_2 : Nat
  /-- Number of sample sources whose parallax interval satisfies hi <= 1.1 lo with lo > 0. -/
  n_11 : Nat
  /-- The offset c left in Gaia DR4 parallaxes after the tentative bias is at most +30.4 microarcsec. -/
  OffsetAtMost : Prop
  /-- The offset c is at least -97.9 microarcsec. -/
  OffsetAtLeast : Prop
  /-- In every bin the Gaia-CRF4 sources have a mean true parallax below 0.010 mas (z21.quasar_parallax). -/
  QuasarsFar : Prop
  /-- At most 17 intervals of the sample fail on the positive side (no more than the 17 that visibly fail on the negative side). -/
  FailuresBounded : Prop
  /-- For sources brighter than G = 15.5, where neither population measures c, Gaias bias correction b errs by at most 0.020 mas (delta_c). -/
  BiasBright : Prop
  /-- At least 5262 sample sources have a distance certain within a factor 2 and at least 172 within 10 percent. -/
  TolAsStated : Prop

/-- The premises of entry z21.sample_counts. -/
inductive Field where
  /-- OBS Gaia DR4 gaia_source random sample, intervals with both ends of c NUM[results/lean.json:n_2 >= 5279] -/
  | obs_n2
  /-- OBS the same intervals NUM[results/lean.json:n_11 >= 189] -/
  | obs_n11
  /-- DER[z21.offset_upper] the offset c is at most +30.4 microarcsec -/
  | der_upper
  /-- DER[z21.offset_lower] the offset c is at least -97.9 microarcsec, or the quasars are nearer -/
  | der_lower
  /-- MATH hi <= R lo means the distance is known within the factor R (Spine Z21.within_ratio) unless the interval fails; removing at most 17 failures -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_n2 => .obs
  | .obs_n11 => .obs
  | .der_upper => .der
  | .der_lower => .der
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_n2, v => v.n_2 ≥ 5279
  | .obs_n11, v => v.n_11 ≥ 189
  | .der_upper, v => v.OffsetAtMost
  | .der_lower, v => v.OffsetAtLeast ∨ ¬ v.QuasarsFar
  | .math_step, v => v.n_2 ≥ 5279 → v.n_11 ≥ 189 → v.OffsetAtMost → v.OffsetAtLeast → v.FailuresBounded → v.BiasBright → v.TolAsStated

/-- At least 5262 sample sources have a distance certain within a factor 2 and at least 172 within 10 percent, unless the quasars are nearer, or more than 17 intervals fail on the positive side, or b errs beyond delta_c for sources brighter than G = 15.5. -/
def Conclusion (v : Vocab) : Prop := v.TolAsStated ∨ ¬ v.QuasarsFar ∨ ¬ v.FailuresBounded ∨ ¬ v.BiasBright

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (p .der_lower).elim
    (fun h => (Classical.em v.FailuresBounded).elim
      (fun hf => (Classical.em v.BiasBright).elim
        (fun hb => Or.inl (p .math_step (p .obs_n2) (p .obs_n11) (p .der_upper) h hf hb))
        (fun hb => Or.inr (Or.inr (Or.inr hb))))
      (fun hf => Or.inr (Or.inr (Or.inl hf))))
    (fun h => Or.inr (Or.inl h))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨5279, 189, True, True, True, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨5279, 189, True, True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨5279, 189, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨5279, 189, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨5279, 189, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨5279, 189, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨5279, 189, False, True, True, True, True, False⟩ (by simp [prem])

theorem obs_n2_needed : ¬ ∀ v, Without .obs_n2 v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨5278, 189, True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_n11_needed : ¬ ∀ v, Without .obs_n11 v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨5279, 188, True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_upper_needed : ¬ ∀ v, Without .der_upper v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨5279, 189, False, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_lower_needed : ¬ ∀ v, Without .der_lower v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨5279, 189, True, False, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨5279, 189, True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
