/- N1. Aritmética de la convención sin año cero. -/
namespace Logos
def distancia (antes despues : Nat) : Nat := antes + despues - 1
theorem desde457 : distancia 457 27 = 483 := by decide
end Logos
