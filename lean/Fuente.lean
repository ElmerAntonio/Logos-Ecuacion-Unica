/- N1. Teoremas generales que reemplazan las comprobaciones de 1 a 6 entes de la sección AP
   y recogen las pruebas no circulares propuestas por Gemini en la ronda 7.
   Lean verifica la deducción, no la verdad de las premisas ni la existencia de Dios (N5). -/
namespace Logos

/-- Argumento de la fuente, versión general: si la dependencia sube siempre de nivel y solo hay
    `m` niveles (cualquier cantidad finita de niveles, con cualquier número de entes), algún ente no
    depende de nada. Vale para todo `m`, no solo para mundos de 1 a 6 entes. -/
theorem fuente_niveles_finitos {α : Type} {m : Nat} (R : α → α → Prop) (nivel : α → Fin m)
    (sube : ∀ x y, R x y → (nivel x).val < (nivel y).val) (x0 : α) :
    ∃ x, ∀ y, ¬ R x y := by
  apply Classical.byContradiction
  intro h
  have todos : ∀ x, ∃ y, R x y := by
    intro x
    apply Classical.byContradiction
    intro hx
    exact h ⟨x, fun y hy => hx ⟨y, hy⟩⟩
  have alto : ∀ k, ∃ x, k ≤ (nivel x).val := by
    intro k
    induction k with
    | zero => exact ⟨x0, Nat.zero_le _⟩
    | succ k ih =>
      obtain ⟨x, hx⟩ := ih
      obtain ⟨y, hy⟩ := todos x
      exact ⟨y, Nat.lt_of_le_of_lt hx (sube x y hy)⟩
  obtain ⟨x, hx⟩ := alto m
  exact Nat.lt_irrefl _ (Nat.lt_of_le_of_lt hx (nivel x).isLt)

/-- Límite honesto: con infinitos niveles el regreso sin fuente es posible (cada número depende del siguiente). -/
theorem regreso_infinito_posible : ∀ x : Nat, ∃ y, x < y :=
  fun x => ⟨x + 1, Nat.lt_succ_self x⟩

/-- Kretzmann sin circularidad (propuesta de Gemini): un saber que es exactamente la verdad de cada instante
    y que no cambia de un instante a otro choca con una verdad que sí cambia (proposición «es ahora t₁»).
    Ningún axioma menciona el tiempo de Dios: el choque sale solo. -/
theorem kretzmann_tipo_A {P T : Type} (verdadEn sabeEn : P → T → Prop)
    (factivo : ∀ p t, sabeEn p t ↔ verdadEn p t)
    (inmutable : ∀ p t t', sabeEn p t ↔ sabeEn p t')
    (p : P) (t₁ t₂ : T) (h₁ : verdadEn p t₁) (h₂ : ¬ verdadEn p t₂) : False :=
  h₂ ((factivo p t₂).mp ((inmutable p t₁ t₂).mp ((factivo p t₁).mpr h₁)))

/-- Y con verdades fechadas (tipo B), que no cambian, el mismo saber inmutable es consistente. -/
theorem kretzmann_tipo_B :
    ∃ (verdadEn sabeEn : Unit → Bool → Prop),
      (∀ p t, sabeEn p t ↔ verdadEn p t) ∧ (∀ p t t', sabeEn p t ↔ sabeEn p t') ∧ verdadEn () true :=
  ⟨fun _ _ => True, fun _ _ => True, fun _ _ => Iff.rfl, fun _ _ _ => Iff.rfl, trivial⟩

/-- Paradoja de la piedra (Mackie 1955), con omnipotencia ESENCIAL: crear una piedra que luego no se pueda
    levantar es imposible si se sigue siendo omnipotente en todo estado. -/
theorem piedra_esencial {E O : Type} (omni : E → Prop) (existe : O → E → Prop)
    (levanta : O → E → Prop) (despues : E)
    (esencial : ∀ e, omni e)
    (poder : ∀ o e, omni e → existe o e → levanta o e)
    (piedra : ∃ o, existe o despues ∧ ¬ levanta o despues) : False := by
  obtain ⟨o, ho, hno⟩ := piedra
  exact hno (poder o despues (esencial despues) ho)

/-- Con autolimitación (omnipotencia no esencial) sí hay modelo: la contradicción la produce la esencialidad. -/
theorem piedra_autolimitacion :
    ∃ (omni : Bool → Prop) (existe levanta : Unit → Bool → Prop),
      omni false ∧ (∀ o e, omni e → existe o e → levanta o e) ∧ (existe () true ∧ ¬ levanta () true) := by
  refine ⟨fun e => e = false, fun _ e => e = true, fun _ _ => False, rfl, ?_, rfl, id⟩
  intro _ e he hx
  have h1 : e = false := he
  have h2 : e = true := hx
  rw [h1] at h2
  cases h2

end Logos
