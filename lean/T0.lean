/- N1. Consecuencias de las premisas declaradas, no existencia de Dios. -/
namespace Logos

structure T0 (S T P A : Type) where
  dios : S → Prop
  fisico : S → Prop
  enTiempo : S → Prop
  ley : S → Prop
  depende : S → S → Prop
  observa : S → Prop
  sustenta : S → S → Prop
  perfecto : S → Prop
  verdad : P → Prop
  sabe : S → P → Prop
  posible : A → Prop
  puede : S → A → Prop
  edad : S → T → Int
  presente : S → T → Prop
  existe : ∃ s, dios s
  unico : ∀ x y, dios x → dios y → x = y
  fuente : ∀ x y, ¬ dios x → dios y → depende x y
  independiente : ∀ x y, dios x → ¬ depende x y
  fuera : ∀ x, dios x → ¬ enTiempo x
  sinLey : ∀ x, dios x → ¬ ley x
  fisTiempo : ∀ x, fisico x → ley x ∧ enTiempo x
  omnisciente : ∀ x p, dios x → verdad p → sabe x p
  omnipotente : ∀ x a, dios x → posible a → puede x a
  sostiene : ∀ x y, dios x → fisico y → sustenta x y
  visible : ∀ x, observa x → fisico x
  perfeccion : ∀ x, dios x → perfecto x
  sinEdad : ∀ x i j, dios x → edad x i = edad x j
  siempre : ∀ x i, dios x → presente x i

theorem noFisico {S T P A} (m : T0 S T P A) (x : S) :
    m.dios x → m.fisico x → False := by
  intro hd hf
  exact m.sinLey x hd (m.fisTiempo x hf).1

theorem noEnvejece {S T P A} (m : T0 S T P A) (x : S) (i j : T) :
    m.dios x → m.edad x i < m.edad x j → False := by
  intro hd h
  have he := m.sinEdad x i j hd
  rw [he] at h
  exact (Int.lt_irrefl _) h

theorem conoceFuturo {S T P A} (m : T0 S T P A) (x : S) (p : P)
    (ocurre : P → T → Prop) (manana : T)
    (hechoReal : ∀ p t, ocurre p t → m.verdad p) :
    m.dios x → ocurre p manana → m.sabe x p := by
  intro hd hp
  exact m.omnisciente x p hd (hechoReal p manana hp)

-- Pike depende de los puentes sabeAntes → fijo → no libre.
theorem pike {S P : Type} (dios : S → Prop) (sabe antes : S → P → Prop)
    (fijo libre : P → Prop) (x : S) (p : P)
    (puente : ∀ x p, dios x → sabe x p → antes x p)
    (fijacion : ∀ x p, antes x p → fijo p)
    (incompatible : ∀ p, fijo p → ¬ libre p) :
    dios x → sabe x p → libre p → False := by
  intro hd hs hl
  exact incompatible p (fijacion x p (puente x p hd hs)) hl

-- Sin el puente temporal hay un modelo con conocimiento y libertad.
theorem modeloSinPuente :
    ∃ (sabe antes : Unit → Unit → Prop) (fijo libre : Unit → Prop),
      (∀ x p, antes x p → fijo p) ∧ (∀ p, fijo p → ¬ libre p) ∧
      sabe () () ∧ libre () := by
  exact ⟨fun _ _ => True, fun _ _ => False, fun _ => False, fun _ => True,
    (by simp), (by simp), True.intro, True.intro⟩

-- Modelo explícito con dos seres y dos instantes.
def modelo : T0 Bool Bool Unit Unit where
  dios := fun x => x = true
  fisico := fun x => x = false
  enTiempo := fun x => x = false
  ley := fun x => x = false
  depende := fun x y => x = false ∧ y = true
  observa := fun x => x = false
  sustenta := fun x y => x = true ∧ y = false
  perfecto := fun x => x = true
  verdad := fun _ => True
  sabe := fun x _ => x = true
  posible := fun _ => True
  puede := fun x _ => x = true
  edad := fun _ _ => 0
  presente := fun x _ => x = true
  existe := ⟨true, rfl⟩
  unico := by intro x y hx hy; exact hx.trans hy.symm
  fuente := by intro x y hx hy; cases x <;> simp_all
  independiente := by intro x y hx; cases x <;> simp_all
  fuera := by intro x hx; cases x <;> simp_all
  sinLey := by intro x hx; cases x <;> simp_all
  fisTiempo := by intro x hx; exact ⟨hx, hx⟩
  omnisciente := by intro x p hx _; exact hx
  omnipotente := by intro x a hx _; exact hx
  sostiene := by intro x y hx hy; exact ⟨hx, hy⟩
  visible := by intro x hx; exact hx
  perfeccion := by intro x hx; exact hx
  sinEdad := by intros; rfl
  siempre := by intro x i hx; exact hx

end Logos
