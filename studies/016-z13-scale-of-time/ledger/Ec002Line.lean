/-
Ledger entry z13.ec002_line (Z13 README 2.1 S3).

The 22 acid-leached residues of Erg Chech 002 lie on one straight line in the plane 204Pb/206Pb, 207Pb/206Pb
(MSWD 1.49, gate 2.26); its intercept at 204Pb/206Pb = 0 lies between 0.624425 and 0.624797. The York fit is in
run.py (results/lean.json); the intercept is in millionths.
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

/-- The atoms of entry z13.ec002_line. -/
structure Vocab where
  /-- MSWD of the York line through the residues, times 100, rounded up. -/
  mswd_centi : Nat
  /-- Lower end of the intercept at 5 sigma (sigma times the square root of MSWD), in millionths, rounded down. -/
  r_lo_e6 : Nat
  /-- Upper end of the intercept, in millionths, rounded up. -/
  r_hi_e6 : Nat
  /-- The residues pass the line gate (MSWD at most 2.26) and the intercept lies between 0.624425 and 0.624797. -/
  LineAsStated : Prop

/-- The premises of entry z13.ec002_line. -/
inductive Field where
  /-- OBS Krestianinov et al. 2023 Pb isotope ratios of the 22 residues of Erg Chech 002 with errors and correlations, York fit: MSWD NUM[results/lean.json:mswd_centi <= 150] -/
  | obs_mswd
  /-- OBS the same fit, lower end of the intercept NUM[results/lean.json:r_lo_e6 >= 624425] -/
  | obs_rlo
  /-- OBS the same fit, upper end of the intercept NUM[results/lean.json:r_hi_e6 <= 624797] -/
  | obs_rhi
  /-- MATH the York fit (README 4.4): MSWD 1.50 is below the gate 1 + 4 sqrt(2/20) = 2.26 for 20 degrees of freedom, and the 5 sigma interval of the intercept is the stated one -/
  | math_gate
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_mswd => .obs
  | .obs_rlo => .obs
  | .obs_rhi => .obs
  | .math_gate => .math

def prem : Field → Vocab → Prop
  | .obs_mswd, v => v.mswd_centi ≤ 150
  | .obs_rlo, v => v.r_lo_e6 ≥ 624425
  | .obs_rhi, v => v.r_hi_e6 ≤ 624797
  | .math_gate, v => v.mswd_centi ≤ 150 → v.r_lo_e6 ≥ 624425 → v.r_hi_e6 ≤ 624797 → v.LineAsStated

/-- The residues pass the line gate (MSWD at most 2.26) and the intercept lies between 0.624425 and 0.624797. -/
def Conclusion (v : Vocab) : Prop := v.LineAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_gate (p .obs_mswd) (p .obs_rlo) (p .obs_rhi)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨150, 624425, 624797, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨0, 0, 0, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 624425, 0, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨1000, 0, 0, False⟩ (by simp [prem])

theorem obs_mswd_needed : ¬ ∀ v, Without .obs_mswd v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨1000, 624425, 0, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_rlo_needed : ¬ ∀ v, Without .obs_rlo v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_rhi_needed : ¬ ∀ v, Without .obs_rhi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 624425, 10000000, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_gate_needed : ¬ ∀ v, Without .math_gate v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 624425, 0, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun _ p => p .math_gate (by decide) (by decide) (p .obs_mswd (by decide) (by decide))
    (p .obs_rlo (by decide) (by decide)) (p .obs_rhi (by decide) (by decide))

end Ledger
