/-
Ledger entry z12.sun_mass (Z12 README 2.1 S5; amendment 2 moves it to the inference frontier).

With G from CODATA 2022 (cited, not recomputed), the Sun's mass lies between 1.41177e+30 and 2.12569e+30 kg,
and with it each planet's mass is its ratio (z12.planet_masses) times the Sun's. G is measured with torsion
balances, between masses of kilograms over centimetres to metres; the fit measures only GM. Using the laboratory
G for the Sun extrapolates it outside its tested domain, as K04 does for decay rates over billions of years.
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

/-- The atoms of entry z12.sun_mass. -/
structure Vocab where
  /-- The Sun's GM lies in the stated interval. -/
  GmAsStated : Prop
  /-- G lies within 5 sigma of its CODATA 2022 value. -/
  GravConst : Prop
  /-- The laboratory G holds for the Sun and the planets. -/
  GUniversal : Prop
  /-- The Sun's mass lies in the stated interval. -/
  MassAsStated : Prop

/-- The premises of entry z12.sun_mass. -/
inductive Field where
  /-- DER[z12.sun_gm] the Sun's GM lies between 9.423684e+10 and 1.418589e+11 km^3 s^-2 -/
  | der_gmasstated
  /-- LAW[K03] G = 6.67430(15) x 10^-11 m^3 kg^-1 s^-2, CODATA 2022, cited and not recomputed -/
  | law_gravconst
  /-- EXTRAP the constant G measured with torsion balances between laboratory masses holds for the Sun and the planets, laboratory G used outside its tested domain -/
  | extrap_guniversal
  /-- MATH M = GM / G with G at its CODATA value +- 5 sigma, at the least favourable ends; computed in run.py -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_gmasstated => .der
  | .law_gravconst => .law
  | .extrap_guniversal => .extrap
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_gmasstated, v => v.GmAsStated
  | .law_gravconst, v => v.GravConst
  | .extrap_guniversal, v => v.GUniversal
  | .math_step, v => v.GmAsStated → v.GravConst → v.GUniversal → v.MassAsStated

/-- The Sun's mass lies between 1.41177e+30 and 2.12569e+30 kg. -/
def Conclusion (v : Vocab) : Prop := v.MassAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_step (p .der_gmasstated) (p .law_gravconst) (p .extrap_guniversal)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, False, False⟩ (by simp [prem])

theorem der_gmasstated_needed : ¬ ∀ v, Without .der_gmasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_gravconst_needed : ¬ ∀ v, Without .law_gravconst v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem extrap_guniversal_needed : ¬ ∀ v, Without .extrap_guniversal v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Beyond the frontier: without the EXTRAP premise the conclusion does not follow. -/
theorem certain_insufficient : ¬ ∀ v, Certain v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False, False⟩
    (by intro f h1 h2; cases f <;> simp_all [prem, cls])

end Ledger
