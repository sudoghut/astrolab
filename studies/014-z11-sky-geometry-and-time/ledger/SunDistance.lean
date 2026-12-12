/-
Ledger entry z11.sun_distance (Z11 README 2.1 and 4).

Around 1900, averaged over the Sun's longitude, the Earth-Sun distance lies between 148.0 and 151.5
million km, or Earth's motion departs from the classical aberration pattern by more than 0.1 km/s,
or the star frame rotates relative to inertial space by more than 1 arcsec per year. The measured
constant of annual aberration, at 5 sigma plus the floor, contains the amplitude that a classical
reduction of error-free star positions would return; under the pattern the true amplitude K of the
varying part of Earth's velocity relative to the Sun lies within 0.1 km/s of it. The kinematic
identity r_bar = (P / 2 pi) (K (1 - s s) + w_bar) turns K into a distance, with s bounded by the
ratio rho of the Sun's fastest to slowest daily motion: s at most (rho - 1) / pi. A rotation of the
star frame enters the period and the measured rate, so P is widened to P (1 - f) / (1 + rho f) and
P (1 + f) / (1 - rho f) with f = omega P / 2 pi. Taken exactly
the pattern would be Kepler's first two laws, so it is a disjunct, not an observation. The numbers
are computed in run.py (interval arithmetic, conservative ends); Lean checks the structure.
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
  /-- Lower end of the constant of annual aberration, in milliarcseconds (primary value minus 5 sigma minus the floor). -/
  kappa_lo_mas : Nat
  /-- Upper end of the constant of annual aberration, in milliarcseconds. -/
  kappa_hi_mas : Nat
  /-- Lower end of the sidereal year, in thousandths of a day of 86400 s. -/
  year_lo_md : Nat
  /-- Upper end of the sidereal year, in thousandths of a day of 86400 s. -/
  year_hi_md : Nat
  /-- Upper end of the ratio of the Sun's fastest to slowest daily motion among the stars, in hundredths. -/
  rho_hi_c : Nat
  /-- Largest absolute ecliptic latitude of the Sun over the year, in milliarcseconds. -/
  lat_max_mas : Nat
  /-- Light reaches an observer moving at v from a direction displaced toward v by v_perp / c. -/
  AberrationLaw : Prop
  /-- For some amplitude K, at every time of the year Earth's velocity relative to the Sun equals the pattern K times the unit vector 90 degrees west of the Sun minus its yearly mean, to within 0.1 km/s, and a classical reduction of error-free star positions over the observing epoch around 1900 would return an amplitude within 0.1 km/s of K. -/
  TemplateHolds : Prop
  /-- The star frame rotates by less than 1 arcsec per year relative to inertial space. -/
  FrameSteady : Prop
  /-- Around 1900, averaged over the Sun's longitude, the Earth-Sun distance lies between 148.0 and 151.5 million km. -/
  DistBetween : Prop

/-- The premises of entry z11.sun_distance. -/
inductive Field where
  /-- OBS Doolittle 1912 and the classical programmes (Boehme and Fricke 1965): 20.525 arcsec, probable error 0.0043, at 5 sigma plus the 0.050 arcsec floor of their disagreement; this interval contains the amplitude an error-free classical reduction would return; lower end NUM[results/sun_distance.json:kappa.lo_arcsec >= 20.443] -/
  | obs_kappa_lo
  /-- OBS the same constant of aberration, upper end NUM[results/sun_distance.json:kappa.hi_arcsec <= 20.607] -/
  | obs_kappa_hi
  /-- OBS IERS sidereal year 365.256363 d mean value with a 0.01 d floor, lower end NUM[results/sun_distance.json:year.lo_d >= 365.246] -/
  | obs_year_lo
  /-- OBS the same sidereal year, upper end NUM[results/sun_distance.json:year.hi_d <= 365.267] -/
  | obs_year_hi
  /-- OBS JPL Horizons, the Sun from the geocentre over 1900: fastest over slowest daily motion in ecliptic longitude, plus a 0.03 floor NUM[results/sun_distance.json:rho.hi <= 1.11] -/
  | obs_rho
  /-- OBS JPL Horizons, the same series: the Sun stays within 1 arcsec of the ecliptic NUM[results/sun_distance.json:rho.max_abs_lat_arcsec < 1.0] -/
  | obs_plane
  /-- LAW[K02] aberration of light at first order in v over c, from a speed of light that is the same in every direction for a moving observer (BIPM; Herrmann et al. 2009; Tobar et al. 2010) -/
  | law_aberration
  /-- MATH with the aberration law, the pattern and a steady frame, the amplitude K lies within 0.1 km/s of the classical amplitude, which lies between 20.443 and 20.607 arcsec times c; Earth's velocity relative to the Sun is K times the unit vector 90 degrees west of the Sun minus its yearly mean, up to 0.1 km/s; with motion in the ecliptic its component along that vector is r times the Sun's angular rate; integrating over one year gives r_bar = (P / 2 pi) (K (1 - s s) + w_bar) with s at most (rho - 1) / pi; with P 365.246 and 365.267 d widened for the frame rotation (in P and in the measured rate) and rho 1.11 this gives 148.04 to 151.45 million km, inside 148.0 to 151.5; this calculation is done by interval arithmetic in run.py and checked by test_conclusions.py, not derived in Lean -/
  | math_distance
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_kappa_lo => .obs
  | .obs_kappa_hi => .obs
  | .obs_year_lo => .obs
  | .obs_year_hi => .obs
  | .obs_rho => .obs
  | .obs_plane => .obs
  | .law_aberration => .law
  | .math_distance => .math

def prem : Field → Vocab → Prop
  | .obs_kappa_lo, v => v.kappa_lo_mas ≥ 20443
  | .obs_kappa_hi, v => v.kappa_hi_mas ≤ 20607
  | .obs_year_lo, v => v.year_lo_md ≥ 365246
  | .obs_year_hi, v => v.year_hi_md ≤ 365267
  | .obs_rho, v => v.rho_hi_c ≤ 111
  | .obs_plane, v => v.lat_max_mas < 1000
  | .law_aberration, v => v.AberrationLaw
  | .math_distance, v => v.AberrationLaw → v.TemplateHolds → v.FrameSteady → v.kappa_lo_mas ≥ 20443 → v.kappa_hi_mas ≤ 20607 →
      v.year_lo_md ≥ 365246 → v.year_hi_md ≤ 365267 → v.rho_hi_c ≤ 111 → v.lat_max_mas < 1000 → v.DistBetween

/-- Around 1900 the longitude-averaged Earth-Sun distance lies between 148.0 and 151.5 million km, or the pattern fails by more than 0.1 km/s, or the star frame rotates by more than 1 arcsec per year. -/
def Conclusion (v : Vocab) : Prop := v.DistBetween ∨ ¬ v.TemplateHolds ∨ ¬ v.FrameSteady

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (Classical.em v.TemplateHolds).elim
    (fun ht => (Classical.em v.FrameSteady).elim
      (fun hf => Or.inl (p .math_distance (p .law_aberration) ht hf (p .obs_kappa_lo) (p .obs_kappa_hi)
        (p .obs_year_lo) (p .obs_year_hi) (p .obs_rho) (p .obs_plane)))
      (fun hf => Or.inr (Or.inr hf)))
    (fun ht => Or.inr (Or.inl ht))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, 789, True, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨20443, 20607, 365246, 365267, 111, 789, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨20443, 0, 0, 0, 0, 789, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, 789, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 365246, 0, 0, 789, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, 789, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, 789, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, 789, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, 789, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, 0, 789, True, True, True, False⟩ (by simp [prem])

theorem obs_kappa_lo_needed : ¬ ∀ v, Without .obs_kappa_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 20607, 365246, 365267, 111, 789, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_kappa_hi_needed : ¬ ∀ v, Without .obs_kappa_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨20443, 30000, 365246, 365267, 111, 789, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_year_lo_needed : ¬ ∀ v, Without .obs_year_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨20443, 20607, 0, 365267, 111, 789, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_year_hi_needed : ¬ ∀ v, Without .obs_year_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨20443, 20607, 365246, 400000, 111, 789, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_rho_needed : ¬ ∀ v, Without .obs_rho v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨20443, 20607, 365246, 365267, 200, 789, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_plane_needed : ¬ ∀ v, Without .obs_plane v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨20443, 20607, 365246, 365267, 111, 5000, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_aberration_needed : ¬ ∀ v, Without .law_aberration v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨20443, 20607, 365246, 365267, 111, 789, False, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_distance_needed : ¬ ∀ v, Without .math_distance v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨20443, 20607, 365246, 365267, 111, 789, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => (Classical.em v.TemplateHolds).elim
    (fun ht => (Classical.em v.FrameSteady).elim
      (fun hf => Or.inl (p .math_distance (by decide) (by decide) (p .law_aberration (by decide) (by decide)) ht hf
        (p .obs_kappa_lo (by decide) (by decide)) (p .obs_kappa_hi (by decide) (by decide))
        (p .obs_year_lo (by decide) (by decide)) (p .obs_year_hi (by decide) (by decide))
        (p .obs_rho (by decide) (by decide)) (p .obs_plane (by decide) (by decide))))
      (fun hf => Or.inr (Or.inr hf)))
    (fun ht => Or.inr (Or.inl ht))

end Ledger
