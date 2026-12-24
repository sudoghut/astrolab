/-
Ledger entry z11.aberration_loop (Z11 README 2.6 and 4.7, amendment 5 step S3, amendment 5d).

In Bradley's zenith-sector readings at Wanstead, 1727-1747, every star within 3 deg of the zenith with at
least 40 readings moves, after its slow terms are removed, through a yearly cycle fitted by one common
law kappa e.u(t), with u(t) turning once a year in one plane fitted from the stars, and kappa lies
between 14.95 and 25.17 arcsec; or the sector's scale (1 division = 0.98886 arcsec) is wrong by more
than 1e-3 of itself, or the sector had a yearly change common to all stars larger than 0.2 arcsec.
The last disjunct is there because step 4 (decided from dates and positions only, before any reading
was fitted) found that such a change could not be separated from kappa: worst case over the plane's
orientations sigma(kappa) 0.26 arcsec for 1 arcsec per reading, correlation 0.93 (limits 0.2 and 0.9).
The readings are Busch's Table V (1838) as transcribed in s3_bradley.py; the fits, the error estimates,
the floor and the interval are computed there and checked by test_conclusions.py; Lean checks the
structure and the classes, not the arithmetic.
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

/-- The atoms of entry z11.aberration_loop. -/
structure Vocab where
  /-- Lower end of kappa, in hundredths of an arcsec. -/
  k_lo_c : Nat
  /-- Upper end of kappa, in hundredths of an arcsec. -/
  k_hi_c : Nat
  /-- Largest distance of a star's own kappa from the common kappa, in thousandths of its allowed limit (5 sigma of the star plus the floor). -/
  law_m : Nat
  /-- Fraction of readings clipped as outliers, in thousandths. -/
  clip_m : Nat
  /-- The Wanstead sector's scale, 1 division = 0.98886 arcsec, is right to 1e-3 of itself. -/
  ScaleGood : Prop
  /-- The sector had no yearly change common to all stars larger than 0.2 arcsec. -/
  InstrumentSteady : Prop
  /-- The common law fits every star and kappa lies between 14.95 and 25.17 arcsec. -/
  LoopAsStated : Prop

/-- The premises of entry z11.aberration_loop. -/
inductive Field where
  /-- OBS Busch 1838 Table V, Wanstead readings 1727-1747 of the selected stars, lower end of kappa at 5 sigma plus the floor, times 1 - 1e-3 NUM[results/aberration_loop.json:kappa_lo >= 14.95] -/
  | obs_k_lo
  /-- OBS the same readings, upper end of kappa, the same way NUM[results/aberration_loop.json:kappa_hi <= 25.17] -/
  | obs_k_hi
  /-- OBS the same readings, every star's own kappa within 5 sigma of the star plus the floor of the common kappa, as a fraction of that limit NUM[results/aberration_loop.json:common_law_worst_ratio <= 1.0] -/
  | obs_law
  /-- OBS the same readings, fraction clipped by the common outlier rule NUM[results/aberration_loop.json:clipped_fraction <= 0.02] -/
  | obs_clip
  /-- MATH with the scale right and no common yearly change of the sector, the fit of the common law with its floor gives the stated interval and the per-star test; computed in s3_bradley.py and checked by test_conclusions.py, not derived in Lean -/
  | math_fit
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_k_lo => .obs
  | .obs_k_hi => .obs
  | .obs_law => .obs
  | .obs_clip => .obs
  | .math_fit => .math

def prem : Field → Vocab → Prop
  | .obs_k_lo, v => v.k_lo_c ≥ 1495
  | .obs_k_hi, v => v.k_hi_c ≤ 2517
  | .obs_law, v => v.law_m ≤ 1000
  | .obs_clip, v => v.clip_m ≤ 20
  | .math_fit, v => v.ScaleGood → v.InstrumentSteady → v.k_lo_c ≥ 1495 → v.k_hi_c ≤ 2517 →
      v.law_m ≤ 1000 → v.clip_m ≤ 20 → v.LoopAsStated

/-- The common law fits every star and kappa lies between 14.95 and 25.17 arcsec, or the sector's scale is wrong by more than 1e-3 of itself, or the sector had a yearly change common to all stars larger than 0.2 arcsec. -/
def Conclusion (v : Vocab) : Prop := v.LoopAsStated ∨ ¬ v.ScaleGood ∨ ¬ v.InstrumentSteady

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => (Classical.em v.ScaleGood).elim
    (fun hs => (Classical.em v.InstrumentSteady).elim
      (fun hi => Or.inl (p .math_fit hs hi (p .obs_k_lo) (p .obs_k_hi) (p .obs_law) (p .obs_clip)))
      (fun hi => Or.inr (Or.inr hi)))
    (fun hs => Or.inr (Or.inl hs))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨1495, 2517, 1000, 20, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨1495, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, 0, True, True, False⟩ (by simp [prem])

theorem obs_k_lo_needed : ¬ ∀ v, Without .obs_k_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 2517, 1000, 20, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_k_hi_needed : ¬ ∀ v, Without .obs_k_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨1495, 9999, 1000, 20, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_law_needed : ¬ ∀ v, Without .obs_law v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨1495, 2517, 9999, 20, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_clip_needed : ¬ ∀ v, Without .obs_clip v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨1495, 2517, 1000, 999, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_fit_needed : ¬ ∀ v, Without .math_fit v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨1495, 2517, 1000, 20, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => (Classical.em v.ScaleGood).elim
    (fun hs => (Classical.em v.InstrumentSteady).elim
      (fun hi => Or.inl (p .math_fit (by decide) (by decide) hs hi
        (p .obs_k_lo (by decide) (by decide)) (p .obs_k_hi (by decide) (by decide))
        (p .obs_law (by decide) (by decide)) (p .obs_clip (by decide) (by decide))))
      (fun hi => Or.inr (Or.inr hi)))
    (fun hs => Or.inr (Or.inl hs))

end Ledger
