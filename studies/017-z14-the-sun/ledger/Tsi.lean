/-
Ledger entry z14.tsi (Z14 README 2.1 S1, amendment 1 in 4.8).

On each of 8036 valid days from 2003-02-25 to 2026-12-21 the total solar irradiance at the Earth's mean distance
lay between 1349.3 and 1371.0 W m^-2 (SORCE TIM and TSIS-1 TIM at 5 sigma plus the 5.0 W m^-2 floor, widened by
the largest variant and by the largest difference, 1.76e-4 in distance, between the provider's daily Earth-Sun
distances and a fixed ellipse with the eccentricity of z12.earth_orbit); or the Earth's orbit in 2003-2026 was not
the one Z12 measured. The interval is computed in run.py (results/lean.json), in tenths of W m^-2.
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
  /-- Over 1977-1995 the Earth-Moon barycentre followed Z12's ellipse (z12.earth_orbit). -/
  OrbitAsStated : Prop
  /-- The Earth's orbit at the epochs of the measurements used (the irradiance 2003-2026, the angular radii back to the nineteenth century) was the one Z12 measured for 1977-1995: the same semi-major axis and ellipse. -/
  OrbitSame : Prop
  /-- The irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m^-2 on every valid day. -/
  TsiAsStated : Prop

/-- The premises of entry z14.tsi. -/
inductive Field where
  /-- OBS LASP LISIRD SORCE TIM and TSIS-1 TIM daily irradiance at 1 au, lowest day minus 5 sigma and the floor, less the reduction check NUM[results/lean.json:f_lo_dw >= 13493] -/
  | obs_flo
  /-- OBS the same series, highest day plus 5 sigma and the floor, plus the reduction check NUM[results/lean.json:f_hi_dw <= 13710] -/
  | obs_fhi
  /-- DER[z12.earth_orbit] the Earth's path over 1977-1995 stays near Z12's ellipse, eccentricity 0.016711-0.016713 -/
  | der_orbit
  /-- MATH interval arithmetic (README 4.3, 4.4, 4.8): with the provider's reduction checked against that ellipse, the two ends bound every valid day -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_flo => .obs
  | .obs_fhi => .obs
  | .der_orbit => .der
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_flo, v => v.f_lo_dw ≥ 13493
  | .obs_fhi, v => v.f_hi_dw ≤ 13710
  | .der_orbit, v => v.OrbitAsStated
  | .math_step, v => v.f_lo_dw ≥ 13493 → v.f_hi_dw ≤ 13710 → v.OrbitAsStated → v.OrbitSame → v.TsiAsStated

/-- The irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m^-2 on every valid day, or the Earth's orbit then was not Z12's. -/
def Conclusion (v : Vocab) : Prop := v.TsiAsStated ∨ ¬ v.OrbitSame

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.OrbitSame).elim
    (fun hd => Or.inl (p .math_step (p .obs_flo) (p .obs_fhi) (p .der_orbit) hd))
    (fun hd => Or.inr hd)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨13493, 13710, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨13493, 0, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False, True, False⟩ (by simp [prem])

theorem obs_flo_needed : ¬ ∀ v, Without .obs_flo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_fhi_needed : ¬ ∀ v, Without .obs_fhi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13493, 20000, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_orbit_needed : ¬ ∀ v, Without .der_orbit v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13493, 13710, False, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13493, 13710, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
