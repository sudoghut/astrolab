/-
Ledger entry z12.planet_masses (Z12 README 2.1 S6, 4.6).

Mass ratios to the Sun by route (a) and route (b), and masses in kg:
Venus (a) 2.3891e-6 to 2.5235e-6; 3.372e+24 to 5.365e+24 kg; Earth+Moon (a) 2.9968e-6 to 3.1797e-6; 4.230e+24 to 6.759e+24 kg; Mars (a) 1.2902e-7 to 3.7017e-7; 1.821e+23 to 7.869e+23 kg; Jupiter (a) 9.5103e-4 to 9.5660e-4, (b) 9.53861e-4 to 9.55182e-4; 1.342e+27 to 2.034e+27 kg; Saturn (a) 2.8538e-4 to 2.8634e-4, (b) 2.85518e-4 to 2.86052e-4; 4.028e+26 to 6.087e+26 kg; Uranus (a) 3.8508e-5 to 5.6056e-5, (b) 4.19667e-5 to 4.54028e-5; 5.436e+25 to 1.192e+26 kg; Neptune (a) 1.9294e-5 to 6.6687e-5; 2.723e+25 to 1.418e+26 kg.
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

/-- The atoms of entry z12.planet_masses. -/
structure Vocab where
  /-- Within the family of pairwise power laws q lies in the stated interval and the fit passes the gates. -/
  IndexAsStated : Prop
  /-- The Sun's mass lies in the stated interval. -/
  MassAsStated : Prop
  /-- The mass ratios of the same fit of the USNO places are as computed, at 5 sigma plus the largest variant. -/
  RouteAFit : Prop
  /-- The CMC places of Callisto, Ganymede, Titan, Iapetus and Oberon are as measured. -/
  MoonPlaces : Prop
  /-- The planets' mass ratios and masses are as stated. -/
  MassesAsStated : Prop

/-- The premises of entry z12.planet_masses. -/
inductive Field where
  /-- DER[z12.gravity_index] within the family of pairwise power-law attractions q lies between 1.99999896 and 2.00000104 -/
  | der_indexasstated
  /-- DER[z12.sun_mass] the Sun's mass lies between 1.41177e+30 and 2.12569e+30 kg -/
  | der_massasstated
  /-- OBS USNO transit-circle places of the Sun and the planets 1977-1996 (CDS I/334 W1J00, W2J00) with UT1 from IERS C04, the fit of README 4.3-4.5 with amendment 1: route (a), the mass ratios mu_i of the fit -/
  | obs_routeafit
  /-- OBS CMC places of Callisto, Ganymede, Titan, Iapetus and Oberon (CDS I/256), apparent geocentric places of date -/
  | obs_moonplaces
  /-- MATH route (a) from the mutual pulls in the S2 fit; route (b) from Kepler ellipses of the moons about the planets (mean motion and semi-major axis, mu_p = n^2 a^(q+1)); intervals at 5 sigma plus variants and floors; the two routes overlap; masses in kg with the Sun's mass; computed in s12_orbits.py and run.py -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_indexasstated => .der
  | .der_massasstated => .der
  | .obs_routeafit => .obs
  | .obs_moonplaces => .obs
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_indexasstated, v => v.IndexAsStated
  | .der_massasstated, v => v.MassAsStated
  | .obs_routeafit, v => v.RouteAFit
  | .obs_moonplaces, v => v.MoonPlaces
  | .math_step, v => v.IndexAsStated → v.MassAsStated → v.RouteAFit → v.MoonPlaces → v.MassesAsStated

/-- The planets' mass ratios to the Sun (routes a and b) and masses in kg are as stated in the entry. -/
def Conclusion (v : Vocab) : Prop := v.MassesAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun v p => p .math_step (p .der_indexasstated) (p .der_massasstated) (p .obs_routeafit) (p .obs_moonplaces)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, False, False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, False, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, True, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, False, False, False⟩ (by simp [prem])

theorem der_indexasstated_needed : ¬ ∀ v, Without .der_indexasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem der_massasstated_needed : ¬ ∀ v, Without .der_massasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_routeafit_needed : ¬ ∀ v, Without .obs_routeafit v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem obs_moonplaces_needed : ¬ ∀ v, Without .obs_moonplaces v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .der_indexasstated (by decide) (by decide)) (p .der_massasstated (by decide) (by decide)) (p .obs_routeafit (by decide) (by decide)) (p .obs_moonplaces (by decide) (by decide))

end Ledger
