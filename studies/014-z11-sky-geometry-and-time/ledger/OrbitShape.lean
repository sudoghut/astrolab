/-
Ledger entry z11.orbit_shape (Z11 README 2.5 and 4.6, amendments 3 and 4).

Over 2020, sampled at 00:00 TAI on each day with a valid image (amendment 4), the ratio of the
largest to the smallest distance between the Earth's centre and the
Sun's centre lies between 1.031 and 1.0371, or HMI's fitted limb radius, relative to the Sun's true
angular radius over the image scale, changed during 2020 by more than 0.001 of itself (amendment 4:
this covers the Sun's size, the instrument's scale and slow errors of the limb fit together). A sphere of fixed size seen from
distance d has angular radius arcsin(a / d); with image scale p its radius in pixels is that angle
over p, so the ratio of two distances is the inverse ratio of the radii in pixels when a / p is
steady. HMI fits the solar limb in every image; one image a day over 2020 gives the largest and the
smallest radius. The floors (day-to-day scatter at 5 sigma, daily sampling, SDO up to 42200 km
from the geocentre, the arcsin and keyword rounding, aberration of the apparent size by SDO's motion) are computed in run.py by interval arithmetic and checked by
test_conclusions.py; Lean checks the structure and the classes, not the arithmetic. No law of
gravitation is used.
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

/-- The atoms of entry z11.orbit_shape. -/
structure Vocab where
  /-- Lower end of the distance ratio, in ten-thousandths. -/
  q_lo_t : Nat
  /-- Upper end of the distance ratio, in ten-thousandths. -/
  q_hi_t : Nat
  /-- Number of valid daily HMI records over 2020. -/
  n_days : Nat
  /-- Largest distance of SDO from the geocentre, in km. -/
  sdo_km : Nat
  /-- Number of days without a valid record within 5 days of either extreme (inside 2020). -/
  n_gap : Nat
  /-- HMI's fitted limb radius relative to the Sun's true angular radius over the image scale changed during 2020 by at most 0.001 of itself. -/
  ScaleSteady : Prop
  /-- Over 2020, sampled daily at 00:00 TAI, the ratio of the largest to the smallest Earth-Sun distance lies between 1.031 and 1.0371. -/
  RatioBetween : Prop

/-- The premises of entry z11.orbit_shape. -/
inductive Field where
  /-- OBS SDO/HMI limb fits, one image a day over 2020 (JSOC hmi.Ic_720s, RSUN_OBS over CDELT1 equals R_SUN): largest over smallest radius in pixels, widened by the floors, lower end NUM[results/exploration.json:shape.q_lo >= 1.031] -/
  | obs_q_lo
  /-- OBS the same HMI series, upper end NUM[results/exploration.json:shape.q_hi <= 1.0371] -/
  | obs_q_hi
  /-- OBS the same HMI series: valid daily records (QUALITY zero) NUM[results/exploration.json:shape.n_valid_days >= 300] -/
  | obs_days
  /-- OBS SDO is in an inclined geosynchronous orbit (Pesnell, Thompson and Chamberlin 2012), at most 42200 km from the geocentre -/
  | obs_sdo
  /-- OBS the same HMI series: every day within 5 days of each extreme has a valid record NUM[results/exploration.json:shape.cover_missing == 0] -/
  | obs_cover
  /-- MATH a sphere of fixed size seen from distance d has angular radius arcsin(a / d); with a over the image scale steady to 0.001, the ratio of SDO distances is the inverse ratio of the radii in pixels within that tolerance; with the scatter, the daily sampling (which needs the days around each extreme), the SDO offset, the arcsin and the aberration this gives 1.03108 to 1.03706, inside 1.031 to 1.0371; computed by interval arithmetic in run.py and checked by test_conclusions.py, not derived in Lean -/
  | math_shape
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_q_lo => .obs
  | .obs_q_hi => .obs
  | .obs_days => .obs
  | .obs_sdo => .obs
  | .obs_cover => .obs
  | .math_shape => .math

def prem : Field → Vocab → Prop
  | .obs_q_lo, v => v.q_lo_t ≥ 10310
  | .obs_q_hi, v => v.q_hi_t ≤ 10371
  | .obs_days, v => v.n_days ≥ 300
  | .obs_sdo, v => v.sdo_km ≤ 42200
  | .obs_cover, v => v.n_gap = 0
  | .math_shape, v => v.ScaleSteady → v.q_lo_t ≥ 10310 → v.q_hi_t ≤ 10371 → v.n_days ≥ 300 →
      v.sdo_km ≤ 42200 → v.n_gap = 0 → v.RatioBetween

/-- Over 2020, sampled daily at 00:00 TAI, the ratio of the largest to the smallest Earth-Sun distance lies between 1.031 and 1.0371, or HMI's fitted limb radius relative to the Sun's true angular radius over the image scale changed by more than 0.001 of itself. -/
def Conclusion (v : Vocab) : Prop := v.RatioBetween ∨ ¬ v.ScaleSteady

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (Classical.em v.ScaleSteady).elim
    (fun hs => Or.inl (p .math_shape hs (p .obs_q_lo) (p .obs_q_hi) (p .obs_days) (p .obs_sdo) (p .obs_cover)))
    (fun hs => Or.inr hs)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨10310, 10371, 300, 42200, 0, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨10310, 0, 0, 0, 0, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 300, 0, 0, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, True, False⟩ (by simp [prem])

theorem obs_q_lo_needed : ¬ ∀ v, Without .obs_q_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 10371, 300, 42200, 0, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_q_hi_needed : ¬ ∀ v, Without .obs_q_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨10310, 20000, 300, 42200, 0, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_days_needed : ¬ ∀ v, Without .obs_days v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨10310, 10371, 0, 42200, 0, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_sdo_needed : ¬ ∀ v, Without .obs_sdo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨10310, 10371, 300, 50000, 0, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_cover_needed : ¬ ∀ v, Without .obs_cover v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨10310, 10371, 300, 42200, 1, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_shape_needed : ¬ ∀ v, Without .math_shape v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨10310, 10371, 300, 42200, 0, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => (Classical.em v.ScaleSteady).elim
    (fun hs => Or.inl (p .math_shape (by decide) (by decide) hs
      (p .obs_q_lo (by decide) (by decide)) (p .obs_q_hi (by decide) (by decide))
      (p .obs_days (by decide) (by decide)) (p .obs_sdo (by decide) (by decide))
      (p .obs_cover (by decide) (by decide))))
    (fun hs => Or.inr hs)

end Ledger
