/-
Ledger entry z21.proxima.

Unless Gaias bias correction b errs by more than 0.020 mas (delta_c) for sources brighter than G = 15.5, where neither population measures c (Proxima is at G = 9.02): Gaia DR4 source 5853498713190525696, in the direction of Proxima Centauri, is at most 1.3022 pc away, and at least 1.3015 pc unless the Gaia-CRF4 sources mean true parallax exceeds 0.010 mas in some bin (z21.quasar_parallax fails). Unless that fails or the Earths orbit in 2014-2020 was not the one Z12 measured for 1977-1995, it is between 3.5827e+13 and 4.1089e+13 km away and its light takes between 3.787 and 4.343 years to reach us. The ends are computed in run.py (results/lean.json).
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

/-- The atoms of entry z21.proxima. -/
structure Vocab where
  /-- Far end of the distance from the lower end of the parallax interval, in 1e-4 pc, rounded up. -/
  pc_hi : Nat
  /-- Near end of the distance from the upper end of the parallax interval, in 1e-4 pc, rounded down. -/
  pc_lo : Nat
  /-- The offset c left in Gaia DR4 parallaxes after the tentative bias is at most +30.4 microarcsec. -/
  OffsetAtMost : Prop
  /-- The offset c is at least -97.9 microarcsec. -/
  OffsetAtLeast : Prop
  /-- In every bin the Gaia-CRF4 sources have a mean true parallax below 0.010 mas (z21.quasar_parallax). -/
  QuasarsFar : Prop
  /-- Earths semi-major axis lies in the interval of z12.au_km. -/
  AuAsStated : Prop
  /-- Over 1977-1995 the Earth-Moon barycentre followed Z12s ellipse (z12.earth_orbit). -/
  OrbitAsStated : Prop
  /-- The Earths orbit during the Gaia DR4 observations (2014-2020) was the one Z12 measured for 1977-1995. -/
  OrbitSame : Prop
  /-- For sources brighter than G = 15.5, where neither population measures c, Gaias bias correction b errs by at most 0.020 mas (delta_c). -/
  BiasBright : Prop
  /-- The source is at most 1.3022 pc away. -/
  FarAsStated : Prop
  /-- The source is at least 1.3015 pc away. -/
  NearAsStated : Prop
  /-- Its distance in km and light-years lies in the stated interval (light travel 3.787 to 4.343 years). -/
  KmAsStated : Prop

/-- The premises of entry z21.proxima. -/
inductive Field where
  /-- OBS Gaia DR4 parallax of the source, minus b, c_hi and 5 u sigma + delta_c, as a distance NUM[results/lean.json:prox_pc_hi_e4 <= 13022] -/
  | obs_pc_hi
  /-- OBS Gaia DR4 parallax of the source, minus b and c_lo, plus 5 u sigma + delta_c, as a distance NUM[results/lean.json:prox_pc_lo_e4 >= 13015] -/
  | obs_pc_lo
  /-- DER[z21.offset_upper] the offset c is at most +30.4 microarcsec -/
  | der_upper
  /-- DER[z21.offset_lower] the offset c is at least -97.9 microarcsec, or the quasars are nearer -/
  | der_lower
  /-- DER[z12.au_km] Earths semi-major axis lies in Z12s interval -/
  | der_au
  /-- DER[z12.earth_orbit] the Earths path over 1977-1995 stays near Z12s ellipse -/
  | der_orbit
  /-- MATH d = A / p at the lower end of the parallax interval (Spine Z21.distance_bounds), rounded up -/
  | math_far
  /-- MATH d = A / p at the upper end of the parallax interval, rounded down -/
  | math_near
  /-- MATH km = pc x 206264.806 x a with a from z12.au_km widened by 2e-5 for the orbit over 2014-2020; years = km / (c x 365.25 d) -/
  | math_km
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_pc_hi => .obs
  | .obs_pc_lo => .obs
  | .der_upper => .der
  | .der_lower => .der
  | .der_au => .der
  | .der_orbit => .der
  | .math_far => .math
  | .math_near => .math
  | .math_km => .math

def prem : Field → Vocab → Prop
  | .obs_pc_hi, v => v.pc_hi ≤ 13022
  | .obs_pc_lo, v => v.pc_lo ≥ 13015
  | .der_upper, v => v.OffsetAtMost
  | .der_lower, v => v.OffsetAtLeast ∨ ¬ v.QuasarsFar
  | .der_au, v => v.AuAsStated
  | .der_orbit, v => v.OrbitAsStated
  | .math_far, v => v.pc_hi ≤ 13022 → v.OffsetAtMost → v.BiasBright → v.FarAsStated
  | .math_near, v => v.pc_lo ≥ 13015 → v.OffsetAtLeast → v.BiasBright → v.NearAsStated
  | .math_km, v => v.FarAsStated → v.NearAsStated → v.AuAsStated → v.OrbitAsStated → v.OrbitSame → v.KmAsStated

/-- Unless b errs beyond delta_c for this bright source: it is at most 1.3022 pc away; at least 1.3015 pc unless the quasars are nearer; its distance in km and light-years is as stated unless the quasars are nearer or the Earths orbit in 2014-2020 was not Z12s. -/
def Conclusion (v : Vocab) : Prop := (v.FarAsStated ∨ ¬ v.BiasBright) ∧ (v.NearAsStated ∨ ¬ v.QuasarsFar ∨ ¬ v.BiasBright) ∧ (v.KmAsStated ∨ ¬ v.QuasarsFar ∨ ¬ v.OrbitSame ∨ ¬ v.BiasBright)

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.BiasBright).elim
    (fun hb =>
      have far := p .math_far (p .obs_pc_hi) (p .der_upper) hb
      ⟨Or.inl far,
       (p .der_lower).elim (fun h => Or.inl (p .math_near (p .obs_pc_lo) h hb)) (fun h => Or.inr (Or.inl h)),
       (p .der_lower).elim
         (fun h => (Classical.em v.OrbitSame).elim
           (fun ho => Or.inl (p .math_km far (p .math_near (p .obs_pc_lo) h hb) (p .der_au) (p .der_orbit) ho))
           (fun ho => Or.inr (Or.inr (Or.inl ho))))
         (fun h => Or.inr (Or.inl h))⟩)
    (fun hb => ⟨Or.inr hb, Or.inr (Or.inr hb), Or.inr (Or.inr (Or.inr hb))⟩)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨13022, 13015, True, True, True, True, True, True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, False, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by simp [prem])

theorem obs_pc_hi_needed : ¬ ∀ v, Without .obs_pc_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13023, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_pc_lo_needed : ¬ ∀ v, Without .obs_pc_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13014, True, True, True, True, True, True, True, True, False, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_upper_needed : ¬ ∀ v, Without .der_upper v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, False, True, True, True, True, True, True, False, True, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_lower_needed : ¬ ∀ v, Without .der_lower v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, True, False, True, True, True, True, True, True, False, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_au_needed : ¬ ∀ v, Without .der_au v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, True, True, True, False, True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_orbit_needed : ¬ ∀ v, Without .der_orbit v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, False, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_far_needed : ¬ ∀ v, Without .math_far v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, False, True, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_near_needed : ¬ ∀ v, Without .math_near v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, True, False, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_km_needed : ¬ ∀ v, Without .math_km v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨13022, 13015, True, True, True, True, True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
