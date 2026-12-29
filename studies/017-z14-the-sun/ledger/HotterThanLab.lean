/-
Ledger entry z14.hotter_than_lab (Z14 README 2.1 S3, amendment 1 in 4.8).

From z14.tsi and z14.angular_radius the mean intensity of the visible disc, F / (pi sin^2 alpha), is at least
1.98e7 W m^-2 sr^-1 (no distance enters). A thermal emitter at the top of the laboratory's tested domain for
Planck's law (the aluminium point, 933.473 K, the top of gas thermometry) sends at most sigma T^4 / pi = 1.38e4
W m^-2 sr^-1. So part of the layers the light leaves from is hotter than 933.473 K, or not all of the light is
thermal emission, or the Earth's orbit then was not Z12's (the escape clause of z14.tsi). Numbers in run.py
(results/lean.json).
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

/-- The atoms of entry z14.hotter_than_lab. -/
structure Vocab where
  /-- The irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m^-2 on every valid day. -/
  TsiAsStated : Prop
  /-- The Sun's angular radius at the Earth's mean distance lies between 958.41 and 960.44 arcsec. -/
  AlphaAsStated : Prop
  /-- The most intensity a thermal emitter at 933.473 K can send, in kW m^-2 sr^-1, rounded up. -/
  i_lab_kw : Nat
  /-- The brightest of the layers the Sun's light leaves from emits thermally. -/
  Thermal : Prop
  /-- Part of the layers the Sun's light leaves from is hotter than 933.473 K. -/
  Hotter : Prop
  /-- The Earth's orbit at the epochs of the measurements used (the irradiance 2003-2026, the angular radii back to the nineteenth century) was the one Z12 measured for 1977-1995: the same semi-major axis and ellipse. -/
  OrbitSame : Prop

/-- The premises of entry z14.hotter_than_lab. -/
inductive Field where
  /-- DER[z14.tsi] the irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m^-2, or the Earth's orbit then was not Z12's -/
  | der_tsi
  /-- DER[z14.angular_radius] the angular radius lies between 958.41 and 960.44 arcsec -/
  | der_alpha
  /-- LAW[K05] thermal emission at T sends at most sigma T^4 / pi per steradian, tested up to 933.473 K NUM[results/lean.json:i_lab_kw <= 14] -/
  | law_planck
  /-- MATH the disc integral pi sin^2(alpha): mean intensity F / (pi sin^2 alpha) at least 19810 kW m^-2 sr^-1 at the least favourable ends, above 14; intensity rises with T (README 4.2) -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_tsi => .der
  | .der_alpha => .der
  | .law_planck => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_tsi, v => v.TsiAsStated ∨ ¬ v.OrbitSame
  | .der_alpha, v => v.AlphaAsStated
  | .law_planck, v => v.i_lab_kw ≤ 14
  | .math_step, v => v.TsiAsStated → v.AlphaAsStated → v.i_lab_kw ≤ 14 → v.Thermal → v.Hotter

/-- Part of the layers the Sun's light leaves from is hotter than 933.473 K, or not all of the light is thermal emission, or the Earth's orbit then was not Z12's. -/
def Conclusion (v : Vocab) : Prop := v.Hotter ∨ ¬ v.Thermal ∨ ¬ v.OrbitSame

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v := fun v p =>
  (Classical.em v.OrbitSame).elim
    (fun hd => (Classical.em v.Thermal).elim
      (fun ht => Or.inl (p .math_step (Or.resolve_right (p .der_tsi) (fun h => h hd)) (p .der_alpha)
        (p .law_planck) ht))
      (fun ht => Or.inr (Or.inl ht)))
    (fun hd => Or.inr (Or.inr hd))

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, 0, True, False, True⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, 14, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, 0, True, False, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, 0, True, False, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, 0, True, False, True⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, 0, True, False, True⟩ (by simp [prem])

theorem der_tsi_needed : ¬ ∀ v, Without .der_tsi v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, 14, True, False, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem der_alpha_needed : ¬ ∀ v, Without .der_alpha v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, 14, True, False, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem law_planck_needed : ¬ ∀ v, Without .law_planck v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, 100, True, False, True⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, 14, True, False, True⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => final v (fun f => p f (by cases f <;> decide) (by cases f <;> decide))

end Ledger
