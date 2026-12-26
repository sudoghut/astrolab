/-
Ledger entry z12.au_km (Z12 README 2.1 S4).

With the SI speed of light, the astronomical unit lies between 133463438 and 152958584 km.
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

/-- The atoms of entry z12.au_km. -/
structure Vocab where
  /-- The light time across Earth's semi-major axis lies in the stated interval. -/
  LightTimeAsStated : Prop
  /-- Light travels at one finite speed along every path; c has its SI value. -/
  LightDelay : Prop
  /-- The astronomical unit lies in the stated interval. -/
  AuAsStated : Prop

/-- The premises of entry z12.au_km. -/
inductive Field where
  /-- DER[z12.light_time] the light time across Earth's semi-major axis lies between 445.186 and 510.215 s -/
  | der_lighttimeasstated
  /-- LAW[K02] light travels at one finite speed c along every path; c = 299792458 m/s (BIPM SI; earned in Z11) -/
  | law_lightdelay
  /-- MATH AU = c T, monotone; computed in run.py, not derived in Lean -/
  | math_step
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .der_lighttimeasstated => .der
  | .law_lightdelay => .law
  | .math_step => .math

def prem : Field → Vocab → Prop
  | .der_lighttimeasstated, v => v.LightTimeAsStated
  | .law_lightdelay, v => v.LightDelay
  | .math_step, v => v.LightTimeAsStated → v.LightDelay → v.AuAsStated

/-- Over 1977-1996 the astronomical unit lies between 133463438 and 152958584 km. -/
def Conclusion (v : Vocab) : Prop := v.AuAsStated

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_step (p .der_lighttimeasstated) (p .law_lightdelay)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, False, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨True, True, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · simpa [Conclusion] using h ⟨True, False, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, True, False⟩ (by simp [prem])
  · simpa [Conclusion] using h ⟨False, False, False⟩ (by simp [prem])

theorem der_lighttimeasstated_needed : ¬ ∀ v, Without .der_lighttimeasstated v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨False, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem law_lightdelay_needed : ¬ ∀ v, Without .law_lightdelay v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, False, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

theorem math_step_needed : ¬ ∀ v, Without .math_step v → Conclusion v := fun h => by
  simpa [Conclusion] using h ⟨True, True, False⟩
    (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun v p => p .math_step (by decide) (by decide) (p .der_lighttimeasstated (by decide) (by decide)) (p .law_lightdelay (by decide) (by decide))

end Ledger
