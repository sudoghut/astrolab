/-
Ledger entry z11.sun_motion (Z11 README 2.6 and 4.7, amendment 5 step S2, amendment 5c).

Seen from SOHO in 2020, the Sun moves among the stars along a great circle, apart from a half-year
wobble across it, departing from it by less than 0.04 deg after that wobble; it returns to the same
stars after a time between 364.78 and 365.89 days of UTC; the ratio of its fastest to slowest motion over
the year is below 1.122. Both bounds include the half-year term that one year of data cannot separate
from SOHO's own orbit. Or the LASCO C3 image geometry (scale and distortion) changed during 2020 by
more than 1e-3 of itself, or SOHO's pointing let the occulter wander relative to the Sun's centre by
more than 1 arcmin between frames of the same roll state. Only star pixels, the occulter's shadow and
the observation times are used; the header's WCS and CDELT are not. The scale comes from the year
closing on itself. The fits, the error estimates and the intervals are computed in s2_sun.py and
checked by test_conclusions.py; Lean checks the structure and the classes, not the arithmetic.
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

/-- The atoms of entry z11.sun_motion. -/
structure Vocab where
  /-- Lower end of the sidereal year P, in hundredths of a day. -/
  p_lo_c : Nat
  /-- Upper end of the sidereal year P, in hundredths of a day. -/
  p_hi_c : Nat
  /-- Upper bound on the ratio of the fastest to the slowest motion, in thousandths. -/
  rho_hi_m : Nat
  /-- Largest departure from the great circle after the half-year term, in hundredths of a degree. -/
  bmax_cdeg : Nat
  /-- The image geometry (scale and distortion) stayed within 1e-3 of itself during 2020. -/
  GeometrySteady : Prop
  /-- Between frames of the same roll state the occulter stayed within 1 arcmin of the Sun's centre. -/
  PointingGood : Prop
  /-- The Sun's path, year and ratio of motions are as stated. -/
  MotionAsStated : Prop

/-- The premises of entry z11.sun_motion. -/
inductive Field where
  /-- OBS LASCO C3 frames 2020-01-01 to 2021-01-31, lower end of P at 5 sigma plus the floor NUM[results/sun_motion.json:interval.P_lo_d >= 364.78] -/
  | obs_p_lo
  /-- OBS the same frames, upper end of P, the same way NUM[results/sun_motion.json:interval.P_hi_d <= 365.89] -/
  | obs_p_hi
  /-- OBS the same frames, upper bound on the ratio of fastest to slowest motion NUM[results/sun_motion.json:rho.rho_hi <= 1.122] -/
  | obs_rho
  /-- OBS the same frames, largest departure from the fitted great circle after the half-year term, in degrees NUM[results/sun_motion.json:great_circle.b_max_after_half_year_deg <= 0.04] -/
  | obs_gc
  /-- MATH with the image geometry and the pointing within their bounds, the closure, the fit of the longitude and the great circle give the stated intervals, because each interval adds to 5 sigma the floor of the half-year term; computed in s2_sun.py and checked by test_conclusions.py, not derived in Lean -/
  | math_fit
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_p_lo => .obs
  | .obs_p_hi => .obs
  | .obs_rho => .obs
  | .obs_gc => .obs
  | .math_fit => .math

def prem : Field → Vocab → Prop
  | .obs_p_lo, v => v.p_lo_c ≥ 36478
  | .obs_p_hi, v => v.p_hi_c ≤ 36589
  | .obs_rho, v => v.rho_hi_m ≤ 1122
  | .obs_gc, v => v.bmax_cdeg ≤ 4
  | .math_fit, v => v.GeometrySteady → v.PointingGood → v.p_lo_c ≥ 36478 → v.p_hi_c ≤ 36589 →
      v.rho_hi_m ≤ 1122 → v.bmax_cdeg ≤ 4 → v.MotionAsStated

/-- The Sun's path, year and ratio of motions are as stated, or the image geometry changed by more than 1e-3 of itself, or the occulter wandered from the Sun's centre by more than 1 arcmin within a roll state. -/
def Conclusion (v : Vocab) : Prop := v.MotionAsStated ∨ ¬ v.GeometrySteady ∨ ¬ v.PointingGood

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (Classical.em v.GeometrySteady).elim
    (fun hg => (Classical.em v.PointingGood).elim
      (fun hp => Or.inl (p .math_fit hg hp (p .obs_p_lo) (p .obs_p_hi) (p .obs_rho) (p .obs_gc)))
      (fun hp => Or.inr (Or.inr hp)))
    (fun hg => Or.inr (Or.inl hg))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨36478, 36589, 1122, 4, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨36478, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])

theorem obs_p_lo_needed : ¬ ∀ v, Without .obs_p_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 36589, 1122, 4, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_p_hi_needed : ¬ ∀ v, Without .obs_p_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨36478, 99999, 1122, 4, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_rho_needed : ¬ ∀ v, Without .obs_rho v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨36478, 36589, 9999, 4, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_gc_needed : ¬ ∀ v, Without .obs_gc v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨36478, 36589, 1122, 9999, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_fit_needed : ¬ ∀ v, Without .math_fit v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨36478, 36589, 1122, 4, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => (Classical.em v.GeometrySteady).elim
    (fun hg => (Classical.em v.PointingGood).elim
      (fun hp => Or.inl (p .math_fit (by decide) (by decide) hg hp
        (p .obs_p_lo (by decide) (by decide)) (p .obs_p_hi (by decide) (by decide))
        (p .obs_rho (by decide) (by decide)) (p .obs_gc (by decide) (by decide))))
      (fun hp => Or.inr (Or.inr hp)))
    (fun hg => Or.inr (Or.inl hg))

end Ledger
