/-
Ledger entry z11.au (Z11 README 2.1; amendment 5 S6 changes only its references).

In the 1730s the astronomical unit, the semi-major axis of Earth's orbit, lies between 107.4 and 185.6
million km, or one of the alternatives that z11.sun_distance names and no hypothesis here removes holds.
From z11.sun_distance this needs the aberration pattern, a steady star frame and Kepler's first and
second laws: then the longitude-averaged distance is the semi-minor axis b and s is the eccentricity e,
so the semi-major axis b over the square root of (1 - e e) lies between the distance's lower end and its
upper end divided by the square root of (1 - s_max s_max), with s_max from z11.sun_motion's rho. All three
are hypotheses until Z12 measures the law of gravitation (and the frame is compared with inertial space).
certain_insufficient is the machine evidence that the statement lies beyond the inference frontier.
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

/-- The atoms of entry z11.au. -/
structure Vocab where
  /-- The Sun's path, year and ratio of motions are as stated. -/
  MotionAsStated : Prop
  /-- The image geometry (scale and distortion) stayed within 1e-3 of itself during 2020. -/
  GeometrySteady : Prop
  /-- Between frames of the same roll state the occulter stayed within 1 arcmin of the Sun's centre. -/
  PointingGood : Prop
  /-- The Wanstead sector's scale, 1 division = 0.98886 arcsec, is right to 1e-3 of itself. -/
  ScaleGood : Prop
  /-- The sector had no yearly change common to all stars larger than 0.2 arcsec. -/
  InstrumentSteady : Prop
  /-- For some amplitude K, at every time of the year Earth's velocity relative to the Sun equals the pattern K times the unit vector 90 degrees west of the Sun minus its yearly mean, to within 0.1 km/s, and the fit of S3 to error-free readings would return an amplitude within 0.1 km/s of K. -/
  TemplateHolds : Prop
  /-- The star frame rotates by less than 1 arcsec per year relative to inertial space. -/
  FrameSteady : Prop
  /-- Between the 1730s and 2020 the sidereal year changed by at most 0.05 d and the ratio of the Sun's fastest to slowest motion by at most 0.1. -/
  EpochSteady : Prop
  /-- In the 1730s, averaged over the Sun's longitude, the Earth-Sun distance lies between 107.4 and 185.1 million km. -/
  DistBetween : Prop
  /-- Earth's orbit obeys Kepler's first and second laws: an ellipse with the Sun at a focus, swept at a constant areal rate. -/
  Kepler : Prop
  /-- In the 1730s the semi-major axis of Earth's orbit lies between 107.4 and 185.6 million km. -/
  AuBetween : Prop

/-- The premises of entry z11.au. -/
inductive Field where
  /-- DER[z11.sun_distance] in the 1730s the longitude-averaged distance lies between 107.4 and 185.1 million km, or the pattern fails, or the star frame rotates, or the epoch changed, or the sector or LASCO C3 fails as named -/
  | der_distance
  /-- DER[z11.sun_motion] the ratio of the Sun's fastest to slowest motion is below 1.122, or the LASCO C3 geometry or pointing fails as named -/
  | der_motion
  /-- HYPO Earth's velocity relative to the Sun follows the aberration pattern to 0.1 km/s all year, and the fit of S3 returns its amplitude to within 0.1 km/s, which needs dynamics (Z12) or a modern test of its shape -/
  | hypo_template
  /-- HYPO the star frame rotates by less than 1 arcsec per year relative to inertial space, which needs the extragalactic frame -/
  | hypo_frame
  /-- HYPO Earth's orbit obeys Kepler's first and second laws, an ellipse with the Sun at a focus swept at a constant areal rate, which needs the law of gravitation (Z12) -/
  | hypo_kepler
  /-- MATH under Kepler first and second laws the longitude-averaged distance is the semi-minor axis and s is the eccentricity, so the semi-major axis lies between 107.4 and 185.1 / sqrt(1 - s_max s_max) with s_max = (1.122 + 0.1 - 1) / pi, which is below 185.6 million km; computed in run.py and checked by test_conclusions.py, not derived in Lean -/
  | math_au
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_distance => .der
  | .der_motion => .der
  | .hypo_template => .hypo
  | .hypo_frame => .hypo
  | .hypo_kepler => .hypo
  | .math_au => .math

def prem : Field → Vocab → Prop
  | .der_distance, v => v.DistBetween ∨ ¬ v.TemplateHolds ∨ ¬ v.FrameSteady ∨ ¬ v.EpochSteady ∨ ¬ v.ScaleGood ∨
      ¬ v.InstrumentSteady ∨ ¬ v.GeometrySteady ∨ ¬ v.PointingGood
  | .der_motion, v => v.MotionAsStated ∨ ¬ v.GeometrySteady ∨ ¬ v.PointingGood
  | .hypo_template, v => v.TemplateHolds
  | .hypo_frame, v => v.FrameSteady
  | .hypo_kepler, v => v.Kepler
  | .math_au, v => v.Kepler → v.DistBetween → v.MotionAsStated → v.AuBetween

/-- In the 1730s the semi-major axis of Earth's orbit lies between 107.4 and 185.6 million km, or the year or rho changed between the 1730s and 2020, or the sector's scale or steadiness fails, or the LASCO C3 geometry or pointing fails. -/
def Conclusion (v : Vocab) : Prop :=
  v.AuBetween ∨ ¬ v.EpochSteady ∨ ¬ v.ScaleGood ∨ ¬ v.InstrumentSteady ∨ ¬ v.GeometrySteady ∨ ¬ v.PointingGood

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (p .der_distance).elim
    (fun hd => (p .der_motion).elim
      (fun hm => Or.inl (p .math_au (p .hypo_kepler) hd hm))
      (fun h => h.elim
        (fun hg => Or.inr (Or.inr (Or.inr (Or.inr (Or.inl hg)))))
        (fun hp => Or.inr (Or.inr (Or.inr (Or.inr (Or.inr hp)))))))
    (fun h => h.elim (fun ht => absurd (p .hypo_template) ht)
      (fun h => h.elim (fun hf => absurd (p .hypo_frame) hf)
        (fun h => Or.inr h)))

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
  · simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, False, False⟩ (by simp [prem])

theorem der_distance_needed : ¬ ∀ v, Without .der_distance v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem der_motion_needed : ¬ ∀ v, Without .der_motion v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, True, True, True, True, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem hypo_template_needed : ¬ ∀ v, Without .hypo_template v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, False, True, True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem hypo_frame_needed : ¬ ∀ v, Without .hypo_frame v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, False, True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem hypo_kepler_needed : ¬ ∀ v, Without .hypo_kepler v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_au_needed : ¬ ∀ v, Without .math_au v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Beyond the frontier: without the HYPO premises the conclusion does not follow. -/
theorem certain_insufficient : ¬ ∀ v, Certain v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, False, False, True, False, False, False⟩
    (by intro f h1 h2; cases f <;> simp_all [prem, cls])

end Ledger
