/-
Ledger entry z21.offset_lower.

The same offset c is at least -97.9 microarcsec, or the Gaia-CRF4 sources mean true parallax exceeds 0.010 mas in some bin (z21.quasar_parallax fails). The ends are computed in run.py (results/lean.json), in 0.1 microarcsec.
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

/-- The atoms of entry z21.offset_lower. -/
structure Vocab where
  /-- Smallest lower end Z - 5 s over the Gaia-CRF4 bins (in_crf4 rows and all rows), in 0.1 microarcsec, rounded down. -/
  qso_lo : Int
  /-- In every bin the Gaia-CRF4 sources have a mean true parallax below 0.010 mas (z21.quasar_parallax). -/
  QuasarsFar : Prop
  /-- The offset c is at least -97.9 microarcsec. -/
  OffsetAtLeast : Prop

/-- The premises of entry z21.offset_lower. -/
inductive Field where
  /-- OBS Gaia DR4 gaia_crf4 joined to gaia_source, weighted mean of parallax - b per G bin and solution type, minus 5 s NUM[results/lean.json:qso_lo_dnas >= -879] -/
  | obs_qso
  /-- MATH if the mean true parallax is below 0.010 mas, c is above the bin mean minus 5 s minus 0.010 mas (Spine Z21.offset_ge) -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_qso => .obs
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_qso, v => v.qso_lo ≥ (-879)
  | .math_step, v => v.qso_lo ≥ (-879) → v.QuasarsFar → v.OffsetAtLeast

/-- The offset c is at least -97.9 microarcsec, or the Gaia-CRF4 sources are not all farther than 100 kpc on average. -/
def Conclusion (v : Vocab) : Prop := v.OffsetAtLeast ∨ ¬ v.QuasarsFar

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.QuasarsFar).elim
    (fun hq => Or.inl (p .math_step (p .obs_qso) hq))
    (fun hq => Or.inr hq)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨(-879), True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨(-879), True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨(-880), True, False⟩ (by simp [prem])

theorem obs_qso_needed : ¬ ∀ v, Without .obs_qso v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨(-880), True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨(-879), True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
