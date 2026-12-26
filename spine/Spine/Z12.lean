module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.SpecialFunctions.Sqrt
public import Mathlib.Analysis.Real.Pi.Bounds

/-!
# Z12 argument spine: from the fitted motion to the scale of the Solar System

The fit itself (sections 4–7) is numerical: its results enter here as hypotheses named after the ledger entries
they come from (`z12.gravity_index`, `z12.earth_orbit`, `z12.light_time`). What follows from them is proved:
the period law of section 6, the light time and the astronomical unit of section 8, the comparison with Z11's
distance, and the Sun's GM of section 9. Every declaration here is proved; nothing is assumed beyond Lean's and
Mathlib's foundations.
-/

@[expose] public section

namespace Z12
open Real

/-- Section 6: a body on a circle of radius `a` turning at `n` radians per day needs an acceleration `n² a`
toward the centre; the pull supplies `μ a^(−q)`. If the two are equal, `n² = μ a^(−(q+1))`. -/
theorem circular_rate (μ a n q : ℝ) (ha : 0 < a) (h : n ^ 2 * a = μ * a ^ (-q)) :
    n ^ 2 = μ * a ^ (-(q + 1)) := by
  have hs : a ^ (-(q + 1)) = a ^ (-q) / a := by
    rw [show -(q + 1) = -q - 1 by ring, rpow_sub ha, rpow_one]
  rw [hs, ← mul_div_assoc, eq_div_iff ha.ne']
  exact h

/-- Section 6: so the ratio of two such rates depends on `q` only through the ratio of the radii:
`(n₁/n₂)² = (a₂/a₁)^(q+1)`. This is why the spread of the planets' distances measures `q`. -/
theorem rate_ratio (μ a₁ a₂ n₁ n₂ q : ℝ) (h₁ : 0 < a₁) (h₂ : 0 < a₂) (hμ : 0 < μ)
    (e₁ : n₁ ^ 2 = μ * a₁ ^ (-(q + 1))) (e₂ : n₂ ^ 2 = μ * a₂ ^ (-(q + 1))) :
    n₁ ^ 2 / n₂ ^ 2 = (a₂ / a₁) ^ (q + 1) := by
  rw [e₁, e₂, div_rpow h₂.le h₁.le, rpow_neg h₁.le, rpow_neg h₂.le]
  have p₁ : 0 < a₁ ^ (q + 1) := rpow_pos_of_pos h₁ _
  have p₂ : 0 < a₂ ^ (q + 1) := rpow_pos_of_pos h₂ _
  field_simp

/-- Section 8: light time across the Earth's semi-major axis, T = τ a_E × 86 400 s, from τ (days per U,
`z12.light_time`'s fit input) and a_E (in U, `z12.earth_orbit`). -/
theorem light_time (τ aE : ℝ) (hτ : 0.005152550 ≤ τ ∧ τ ≤ 0.005905184)
    (haE : 1.00001299 ≤ aE ∧ aE ≤ 1.00001383) :
    445.186 ≤ τ * aE * 86400 ∧ τ * aE * 86400 ≤ 510.216 := by
  obtain ⟨h1, h2⟩ := hτ
  obtain ⟨h3, h4⟩ := haE
  have l := mul_le_mul h1 h3 (by norm_num) (by linarith)
  have u := mul_le_mul h2 h4 (by linarith) (by norm_num)
  constructor <;> nlinarith

/-- Section 8: the astronomical unit is the distance light covers in T, AU = c T with c = 299 792.458 km/s. -/
theorem au_interval (T AU : ℝ) (hT : 445.186 ≤ T ∧ T ≤ 510.216) (hAU : AU = 299792.458 * T) :
    133.4e6 ≤ AU ∧ AU ≤ 153.0e6 := by
  subst hAU
  obtain ⟨h1, h2⟩ := hT
  constructor <;> nlinarith

/-- Section 8: Z11's distance is the longitude-averaged one, which for an ellipse is the semi-minor axis
b = AU √(1 − e²). With e from `z12.earth_orbit`, b lies inside Z11's 107.4–185.1 million km. -/
theorem inside_z11 (AU e b : ℝ) (hAU : 133.4e6 ≤ AU ∧ AU ≤ 153.0e6) (he : 0.016711 ≤ e ∧ e ≤ 0.016713)
    (hb : b = AU * √(1 - e ^ 2)) :
    107.4e6 ≤ b ∧ b ≤ 185.1e6 := by
  subst hb
  obtain ⟨h1, h2⟩ := hAU
  obtain ⟨h3, h4⟩ := he
  have hx0 : 0 ≤ 1 - e ^ 2 := by nlinarith
  have hx1 : 1 - e ^ 2 ≤ 1 := by nlinarith
  have hlo : 0.9997 ≤ √(1 - e ^ 2) := by
    rw [le_sqrt (by norm_num) hx0]
    nlinarith
  have hhi : √(1 - e ^ 2) ≤ 1 := by
    rw [sqrt_le_one]
    exact hx1
  constructor
  · nlinarith [mul_le_mul h1 hlo (by norm_num) (by linarith)]
  · nlinarith [mul_le_mul h2 hhi (sqrt_nonneg _) (by norm_num)]

/-- Section 9: the Sun's GM in km³ s⁻², GM = μ☉ (AU / a_E)³ / 86 400², with μ☉ = (2π/365.25)² U³ d⁻² the
constant that defines U (section 2). The factor a_E^(2−q), within 2 × 10⁻¹¹ of 1, is left out as in the text. -/
theorem sun_gm (AU aE GM : ℝ) (hAU : 133.4e6 ≤ AU ∧ AU ≤ 153.0e6)
    (haE : 1.00001299 ≤ aE ∧ aE ≤ 1.00001383)
    (hGM : GM = (2 * π / 365.25) ^ 2 * (AU / aE) ^ 3 / 86400 ^ 2) :
    9.4e10 ≤ GM ∧ GM ≤ 1.42e11 := by
  subst hGM
  obtain ⟨h1, h2⟩ := hAU
  obtain ⟨h3, h4⟩ := haE
  have hp1 := pi_gt_d6
  have hp2 := pi_lt_d6
  have ha0 : 0 < aE := by linarith
  have hulo : 133.398e6 ≤ AU / aE := by
    rw [le_div_iff₀ ha0]; nlinarith
  have huhi : AU / aE ≤ 153.0e6 := by
    rw [div_le_iff₀ ha0]; nlinarith
  have hu0 : 0 ≤ AU / aE := by linarith
  have c1 : (133.398e6 : ℝ) ^ 3 ≤ (AU / aE) ^ 3 := pow_le_pow_left₀ (by norm_num) hulo 3
  have c2 : (AU / aE) ^ 3 ≤ (153.0e6 : ℝ) ^ 3 := pow_le_pow_left₀ hu0 huhi 3
  have m1 : (2 * 3.141592 / 365.25) ^ 2 ≤ (2 * π / 365.25) ^ 2 :=
    pow_le_pow_left₀ (by norm_num) (by rw [div_le_div_iff_of_pos_right (by norm_num)]; linarith) 2
  have m2 : (2 * π / 365.25) ^ 2 ≤ (2 * 3.141593 / 365.25) ^ 2 :=
    pow_le_pow_left₀ (by positivity) (by rw [div_le_div_iff_of_pos_right (by norm_num)]; linarith) 2
  constructor
  · rw [le_div_iff₀ (by norm_num)]
    nlinarith [mul_le_mul m1 c1 (by norm_num) (by positivity)]
  · rw [div_le_iff₀ (by norm_num)]
    nlinarith [mul_le_mul m2 c2 (by positivity) (by norm_num)]

/-- The chain of sections 8 and 9, with the fit's results as named hypotheses: `hτ` the light-time constant and
`haE` the Earth's semi-major axis in U (both 5σ plus the largest variant), `he` the eccentricity. -/
theorem scale (τ aE e T AU b GM : ℝ)
    (hτ : 0.005152550 ≤ τ ∧ τ ≤ 0.005905184)
    (haE : 1.00001299 ≤ aE ∧ aE ≤ 1.00001383)
    (he : 0.016711 ≤ e ∧ e ≤ 0.016713)
    (hT : T = τ * aE * 86400) (hAU : AU = 299792.458 * T) (hb : b = AU * √(1 - e ^ 2))
    (hGM : GM = (2 * π / 365.25) ^ 2 * (AU / aE) ^ 3 / 86400 ^ 2) :
    (133.4e6 ≤ AU ∧ AU ≤ 153.0e6) ∧ (107.4e6 ≤ b ∧ b ≤ 185.1e6) ∧ (9.4e10 ≤ GM ∧ GM ≤ 1.42e11) := by
  have hT' := light_time τ aE hτ haE
  rw [← hT] at hT'
  have hA := au_interval T AU hT' hAU
  exact ⟨hA, inside_z11 AU e b hA he hb, sun_gm AU aE GM hA haE hGM⟩

end Z12
