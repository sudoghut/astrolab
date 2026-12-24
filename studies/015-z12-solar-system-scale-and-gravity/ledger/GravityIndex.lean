/-
Ledger entry z12.gravity_index (Z12 README 2.1 S2, 4.6; amendment 1, README 4.9).

Over 1977-1996 the places of the Sun and the seven planets are fitted by motions in which every body
attracts every other with an acceleration proportional to a constant of the attracting body and to the
distance to the power -q; within this family q lies between 1.99999896 and 2.00000104. The fit, the
variants and the intervals are computed in s12_orbits.py and run.py and checked by test_conclusions.py;
Lean checks the structure and the classes, not the arithmetic.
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

/-- The atoms of entry z12.gravity_index. -/
structure Vocab where
  /-- Lower end of q, in units of 1e-8. -/
  q_lo : Nat
  /-- Upper end of q, in units of 1e-8. -/
  q_hi : Nat
  /-- Light travels at one finite speed along every path, so a planet is seen where it was when the light left it. -/
  LightDelay : Prop
  /-- Within the family of pairwise power laws q lies in the stated interval and the fit passes the gates. -/
  IndexAsStated : Prop

/-- The premises of entry z12.gravity_index. -/
inductive Field where
  /-- OBS USNO transit-circle places of the Sun and the planets 1977-1996 (CDS I/334 W1J00, W2J00) with UT1 from IERS C04, the fit of README 4.3-4.5 with amendment 1: lower end of q at 5 sigma plus the largest variant NUM[results/orbits.json:parameters.q.lo >= 1.99999896] -/
  | obs_q_lo
  /-- OBS the same fit, upper end of q NUM[results/orbits.json:parameters.q.hi <= 2.00000104] -/
  | obs_q_hi
  /-- LAW[K02] light travels at one finite speed c along every path (BIPM SI; earned in Z11) -/
  | law_light
  /-- MATH with the light delay in the observation model, the N-body fit (8th-order Runge-Kutta checked against an independent barycentric integration), the gates of README 4.4, the uniqueness test of 4.3 and the variants of 4.5 give the stated interval; computed in run.py, checked by test_conclusions.py, not derived in Lean -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_q_lo => .obs
  | .obs_q_hi => .obs
  | .law_light => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .obs_q_lo, v => v.q_lo ≥ 199999896
  | .obs_q_hi, v => v.q_hi ≤ 200000104
  | .law_light, v => v.LightDelay
  | .math_step, v => v.q_lo ≥ 199999896 → v.q_hi ≤ 200000104 → v.LightDelay → v.IndexAsStated

/-- Within the family of pairwise power-law attractions fitted to the places of 1977-1996, q lies between 1.99999896 and 2.00000104. -/
def Conclusion (v : Vocab) : Prop := v.IndexAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => p .math_step (p .obs_q_lo) (p .obs_q_hi) (p .law_light)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨199999896, 200000104, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨199999896, 0, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 200000104, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, False, False⟩ (by simp [prem])

theorem obs_q_lo_needed : ¬ ∀ v, Without .obs_q_lo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 200000104, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_q_hi_needed : ¬ ∀ v, Without .obs_q_hi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨199999896, 200000105, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_light_needed : ¬ ∀ v, Without .law_light v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨199999896, 200000104, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨199999896, 200000104, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .obs_q_lo (by decide) (by decide)) (p .obs_q_hi (by decide) (by decide)) (p .law_light (by decide) (by decide))

end Ledger
