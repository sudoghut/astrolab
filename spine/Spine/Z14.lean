module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-!
# Z14 argument spine: the Sun's brightness, size and power

The chapter measures two things at the Earth: the flux `F` from the Sun (the total solar irradiance) and the
angular radius `α` of its visible disc. A disc of angular radius `α` whose every point sends at most `Imax` per
steradian delivers at most `Imax · π sin²α` (the disc integral, section 6), so the disc's mean intensity
`F / (π sin²α)` is a lower bound on what its brightest part sends. A thermal emitter at temperature `T` sends
at most `σ T⁴ / π` (K05). When the measured lower bound exceeds what an emitter at the top of the laboratory's
tested domain can send, the brightest layer is hotter than that (section 7).

Sections 10 and 11 are the energy account: a store of at most `ε` joules per kilogram in a mass `M` keeps a power
`L` for at most `ε M / L`; matter falling onto a body of radius `R` releases at most `GM/R` per kilogram, so a
power `L` fed by infall needs at least `L R / GM` kilograms per second. Section 12: without a structure, the
energy a contracting body releases has no upper bound (a shell falling onto a small enough core releases as much
as you like).

The measured numbers enter as named hypotheses; their values and the ledger bounds are in the study's results.
Every declaration here is proved; nothing is assumed beyond Lean's and Mathlib's foundations.
-/

@[expose] public section

namespace Z14
open Real

/-- Section 6: the disc integral. Over a disc of angular radius `α` the factor `cos θ` (projection onto the
detector) times the solid angle element `2π sin θ dθ` integrates to `π sin²α`. -/
theorem disc_integral (α : ℝ) : ∫ θ in (0 : ℝ)..α, 2 * π * sin θ * cos θ = π * sin α ^ 2 := by
  have h : ∀ x ∈ Set.uIcc (0 : ℝ) α,
      HasDerivAt (fun θ => π * (sin θ * sin θ)) (2 * π * sin x * cos x) x := by
    intro x _
    have := HasDerivAt.const_mul π (HasDerivAt.mul (hasDerivAt_sin x) (hasDerivAt_sin x))
    convert this using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt h (by apply Continuous.intervalIntegrable; fun_prop)]
  simp only [sin_zero, mul_zero, sub_zero]
  ring

/-- Section 6: if the flux is at most `Imax · π sin²α`, the brightest part sends at least the mean intensity
`F / (π sin²α)`. -/
theorem mean_le_max (F Imax α : ℝ) (hα : 0 < sin α) (hdisc : F ≤ Imax * (π * sin α ^ 2)) :
    F / (π * sin α ^ 2) ≤ Imax := by
  have hp : 0 < π * sin α ^ 2 := mul_pos pi_pos (pow_pos hα 2)
  rw [div_le_iff₀ hp]
  exact hdisc

/-- Section 7: the measured lower ends `Flo ≤ F` and `sin α ≤ shi` bound the mean intensity from below, with
no distance in it. -/
theorem mean_lower (F Flo α shi : ℝ) (hFlo : 0 < Flo) (hF : Flo ≤ F) (hα : 0 < sin α) (hshi : sin α ≤ shi) :
    Flo / (π * shi ^ 2) ≤ F / (π * sin α ^ 2) := by
  have h1 : 0 < π * sin α ^ 2 := mul_pos pi_pos (pow_pos hα 2)
  have h2 : π * sin α ^ 2 ≤ π * shi ^ 2 := by
    have : sin α ^ 2 ≤ shi ^ 2 := pow_le_pow_left₀ hα.le hshi 2
    nlinarith [pi_pos]
  calc Flo / (π * shi ^ 2) ≤ Flo / (π * sin α ^ 2) := div_le_div_of_nonneg_left hFlo.le h1 h2
    _ ≤ F / (π * sin α ^ 2) := div_le_div_of_nonneg_right hF h1.le

/-- Section 7: an emitter that sends more than a thermal emitter at `Tlab` can, and is itself thermal at `T`,
is hotter than `Tlab`. -/
theorem hotter (σ T Tlab I : ℝ) (hσ : 0 < σ) (hT : 0 ≤ T)
    (hthermal : I ≤ σ * T ^ 4 / π) (hgap : σ * Tlab ^ 4 / π < I) : Tlab < T := by
  have h : σ * Tlab ^ 4 / π < σ * T ^ 4 / π := lt_of_lt_of_le hgap hthermal
  have h' : Tlab ^ 4 < T ^ 4 := by
    have := (div_lt_div_iff_of_pos_right pi_pos).1 h
    exact lt_of_mul_lt_mul_left this hσ.le
  by_contra hlt
  have hle : T ≤ Tlab := not_lt.1 hlt
  rcases le_or_gt 0 Tlab with h0 | h0
  · exact absurd h' (not_lt.2 (pow_le_pow_left₀ hT hle 4))
  · linarith

/-- Section 10: a store of at most `ε M` joules spent at a power of at least `Llo` lasts at most `ε M / Llo`. -/
theorem store_lifetime (ε M L Llo E t : ℝ) (hLlo : 0 < Llo) (hL : Llo ≤ L) (ht : 0 ≤ t)
    (hE : E ≤ ε * M) (hspent : t * L ≤ E) : t ≤ ε * M / Llo := by
  rw [le_div_iff₀ hLlo]
  nlinarith

/-- Section 11: a kilogram falling from rest at distance `r ≥ R` onto the surface `R` releases
`GM (1/R − 1/r)`, at most `GM / R`. -/
theorem infall_release_le (GM R r : ℝ) (hGM : 0 < GM) (hR : 0 < R) (hr : R ≤ r) :
    GM * (1 / R - 1 / r) ≤ GM / R := by
  have : 0 < 1 / r := one_div_pos.2 (lt_of_lt_of_le hR hr)
  have h : GM * (1 / R - 1 / r) = GM / R - GM * (1 / r) := by ring
  rw [h]
  nlinarith

/-- Section 11: a power `L` fed by infall that releases at most `GM / R` per kilogram needs at least
`L R / GM` kilograms per second. -/
theorem infall_rate (L GM R mdot : ℝ) (hGM : 0 < GM) (hR : 0 < R) (hfeed : L ≤ mdot * (GM / R)) :
    L * R / GM ≤ mdot := by
  rw [div_le_iff₀ hGM]
  have : L * R ≤ mdot * (GM / R) * R := mul_le_mul_of_nonneg_right hfeed hR.le
  calc L * R ≤ mdot * (GM / R) * R := this
    _ = mdot * GM := by field_simp

/-- Section 12: without a structure, contraction releases as much as you like. A shell of mass `m` falling from
radius `R` onto a core of mass `M − m` at radius `r` releases `G (M − m) m (1/r − 1/R)`; for every bound `B`
some `r` between 0 and `R` exceeds it. -/
theorem contraction_unbounded (G M m R B : ℝ) (hk : 0 < G * (M - m) * m) (hR : 0 < R) :
    ∃ r, 0 < r ∧ r < R ∧ B < G * (M - m) * m * (1 / r - 1 / R) := by
  set k := G * (M - m) * m with hkdef
  set x := |B| / k + 1 / R + 1 with hx
  have hB : 0 ≤ |B| / k := div_nonneg (abs_nonneg B) hk.le
  have hxpos : 0 < x := by have := one_div_pos.2 hR; linarith
  refine ⟨1 / x, one_div_pos.2 hxpos, ?_, ?_⟩
  · rw [div_lt_iff₀ hxpos]
    have : 1 / R < x := by linarith
    rw [div_lt_iff₀ hR] at this
    linarith
  · rw [one_div_one_div]
    have e : k * (x - 1 / R) = |B| + k := by
      rw [hx]; field_simp; ring
    rw [e]
    have := le_abs_self B
    linarith

/-- The chain of sections 6, 7, 10 and 11. Measured: `Flo ≤ F` (`hF`), `sin α ≤ shi` (`hshi`), `Llo ≤ L`
(`hL`), `Rlo ≤ R` (`hR`), `GM ≤ GMhi` (`hGM`), `M ≤ Mhi` (`hM`, which needs the laboratory G). Laws: the
brightest layer of the disc, at temperature `T`, is a thermal emitter (`hthermal`, K05 used at the Sun's
temperature); a chemical store holds at most `ε` per kilogram (`hstore`, K06); infall releases at most `GM / R`
per kilogram (`hfeed`). The measured gap `hgap` is a number in the study's results. Then the brightest layer is
hotter than `Tlab`, a chemical store lasts at most `ε Mhi / Llo`, and infall needs at least `Llo Rlo / GMhi`
kilograms per second. -/
theorem sun (F Flo α shi Imax σ T Tlab ε M Mhi L Llo E t GM GMhi R Rlo mdot : ℝ)
    (hpos : 0 < Flo ∧ 0 < sin α ∧ 0 < σ ∧ 0 ≤ T ∧ 0 < Llo ∧ 0 ≤ ε ∧ 0 ≤ t ∧ 0 < GM ∧ 0 < Rlo)
    (hF : Flo ≤ F) (hshi : sin α ≤ shi) (hL : Llo ≤ L) (hR : Rlo ≤ R) (hGM : GM ≤ GMhi) (hM : M ≤ Mhi)
    (hdisc : F ≤ Imax * (π * sin α ^ 2))
    (hthermal : Imax ≤ σ * T ^ 4 / π)
    (hgap : σ * Tlab ^ 4 / π < Flo / (π * shi ^ 2))
    (hstore : E ≤ ε * M ∧ t * L ≤ E)
    (hfeed : L ≤ mdot * (GM / R)) :
    Tlab < T ∧ t ≤ ε * Mhi / Llo ∧ Llo * Rlo / GMhi ≤ mdot := by
  obtain ⟨hFlo, hα, hσ, hT, hLlo, hε, ht, hGM0, hRlo⟩ := hpos
  refine ⟨?_, ?_, ?_⟩
  · have h1 := mean_lower F Flo α shi hFlo hF hα hshi
    have h2 := mean_le_max F Imax α hα hdisc
    exact hotter σ T Tlab Imax hσ hT hthermal (lt_of_lt_of_le hgap (le_trans h1 h2))
  · have h := store_lifetime ε M L Llo E t hLlo hL ht hstore.1 hstore.2
    have : ε * M / Llo ≤ ε * Mhi / Llo :=
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hM hε) hLlo.le
    linarith
  · have hR0 : 0 < R := lt_of_lt_of_le hRlo hR
    have h := infall_rate L GM R mdot hGM0 hR0 hfeed
    have hGMhi : 0 < GMhi := lt_of_lt_of_le hGM0 hGM
    have : Llo * Rlo / GMhi ≤ L * R / GM := by
      calc Llo * Rlo / GMhi ≤ L * R / GMhi :=
            div_le_div_of_nonneg_right (mul_le_mul hL hR hRlo.le (le_trans hLlo.le hL)) hGMhi.le
        _ ≤ L * R / GM := div_le_div_of_nonneg_left (mul_nonneg (le_trans hLlo.le hL) hR0.le) hGM0 hGM
    linarith

end Z14
