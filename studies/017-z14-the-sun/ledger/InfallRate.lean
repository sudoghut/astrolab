/-
Ledger entry z14.infall_rate (Z14 README 2.1 S7).

A kilogram falling from rest far away and stopping at the Sun's visible surface releases at most GM/R (matter arriving
with its own speed, or sinking below the surface, could release more: the statement is about this case). To supply the power
L_iso (z14.luminosity_iso) with R from z14.radius and GM from z12.sun_gm, at least L R / GM = 1.32e15 kg would
have to fall every second; or the Sun's total power is below 3.02e26 W, or the Earth's orbit at the
epochs used was not the one Z12 measured. No G enters. Numbers in run.py (results/lean.json: mdot_e12).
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

/-- The atoms of entry z14.infall_rate. -/
structure Vocab where
  /-- The Sun's isotropic-equivalent luminosity lies between 3.02e26 and 4.04e26 W. -/
  LumAsStated : Prop
  /-- The radius of the Sun's visible disc lies between 620100 and 712300 km. -/
  RadiusAsStated : Prop
  /-- The Earth's orbit at the epochs of the measurements used (the irradiance 2003-2026, the angular radii back to the nineteenth century) was the one Z12 measured for 1977-1995: the same semi-major axis and ellipse. -/
  OrbitSame : Prop
  /-- The Sun's GM lies in the interval of z12.sun_gm. -/
  GmAsStated : Prop
  /-- The Sun sends per unit solid angle as much in every direction as towards the Earth's orbit, or more. -/
  Isotropic : Prop
  /-- Infall from rest, stopping at the visible surface, powering the Sun needs at least 1.32e15 kg per second. -/
  Result : Prop

/-- The premises of entry z14.infall_rate. -/
inductive Field where
  /-- DER[z14.luminosity_iso] the isotropic-equivalent luminosity lies between 3.02e26 and 4.04e26 W, or the Earth's orbit then was not Z12's -/
  | der_lum
  /-- DER[z14.radius] the radius lies between 620100 and 712300 km, or the Earth's orbit then was not Z12's -/
  | der_radius
  /-- DER[z12.sun_gm] the Sun's GM lies in Z12's interval -/
  | der_gm
  /-- MATH mdot = L_lo R_lo / GM_hi: 3.02e26 x 6.201e8 / 1.418589e20 kg/s, at least 1320e12 kg/s -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_lum => .der
  | .der_radius => .der
  | .der_gm => .der
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_lum, v => v.LumAsStated ∨ ¬ v.OrbitSame
  | .der_radius, v => v.RadiusAsStated ∨ ¬ v.OrbitSame
  | .der_gm, v => v.GmAsStated
  | .math_step, v => v.LumAsStated → v.RadiusAsStated → v.GmAsStated → v.Isotropic → v.Result

/-- Infall powering the Sun needs at least 1.32e15 kg per second, or the Sun's total power is below 3.02e26 W, or the Earth's orbit then was not Z12's. -/
def Conclusion (v : Vocab) : Prop := v.Result ∨ ¬ v.Isotropic ∨ ¬ v.OrbitSame

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.OrbitSame).elim
    (fun hd => (Classical.em v.Isotropic).elim
      (fun hi => Or.inl (p .math_step (Or.resolve_right (p .der_lum) (fun h => h hd))
        (Or.resolve_right (p .der_radius) (fun h => h hd)) (p .der_gm) hi))
      (fun hi => Or.inr (Or.inl hi)))
    (fun hd => Or.inr (Or.inr hd))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, True, False, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, True, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, True, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, True, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, True, False, True, False⟩ (by simp [prem])

theorem der_lum_needed : ¬ ∀ v, Without .der_lum v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_radius_needed : ¬ ∀ v, Without .der_radius v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_gm_needed : ¬ ∀ v, Without .der_gm v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
