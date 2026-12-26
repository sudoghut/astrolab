module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
public import Mathlib.Analysis.Real.Pi.Bounds
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-!
# Z11 argument spine: section 4.2, the tilt seen by a moving observer

Every declaration here is proved; nothing is assumed beyond Lean's and Mathlib's foundations.
-/

@[expose] public section

namespace Z11
open Real

/-- Section 4.2, the triangle: A→P is the light, length `c`; P→O is the observer's velocity reversed,
length `v`, at angle `θ` from the star's direction. F is the foot of the perpendicular from O. -/
noncomputable def AF (c v θ : ℝ) : ℝ := c + v * cos θ
noncomputable def FO (v θ : ℝ) : ℝ := v * sin θ
noncomputable def AO2 (c v θ : ℝ) : ℝ := AF c v θ ^ 2 + FO v θ ^ 2

/-- Section 4.2: AO² = c² + 2cv cos θ + v² (Pythagoras in AFO, then sin² + cos² = 1). -/
theorem AO2_eq (c v θ : ℝ) : AO2 c v θ = c ^ 2 + 2 * c * v * cos θ + v ^ 2 := by
  have h := sin_sq_add_cos_sq θ
  unfold AO2 AF FO
  nlinarith [h]

/-- Section 4.2, the largest tilt: sin δ = FO / AO is at most v / c, written without division:
FO² c² ≤ v² AO². The gap is exactly v² (c cos θ + v)². -/
theorem largest_tilt (c v θ : ℝ) :
    FO v θ ^ 2 * c ^ 2 + v ^ 2 * (c * cos θ + v) ^ 2 = v ^ 2 * AO2 c v θ := by
  have h := sin_sq_add_cos_sq θ
  rw [AO2_eq]; unfold FO
  linear_combination (v ^ 2 * c ^ 2) * h

theorem sin_tilt_le (c v θ : ℝ) : FO v θ ^ 2 * c ^ 2 ≤ v ^ 2 * AO2 c v θ := by
  have := largest_tilt c v θ
  nlinarith [mul_nonneg (sq_nonneg v) (sq_nonneg (c * cos θ + v))]

/-- Section 4.2: equality, the largest tilt, exactly when c cos θ = −v (the touching point). -/
theorem sin_tilt_eq_iff (c v θ : ℝ) (hv : v ≠ 0) :
    FO v θ ^ 2 * c ^ 2 = v ^ 2 * AO2 c v θ ↔ c * cos θ + v = 0 := by
  have := largest_tilt c v θ
  constructor
  · intro h
    have h2 : v ^ 2 * (c * cos θ + v) ^ 2 = 0 := by linarith
    have hv2 : v ^ 2 ≠ 0 := pow_ne_zero 2 hv
    have := (mul_eq_zero.mp h2).resolve_left hv2
    exact pow_eq_zero_iff (n := 2) (by norm_num) |>.mp this
  · intro h; rw [h] at this; linarith

/-- Section 4.2: at right angles (θ = 90°) F is P and tan δ = FO / AF = v / c exactly. -/
theorem tilt_right_angle (c v : ℝ) : FO v (π / 2) / AF c v (π / 2) = v / c := by
  simp [FO, AF]

/-! ## Section 4.2, small angles -/

/-- sin x < x < tan x for 0 < x < π/2. -/
theorem sin_lt_lt_tan (x : ℝ) (h0 : 0 < x) (h1 : x < π / 2) : sin x < x ∧ x < tan x :=
  ⟨sin_lt h0, lt_tan h0 h1⟩

/-- tan x − x ≤ tan x · x² / 2 for 0 < x < π/2: tan x − x ≤ tan x − sin x = tan x (1 − cos x),
and 1 − cos x ≤ x² / 2. -/
theorem tan_sub_le (x : ℝ) (h0 : 0 < x) (h1 : x < π / 2) : tan x - x ≤ tan x * x ^ 2 / 2 := by
  have hc : 0 < cos x := cos_pos_of_mem_Ioo ⟨by linarith [pi_pos], h1⟩
  have ht : 0 < tan x := by rw [tan_eq_sin_div_cos]; exact div_pos (sin_pos_of_pos_of_lt_pi h0 (by linarith)) hc
  have hs : sin x = tan x * cos x := by rw [tan_eq_sin_div_cos]; field_simp
  have h2 := one_sub_sq_div_two_le_cos (x := x)
  have h3 := sin_le h0.le
  nlinarith [mul_le_mul_of_nonneg_left h2 ht.le]

/-- tan x ≤ x / (1 − x² / 2) for 0 < x < 1. -/
theorem tan_le (x : ℝ) (h0 : 0 < x) (h1 : x < 1) : tan x ≤ x / (1 - x ^ 2 / 2) := by
  have hpi := pi_gt_three
  have hc2 := one_sub_sq_div_two_le_cos (x := x)
  have hd : 0 < 1 - x ^ 2 / 2 := by nlinarith
  have hc : 0 < cos x := lt_of_lt_of_le hd hc2
  rw [tan_eq_sin_div_cos, div_le_div_iff₀ hc hd]
  have hs := sin_le h0.le
  have hs0 : 0 ≤ sin x := (sin_pos_of_pos_of_lt_pi h0 (by linarith)).le
  nlinarith [mul_le_mul hs hc2 hd.le h0.le]

/-! ## Section 4.2: how large v/c can be, if the candidate is the cause -/

/-- An angle of `a` arcseconds in radians: a × π / 648 000 (section 2: 1° = 3600″, 180° = π). -/
noncomputable def arcsec (a : ℝ) : ℝ := a * π / 648000

theorem arcsec_pos {a : ℝ} (h : 0 < a) : 0 < arcsec a := by
  unfold arcsec; positivity

/-- Section 4.2: at right angles tan δ = v / c, and δ is at most κ_hi = 25.17″, so v / c < 1.23 × 10⁻⁴. -/
theorem v_over_c_lt (v c δ : ℝ) (h : tan δ = v / c) (h0 : 0 < δ) (h1 : δ ≤ arcsec 25.17) :
    v / c < 1.23e-4 := by
  have hpi := pi_lt_d2
  have hx : δ < 1.2236e-4 := by
    unfold arcsec at h1; nlinarith
  have ht := tan_le δ h0 (by linarith)
  have hd : 0 < 1 - δ ^ 2 / 2 := by nlinarith
  rw [← h]
  calc tan δ ≤ δ / (1 - δ ^ 2 / 2) := ht
    _ < 1.23e-4 := by rw [div_lt_iff₀ hd]; nlinarith

/-! ## Section 4.4: what each picture predicts

The Sun's direction among the stars turns eastward at the rate ω > 0 (section 3.2): in the plane of its
great circle, s(t) = (cos ωt, sin ωt). Picture 2: the observer goes round a resting Sun at distance D, so its
position measured from the Sun is −D s(t). -/

/-- The changing viewpoint (parallax): a star at distance d is seen shifted against the observer's
displacement −D s, i.e. by (D / d) s: along the Sun's direction, an angle of 0° from the Sun. -/
theorem viewpoint_shift (D d φ : ℝ) :
    (-(1 / d) * (-D * cos φ), -(1 / d) * (-D * sin φ)) = ((D / d) * cos φ, (D / d) * sin φ) := by
  ext <;> simp <;> ring

/-- The changing velocity: the time derivative of the observer's position −D s(t), with D steady. -/
theorem observer_velocity (D ω t : ℝ) :
    HasDerivAt (fun t => -D * cos (ω * t)) (D * ω * sin (ω * t)) t ∧
    HasDerivAt (fun t => -D * sin (ω * t)) (-(D * ω) * cos (ω * t)) t := by
  have h1 : HasDerivAt (fun t => ω * t) ω t := by simpa using (hasDerivAt_id t).const_mul ω
  constructor
  · convert h1.cos.const_mul (-D) using 1; ring
  · convert h1.sin.const_mul (-D) using 1; ring

/-- That velocity is the Sun's direction turned by −90° (against the drift: west of the Sun), times Dω. -/
theorem velocity_west_of_sun (D ω φ : ℝ) :
    (D * ω * sin φ, -(D * ω) * cos φ) = (D * ω * cos (φ - π / 2), D * ω * sin (φ - π / 2)) := by
  rw [cos_sub_pi_div_two, sin_sub_pi_div_two]; ext <;> simp

/-- If D changes, the extra part of the velocity, −(dD/dt) s, lies along the Sun's line, and over one year
(D back where it was) dD/dt integrates to zero: it cannot move the year's average. -/
theorem radial_part_averages_out (D D' : ℝ → ℝ) (T : ℝ) (hD : ∀ t, HasDerivAt D (D' t) t)
    (hc : Continuous D') (hper : D T = D 0) : ∫ t in (0 : ℝ)..T, D' t = 0 := by
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hD t) (hc.intervalIntegrable 0 T),
    hper, sub_self]

/-! ## Section 4.4: the data choose -/

/-- A prediction p survives the measured angle a (one standard deviation σ, floor f) when
|a − p| ≤ 5σ + f: the rule for "certain" on the handbook's front page. -/
def Survives (a σ f p : ℝ) : Prop := |a - p| ≤ 5 * σ + f

/-- The measured angle from the Sun to Bradley's push (amendment 5f).
NUM results/aberration_loop.json: push_vs_sun.angle_deg, sigma_angle_deg, and the floor f, the difference
between the two Sun sources (|uniform_sun_from_equinox.angle_deg − angle_deg|). -/
structure PhaseData where
  a : ℝ
  σ : ℝ
  f : ℝ
  ha_lo : -89.78 ≤ a
  ha_hi : a ≤ -89.75
  hσ0 : 0.44 ≤ σ
  hσ : σ ≤ 0.45
  hf0 : 0 ≤ f
  hf : f ≤ 3.85

/-- The loop's radius κ (radians): DER z11.aberration_loop, 14.95″ ≤ κ ≤ 25.17″, or the sector's scale is
wrong, or the sector had a yearly change of its own common to all stars (`InstrumentSteady` false). -/
structure LoopData (ScaleGood InstrumentSteady : Prop) where
  κ : ℝ
  hκ : (arcsec 14.95 ≤ κ ∧ κ ≤ arcsec 25.17) ∨ ¬ ScaleGood ∨ ¬ InstrumentSteady

/-- Picture 1 (the observer still among the stars) predicts no loop from the observer at all: the only
loop left would be the sector's own (`InstrumentSteady` false). -/
def Picture1Predicts (InstrumentSteady : Prop) (κ : ℝ) : Prop := InstrumentSteady → κ = 0

/-- What section 4.4 establishes: picture 1 is out, and of picture 2's two effects the changing velocity
survives and the changing viewpoint does not. -/
structure ObserverMoves (InstrumentSteady : Prop) (L : LoopData ScaleGood InstrumentSteady) (P : PhaseData) :
    Prop where
  not_picture1 : ¬ Picture1Predicts InstrumentSteady L.κ
  tilt : Survives P.a P.σ P.f (-90)
  not_viewpoint : ¬ Survives P.a P.σ P.f 0

theorem tilt_survives (P : PhaseData) : Survives P.a P.σ P.f (-90) := by
  unfold Survives; rw [abs_le]; have := P.ha_lo; have := P.ha_hi; have := P.hσ0; have := P.hf0
  constructor <;> linarith

theorem viewpoint_excluded (P : PhaseData) : ¬ Survives P.a P.σ P.f 0 := by
  unfold Survives; rw [not_le, sub_zero, abs_of_neg (by linarith [P.ha_hi])]
  have := P.hσ; have := P.hf; linarith [P.ha_hi]

/-- Section 4.4: the data choose a moving observer, unless the sector's scale is wrong or the sector
changed through the year by itself. -/
theorem data_choose (ScaleGood InstrumentSteady : Prop) (L : LoopData ScaleGood InstrumentSteady)
    (P : PhaseData) :
    ObserverMoves InstrumentSteady L P ∨ ¬ ScaleGood ∨ ¬ InstrumentSteady := by
  rcases L.hκ with ⟨hlo, -⟩ | h | h
  · by_cases hi : InstrumentSteady
    · left
      refine ⟨fun h1 => ?_, tilt_survives P, viewpoint_excluded P⟩
      have := arcsec_pos (a := 14.95) (by norm_num)
      linarith [h1 hi]
    · exact Or.inr (Or.inr hi)
  · exact Or.inr (Or.inl h)
  · exact Or.inr (Or.inr h)

/-! ## Sections 4.5 and 5: from the loop to the Earth's velocity

Only now, with `ObserverMoves` in hand, is the loop read as the tilt: κ is the tilt at right angles, so
tan κ = v / c (section 4.2, `tilt_right_angle`). -/

/-- The loop read as the tilt. It can only be formed from section 4.4's result. -/
structure TiltReading (InstrumentSteady : Prop) (L : LoopData ScaleGood InstrumentSteady) (P : PhaseData)
    (v c : ℝ) : Prop where
  chosen : ObserverMoves InstrumentSteady L P
  rel : tan L.κ = v / c

/-- Section 5.3: with the loop read as the tilt, κ in its interval, and the Earth's velocity relative to the
Sun following the pattern to within w = 0.1 km/s (`hK`, a named premise: the pattern, and the Sun steady
among the stars, section 5.3), K lies between 21.62 and 36.69 km/s. c = 299 792.458 km/s. -/
theorem speed_interval (InstrumentSteady : Prop) (L : LoopData ScaleGood InstrumentSteady) (P : PhaseData)
    (v K : ℝ) (hT : TiltReading InstrumentSteady L P v 299792.458)
    (hκ : arcsec 14.95 ≤ L.κ ∧ L.κ ≤ arcsec 25.17) (hK : |K - v| ≤ 0.1) :
    21.6288 ≤ K ∧ K ≤ 36.6831 := by
  have hpi1 := pi_gt_d20
  have hpi2 := pi_lt_d20
  have hκ0 : 0 < L.κ := lt_of_lt_of_le (arcsec_pos (by norm_num)) hκ.1
  have hx : L.κ < 1.2236e-4 := by
    have := hκ.2; unfold arcsec at this; nlinarith
  have hv : v = 299792.458 * tan L.κ := by rw [hT.rel]; field_simp
  have hlt := lt_tan hκ0 (by nlinarith [pi_gt_three])
  have hle := tan_le L.κ hκ0 (by linarith)
  have hd : 0 < 1 - L.κ ^ 2 / 2 := by nlinarith
  have hup : tan L.κ ≤ L.κ / (1 - 1.5e-8) := by
    calc tan L.κ ≤ L.κ / (1 - L.κ ^ 2 / 2) := hle
      _ ≤ L.κ / (1 - 1.5e-8) := by
        apply div_le_div_of_nonneg_left hκ0.le (by norm_num); nlinarith
  rw [abs_le] at hK
  have h1 := hκ.1; have h2 := hκ.2
  unfold arcsec at h1 h2
  have hlo : 7.24796e-5 ≤ tan L.κ := by nlinarith
  have hhi : tan L.κ ≤ 1.220277e-4 := by
    refine le_trans hup ?_
    rw [div_le_iff₀ (by norm_num)]; nlinarith
  constructor <;> nlinarith

/-! ## Section 6: from the velocity to the distance -/

/-- Section 6.3: the longitude-averaged Earth–Sun distance D (km), in the 1730s, lies between 107.4 and
185.1 million km. Hypotheses, by class:
* DER z11.aberration_loop (`L`), DER the push against the Sun, amendment 5f (`P`), DER z11.sun_motion (`hP`, the
  year widened for the epoch; `hρ`, ρ_hi widened for the epoch);
* named premises, each a disjunct of the ledger statement: the sector's scale and steadiness (`hscale`, `hinst`),
  the pattern and a Sun steady among the stars (`hK`);
* MATH not yet proved in Lean: the identity of section 6.1 with the bound of section 6.2 (`hid`). -/
theorem sun_distance (ScaleGood InstrumentSteady : Prop) (hscale : ScaleGood) (hinst : InstrumentSteady)
    (L : LoopData ScaleGood InstrumentSteady) (P : PhaseData) (v K Pyr s D : ℝ)
    (hrel : ObserverMoves InstrumentSteady L P → tan L.κ = v / 299792.458)
    (hK : |K - v| ≤ 0.1)
    (hP : 364.73 * 86400 ≤ Pyr ∧ Pyr ≤ 365.94 * 86400)
    (hρ : 0 ≤ s ∧ s ≤ (1.222 - 1) / π)
    (hid : Pyr / (2 * π) * (K * (1 - s ^ 2) - 0.1) ≤ D ∧ D ≤ Pyr / (2 * π) * (K + 0.1)) :
    107.4e6 ≤ D ∧ D ≤ 185.1e6 := by
  have hchosen : ObserverMoves InstrumentSteady L P := by
    rcases data_choose ScaleGood InstrumentSteady L P with h | h | h
    · exact h
    · exact absurd hscale h
    · exact absurd hinst h
  have hκ : arcsec 14.95 ≤ L.κ ∧ L.κ ≤ arcsec 25.17 := by
    rcases L.hκ with h | h | h
    · exact h
    · exact absurd hscale h
    · exact absurd hinst h
  obtain ⟨hKlo, hKhi⟩ := speed_interval InstrumentSteady L P v K ⟨hchosen, hrel hchosen⟩ hκ hK
  have hpi1 := pi_gt_d20
  have hpi2 := pi_lt_d20
  have hpi0 := pi_pos
  have hs : s ≤ 0.0706652 := by
    have h := hρ.2
    rw [le_div_iff₀ hpi0] at h
    nlinarith [hρ.1]
  have hs2 : s ^ 2 ≤ 0.0049936 := by nlinarith [hρ.1]
  have hin : 21.4207 ≤ K * (1 - s ^ 2) - 0.1 := by nlinarith [hρ.1]
  have hP0 : 0 < Pyr := by linarith [hP.1]
  obtain ⟨hlo, hhi⟩ := hid
  constructor
  · refine le_trans ?_ hlo
    rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
    nlinarith [mul_le_mul hP.1 hin (by norm_num) hP0.le]
  · refine le_trans hhi ?_
    have hK0 : 0 ≤ K + 0.1 := by linarith
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    nlinarith [mul_le_mul hP.2 (show K + 0.1 ≤ 36.7831 by linarith) hK0 (by norm_num)]

end Z11
