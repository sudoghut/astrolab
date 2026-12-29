/-
Ledger entry z14.chemical_limit (Z14 README 2.1 S6).

Chemistry among neutral atoms releases at most 1e9 J per kg (K06). With the Sun's mass from z12.sun_gm and the
laboratory G (at most 2.12569e30 kg) and its power at least L_iso (z14.luminosity_iso), chemistry could keep the
Sun shining for at most eps M / L = 224000 years; or the laboratory G does not hold for the Sun, or the Sun's total
power is below 3.02e26 W (it sends less in other directions), or the Earth's orbit at the epochs used
was not the one Z12 measured. Numbers in run.py (results/lean.json: t_chem_kyr).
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

/-- The atoms of entry z14.chemical_limit. -/
structure Vocab where
  /-- The Sun's isotropic-equivalent luminosity lies between 3.02e26 and 4.04e26 W. -/
  LumAsStated : Prop
  /-- The Earth's orbit at the epochs of the measurements used (the irradiance 2003-2026, the angular radii back to the nineteenth century) was the one Z12 measured for 1977-1995: the same semi-major axis and ellipse. -/
  OrbitSame : Prop
  /-- The Sun's GM lies in the interval of z12.sun_gm. -/
  GmAsStated : Prop
  /-- Forming chemical bonds among neutral atoms releases at most 1e9 J/kg. -/
  ChemBound : Prop
  /-- G lies within 5 sigma of its CODATA 2022 value. -/
  GravConst : Prop
  /-- The laboratory G holds for the Sun. -/
  GUniversal : Prop
  /-- The Sun sends per unit solid angle as much in every direction as towards the Earth's orbit, or more. -/
  Isotropic : Prop
  /-- Chemistry could keep the Sun shining at its power for at most 224000 years. -/
  Result : Prop

/-- The premises of entry z14.chemical_limit. -/
inductive Field where
  /-- DER[z14.luminosity_iso] the isotropic-equivalent luminosity lies between 3.02e26 and 4.04e26 W, or the Earth's orbit then was not Z12's -/
  | der_lum
  /-- DER[z12.sun_gm] the Sun's GM lies in Z12's interval -/
  | der_gm
  /-- LAW[K06] chemical bonds among neutral atoms release at most 1e9 J/kg (H2 2.14e8 J/kg, NIST) -/
  | law_chem
  /-- LAW[K03] G = 6.67430(15) x 10^-11 m^3 kg^-1 s^-2, CODATA 2022, cited and not recomputed -/
  | law_grav
  /-- MATH t = eps M_hi / L_lo with M_hi = GM_hi / G_lo: 1e9 x 2.12569e30 / 3.02e26 s, at most 224 kyr -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_lum => .der
  | .der_gm => .der
  | .law_chem => .law
  | .law_grav => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_lum, v => v.LumAsStated ∨ ¬ v.OrbitSame
  | .der_gm, v => v.GmAsStated
  | .law_chem, v => v.ChemBound
  | .law_grav, v => v.GravConst
  | .math_step, v => v.LumAsStated → v.GmAsStated → v.ChemBound → v.GravConst → v.GUniversal → v.Isotropic → v.Result

/-- Chemistry could keep the Sun shining for at most 224000 years, or the laboratory G does not hold for the Sun, or the Sun's total power is below 3.02e26 W, or the Earth's orbit then was not Z12's. -/
def Conclusion (v : Vocab) : Prop := v.Result ∨ ¬ v.GUniversal ∨ ¬ v.Isotropic ∨ ¬ v.OrbitSame

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.OrbitSame).elim
    (fun hd => (Classical.em v.Isotropic).elim
      (fun hi => (Classical.em v.GUniversal).elim
        (fun hg => Or.inl (p .math_step (Or.resolve_right (p .der_lum) (fun h => h hd)) (p .der_gm)
          (p .law_chem) (p .law_grav) hg hi))
        (fun hg => Or.inr (Or.inl hg)))
      (fun hi => Or.inr (Or.inr (Or.inl hi))))
    (fun hd => Or.inr (Or.inr (Or.inr hd)))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, False, False, False, True, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, True, False, False, False, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, True, False, False, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False, True, False, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False, False, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False, False, False, True, True, False⟩ (by simp [prem])

theorem der_lum_needed : ¬ ∀ v, Without .der_lum v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_gm_needed : ¬ ∀ v, Without .der_gm v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_chem_needed : ¬ ∀ v, Without .law_chem v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_grav_needed : ¬ ∀ v, Without .law_grav v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, False, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
