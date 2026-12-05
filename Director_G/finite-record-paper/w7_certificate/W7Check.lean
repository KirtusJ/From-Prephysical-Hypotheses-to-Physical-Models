import Std.Tactic.BVDecide.LRAT.Checker
import Std.Tactic.BVDecide.LRAT.Parser
import Std.Sat.CNF.Dimacs

open Std.Sat
open Std.Tactic.BVDecide

def main (args : List String) : IO Unit := do
  let [cnfPath, proofPath] := args | throw (IO.userError "Expected CNF and LRAT filenames")
  let input := (← IO.FS.readFile cnfPath).replace "\r\n" "\n"
  let mut clauses : Array (CNF.Clause Nat) := #[]
  for line in (input.splitOn "\n").drop 1 do
    if line.isEmpty then continue
    let mut clause := #[]
    for token in (line.splitOn " ").dropLast do
      let some lit := token.toInt? | throw (IO.userError "Invalid literal")
      clause := clause.push (lit.natAbs - 1, decide (lit > 0))
    clauses := clauses.push clause.toList
  let cnf : CNF Nat := clauses.toList
  unless CNF.dimacs cnf == input do throw (IO.userError "DIMACS round-trip differs")
  let proof ← LRAT.loadLRATProof proofPath
  unless LRAT.check proof cnf do throw (IO.userError "LRAT check failed")
  IO.println s!"LRAT verified for {clauses.size} clauses"
