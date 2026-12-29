/-
Ledger entry z14.luminosity_iso (Z14 README 2.1 S5).

L_iso = 4 pi a^2 F, with F from z14.tsi and a from z12.au_km at the least favourable ends: the power the Sun
would send if it sent in every direction what it sends towards the Earth lies between 3.02e26 and 4.04e26 W,
or the Earth's orbit at the epochs used was not Z12's. Numbers in run.py (results/lean.json).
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

/-- The atoms of entry z14.luminosity_iso. -/
structure Vocab where
  /-- The irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m^-2 on every valid day. -/
  TsiAsStated : Prop
  /-- Earth's semi-major axis lies in the interval of z12.au_km. -/
  AuAsStated : Prop
  /-- The flux of a source falls off as the inverse square of the distance (no loss on the way). -/
  InverseSquare : Prop
  /-- The Earth's orbit at the epochs of the measurements used (the irradiance 2003-2026, the angular radii back to the nineteenth century) was the one Z12 measured for 1977-1995: the same semi-major axis and ellipse. -/
  OrbitSame : Prop
  /-- The Sun's isotropic-equivalent luminosity lies between 3.02e26 and 4.04e26 W. -/
  LumAsStated : Prop

/-- The premises of entry z14.luminosity_iso. -/
inductive Field where
  /-- DER[z14.tsi] the irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m^-2, or the Earth's orbit then was not Z12's -/
  | der_tsi
  /-- DER[z12.au_km] Earth's semi-major axis lies in Z12's interval -/
  | der_au
  /-- LAW[K05] the inverse-square dilution of radiated flux through spheres around the source -/
  | law_dilution
  /-- MATH L_iso = 4 pi a^2 F at the least favourable ends: 3020e23 to 4031e23 W -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_tsi => .der
  | .der_au => .der
  | .law_dilution => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_tsi, v => v.TsiAsStated ∨ ¬ v.OrbitSame
  | .der_au, v => v.AuAsStated
  | .law_dilution, v => v.InverseSquare
  | .math_step, v => v.TsiAsStated → v.AuAsStated → v.InverseSquare → v.OrbitSame → v.LumAsStated

/-- The Sun's isotropic-equivalent luminosity lies between 3.02e26 and 4.04e26 W, or the Earth's orbit at the epochs used was not Z12's. -/
def Conclusion (v : Vocab) : Prop := v.LumAsStated ∨ ¬ v.OrbitSame

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.OrbitSame).elim
    (fun hd => Or.inl (p .math_step (Or.resolve_right (p .der_tsi) (fun h => h hd)) (p .der_au) (p .law_dilution) hd))
    (fun hd => Or.inr hd)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, False, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, False, True, False⟩ (by simp [prem])

theorem der_tsi_needed : ¬ ∀ v, Without .der_tsi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_au_needed : ¬ ∀ v, Without .der_au v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_dilution_needed : ¬ ∀ v, Without .law_dilution v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
