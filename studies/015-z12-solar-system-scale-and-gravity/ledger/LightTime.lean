/-
Ledger entry z12.light_time (Z12 README 2.1 S4).

Over 1977-1996 the light time across Earth's semi-major axis lies between 445.186 and 510.215 s.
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

/-- The atoms of entry z12.light_time. -/
structure Vocab where
  /-- Lower end of the light-time constant tau, in units of 1e-7 day per U. -/
  tau_lo : Nat
  /-- Upper end of tau, in units of 1e-7 day per U. -/
  tau_hi : Nat
  /-- Within the family of pairwise power laws q lies in the stated interval and the fit passes the gates. -/
  IndexAsStated : Prop
  /-- Earth's orbit over 1977-1996 is as stated. -/
  OrbitAsStated : Prop
  /-- Light travels at one finite speed along every path; c has its SI value. -/
  LightDelay : Prop
  /-- The light time across Earth's semi-major axis lies in the stated interval. -/
  LightTimeAsStated : Prop

/-- The premises of entry z12.light_time. -/
inductive Field where
  /-- DER[z12.gravity_index] within the family of pairwise power-law attractions q lies between 1.99999896 and 2.00000104 -/
  | der_indexasstated
  /-- DER[z12.earth_orbit] the EMB path stays within 7820 km of one ellipse, sweeps area at a rate constant to 0.0000252, with a_E between 1.00001299 and 1.00001383 U and e_E between 0.016711 and 0.016713 -/
  | der_orbitasstated
  /-- LAW[K02] light travels at one finite speed c along every path; c = 299792458 m/s (BIPM SI; earned in Z11) -/
  | law_lightdelay
  /-- OBS USNO transit-circle places of the Sun and the planets 1977-1996 (CDS I/334 W1J00, W2J00) with UT1 from IERS C04, the fit of README 4.3-4.5 with amendment 1: lower end of the light-time constant tau at 5 sigma plus the largest variant NUM[results/orbits.json:parameters.tau.lo >= 0.0051525] -/
  | obs_tau_lo
  /-- OBS the same fit, upper end of tau NUM[results/orbits.json:parameters.tau.hi <= 0.0059052] -/
  | obs_tau_hi
  /-- MATH T = tau a_E 86400 s with tau and a_E at their interval ends (monotone); computed in run.py, not derived in Lean -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_indexasstated => .der
  | .der_orbitasstated => .der
  | .law_lightdelay => .law
  | .obs_tau_lo => .obs
  | .obs_tau_hi => .obs
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_indexasstated, v => v.IndexAsStated
  | .der_orbitasstated, v => v.OrbitAsStated
  | .law_lightdelay, v => v.LightDelay
  | .obs_tau_lo, v => v.tau_lo ≥ 51525
  | .obs_tau_hi, v => v.tau_hi ≤ 59052
  | .math_step, v => v.IndexAsStated → v.OrbitAsStated → v.LightDelay → v.tau_lo ≥ 51525 → v.tau_hi ≤ 59052 → v.LightTimeAsStated

/-- Over 1977-1996 the light time across Earth's semi-major axis lies between 445.186 and 510.215 s. -/
def Conclusion (v : Vocab) : Prop := v.LightTimeAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_step (p .der_indexasstated) (p .der_orbitasstated) (p .law_lightdelay) (p .obs_tau_lo) (p .obs_tau_hi)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False, False, False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨51525, 59052, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨0, 0, True, False, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False, True, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨51525, 0, False, False, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 59052, False, False, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False, False, False, False⟩ (by simp [prem])

theorem der_indexasstated_needed : ¬ ∀ v, Without .der_indexasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨51525, 59052, False, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem der_orbitasstated_needed : ¬ ∀ v, Without .der_orbitasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨51525, 59052, True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_lightdelay_needed : ¬ ∀ v, Without .law_lightdelay v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨51525, 59052, True, True, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_tau_lo_needed : ¬ ∀ v, Without .obs_tau_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 59052, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_tau_hi_needed : ¬ ∀ v, Without .obs_tau_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨51525, 59053, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨51525, 59052, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .der_indexasstated (by decide) (by decide)) (p .der_orbitasstated (by decide) (by decide)) (p .law_lightdelay (by decide) (by decide)) (p .obs_tau_lo (by decide) (by decide)) (p .obs_tau_hi (by decide) (by decide))

end Ledger
