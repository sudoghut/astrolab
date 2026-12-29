/-
Ledger entry z14.angular_radius (Z14 README 2.1 S2).

The angular radius of the Sun's visible disc at the Earth's mean distance lies between 958.41 and 960.44 arcsec:
the three cited values (959.01 +- 0.02 astrolabes, 959.63 heliometer, 959.94 eclipses and transits) at 5 sigma
plus the 0.50 arcsec floor. The interval is computed in run.py (results/lean.json), in hundredths of an arcsec.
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

/-- The atoms of entry z14.angular_radius. -/
structure Vocab where
  /-- Lower end of the angular radius over the three values, in 0.01 arcsec, rounded down. -/
  a_lo_cas : Nat
  /-- Upper end, in 0.01 arcsec, rounded up. -/
  a_hi_cas : Nat
  /-- The Sun's angular radius at the Earth's mean distance lies between 958.41 and 960.44 arcsec. -/
  AlphaAsStated : Prop

/-- The premises of entry z14.angular_radius. -/
inductive Field where
  /-- OBS Penna et al. 2002 astrolabe value 959.01 +- 0.02 and the heliometer and eclipse values of arXiv:1512.08743, lowest minus 5 sigma and the floor NUM[results/lean.json:a_lo_cas >= 95841] -/
  | obs_alo
  /-- OBS the same values, highest plus 5 sigma and the floor NUM[results/lean.json:a_hi_cas <= 96044] -/
  | obs_ahi
  /-- MATH interval arithmetic (README 4.3, 4.4): the two ends bound all three values -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_alo => .obs
  | .obs_ahi => .obs
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_alo, v => v.a_lo_cas ≥ 95841
  | .obs_ahi, v => v.a_hi_cas ≤ 96044
  | .math_step, v => v.a_lo_cas ≥ 95841 → v.a_hi_cas ≤ 96044 → v.AlphaAsStated

/-- The Sun's angular radius at the Earth's mean distance lies between 958.41 and 960.44 arcsec. -/
def Conclusion (v : Vocab) : Prop := v.AlphaAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_step (p .obs_alo) (p .obs_ahi)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨95841, 96044, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨95841, 0, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False⟩ (by simp [prem])

theorem obs_alo_needed : ¬ ∀ v, Without .obs_alo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_ahi_needed : ¬ ∀ v, Without .obs_ahi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨95841, 99999, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨95841, 96044, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun _ p => p .math_step (by decide) (by decide) (p .obs_alo (by decide) (by decide)) (p .obs_ahi (by decide) (by decide))

end Ledger
