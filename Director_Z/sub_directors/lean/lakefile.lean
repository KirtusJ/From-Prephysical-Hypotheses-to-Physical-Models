import Lake
open Lake DSL
package sdlean
require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.12.0"
@[default_target] lean_lib SdLean where
  roots := #[`SignSum, `Contrast, `Closure, `DegreeCheck]
