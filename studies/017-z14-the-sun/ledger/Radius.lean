/-
Ledger entry z14.radius (Z14 README 2.1 S4).

R = a sin(alpha) with alpha from z14.angular_radius and a from z12.au_km at the least favourable ends: the radius of
the Sun's visible disc lies between 620100 and 712300 km, or the Earth's orbit at the epochs of the angular radii (the nineteenth century to 2015) was not the one Z12
measured for 1977-1995. Numbers in run.py (results/lean.json).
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

/-- The atoms of entry z14.radius. -/
structure Vocab where
  /-- The Sun's angular radius at the Earth's mean distance lies between 958.41 and 960.44 arcsec. -/
  AlphaAsStated : Prop
  /-- Earth's semi-major axis lies in the interval of z12.au_km. -/
  AuAsStated : Prop
  /-- The Earth's orbit at the epochs of the measurements used (the irradiance 2003-2026, the angular radii back to the nineteenth century) was the one Z12 measured for 1977-1995: the same semi-major axis and ellipse. -/
  OrbitSame : Prop
  /-- The radius of the Sun's visible disc lies between 620100 and 712300 km. -/
  RadiusAsStated : Prop

/-- The premises of entry z14.radius. -/
inductive Field where
  /-- DER[z14.angular_radius] the angular radius lies between 958.41 and 960.44 arcsec -/
  | der_alpha
  /-- DER[z12.au_km] Earth's semi-major axis lies in Z12's interval -/
  | der_au
  /-- MATH R = a sin(alpha) at the least favourable ends, rounded outward to 100 km -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_alpha => .der
  | .der_au => .der
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_alpha, v => v.AlphaAsStated
  | .der_au, v => v.AuAsStated
  | .math_step, v => v.AlphaAsStated → v.AuAsStated → v.OrbitSame → v.RadiusAsStated

/-- The radius of the Sun's visible disc lies between 620100 and 712300 km, or the Earth's orbit at the epochs used was not Z12's. -/
def Conclusion (v : Vocab) : Prop := v.RadiusAsStated ∨ ¬ v.OrbitSame

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.OrbitSame).elim
    (fun hd => Or.inl (p .math_step (p .der_alpha) (p .der_au) hd))
    (fun hd => Or.inr hd)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, True, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, True, False⟩ (by simp [prem])

theorem der_alpha_needed : ¬ ∀ v, Without .der_alpha v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_au_needed : ¬ ∀ v, Without .der_au v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
