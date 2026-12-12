/-
One ledger entry of a zero-assumption series study, as a Lean module (template).

Rules: studies/013-z00-zero-assumption-framework/README.md section 4.4 and plan 030 section 11.
Checked by tests/test_lean_ledger.py. Copy this folder to studies/<id>/ledger/, give each entry its
own file (Name.lean, ASCII), keep FIXED BLOCK A and FIXED BLOCK B unchanged and keep the names of
the required theorems. Every module uses `namespace Ledger`.

The EXAMPLE is illustrative only: a star whose conservative parallax is at least 100 mas lies
within 10 pc.

Conventions (summary; the spec is authoritative)
* Vocab: atoms only (as in the paper-study format). Every field has a doc comment.
* Field: one argument-free constructor per premise. Doc comment starts with the class tag:
    MATH | OBS <source> | LAW[Kxx] <what> | DER[<entry id>] | EXTRAP <what> | HYPO <what>
  Kxx is a knowledge block of the framework; DER cites a ledger entry. Any premise of the form
  "field op literal" may carry NUM[results/<file>.json:<key> <op> <value>] bindings.
  OBS bodies are literals. No top-level conjunction in a premise.
* cls and prem: one equation per constructor, no wildcard; prem and Conclusion use only Vocab
  fields, logical connectives, integer literals and comparisons.
* Required theorems: final, final_nontrivial, consistent, alone_insufficient; for every premise c
  exactly one of c_needed / c_redundant; exactly one of certain_sufficient (the conclusion is
  inside the certainty frontier) / certain_insufficient (it needs an EXTRAP or HYPO premise).
* Identifiers are ASCII. No string literals outside comments.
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

/-- The atoms of the entry (EXAMPLE). -/
structure Vocab where
  /-- Conservative lower end of the star's measured parallax, in milliarcseconds. -/
  parallax_lower_mas : Nat
  /-- The star lies within 10 parsecs. -/
  Within10pc : Prop

/-- The premises (EXAMPLE). -/
inductive Field where
  /-- OBS Gaia DR3 parallax at the conservative end, value - (5 sigma + floor) NUM[results/example.json:parallax_lower_mas >= 100] -/
  | obs_parallax
  /-- MATH distance in parsecs is 1000 divided by the parallax in milliarcseconds -/
  | math_distance
  deriving DecidableEq, Repr

def cls : Field → Cls
  | .obs_parallax => .obs
  | .math_distance => .math

def prem : Field → Vocab → Prop
  | .obs_parallax, v => v.parallax_lower_mas ≥ 100
  | .math_distance, v => v.parallax_lower_mas ≥ 100 → v.Within10pc

/-- The star lies within 10 parsecs. -/
def Conclusion (v : Vocab) : Prop := v.Within10pc

-- FIXED BLOCK B (identical in every ledger module)
def Premises (v : Vocab) : Prop := ∀ f, prem f v
def Without (g : Field) (v : Vocab) : Prop := ∀ f, f ≠ g → prem f v
def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v
-- END FIXED BLOCK B

theorem final : ∀ v, Premises v → Conclusion v :=
  fun _ p => p .math_distance (p .obs_parallax)

theorem final_nontrivial : ¬ ∀ v : Vocab, Conclusion v :=
  fun h => h ⟨0, False⟩

theorem consistent : ∃ v, Premises v :=
  ⟨⟨100, True⟩, by intro f; cases f <;> simp [prem]⟩

theorem alone_insufficient : ∀ g, ¬ ∀ v, prem g v → Conclusion v := by
  intro g h
  cases g
  · exact h ⟨100, False⟩ (by simp [prem])
  · exact h ⟨0, False⟩ (by simp [prem])

theorem obs_parallax_needed : ¬ ∀ v, Without .obs_parallax v → Conclusion v := fun h =>
  h ⟨0, False⟩ (by intro f hf; cases f <;> simp_all [prem])

theorem math_distance_needed : ¬ ∀ v, Without .math_distance v → Conclusion v := fun h =>
  h ⟨100, False⟩ (by intro f hf; cases f <;> simp_all [prem])

/-- Inside the frontier: no EXTRAP or HYPO premise is used. -/
theorem certain_sufficient : ∀ v, Certain v → Conclusion v :=
  fun _ p => p .math_distance (by decide) (by decide) (p .obs_parallax (by decide) (by decide))

end Ledger
