/-
Ledger entry z12.star_frame (Z12 README 2.1 S2; amendment 1).

Over 1977-1996 the star frame of the W1J00/W2J00 places turns, relative to the frame in which the fitted
motions need no rotation, by less than 0.527 arcsec per year about any axis.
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

/-- The atoms of entry z12.star_frame. -/
structure Vocab where
  /-- Upper bound on the rotation rate about any axis (norm of the largest component ends), in units of 1e-3 arcsec per year. -/
  omega_max : Nat
  /-- Light travels at one finite speed along every path, so a planet is seen where it was when the light left it. -/
  LightDelay : Prop
  /-- The star frame of these places turns by less than the stated rate about any axis. -/
  FrameSpinBelow : Prop

/-- The premises of entry z12.star_frame. -/
inductive Field where
  /-- OBS USNO transit-circle places of the Sun and the planets 1977-1996 (CDS I/334 W1J00, W2J00) with UT1 from IERS C04, the fit of README 4.3-4.5 with amendment 1: the norm of the largest ends of the three rotation rates NUM[results/orbits.json:S2.omega_max_arcsec_yr <= 0.527] -/
  | obs_omega
  /-- LAW[K02] light travels at one finite speed c along every path (BIPM SI; earned in Z11) -/
  | law_light
  /-- MATH the rotation omega (t - t0) of the model directions is a free 3-vector of the same fit; each component's interval at 5 sigma plus the largest variant, and the norm of their largest ends, bound the rate about any axis; computed in run.py, not derived in Lean -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_omega => .obs
  | .law_light => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_omega, v => v.omega_max ≤ 527
  | .law_light, v => v.LightDelay
  | .math_step, v => v.omega_max ≤ 527 → v.LightDelay → v.FrameSpinBelow

/-- Over 1977-1996 the star frame of the W1J00/W2J00 places turns by less than 0.527 arcsec per year about any axis. -/
def Conclusion (v : Vocab) : Prop := v.FrameSpinBelow

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_step (p .obs_omega) (p .law_light)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨527, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨527, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, False, False⟩ (by simp [prem])

theorem obs_omega_needed : ¬ ∀ v, Without .obs_omega v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨528, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_light_needed : ¬ ∀ v, Without .law_light v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨527, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨527, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .obs_omega (by decide) (by decide)) (p .law_light (by decide) (by decide))

end Ledger
