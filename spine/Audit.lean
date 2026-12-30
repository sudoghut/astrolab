import Spine.Z11
import Spine.Z12
import Spine.Z13
import Spine.Z14
import Spine.Z21
open Lean Elab Command Meta

-- Spine audit: every declaration of each chapter module uses only Lean's three standard axioms (no `sorry`,
-- (no sorry, no new axiom), and list the hypotheses of each final theorem.
#eval show CommandElabM Unit from do
  let env ← getEnv
  let allowed := [``propext, ``Quot.sound, ``Classical.choice]
  for (modName, final) in [(`Spine.Z11, `Z11.sun_distance), (`Spine.Z12, `Z12.scale), (`Spine.Z13, `Z13.scale_of_time), (`Spine.Z14, `Z14.sun), (`Spine.Z21, `Z21.sphere)] do
    let some idx := env.getModuleIdx? modName | logError m!"module {modName} not found"; return
    let names := env.header.moduleData[idx.toNat]!.constNames
    let decls := names.filter (fun n => !n.isInternal)
    for n in decls do
      let ax ← liftCoreM <| collectAxioms n
      for a in ax do
        unless allowed.contains a do
          logError m!"{n} depends on non-standard axiom {a}"
    logInfo m!"AUDIT {modName}: {decls.size} declarations checked"
    let some ci := env.find? final | logError m!"{final} not found"; return
    let hyps ← liftTermElabM <| forallTelescope ci.type fun xs _ => xs.toList.mapM fun x => do
      let d ← x.fvarId!.getDecl
      return s!"{d.userName}"
    logInfo m!"HYPS {final}: {hyps}"
