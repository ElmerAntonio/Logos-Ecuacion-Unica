import Lake
open Lake DSL

-- Sin dependencias externas: los teoremas solo usan el núcleo de Lean (se retiró Mathlib, que no se usaba).
package logos
lean_lib Logos where
  srcDir := "lean"
  roots := #[`T0, `Daniel9, `Fuente, `Pike]
