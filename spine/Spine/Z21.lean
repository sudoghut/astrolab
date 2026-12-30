module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

/-!
# Z21 argument spine: the sphere of geometric distances

An observer at distance `A` from the Sun's centre (along the part of its path perpendicular to the line of sight)
sees a point at distance `d` shifted by the angle `p = A / d`, the parallax (section 2.1). A true parallax is
never negative (section 3). An instrument adds an offset `c` to every measured parallax; the weighted mean of a
population's measured parallaxes is `c` plus the population's weighted mean true parallax, which is `≥ 0`, so any
population bounds `c` from above (section 4); only an upper bound on the population's true parallax bounds `c` from
below (section 5). With `c` bounded and the measuring error bounded, each source's true parallax lies in an
interval (section 6), which gives its distance (section 7) and the tolerance within which that distance is known
(section 8); the largest distance at which a source with interval width `W` still meets a tolerance `R` is
`2 (R − 1) / ((R + 1) W)` (section 9, the radius of the certainty sphere).

The measured numbers enter as named hypotheses; their values and the ledger bounds are in the study's results.
Every declaration here is proved; nothing is assumed beyond Lean's and Mathlib's foundations.
-/

@[expose] public section

namespace Z21

/-- Section 3: the parallax of a point at a positive distance, with a positive baseline, is positive. -/
theorem parallax_pos (A d : ℝ) (hA : 0 < A) (hd : 0 < d) : 0 < A / d := div_pos hA hd

/-- Section 3: so an interval of true parallaxes that lies wholly below zero cannot hold. -/
theorem no_certain_negative (p hi : ℝ) (hp : 0 ≤ p) (hhi : p ≤ hi) : ¬ hi < 0 := by
  intro h; linarith

/-- Section 4: the weighted mean of non-negative values with positive weights is non-negative. -/
theorem weighted_mean_nonneg {ι : Type*} (s : Finset ι) (w p : ι → ℝ) (hw : ∀ i ∈ s, 0 < w i)
    (hp : ∀ i ∈ s, 0 ≤ p i) : 0 ≤ (∑ i ∈ s, w i * p i) / (∑ i ∈ s, w i) := by
  apply div_nonneg
  · exact Finset.sum_nonneg (fun i hi => mul_nonneg (hw i hi).le (hp i hi))
  · exact Finset.sum_nonneg (fun i hi => (hw i hi).le)

/-- Section 4: if a population's measured mean is `Z = c + P + e` with mean true parallax `P ≥ 0` and an
error `|e| ≤ E`, then `c ≤ Z + E`, whatever the population is. -/
theorem offset_le (Z c P e E : ℝ) (hZ : Z = c + P + e) (hP : 0 ≤ P) (he : |e| ≤ E) : c ≤ Z + E := by
  have := neg_abs_le e
  linarith

/-- Section 5: the lower bound needs an upper bound `P ≤ q` on the population's mean true parallax. -/
theorem offset_ge (Z c P e E q : ℝ) (hZ : Z = c + P + e) (hP : P ≤ q) (he : |e| ≤ E) : Z - E - q ≤ c := by
  have := le_abs_self e
  linarith

/-- Section 6: a measured parallax `x = p + b + c + err` with `Clo ≤ c ≤ Chi` and `|err| ≤ ε` puts the true
parallax `p` in `[x − b − Chi − ε, x − b − Clo + ε]`. -/
theorem true_parallax_bounds (x p b c err ε Clo Chi : ℝ) (hx : x = p + b + c + err) (herr : |err| ≤ ε)
    (hClo : Clo ≤ c) (hChi : c ≤ Chi) : x - b - Chi - ε ≤ p ∧ p ≤ x - b - Clo + ε := by
  have h1 := neg_abs_le err
  have h2 := le_abs_self err
  constructor <;> linarith

/-- Section 7: a true parallax in `[lo, hi]` with `lo > 0` puts the distance `d = A / p` in `[A / hi, A / lo]`. -/
theorem distance_bounds (A d p lo hi : ℝ) (hA : 0 < A) (hlo : 0 < lo) (hplo : lo ≤ p) (hphi : p ≤ hi)
    (hd : d = A / p) : A / hi ≤ d ∧ d ≤ A / lo := by
  have hp : 0 < p := lt_of_lt_of_le hlo hplo
  subst hd
  exact ⟨div_le_div_of_nonneg_left hA.le hp hphi, div_le_div_of_nonneg_left hA.le hlo hplo⟩

/-- Section 8: the far end over the near end is `hi / lo`, so `hi ≤ R lo` means the distance is known within a
factor `R`. -/
theorem within_ratio (A lo hi R : ℝ) (hA : 0 < A) (hlo : 0 < lo) (hR : hi ≤ R * lo) (hhi : 0 < hi) :
    (A / lo) / (A / hi) ≤ R := by
  have e : (A / lo) / (A / hi) = hi / lo := by field_simp
  rw [e, div_le_iff₀ hlo]
  linarith

/-- Section 9: the radius of the certainty sphere. A source whose interval of width `W` is centred on its true
parallax `1 / D` meets the tolerance `R > 1` if `D ≤ 2 (R − 1) / ((R + 1) W)`. -/
theorem sphere_radius (D W R : ℝ) (hD : 0 < D) (hW : 0 < W) (hR : 1 < R)
    (hrad : D ≤ 2 * (R - 1) / ((R + 1) * W)) :
    0 < 1 / D - W / 2 ∧ 1 / D + W / 2 ≤ R * (1 / D - W / 2) := by
  have hR1 : 0 < R + 1 := by linarith
  have hden : 0 < (R + 1) * W := mul_pos hR1 hW
  have h1 : D * ((R + 1) * W) ≤ 2 * (R - 1) := by
    rw [le_div_iff₀ hden] at hrad; linarith
  have key : (R + 1) * W ≤ 2 * (R - 1) / D := by
    rw [le_div_iff₀ hD]; linarith
  have hinv : 2 * (R - 1) / D = 2 * (R - 1) * (1 / D) := by ring
  rw [hinv] at key
  constructor
  · have : W < 2 * (1 / D) := by nlinarith
    linarith
  · nlinarith

/-- Section 9: with no tolerance, a centred interval of width `W` stays above zero out to `D < 2 / W`. -/
theorem finite_radius (D W : ℝ) (hD : 0 < D) (hW : 0 < W) (hrad : D < 2 / W) : 0 < 1 / D - W / 2 := by
  have h : D * W < 2 := by rw [lt_div_iff₀ hW] at hrad; linarith
  have : W / 2 < 1 / D := by
    rw [lt_div_iff₀ hD]; linarith
  linarith

/-- The chain of sections 4, 6, 7 and 8 for one source. Measured: the source's parallax `x` and Gaia's bias `b`;
the offset bounds `c ≤ Chi` (`hChi`, from a population of non-negative true parallaxes, z21.offset_upper) and
`Clo ≤ c` (`hClo`, z21.offset_lower: needs the quasars' mean true parallax below `q`); the error bound `|err| ≤ ε`
(`herr`, the instrument trusted at `5 u σ + δ`). Geometry: `p = A / d` (`hp`). The measured margins `hlo` and
`hRtol` are numbers in the study's results. Then the distance lies in `[A / (x − b − Clo + ε), A / (x − b − Chi − ε)]`
and is known within the factor `R`. -/
theorem sphere (A d p x b c err ε Clo Chi R : ℝ) (hA : 0 < A) (hp : d = A / p)
    (hx : x = p + b + c + err) (herr : |err| ≤ ε) (hClo : Clo ≤ c) (hChi : c ≤ Chi)
    (hlo : 0 < x - b - Chi - ε) (hRtol : x - b - Clo + ε ≤ R * (x - b - Chi - ε)) :
    A / (x - b - Clo + ε) ≤ d ∧ d ≤ A / (x - b - Chi - ε) ∧
      (A / (x - b - Chi - ε)) / (A / (x - b - Clo + ε)) ≤ R := by
  obtain ⟨h1, h2⟩ := true_parallax_bounds x p b c err ε Clo Chi hx herr hClo hChi
  obtain ⟨d1, d2⟩ := distance_bounds A d p _ _ hA hlo h1 h2 hp
  have hhi : 0 < x - b - Clo + ε := by linarith
  exact ⟨d1, d2, within_ratio A _ _ R hA hlo hRtol hhi⟩

end Z21
