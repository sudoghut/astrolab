/-
Ledger entry z21.offset_upper.

The offset c that Gaia DR4 parallaxes keep after Gaias tentative bias correction is at most +30.4 microarcsec (10 quasar bins, 10 LMC bins; the larger of the two populations bounds). The ends are computed in run.py (results/lean.json), in 0.1 microarcsec.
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

/-- The atoms of entry z21.offset_upper. -/
structure Vocab where
  /-- Largest upper end Z + 5 s over the Gaia-CRF4 bins (in_crf4 rows and all rows), in 0.1 microarcsec, rounded up. -/
  qso_hi : Int
  /-- Largest upper end Z + 5 s over the LMC bins, in 0.1 microarcsec, rounded up. -/
  lmc_hi : Int
  /-- The offset c left in Gaia DR4 parallaxes after the tentative bias is at most +30.4 microarcsec. -/
  OffsetAtMost : Prop

/-- The premises of entry z21.offset_upper. -/
inductive Field where
  /-- OBS Gaia DR4 gaia_crf4 joined to gaia_source, weighted mean of parallax - b per G bin and solution type, plus 5 s NUM[results/lean.json:qso_hi_dnas <= 304] -/
  | obs_qso
  /-- OBS Gaia DR4 gaia_source, eight outer LMC fields selected by proper motion, weighted mean of parallax - b per G bin, plus 5 s NUM[results/lean.json:lmc_hi_dnas <= 304] -/
  | obs_lmc
  /-- MATH a true parallax A/d is >= 0, so each population mean of parallax - b is c plus a non-negative number plus an error within 5 s (Spine Z21.offset_le); c is below the largest upper end -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_qso => .obs
  | .obs_lmc => .obs
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_qso, v => v.qso_hi ≤ 304
  | .obs_lmc, v => v.lmc_hi ≤ 304
  | .math_step, v => v.qso_hi ≤ 304 → v.lmc_hi ≤ 304 → v.OffsetAtMost

/-- The offset c is at most +30.4 microarcsec. -/
def Conclusion (v : Vocab) : Prop := v.OffsetAtMost

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun _ p => p .math_step (p .obs_qso) (p .obs_lmc)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨304, 304, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨304, 304, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨304, 304, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨305, 305, False⟩ (by simp [prem])

theorem obs_qso_needed : ¬ ∀ v, Without .obs_qso v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨305, 304, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_lmc_needed : ¬ ∀ v, Without .obs_lmc v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨304, 305, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨304, 304, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
