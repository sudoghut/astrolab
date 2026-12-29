/-
Ledger entry z13.zircon_age (Z13 README 2.1 S2).

A fragment of zircon now in a metasedimentary rock of the Jack Hills (RSES58 z6.10d) formed at least 4103.5 Myr
ago, or the uranium decay rates were not constant over that time, or its U-Pb system was not closed; its two
uranium clocks agree within 5 sigma. The numbers are computed in run.py (results/lean.json), in tenths of a Myr.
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

/-- The atoms of entry z13.zircon_age. -/
structure Vocab where
  /-- The difference of the two uranium clock readings of the fragment in units of its sigma, times 100, rounded up. -/
  zdelta_centi : Nat
  /-- Lower end, in 0.1 Myr, of the fragment 207Pb/206Pb age under the nominal laboratory decay constants: ratio and assumed U at their 5 sigma low ends, ratio lowered by the 0.69 percent floor, minus the largest variant shift. -/
  age_lower_dmyr : Nat
  /-- Largest downward shift, in 0.1 Myr, of that age when the two half-lives move to their 5 sigma ends. -/
  decay_shift_dmyr : Nat
  /-- The uranium decay rates have been those measured in the laboratory since the fragment closed. -/
  RatesConstant : Prop
  /-- The U-Pb system of the fragment stayed closed since it formed. -/
  Closed : Prop
  /-- The fragment formed at least 4103.5 Myr ago. -/
  Older : Prop

/-- The premises of entry z13.zircon_age. -/
inductive Field where
  /-- OBS Keller et al. 2019 CA-ID-TIMS ratios 206Pb/238U and 207Pb/235U of residue RSES58 z6.10d with errors and correlation: the two clock readings differ by 0.24 sigma or less NUM[results/lean.json:zircon_abs_z_centi <= 24] -/
  | obs_concord
  /-- OBS the same residue: 207Pb/206Pb at its 5 sigma low end with U = 137.818 at its 5 sigma low end and the 0.69 percent floor gives at least this age under nominal decay constants NUM[results/lean.json:zircon.lower_nominal_dmyr >= 41298] -/
  | obs_ratio
  /-- LAW[K04] U-238 and U-235 half-lives measured in the laboratory (Jaffey et al. 1971) at their 5 sigma ends move that age down by at most this much, worst of four corners NUM[results/lean.json:zircon.decay_shift_dmyr <= 263] -/
  | law_decay
  /-- MATH with constant decay rates and a closed system the 207Pb/206Pb age is the age (README 4.2), so the fragment is at least 41298 - 263 = 41035 tenths of a Myr old -/
  | math_age
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_concord => .obs
  | .obs_ratio => .obs
  | .law_decay => .law
  | .math_age => .math

def prem : Field → Vocab → Prop
  | .obs_concord, v => v.zdelta_centi ≤ 24
  | .obs_ratio, v => v.age_lower_dmyr ≥ 41298
  | .law_decay, v => v.decay_shift_dmyr ≤ 263
  | .math_age, v => v.RatesConstant → v.Closed → v.age_lower_dmyr ≥ 41298 → v.decay_shift_dmyr ≤ 263 → v.Older

/-- The two clocks agree within 5 sigma, and the fragment formed at least 4103.5 Myr ago or the decay rates were not constant or the system was not closed. -/
def Conclusion (v : Vocab) : Prop := v.zdelta_centi ≤ 500 ∧ (v.Older ∨ ¬ v.RatesConstant ∨ ¬ v.Closed)

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => ⟨Nat.le_trans (p .obs_concord) (by decide),
    (Classical.em v.RatesConstant).elim
      (fun hr => (Classical.em v.Closed).elim
        (fun hc => Or.inl (p .math_age hr hc (p .obs_ratio) (p .law_decay)))
        (fun hc => Or.inr (Or.inr hc)))
      (fun hr => Or.inr (Or.inl hr))⟩

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨0, 41298, 263, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 41298, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 0, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨0, 0, 1000, True, True, False⟩ (by simp [prem])

theorem obs_concord_needed : ¬ ∀ v, Without .obs_concord v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨1000, 41298, 0, True, True, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem obs_ratio_needed : ¬ ∀ v, Without .obs_ratio v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 0, 0, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_decay_needed : ¬ ∀ v, Without .law_decay v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 41298, 1000, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_age_needed : ¬ ∀ v, Without .math_age v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨0, 41298, 0, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => ⟨Nat.le_trans (p .obs_concord (by decide) (by decide)) (by decide),
    (Classical.em v.RatesConstant).elim
      (fun hr => (Classical.em v.Closed).elim
        (fun hc => Or.inl (p .math_age (by decide) (by decide) hr hc
          (p .obs_ratio (by decide) (by decide)) (p .law_decay (by decide) (by decide))))
        (fun hc => Or.inr (Or.inr hc)))
      (fun hr => Or.inr (Or.inl hr))⟩

end Ledger
