/-
Ledger entry z11.sun_distance (Z11 README 2.6 and 4.7, amendment 5 step S6; replaces the first version's
entry, whose inputs were the literature's constant of aberration, the IERS year and an ephemeris).

In the 1730s, averaged over the Sun's longitude, the Earth-Sun distance lies between 107.4 and 185.1
million km; or Earth's motion departs from the aberration pattern by more than 0.1 km/s, or the star
frame rotates relative to inertial space by more than 1 arcsec per year, or between the 1730s and 2020
the sidereal year changed by more than 0.05 d or the ratio of the Sun's fastest to slowest motion by
more than 0.1; or one of the alternatives named by the two entries it rests on holds (the Wanstead
sector's scale wrong by more than 1e-3, a yearly change of the sector common to all stars larger than
0.2 arcsec, the LASCO C3 geometry changed by more than 1e-3, the occulter wandered by more than 1 arcmin).
kappa comes from z11.aberration_loop (Bradley's readings), the year and rho from z11.sun_motion (LASCO
C3, 2020); the identity r_bar = (P / 2 pi) (K (1 - s s) + w_bar) with s at most (rho - 1) / pi turns
them into a distance. The numbers are computed in run.py (interval arithmetic, conservative ends) and
checked by test_conclusions.py; Lean checks the structure and the classes.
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

/-- The atoms of entry z11.sun_distance. -/
structure Vocab where
  /-- The common law fits every star and kappa lies between 14.95 and 25.17 arcsec. -/
  LoopAsStated : Prop
  /-- The Wanstead sector's scale, 1 division = 0.98886 arcsec, is right to 1e-3 of itself. -/
  ScaleGood : Prop
  /-- The sector had no yearly change common to all stars larger than 0.2 arcsec. -/
  InstrumentSteady : Prop
  /-- The Sun's path, year and ratio of motions are as stated. -/
  MotionAsStated : Prop
  /-- The image geometry (scale and distortion) stayed within 1e-3 of itself during 2020. -/
  GeometrySteady : Prop
  /-- Between frames of the same roll state the occulter stayed within 1 arcmin of the Sun's centre. -/
  PointingGood : Prop
  /-- Light reaches an observer moving at v from a direction displaced toward v by v_perp / c. -/
  AberrationLaw : Prop
  /-- For some amplitude K, at every time of the year Earth's velocity relative to the Sun equals the pattern K times the unit vector 90 degrees west of the Sun minus its yearly mean, to within 0.1 km/s, and the fit of S3 to error-free readings would return an amplitude within 0.1 km/s of K. -/
  TemplateHolds : Prop
  /-- The star frame rotates by less than 1 arcsec per year relative to inertial space. -/
  FrameSteady : Prop
  /-- Between the 1730s and 2020 the sidereal year changed by at most 0.05 d and the ratio of the Sun's fastest to slowest motion by at most 0.1. -/
  EpochSteady : Prop
  /-- In the 1730s, averaged over the Sun's longitude, the Earth-Sun distance lies between 107.4 and 185.1 million km. -/
  DistBetween : Prop

/-- The premises of entry z11.sun_distance. -/
inductive Field where
  /-- DER[z11.aberration_loop] the common law fits every star and kappa lies between 14.95 and 25.17 arcsec, or the sector's scale is wrong by more than 1e-3 of itself, or the sector had a yearly change common to all stars larger than 0.2 arcsec -/
  | der_loop
  /-- DER[z11.sun_motion] the Sun's path, year (between 364.78 and 365.89 days) and ratio of motions (below 1.122) are as stated, or the image geometry changed by more than 1e-3 of itself, or the occulter wandered by more than 1 arcmin within a roll state -/
  | der_motion
  /-- LAW[K02] aberration of light at first order in v over c, from a speed of light that is the same in every direction for a moving observer (BIPM; Herrmann et al. 2009; Tobar et al. 2010) -/
  | law_aberration
  /-- MATH with the aberration law, the pattern, a steady frame and a steady epoch, K lies within 0.1 km/s of kappa c with kappa between 14.95 and 25.17 arcsec; with motion in one plane (S2's great circle; a departure below 0.2 deg, b_max plus the half-year wobble, changes the distance by less than 1e-5) the identity r_bar = (P / 2 pi) (K (1 - s s) + w_bar), s at most (rho - 1) / pi, with P between 364.78 - 0.05 and 365.89 + 0.05 days widened for the frame rotation and rho below 1.122 + 0.1, gives 107.4 to 185.1 million km; computed by interval arithmetic in run.py and checked by test_conclusions.py, not derived in Lean -/
  | math_distance
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_loop => .der
  | .der_motion => .der
  | .law_aberration => .law
  | .math_distance => .math

def prem : Field → Vocab → Prop
  | .der_loop, v => v.LoopAsStated ∨ ¬ v.ScaleGood ∨ ¬ v.InstrumentSteady
  | .der_motion, v => v.MotionAsStated ∨ ¬ v.GeometrySteady ∨ ¬ v.PointingGood
  | .law_aberration, v => v.AberrationLaw
  | .math_distance, v => v.AberrationLaw → v.TemplateHolds → v.FrameSteady → v.EpochSteady →
      v.LoopAsStated → v.MotionAsStated → v.DistBetween

/-- In the 1730s the longitude-averaged Earth-Sun distance lies between 107.4 and 185.1 million km, or the pattern fails by more than 0.1 km/s, or the star frame rotates by more than 1 arcsec per year, or the year or rho changed between the 1730s and 2020, or the sector's scale or steadiness fails, or the LASCO C3 geometry or pointing fails. -/
def Conclusion (v : Vocab) : Prop :=
  v.DistBetween ∨ ¬ v.TemplateHolds ∨ ¬ v.FrameSteady ∨ ¬ v.EpochSteady ∨ ¬ v.ScaleGood ∨
    ¬ v.InstrumentSteady ∨ ¬ v.GeometrySteady ∨ ¬ v.PointingGood

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (Classical.em v.TemplateHolds).elim
    (fun ht => (Classical.em v.FrameSteady).elim
      (fun hf => (Classical.em v.EpochSteady).elim
        (fun he => (p .der_loop).elim
          (fun hl => (p .der_motion).elim
            (fun hm => Or.inl (p .math_distance (p .law_aberration) ht hf he hl hm))
            (fun h => h.elim
              (fun hg => Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl hg)))))))
              (fun hp => Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr hp))))))))))
          (fun h => h.elim
            (fun hs => Or.inr (Or.inr (Or.inr (Or.inr (Or.inl hs)))))
            (fun hi => Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl hi))))))))
        (fun he => Or.inr (Or.inr (Or.inr (Or.inl he)))))
      (fun hf => Or.inr (Or.inr (Or.inl hf))))
    (fun ht => Or.inr (Or.inl ht))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True, True, True, True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨True, True, True, True, True, True, False, True, True, True, False⟩ (by simp [prem])

theorem der_loop_needed : ¬ ∀ v, Without .der_loop v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, True, True, True, True, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem der_motion_needed : ¬ ∀ v, Without .der_motion v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False, True, True, True, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_aberration_needed : ¬ ∀ v, Without .law_aberration v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, False, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_distance_needed : ¬ ∀ v, Without .math_distance v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
