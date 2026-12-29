module

public import Mathlib.Analysis.Convex.SpecificFunctions.Basic
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-!
# Z13 argument spine: two uranium clocks and the scale of time

Time is counted backwards: `s` is how long ago. A parent that decays at rate `λ` leaves, for each atom still
here, `exp (λ s) − 1` daughters made since `s` ago; daughters made between `s₂` ago and `s₁` ago number
`exp (λ s₂) − exp (λ s₁)`. With `a = λ235 > b = λ238 > 0` the ratio of the two kinds of lead made in that
window, times `U = 238U/235U` today, is `(exp (a s₂) − exp (a s₁)) / (exp (b s₂) − exp (b s₁))`.

The chapter's two steps are proved here: lead made in a window is never richer in 207Pb than the production
ratio at the window's older end, which bounds how long ago the uranium was made with no assumption about
closure (section 8); and the ratio of a closed system grows with its age, so its age can be read off
(section 9). The measured numbers (the line's intercept, U, the half-lives) enter as named hypotheses; their
values and the ledger bounds are in the study's results. Every declaration here is proved; nothing is assumed
beyond Lean's and Mathlib's foundations.
-/

@[expose] public section

namespace Z13
open Real

/-- Section 9: the clock ratio of a closed system of age `t`, times U: `(e^{a t} − 1)/(e^{b t} − 1)`. -/
noncomputable def clock (a b t : ℝ) : ℝ := (exp (a * t) - 1) / (exp (b * t) - 1)

/-- Section 8, the convexity step: for `0 < b < a` and `u > 0`, `a (e^{b u} − 1) < b (e^{a u} − 1)`. -/
theorem slope_up (a b u : ℝ) (hb : 0 < b) (hab : b < a) (hu : 0 < u) :
    a * (exp (b * u) - 1) < b * (exp (a * u) - 1) := by
  have h := strictConvexOn_exp.secant_strict_mono_aux1 (Set.mem_univ 0) (Set.mem_univ (a * u))
    (show (0 : ℝ) < b * u by positivity) (show b * u < a * u by nlinarith)
  rw [exp_zero] at h
  have : u * (a * (exp (b * u) - 1)) < u * (b * (exp (a * u) - 1)) := by nlinarith
  exact lt_of_mul_lt_mul_left this hu.le

/-- Section 8, the mirror step: for `0 < b < a` and `u > 0`, `b (1 − e^{−a u}) < a (1 − e^{−b u})`. -/
theorem slope_down (a b u : ℝ) (hb : 0 < b) (hab : b < a) (hu : 0 < u) :
    b * (1 - exp (-(a * u))) < a * (1 - exp (-(b * u))) := by
  have h := strictConvexOn_exp.secant_strict_mono_aux1 (Set.mem_univ (-(a * u))) (Set.mem_univ 0)
    (show -(a * u) < -(b * u) by nlinarith) (show -(b * u) < 0 by nlinarith)
  rw [exp_zero] at h
  have : u * (b * (1 - exp (-(a * u)))) < u * (a * (1 - exp (-(b * u)))) := by nlinarith
  exact lt_of_mul_lt_mul_left this hu.le

/-- Section 8: lead made between `s₂` ago and `s₁` ago is poorer in 207Pb than the production ratio
`(a/b) e^{(a−b) s₂}` at the window's older end: `b ΔA < a e^{(a−b) s₂} ΔB`. -/
theorem newer_poorer (a b s₁ s₂ : ℝ) (hb : 0 < b) (hab : b < a) (hs : s₁ < s₂) :
    b * (exp (a * s₂) - exp (a * s₁)) < a * exp ((a - b) * s₂) * (exp (b * s₂) - exp (b * s₁)) := by
  have k := slope_down a b (s₂ - s₁) hb hab (by linarith)
  have hE := exp_pos (a * s₂)
  have e1 : exp (a * s₂) * exp (-(a * (s₂ - s₁))) = exp (a * s₁) := by rw [← exp_add]; ring_nf
  have e2 : exp (a * s₂) * exp (-(b * (s₂ - s₁))) = exp ((a - b) * s₂) * exp (b * s₁) := by
    rw [← exp_add, ← exp_add]; ring_nf
  have e3 : exp ((a - b) * s₂) * exp (b * s₂) = exp (a * s₂) := by rw [← exp_add]; ring_nf
  have := mul_lt_mul_of_pos_left k hE
  nlinarith

/-- Section 9: lead made between `s₂` ago and `s₁` ago is richer in 207Pb than the production ratio at the
window's newer end: `a e^{(a−b) s₁} ΔB < b ΔA`. -/
theorem older_richer (a b s₁ s₂ : ℝ) (hb : 0 < b) (hab : b < a) (hs : s₁ < s₂) :
    a * exp ((a - b) * s₁) * (exp (b * s₂) - exp (b * s₁)) < b * (exp (a * s₂) - exp (a * s₁)) := by
  have k := slope_up a b (s₂ - s₁) hb hab (by linarith)
  have hE := exp_pos (a * s₁)
  have e1 : exp (a * s₁) * exp (b * (s₂ - s₁)) = exp ((a - b) * s₁) * exp (b * s₂) := by
    rw [← exp_add, ← exp_add]; ring_nf
  have e2 : exp (a * s₁) * exp (a * (s₂ - s₁)) = exp (a * s₂) := by rw [← exp_add]; ring_nf
  have e3 : exp ((a - b) * s₁) * exp (b * s₁) = exp (a * s₁) := by rw [← exp_add]; ring_nf
  have := mul_lt_mul_of_pos_left k hE
  nlinarith

/-- Section 8: if the lead made in a window has ratio (times U) at least `ρ > 0`, the window's older end is
at least `s* = log (ρ b / a) / (a − b)` ago. No closure is assumed: any window will do. -/
theorem made_before (a b ρ s₁ s₂ : ℝ) (hb : 0 < b) (hab : b < a) (hρ : 0 < ρ) (hs : s₁ < s₂)
    (hline : ρ * (exp (b * s₂) - exp (b * s₁)) ≤ exp (a * s₂) - exp (a * s₁)) :
    log (ρ * b / a) / (a - b) ≤ s₂ := by
  have hB : 0 < exp (b * s₂) - exp (b * s₁) := by
    have := exp_lt_exp.2 (show b * s₁ < b * s₂ by nlinarith); linarith
  have k := newer_poorer a b s₁ s₂ hb hab hs
  have hlt : ρ * b < a * exp ((a - b) * s₂) := by
    have : b * (ρ * (exp (b * s₂) - exp (b * s₁))) < (a * exp ((a - b) * s₂)) * (exp (b * s₂) - exp (b * s₁)) := by
      nlinarith
    nlinarith
  have ha : 0 < a := by linarith
  rw [div_le_iff₀ (sub_pos.2 hab), log_le_iff_le_exp (by positivity), div_le_iff₀ ha,
    show s₂ * (a - b) = (a - b) * s₂ by ring]
  linarith

/-- Section 9: the clock of a closed system strictly increases with its age. -/
theorem clock_strictMono (a b t t' : ℝ) (hb : 0 < b) (hab : b < a) (ht : 0 < t) (htt : t < t') :
    clock a b t < clock a b t' := by
  have k1 := newer_poorer a b 0 t hb hab ht
  have k2 := older_richer a b t t' hb hab htt
  simp only [mul_zero, exp_zero] at k1
  have hB1 : 0 < exp (b * t) - 1 := by
    have h0 : 0 < b * t := by positivity
    have := add_one_lt_exp h0.ne'; linarith
  have hB2 : 0 < exp (b * t') - exp (b * t) := by
    have := exp_lt_exp.2 (show b * t < b * t' by nlinarith); linarith
  have hB : 0 < exp (b * t') - 1 := by linarith
  unfold clock
  rw [div_lt_div_iff₀ hB1 hB]
  have hE := exp_pos ((a - b) * t)
  have m1 := mul_lt_mul_of_pos_right k1 hB2
  have m2 := mul_lt_mul_of_pos_right k2 hB1
  nlinarith

/-- Section 9: so a closed system whose clock reads at least `clock t₀` is at least `t₀` old. -/
theorem age_from_clock (a b t₀ t : ℝ) (hb : 0 < b) (hab : b < a) (ht : 0 < t)
    (h : clock a b t₀ ≤ clock a b t) : t₀ ≤ t :=
  le_of_not_gt fun hlt => absurd h (not_le.2 (clock_strictMono a b t t₀ hb hab ht hlt))

/-- The chain of sections 8 and 9. `a`, `b`: the decay rates of 235U and 238U (constant, K04); `U` today's
238U/235U; `r` the line's intercept, the 207Pb/206Pb of the lead the uranium made, and `rlo` its low end.
`hfree`: that lead was made between `s₂` ago and `s₁` ago. `hclosed`: the rock stayed closed since it formed
`t` ago, so all its radiogenic lead was made in the window from `t` ago to now. `ht₀`: `t₀` is where the
clock reads `rlo U` or less. Then the uranium was made at least `s*` ago, and the rock is at least `t₀` old. -/
theorem scale_of_time (a b U r rlo s₁ s₂ t t₀ : ℝ)
    (hb : 0 < b) (hab : b < a) (hU : 0 < U) (hrlo : 0 < rlo) (hlo : rlo ≤ r)
    (hfree : s₁ < s₂ ∧ r * U * (exp (b * s₂) - exp (b * s₁)) ≤ exp (a * s₂) - exp (a * s₁))
    (hclosed : 0 < t ∧ r * U = clock a b t)
    (ht₀ : clock a b t₀ ≤ rlo * U) :
    log (rlo * U * b / a) / (a - b) ≤ s₂ ∧ t₀ ≤ t := by
  obtain ⟨hs, hl⟩ := hfree
  have hB : 0 < exp (b * s₂) - exp (b * s₁) := by
    have := exp_lt_exp.2 (show b * s₁ < b * s₂ by nlinarith); linarith
  refine ⟨made_before a b (rlo * U) s₁ s₂ hb hab (by positivity) hs ?_, ?_⟩
  · have : rlo * U * (exp (b * s₂) - exp (b * s₁)) ≤ r * U * (exp (b * s₂) - exp (b * s₁)) :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hlo hU.le) hB.le
    linarith
  · refine age_from_clock a b t₀ t hb hab hclosed.1 ?_
    rw [← hclosed.2]
    exact le_trans ht₀ (mul_le_mul_of_nonneg_right hlo hU.le)

end Z13
