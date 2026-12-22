import Lake
open Lake DSL

package logos
require mathlib from git "https://github.com/leanprover-community/mathlib4.git" @ "v4.19.0"
lean_lib Logos where
  srcDir := "lean"
  roots := #[`T0, `Daniel9]
