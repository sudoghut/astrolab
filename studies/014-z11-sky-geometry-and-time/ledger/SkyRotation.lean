/-
Ledger entry z11.sky_rotation (Z11 README 2.6 and 4.7, amendment 5 step S1, amendments 5a and 5b).

Seen from the all-sky camera MASN01 (Maryland) over 2024, one rigid rotation of a sphere about one
axis fits the stars of the first night to 0.28 pixel rms, and the sky returns to the same place after
a time T between 86163.11 and 86165.33 seconds of UTC; or the camera clock (DATE-OBS) is wrong by more
than 2 s at a frame used, or the horizon misjudges the camera's turning about that axis by more than
5 times its error estimated from the data at a frame used, or the stars move on the sphere by more
than 40 arcsec within the year. The camera's starting values come from a grid search seeded only by
the clock's day of 86400 s; the number of whole turns is counted by a bootstrap from the same day and
uses no known value of the stellar day. The interval is T plus or minus 5 statistical sigma plus the
worst case of the three named bounds, frame by frame. The fit, the error estimate and the interval are
computed in s1_sky.py and checked by test_conclusions.py; Lean checks the structure and the classes,
not the arithmetic.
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

/-- The atoms of entry z11.sky_rotation. -/
structure Vocab where
  /-- Lower end of the turning period T, in hundredths of a second. -/
  t_lo_c : Nat
  /-- Upper end of the turning period T, in hundredths of a second. -/
  t_hi_c : Nat
  /-- Root-mean-square miss of the one rigid rotation over the first night's star positions, in hundredths of a pixel. -/
  rms_cpx : Nat
  /-- Number of later nights (after the first) used in the fit. -/
  n_later : Nat
  /-- The camera clock (DATE-OBS) is right to within 2 s at every frame used. -/
  ClockGood : Prop
  /-- At every frame used, the horizon measures the camera's turning about the axis to within 5 times its estimated error. -/
  HorizonGood : Prop
  /-- Within the year the stars move on the sphere by at most 40 arcsec. -/
  StarsSteady : Prop
  /-- The sky turns as one rigid sphere about one axis and returns after a time between 86163.11 and 86165.33 s. -/
  PeriodBetween : Prop

/-- The premises of entry z11.sky_rotation. -/
inductive Field where
  /-- OBS MASN01 raw frames 2024-01-11 to 2024-11-10, lower end of T at 5 sigma plus the worst case of the named bounds NUM[results/sky_rotation.json:interval.T_lo_s >= 86163.11] -/
  | obs_t_lo
  /-- OBS the same frames, upper end of T, the same way NUM[results/sky_rotation.json:interval.T_hi_s <= 86165.33] -/
  | obs_t_hi
  /-- OBS the same frames, first night: one rigid rotation fits the star positions to this rms NUM[results/sky_rotation.json:night1.rms_px <= 0.3] -/
  | obs_rigid
  /-- OBS the same frames: later nights that passed the star and horizon checks NUM[results/sky_rotation.json:fit.n_later >= 3] -/
  | obs_nights
  /-- MATH with the clock, the horizon and the star positions within their bounds, the period from least squares lies inside the stated interval, because the interval adds to 5 sigma the worst case of those bounds frame by frame (T is linear in each frame's angle and time to first order); computed in s1_sky.py and checked by test_conclusions.py, not derived in Lean -/
  | math_fit
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_t_lo => .obs
  | .obs_t_hi => .obs
  | .obs_rigid => .obs
  | .obs_nights => .obs
  | .math_fit => .math

def prem : Field → Vocab → Prop
  | .obs_t_lo, v => v.t_lo_c ≥ 8616311
  | .obs_t_hi, v => v.t_hi_c ≤ 8616533
  | .obs_rigid, v => v.rms_cpx ≤ 30
  | .obs_nights, v => v.n_later ≥ 3
  | .math_fit, v => v.ClockGood → v.HorizonGood → v.StarsSteady → v.t_lo_c ≥ 8616311 → v.t_hi_c ≤ 8616533 →
      v.rms_cpx ≤ 30 → v.n_later ≥ 3 → v.PeriodBetween

/-- The sky returns after a time between 86163.11 and 86165.33 s, or the clock is wrong by more than 2 s at a frame, or the horizon misjudges the camera's turning about the axis by more than 5 times its estimated error at a frame, or the stars move on the sphere by more than 40 arcsec within the year. -/
def Conclusion (v : Vocab) : Prop := v.PeriodBetween ∨ ¬ v.ClockGood ∨ ¬ v.HorizonGood ∨ ¬ v.StarsSteady

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (Classical.em v.ClockGood).elim
    (fun hc => (Classical.em v.HorizonGood).elim
      (fun hh => (Classical.em v.StarsSteady).elim
        (fun hs => Or.inl (p .math_fit hc hh hs (p .obs_t_lo) (p .obs_t_hi) (p .obs_rigid) (p .obs_nights)))
        (fun hs => Or.inr (Or.inr (Or.inr hs))))
      (fun hh => Or.inr (Or.inr (Or.inl hh))))
    (fun hc => Or.inr (Or.inl hc))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨8616311, 8616533, 30, 3, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨8616311, 0, 0, 0, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 3, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, True, False⟩ (by simp [prem])

theorem obs_t_lo_needed : ¬ ∀ v, Without .obs_t_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 8616533, 30, 3, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_t_hi_needed : ¬ ∀ v, Without .obs_t_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨8616311, 9999999, 30, 3, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_rigid_needed : ¬ ∀ v, Without .obs_rigid v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨8616311, 8616533, 31, 3, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_nights_needed : ¬ ∀ v, Without .obs_nights v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨8616311, 8616533, 30, 0, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_fit_needed : ¬ ∀ v, Without .math_fit v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨8616311, 8616533, 30, 3, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => (Classical.em v.ClockGood).elim
    (fun hc => (Classical.em v.HorizonGood).elim
      (fun hh => (Classical.em v.StarsSteady).elim
        (fun hs => Or.inl (p .math_fit (by decide) (by decide) hc hh hs
          (p .obs_t_lo (by decide) (by decide)) (p .obs_t_hi (by decide) (by decide))
          (p .obs_rigid (by decide) (by decide)) (p .obs_nights (by decide) (by decide))))
        (fun hs => Or.inr (Or.inr (Or.inr hs))))
      (fun hh => Or.inr (Or.inr (Or.inl hh))))
    (fun hc => Or.inr (Or.inl hc))

end Ledger
