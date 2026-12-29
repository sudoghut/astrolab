/-
Ledger entry z14.tsi (Z14 README 2.1 S1).

On each of 8036 valid days from 2003-02-25 to 2026-12-21 the total solar irradiance at the Earth's mean distance
lay between 1349.8 and 1370.5 W m^-2 (SORCE TIM and TSIS-1 TIM at 5 sigma plus the 5.0 W m^-2 floor, widened by
the largest variant). The interval is computed in run.py (results/lean.json), in tenths of W m^-2.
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

/-- The atoms of entry z14.tsi. -/
structure Vocab where
  /-- Lower end of the daily irradiance over all valid days, in 0.1 W m^-2, rounded down. -/
  f_lo_dw : Nat
  /-- Upper end, in 0.1 W m^-2, rounded up. -/
  f_hi_dw : Nat
  /-- The irradiance at the Earth's mean distance lay between 1349.8 and 1370.5 W m^-2 on every valid day. -/
  TsiAsStated : Prop

/-- The premises of entry z14.tsi. -/
inductive Field where
  /-- OBS LASP LISIRD SORCE TIM and TSIS-1 TIM daily irradiance at 1 au, lowest day minus 5 sigma and the floor NUM[results/lean.json:f_lo_dw >= 13498] -/
  | obs_flo
  /-- OBS the same series, highest day plus 5 sigma and the floor NUM[results/lean.json:f_hi_dw <= 13705] -/
  | obs_fhi
  /-- MATH interval arithmetic (README 4.3, 4.4): the two ends bound every valid day -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_flo => .obs
  | .obs_fhi => .obs
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_flo, v => v.f_lo_dw ≥ 13498
  | .obs_fhi, v => v.f_hi_dw ≤ 13705
  | .math_step, v => v.f_lo_dw ≥ 13498 → v.f_hi_dw ≤ 13705 → v.TsiAsStated

/-- The irradiance at the Earth's mean distance lay between 1349.8 and 1370.5 W m^-2 on every valid day. -/
def Conclusion (v : Vocab) : Prop := v.TsiAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_step (p .obs_flo) (p .obs_fhi)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨13498, 13705, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨13498, 0, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False⟩ (by simp [prem])

theorem obs_flo_needed : ¬ ∀ v, Without .obs_flo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_fhi_needed : ¬ ∀ v, Without .obs_fhi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13498, 20000, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13498, 13705, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun _ p => p .math_step (by decide) (by decide) (p .obs_flo (by decide) (by decide)) (p .obs_fhi (by decide) (by decide))

end Ledger
