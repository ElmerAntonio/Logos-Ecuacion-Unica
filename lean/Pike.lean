/- N1. Pike (1965) con mundos posibles: lo que faltaba en la ronda 7 (lógica modal).
   W = mundos posibles; acc w0 w = «w sigue abierto para el agente cuando actúa»;
   cree w = Dios cree (antes, o eternamente) que el acto ocurre; acto w = el acto ocurre en w. -/
namespace Logos

/-- Libertad libertaria: existe un mundo todavía abierto en el que el agente no actúa. -/
def Libre {W : Type} (acc : W → W → Prop) (acto : W → Prop) (w0 : W) : Prop :=
  ∃ w, acc w0 w ∧ ¬ acto w

/-- Argumento de Pike: creencia infalible + creencia FIJA (necesidad accidental) ⇒ no hay libertad.
    La prueba no usa ningún predicado temporal: vale igual si la creencia es pasada o eterna.
    Por eso la atemporalidad SOLA no responde a Pike (Zagzebski 1991, Hasker 1989). -/
theorem pike_modal {W : Type} (acc : W → W → Prop) (cree acto : W → Prop) (w0 : W)
    (infalible : ∀ w, cree w → acto w)
    (fija : ∀ w, acc w0 w → (cree w0 ↔ cree w))
    (h : cree w0) : ¬ Libre acc acto w0 := by
  intro ⟨w, hw, hno⟩
  exact hno (infalible w ((fija w hw).mp h))

/-- Respuesta de Boecio, formalizada: el saber eterno DEPENDE de lo que ocurre («lo ve, no lo prevé»), así que
    no es fijo respecto de los mundos abiertos. Hay un modelo con saber infalible, saber verdadero y libertad. -/
theorem boecio_modelo :
    ∃ (acc : Bool → Bool → Prop) (cree acto : Bool → Prop),
      (∀ w, cree w ↔ acto w) ∧ (∀ w, cree w → acto w) ∧ cree true ∧ Libre acc acto true := by
  refine ⟨fun _ _ => True, fun w => w = true, fun w => w = true,
    fun _ => Iff.rfl, fun _ h => h, rfl, ⟨false, trivial, ?_⟩⟩
  intro h
  cases h

/-- Y la condición exacta: con saber dependiente del acto, la libertad exige que la creencia NO sea fija. -/
theorem libertad_exige_no_fijeza {W : Type} (acc : W → W → Prop) (cree acto : W → Prop) (w0 : W)
    (depende : ∀ w, cree w ↔ acto w) (h : cree w0) (libre : Libre acc acto w0) :
    ¬ (∀ w, acc w0 w → (cree w0 ↔ cree w)) := by
  intro fija
  exact pike_modal acc cree acto w0 (fun w hc => (depende w).mp hc) fija h libre

end Logos
