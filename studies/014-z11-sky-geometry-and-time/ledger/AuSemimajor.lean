/-
Ledger entry z11.au (Z11 README 2.1).

Around 1900 the astronomical unit, the semi-major axis of Earth's orbit, lies between 148.0 and 151.6 million km.
From z11.sun_distance this needs the classical aberration pattern, a steady star frame and Kepler's
first and second laws: then the longitude-averaged distance is the semi-minor axis b and
s is the eccentricity e, so the semi-major axis b over the square root of (1 - e e) lies between
the distance's lower end and its upper end divided by the square root of (1 - s_max s_max). All
three are hypotheses until Z12 measures the law of gravitation (and the frame is compared with
inertial space). certain_insufficient is the machine evidence that the statement lies beyond the
inference frontier.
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
  /-- Upper end of the ratio of the Sun's fastest to slowest daily motion among the stars, in hundredths. -/
  rho_hi_c : Nat
  /-- For some amplitude K, at every time of the year Earth's velocity relative to the Sun equals the pattern K times the unit vector 90 degrees west of the Sun minus its yearly mean, to within 0.1 km/s, and a classical reduction of error-free star positions over the observing epoch around 1900 would return an amplitude within 0.1 km/s of K. -/
  TemplateHolds : Prop
  /-- The star frame rotates by less than 1 arcsec per year relative to inertial space. -/
  FrameSteady : Prop
  /-- Around 1900, averaged over the Sun's longitude, the Earth-Sun distance lies between 148.0 and 151.5 million km. -/
  DistBetween : Prop
  /-- Earth's orbit obeys Kepler's first and second laws: an ellipse with the Sun at a focus, swept at a constant areal rate. -/
  Kepler : Prop
  /-- Around 1900 the semi-major axis of Earth's orbit lies between 148.0 and 151.6 million km. -/
  AuBetween : Prop

/-- The premises of entry z11.au. -/
inductive Field where
  /-- DER[z11.sun_distance] around 1900 the longitude-averaged distance lies between 148.0 and 151.5 million km, or the pattern fails, or the star frame rotates -/
  | der_distance
  /-- HYPO Earth's velocity relative to the Sun follows the classical aberration pattern to 0.1 km/s all year, and a classical reduction of error-free star positions returns its amplitude to within 0.1 km/s, which needs dynamics (Z12) or a modern test of its shape -/
  | hypo_template
  /-- HYPO the star frame rotates by less than 1 arcsec per year relative to inertial space, which needs the extragalactic frame -/
  | hypo_frame
  /-- HYPO Earth's orbit obeys Kepler's first and second laws, an ellipse with the Sun at a focus swept at a constant areal rate, which needs the law of gravitation (Z12) -/
  | hypo_kepler
  /-- OBS JPL Horizons, the Sun from the geocentre over 1900: fastest over slowest daily motion, plus a 0.03 floor NUM[results/sun_distance.json:rho.hi <= 1.11] -/
  | obs_rho
  /-- MATH under Kepler first and second laws the longitude-averaged distance is the semi-minor axis and s is the eccentricity, so the semi-major axis lies between 148.0 and 151.5 / sqrt(1 - s_max s_max) with s_max = (1.11 - 1) / pi, which is below 151.6 million km; computed in run.py and checked by test_conclusions.py, not derived in Lean -/
  | math_au
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_distance => .der
  | .hypo_template => .hypo
  | .hypo_frame => .hypo
  | .hypo_kepler => .hypo
  | .obs_rho => .obs
  | .math_au => .math

def prem : Field → Vocab → Prop
  | .der_distance, v => v.DistBetween ∨ ¬ v.TemplateHolds ∨ ¬ v.FrameSteady
  | .hypo_template, v => v.TemplateHolds
  | .hypo_frame, v => v.FrameSteady
  | .hypo_kepler, v => v.Kepler
  | .obs_rho, v => v.rho_hi_c ≤ 111
  | .math_au, v => v.Kepler → v.DistBetween → v.rho_hi_c ≤ 111 → v.AuBetween

/-- Around 1900 the semi-major axis of Earth's orbit lies between 148.0 and 151.6 million km. -/
def Conclusion (v : Vocab) : Prop := v.AuBetween

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_au (p .hypo_kepler)
    ((p .der_distance).resolve_right
      (fun h => h.elim (fun ht => ht (p .hypo_template)) (fun hf => hf (p .hypo_frame))))
    (p .obs_rho)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v :=
  fun h => h ⟨0, True, True, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨111, True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · exact h ⟨0, True, True, True, True, False⟩ (by simp [prem])
  · exact h ⟨0, True, True, True, True, False⟩ (by simp [prem])
  · exact h ⟨0, True, True, True, True, False⟩ (by simp [prem])
  · exact h ⟨0, True, True, True, True, False⟩ (by simp [prem])
  · exact h ⟨0, True, True, True, True, False⟩ (by simp [prem])
  · exact h ⟨0, True, True, True, False, False⟩ (by simp [prem])

theorem der_distance_needed : ¬ ∀ v, Without .der_distance v → Conclusion v := fun h =>
  h ⟨111, True, True, False, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem hypo_template_needed : ¬ ∀ v, Without .hypo_template v → Conclusion v := fun h =>
  h ⟨111, False, True, False, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem hypo_frame_needed : ¬ ∀ v, Without .hypo_frame v → Conclusion v := fun h =>
  h ⟨111, True, False, False, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem hypo_kepler_needed : ¬ ∀ v, Without .hypo_kepler v → Conclusion v := fun h =>
  h ⟨111, True, True, True, False, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_rho_needed : ¬ ∀ v, Without .obs_rho v → Conclusion v := fun h =>
  h ⟨200, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_au_needed : ¬ ∀ v, Without .math_au v → Conclusion v := fun h =>
  h ⟨111, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Beyond the frontier: without the HYPO premises the conclusion does not follow. -/
theorem certain_insufficient : ¬ ∀ v, Certain v → Conclusion v := fun h =>
  h ⟨111, False, False, False, False, False⟩ (by intro f h1 h2; cases f <;> simp_all [prem, cls])

end Ledger
