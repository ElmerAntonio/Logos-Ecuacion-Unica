# P159 · Paquete de reproducibilidad independiente de «La Ecuación del Logos»

Este paquete permite que otra persona reproduzca los resultados **sin usar el código original**. Contiene la especificación de las pruebas, las convenciones, las tolerancias y diez casos ocultos. No contiene ninguna función del programa original.

## Fase 1 · Convenciones obligatorias

- Años astronómicos: 1 a. C. = 0, 2 a. C. = −1 (no existe el año 0 en el cómputo civil).
- Calendario juliano proléptico para fechas anteriores a 1582; gregoriano para 1844.
- Número de día juliano (JDN) estándar; el día civil empieza a medianoche.
- Luna nueva: cualquier método publicado. Debe declararse cuál (Meeus 1998, cap. 49; JPL DE431 o DE441; JPL Horizons). Escala de tiempo TT, convertida a UT con ΔT declarado (Espenak y Meeus, 2006, o Morrison y Stephenson, 2004).
- Hora local de Jerusalén: UT + 35,23°/15 h.
- Nisán 1 empieza la tarde en que se ve la luna creciente: 1 o 2 tardes después de la fecha local de la conjunción.
- Constantes: CODATA 2018. Cosmología: Planck 2018. H₀ = 67,36 km/s/Mpc; Λ = 1,09 × 10⁻⁵² m⁻².
- Lógica: un argumento es válido si «premisas ∧ ¬conclusión» es insatisfacible en cualquier demostrador (Z3, CVC5, Vampire, etc.).

## Fase 2 · Tolerancias

- Aritmética, calendarios y lógica: coincidencia exacta.
- Instantes de luna nueva: ± 10 minutos con el mismo método; con otro método, declarar la diferencia.
- Monte Carlo: dentro de 2σ del valor exacto o de referencia.
- Diagonalización y series: 10 cifras significativas.
- Fechas históricas: no hay tolerancia numérica; se informa el escenario de calendario usado.

## Fase 3 · Casos ocultos

Resuelve los diez casos de `casos_ocultos_entradas.json` **antes** de pedir las respuestas. Las respuestas originales están selladas en otro archivo, que el autor no entrega hasta recibir las tuyas. Su huella SHA-256 es:

`d610622a67657236762b0c713f1e914950a514d7c4ef5135d4a9e5b6cde5149f`

Si el archivo de respuestas que recibas después no tiene exactamente esta huella, fue modificado.

## Fase 4 · Lista de las pruebas

Categorías: P1 aritmética · P2 formalización lógica · P3 correspondencia empírica · P4 interpretación. Cada prueba debe reproducirse a partir de su enunciado y de sus datos citados.

| # | Sección | Cat. | Prueba | Resultado original |
|---|---|---|---|---|
| 1 | A | P3 | Longitud de Planck ≈ 1,616 × 10⁻³⁵ m | 1.616255e-35 m |
| 2 | A | P3 | Diámetro del universo observable ≈ 8,8 × 10²⁶ m (10^26,9) | 8.798e+26 m, log10 = 26.94 |
| 3 | A | P3 | De Planck al universo observable hay ~62 órdenes de magnitud | 61.74 |
| 4 | A | P3 | Centro geométrico de la escala ≈ 10⁻⁴ m (grosor de un cabello) | 1.19e-04 m |
| 5 | A | P3 | Resolución máxima del LHC (13,6 TeV) ≈ 10⁻²⁰ m | 1.45e-20 m → 'por debajo de ~10⁻¹⁹ m nadie ha medido' es prudente |
| 6 | A | P3 | Materia oscura ≈ 5 veces la ordinaria | 5.36 (Planck 2018) |
| 7 | A | P3 | Λ ≈ 1,1 × 10⁻⁵² m⁻² | 1.089e-52 m⁻² |
| 8 | A | P3 | Modelo Estándar: 19 parámetros; 26 con neutrinos (Dirac) | 19 y 26 |
| 9 | B | P1 | Marca «Planck» (10^-35) | debería estar en x = 30.0, está en 30 |
| 10 | B | P1 | Marca «Protón» (10^-15) | debería estar en x = 222.0, está en 222 |
| 11 | B | P1 | Marca «Átomo» (10^-10) | debería estar en x = 270.0, está en 270 |
| 12 | B | P1 | Marca «Célula» (10^-5) | debería estar en x = 318.0, está en 318 |
| 13 | B | P1 | Marca «Ser humano» (10^0) | debería estar en x = 366.0, está en 366 |
| 14 | B | P1 | Marca «Tierra» (10^7) | debería estar en x = 433.2, está en 433 |
| 15 | B | P1 | Marca «Órbita terrestre» (10^11) | debería estar en x = 471.6, está en 471 |
| 16 | B | P1 | Marca «Vía Láctea» (10^21) | debería estar en x = 567.6, está en 567 |
| 17 | B | P3 | Marca «Universo observable» (10^27) | debería estar en x = 625.2, está en 625 |
| 18 | C | P1 | Término (R − 2Λ)/16πG tiene dimensión 4 ⇒ ∫d⁴x(...) adimensional | [(R − 2Λ)/16πG] = 4 |
| 19 | C | P1 | Término Tr F F tiene dimensión 4 ⇒ ∫d⁴x(...) adimensional | [Tr F F] = 4 |
| 20 | C | P1 | Término i ψ̄ γ D ψ tiene dimensión 4 ⇒ ∫d⁴x(...) adimensional | [i ψ̄ γ D ψ] = 4 |
| 21 | C | P1 | Término /D φ/² tiene dimensión 4 ⇒ ∫d⁴x(...) adimensional | [/D φ/²] = 4 |
| 22 | C | P1 | Término V(φ) = μ²/φ/² + λ/φ/⁴ tiene dimensión 4 ⇒ ∫d⁴x(...) adimensional | [V(φ) = μ²/φ/² + λ/φ/⁴] = 4 |
| 23 | C | P1 | Término ψ̄ y φ ψ tiene dimensión 4 ⇒ ∫d⁴x(...) adimensional | [ψ̄ y φ ψ] = 4 |
| 24 | C | P1 | SI: (c⁴/16πG)∫R √−g dt d³x tiene unidades de ħ (J·s) | kg*m**2/s |
| 25 | D | P1 | −/∂φ/² = +(∂tφ)² − (∇φ)²: energía cinética positiva | 3.170 |
| 26 | D | P1 | Con (R − 2Λ): en el vacío R = 4Λ > 0 (de Sitter, expansión acelerada) |  |
| 27 | D | P1 | {γ^μ, γ^ν} = −2g^{μν}: así «+ i ψ̄γ^μD_μψ» es el término de Dirac correcto |  |
| 28 | E | P1 | Tr(TᵃTᵇ) = ½ δᵃᵇ |  |
| 29 | E | P1 | −½ Tr F_μν F^μν = −¼ Fᵃ_μν Fᵃ^μν | 2.230347 = 2.230347 |
| 30 | E | P1 | «−¼ Tr F F» (lo que estaba escrito) da la mitad: hay que escribir −½ Tr F F | −¼ Tr F F = 1.115173 ≠ 2.230347 |
| 31 | F | P1 | λ = 0 ⇒ C = P·Y (antes de la gracia) |  |
| 32 | F | P1 | λ = 1 ⇒ C = P·K: Y desaparece, P permanece |  |
| 33 | F | P1 | Los pesos (1 − λ) y λ suman 1 (mezcla convexa) |  |
| 34 | F | P1 | Iterar 6 veces = mezcla con λ₆ = 1 − (1 − a)⁶ |  |
| 35 | F | P1 | Con 0 < a < 1, λₙ < 1 para todo n finito (λ < 1 en esta vida) | exacto: 1 − λ₁₉₉ = 0,7¹⁹⁹ ≈ 1.49e-31 > 0 |
| 36 | F | P1 | Demostración simbólica: 1 − λₙ = (1 − a)ⁿ > 0 si 0 < a < 1 |  |
| 37 | F | P1 | λₙ → 1 solo en el límite n → ∞ |  |
| 38 | F | P1 | Con caídas λ sube y baja pero nunca llega a 1 sin el salto final | exacto: 244 subidas, 149 caídas, λ final < 1; prueba: 1 − λₖ₊₁ = (1 − aₖ)(1 − λₖ) > 0 |
| 39 | G | P2 | De A ⇒ (B ∧ F) se sigue ¬F ⇒ ¬A (contrapositivo válido) | 8/8 filas de la tabla de verdad |
| 40 | G | P2 | El recíproco F ⇒ A NO se sigue (buenos frutos no bastan, Mat 7:21-23) | hay contraejemplo: A falso, F verdadero |
| 41 | G | P2 | Por eso «⟹» y no «⟺» |  |
| 42 | G | P2 | 𝔉 tiene 9 elementos (Gál 5:22-23) |  |
| 43 | G | P2 | Se usa ⊆ (conjunto de frutos contenido en 𝔉), no ∈ |  |
| 44 | H | P1 | λ(Ω) = 1 ⇒ (1 − λ(Ω))·Y = 0 |  |
| 45 | H | P1 | 𝕊 = {t : t ≡ 0 (mod 7)} contando desde el día 1 de la creación marca los días 7, 14, 21… | [7, 14, 21, 28, 35, 42, 49] |
| 46 | I | P2 | Solo un candidato cumple todos los hechos históricos H(x) | cumple(n): ['Jesús de Nazaret'] |
| 47 | I | P2 | Sustituir 𝔏 por «el Tao» ya no funciona: falla los 7 hechos |  |
| 48 | I | P2 | Una persona histórica distinta (Juan el Bautista) también falla: no fue ejecutado por Pilato |  |
| 49 | I | P2 | ιx H(x) está bien definido: existe y es único (∃!x H(x)) |  |
| 50 | J | P1 | 69 semanas = 483 años: de 457 a. C. a 27 d. C. (bautismo y unción) | 27 d. C. |
| 51 | J | P4 | Mitad de la semana 70: 27 + 3,5 ≈ 31 d. C. (la cruz, lectura adventista) | 30.5 |
| 52 | J | P1 | 70 semanas = 490 años: termina en 34 d. C. | 34 d. C. |
| 53 | J | P1 | 2300 tardes y mañanas = 2300 años desde 457 a. C.: 1844 | 1844 d. C. |
| 54 | J | P1 | Si se olvida que no hay año 0, da 26 d. C. (error común) | por eso se cuenta con años astronómicos |
| 55 | J | P1 | La copia de Daniel más antigua (Qumrán, fines del s. II a. C.) es ~150 años anterior a 27 d. C. | 151 años |
| 56 | J | P1 | El rollo de Isaías (con Isaías 53) es anterior a la cruz |  |
| 57 | K | P3 | Isaías 53: el manuscrito es al menos 78 años anterior a la cruz (peor caso del carbono 14) | 78 años |
| 58 | K | P3 | Daniel 9:25: copia al menos ~126 años anterior al año 27 | 126 años |
| 59 | K | P3 | Daniel 2 y 7: copia al menos ~575 años anterior a la división de Roma (476) | 575 años |
| 60 | K | P3 | Daniel 8:14: la fecha 1844 se calcula; el cumplimiento (en el santuario celestial) se cree | la aritmética es comprobable; el suceso no lo puede observar un historiador |
| 61 | L | P3 | Tabaco «veneno lento» (Spiritual Gifts 4a, 1864) → Informe del Cirujano General de EE. UU. (1964) | 100 años; pero reformadores y metodistas ya lo condenaban antes: no fue exclusiva de ella |
| 62 | L | P3 | «Gérmenes cancerosos» (El ministerio de curación, 1905) → Rous demuestra virus que causan cáncer (1911; Nobel 1966) | confirmado en parte: virus causan algunos cánceres |
| 63 | L | P3 | Mente y cuerpo unidos (1867, 1905) → psiconeuroinmunología (término de 1964) | 97 años |
| 64 | L | P3 | Hombres adventistas viven 7,28 años más (IC 95 % 6,59-7,97): el intervalo no incluye 0 |  |
| 65 | L | P3 | Mujeres adventistas viven 4,42 años más (IC 95 % 3,96-4,88): el intervalo no incluye 0 | es una correlación medida, no prueba por sí sola la inspiración |
| 66 | M | P2 | Quitando cualquiera de los 7 hechos, Jesús sigue siendo el único que cumple los otros 6 | 7 de 7 escenarios |
| 67 | M | P2 | Cada hecho tiene al menos 2 testimonios independientes | h1: 2, h2: 3, h3: 3, h4: 2, h5: 2, h6: 2, h7: 2 |
| 68 | M | P2 | Al menos 4 de los 7 hechos tienen una fuente no cristiana (romana, judía o arqueológica) |  |
| 69 | O | P2 | Solo cuentan como prueba principal las que cumplen AMBOS criterios | principales: ['Isaías 53', 'Daniel 9', 'Daniel 2 y 7']; las demás se citan como apoyo, no como prueba |
| 70 | P | P4 | Coherencia: el principio que da 27 d. C. en Daniel 9 da 1844 en Daniel 8:14, desde el mismo punto de partida | rechazar 1844 obliga a usar dos reglas distintas en dos capítulos que el ángel Gabriel une (Dan 9:21-23) |
| 71 | Q | P1 | Las tres expresiones dan el mismo número: 3½ tiempos = 42 meses = 1260 días | 1260 = 1260 = 1260 |
| 72 | Q | P1 | 538 d. C. + 1260 = 1798 d. C. (ambas fechas después de Cristo: no hay salto por el año 0) |  |
| 73 | R | P2 | Los hitos proféticos quedan en orden: α < 27 < 31 < 34 < 538 < 1798 < 1844 < Ω |  |
| 74 | R | P4 | De 38 afirmaciones, 21 son comprobables (N1-N3), 9 interpretación (N4) y 8 fe (N5) | 55% comprobable · 24% interpretación · 21% fe |
| 75 | S | P2 | Kalam: de «todo lo que comienza tiene causa» y «el universo comenzó» se DEDUCE que el universo tiene causa | Z3: premisas ∧ ¬conclusión = imposible |
| 76 | S | P2 | Leibniz: si lo contingente se explica por un ser necesario y el universo es contingente, EXISTE un ser necesario |  |
| 77 | S | P2 | Diseño: F → (N ∨ A ∨ D), F, ¬N, ¬A ⊢ D |  |
| 78 | S | P2 | Moral: (O → G), O ⊢ G (modus ponens) |  |
| 79 | S | P2 | Revelación: de «existe quien cumple H» (historia) y del axioma de Juan 1:3,14 (fe) se DEDUCE que el Creador entró en la historia | el único paso que no es historia ni lógica es el axioma R |
| 80 | S | P2 | Sin el axioma de fe R, la conclusión NO se deduce (Z3 encuentra un contraejemplo): la fe es un axioma declarado, no un truco |  |
| 81 | S | P2 | Control: «afirmar el consecuente» (P → Q, Q ⊢ P) es rechazado por Z3 |  |
| 82 | S | P2 | Control: «negar el antecedente» (P → Q, ¬P ⊢ ¬Q) es rechazado por Z3 |  |
| 83 | S | P2 | Consistencia: el sistema completo de axiomas tiene un modelo (Z3: sat), así que no encierra ninguna contradicción |  |
| 84 | S | P3 | BGV: si la expansión media es positiva, el pasado es finito (Δs ≤ 1/H_mín); 1/H₀ ≈ 14,5 mil millones de años y la edad medida, 13,8, cabe dentro | 1/H₀ = 14.52 mil millones de años; edad = 13,80 |
| 85 | T | P2 | De los 4 decretos bíblicos posibles, solo 1 (457 a. C.) lleva con 483 años a la ventana histórica del bautismo (26-30 d. C.) | Ciro (Esdras 1), 538 a. C. → 55 a. C.; Darío (Esdras 6), 520 a. C. → 37 a. C.; Artajerjes (Esdras 7), 457 a. C. → 27 d. C.; Artajerjes a Nehemías (Neh 2), 444 a. C. → 40 d. C. |
| 86 | T | P2 | Concesión al estadístico: un inicio elegido al azar en el período persa acertaría con probabilidad ~2,4 %; con 4 decretos para elegir, ~9,3 % | p = 0.024; con 4 intentos: 0.093. Es evidencia, no prueba |
| 87 | U | P2 | Carroll: «la física de S es cerrada» + «ocurrió la resurrección» es CONTRADICTORIO (Z3: unsat). La versión anterior escondía esto | la consistencia anterior pasaba porque estas premisas no estaban formalizadas |
| 88 | U | P2 | Corrección: con el axioma de intervención («S rige lo ordinario; el Verbo puede actuar») el sistema vuelve a ser consistente | nuevo axioma de fe declarado: A_int. Choca con el naturalismo de Carroll, y se dice |
| 89 | U | P2 | Problema de la brecha: sin un axioma de identidad, la causa, el ser necesario y el diseñador pueden ser tres entes distintos (Z3 encuentra el modelo) |  |
| 90 | U | P2 | Con el axioma de identidad (Juan 1:3: «todas las cosas por él fueron hechas») se deduce que son uno; es un axioma de fe más (A_id) |  |
| 91 | U | P2 | Hawking: si la ley de la gravedad es contingente, el principio de Leibniz se le aplica a ella y exige un ser necesario: la objeción traslada la pregunta, no la elimina | pero si alguien niega L1 (razón suficiente), la objeción de Hawking se sostiene: L1 es un axioma, no un teorema |
| 92 | U | P2 | Calendario juliano: ida y vuelta exacta día por día durante 3 años (corrige un error de meses de mayo a diciembre hallado en el cuarto tribunal) |  |
| 93 | U | P2 | Anderson afirmó «exacto al día»: del 14 mar 445 a. C. + 173 880 días al 6 abr 32 d. C. El cálculo juliano da el 4 de abril: falla por 2 días | resultado: 4/4/32 d. C. |
| 94 | U | P2 | Con 4 decretos × 2 tipos de año = 8 combinaciones, 2 caen en la vida adulta de Jesús (26-33 d. C.): 457 a. C. solar y 444 a. C. de 360 días | Ciro (Esdras 1) (solar) → 55 a. C.; Ciro (Esdras 1) (profético de 360 días) → 62 a. C.; Darío (Esdras 6) (solar) → 37 a. C.; Darío (Esdras 6) (profético de 360 días) → 44 a. C.; Artajerjes (Esdras 7) (solar) → 27 d. C.;  |
| 95 | U | P2 | Con esa flexibilidad, un acierto por azar tendría una probabilidad de ~27 %: Daniel 9 es evidencia débil como estadística, aunque el texto sea anterior | p por intento = 0.039; con 8 intentos = 0.27 |
| 96 | U | P2 | Ehrman/Hume: el estudio ya clasifica la resurrección como fe (N5), no como historia |  |
| 97 | U | P4 | Se retira h₇ de H por ser interpretación (N4); con h₁-h₆ el único candidato sigue siendo Jesús |  |
| 98 | U | P2 | Longevidad: hombres adventistas +7,28 años (Fraser 2001) y SUD +9,8 años (Enstrom 2008): la longevidad no distingue a una sola profecía | confirma los consejos (no fumar, no beber), no la inspiración de una autora en particular |
| 99 | V | P4 | Ford: leídos como 1150 días, los 2300 sacrificios dan ~3,15 años, cerca de los 3 años entre la profanación (167 a. C.) y la purificación del templo (164 a. C.) | 1150 días vs 3 años solares (1096 d): +54 d; vs 3 años lunares (1063 d): +87 d |
| 100 | V | P4 | Por eso la cadena 2300 → 1844 depende de dos pasos de interpretación (N4): día por año, y que el cuerno pequeño no se agote en Antíoco |  |
| 101 | V | P4 | Aun aceptando la fecha más tardía (163 a. C.), Daniel 9 se escribió 189 años antes del 27 d. C.: la fecha tardía no anula esa predicción | 163 a. C. → 27 d. C. |
| 102 | V | P4 | Pero con la fecha tardía, el cuarto reino de Daniel 2 y 7 sería Grecia, no Roma: por eso la fecha del libro se clasifica como N4 |  |
| 103 | V | P4 | Hay dos anclas en la propia tradición historicista: 533 + 1260 = 1793 y 538 + 1260 = 1798. Las cuentas son exactas; elegir el ancla es interpretación |  |
| 104 | V | P2 | Oppy: sin la premisa «todo lo que comienza tiene causa», el kalam ya no deduce nada. La validez no prueba las premisas | Z3 encuentra un modelo sin la premisa 1 |
| 105 | V | P4 | Sin la premisa «el universo comenzó», tampoco: el BGV muestra un límite de la inflación clásica, no un comienzo absoluto demostrado | Z3 encuentra un modelo sin la premisa 2 |
| 106 | W | P4 | De los 7 eslabones, 5 tienen apoyo en el Nuevo Testamento o en Apocalipsis; 2 (Dan 8-9 como una visión y el año 457) descansan solo en el AT |  |
| 107 | W | P4 | Ningún eslabón sube de nivel por tener más textos: los 7 siguen siendo interpretación (N4), porque cada texto también admite otra lectura |  |
| 108 | W | P4 | Los 7 textos del período (3 formas: tiempos, meses y días; en Daniel y en Apocalipsis) dan todos 1260 con años de 360 días y meses de 30 | Dan 7:25=1260, Dan 12:7=1260, Ap 12:14=1260, Ap 11:2=1260, Ap 13:5=1260, Ap 11:3=1260, Ap 12:6=1260 |
| 109 | W | P4 | Daniel 9 (copia 4QDanᶜ, s. II a. C.; fecha crítica más tardía, 163 a. C.): el texto existía antes del hecho que se le atribuye (27 d. C.): la copia entre autores no explica eso | diferencia mínima: 189 años |
| 110 | W | P4 | Isaías 53 (1QIsaᵃ, datada por C14 hasta 48 a. C.; que hable de Jesús es N4): el texto existía antes del hecho que se le atribuye (30 d. C.): la copia entre autores no explica eso | diferencia mínima: 77 años |
| 111 | X | P3 | Astronomía: en el año 30 d. C., Nisán 14 pudo caer en viernes, como dicen los cuatro evangelios (Humphreys y Waddington, Nature, 1983) | conjunción 22/3/30 (juliano); Nisán 14: 6/4/30 (jueves) o 7/4/30 (viernes) |
| 112 | X | P3 | Astronomía: en el año 33 d. C., Nisán 14 pudo caer en viernes, como dicen los cuatro evangelios (Humphreys y Waddington, Nature, 1983) | conjunción 19/3/33 (juliano); Nisán 14: 3/4/33 (viernes) o 4/4/33 (sábado) |
| 113 | X | P4 | En el año 31 d. C., con la lectura de Juan (muerte el 14 de Nisán), no cae en viernes con ninguna de las dos lunas; la auditoría AB muestra que con la de los sinópticos (15 de Nisán) y un mes intercalado sí es posible (27 de abril) | días posibles: martes, miércoles, miércoles, jueves |
| 114 | X | P3 | Los años 30 y 33 están dentro del gobierno de Pilato (26-36 d. C.), como exigen Tácito y los evangelios |  |
| 115 | X | P3 | Astronomía: con la luna nueva de octubre de 1844 (11 oct, 23:25 UT; ya 12 oct en Jerusalén), el 10 de Tishri caraíta empieza al atardecer del 22 o del 23 de octubre: el 22 de octubre es astronómicamente coherente | conjunción 12/10/1844 (hora de Jerusalén); comienza: tarde del 22/10/1844 (martes) o tarde del 23/10/1844 (miércoles) |
| 116 | X | P3 | Ajuste fino: Λ medida en unidades de Planck vale ~10⁻¹²² (Λ·l_P² ≈ 2,8 × 10⁻¹²²), el valor más pequeño y más ajustado de la física | Λ·l_P² = 2.85e-122 |
| 117 | X | P3 | La entropía del horizonte cósmico (Bekenstein-Hawking, S = A/4l_P²) es ~10¹²²: la base del cálculo de Penrose sobre lo improbable del estado inicial del universo | R = c/H₀ = 1.373e+26 m; S/k = 2.27e+122 |
| 118 | X | P3 | AHS-2, todos los vegetarianos: riesgo de muerte 0.88 (IC 95 % 0.8-0.97) → significativo (p < 0,05) | z = -2.60, p = 0.009 |
| 119 | X | P3 | AHS-2, hombres vegetarianos: riesgo de muerte 0.82 (IC 95 % 0.72-0.94) → significativo (p < 0,05) | z = -2.92, p = 0.004 |
| 120 | X | P3 | AHS-2, mujeres vegetarianas: riesgo de muerte 0.93 (IC 95 % 0.82-1.05) → NO significativo (p > 0,05) | z = -1.15, p = 0.250 |
| 121 | X | P3 | Bayes: con 27 % de acierto por azar, Daniel 9 multiplica las probabilidades a favor por ~3,7. En la escala de Jeffreys eso es evidencia «sustancial», no decisiva (<10) | razón de verosimilitud = 1/0.27 = 3.7 |
| 122 | X | P3 | Bayes: quien empieza con 1 % de confianza llega a ~4 %; quien empieza con 50 % llega a ~79 %. La profecía refuerza, pero no sustituye, la fe | 1 % → 3.6%; 50 % → 78.7% |
| 123 | X | P3 | Daniel 2 y 7: los cuatro imperios se suceden sin huecos ni solapamientos (605 a. C. → 476 d. C.); las fechas son históricas (N3), la identificación es N4 | Babilonia (605 a. C.-539 a. C.) → Medo-Persia (539 a. C.-331 a. C.) → Grecia (331 a. C.-168 a. C.) → Roma (168 a. C.-476 d. C.) |
| 124 | X | P4 | Mateo 24:15 se pronunció unos 194 años después de la purificación del templo (164 a. C.): Jesús ubicó en el futuro una abominación que la lectura de solo Antíoco ya daba por cumplida |  |
| 125 | Y | P3 | Unitariedad: Σ_Ω /⟨Ω/Û/α⟩/² = 1 (la probabilidad total se conserva exactamente; la historia no pierde nada) | /1 − Σ/ = 3.2e-15 |
| 126 | Y | P3 | Reversibilidad: Û(−t)·Û(t)/α⟩ = /α⟩ (la evolución cuántica de S no destruye información) |  |
| 127 | Y | P3 | Conservación de la energía: ⟨H⟩ es igual al principio y al final de la evolución | ⟨H⟩ = -8.000000000000 → -8.000000000000 |
| 128 | Y | P3 | La suma de caminos (Trotter) converge a ⟨Ω/Û/α⟩ con error ∝ 1/M²: duplicar los pasos divide el error entre 4 | errores: M=8: 3.7e-02, M=16: 9.4e-03, M=32: 2.3e-03, M=64: 5.8e-04; cocientes 4.00, 4.00, 4.00 |
| 129 | Y | P3 | Ising cuántico, 10 espines: la diagonalización da la energía exacta de Pfeuty (1970) hasta 13 cifras | -12.7849064429993 vs -12.7849064429993 |
| 130 | Y | P3 | Límite de la máquina: Lanczos con 27 espines (134,217,728 amplitudes cuánticas, 4.29 GB) reproduce la energía exacta | N=20: Δ=5e-12, 0.48 s; N=22: Δ=1e-12, 2.8 s; N=24: Δ=1e-12, 12.74 s; N=26: Δ=2e-12, 48.39 s; N=27: Δ=2e-12, 134.49 s |
| 131 | Y | P3 | Integral de caminos de Feynman (Monte Carlo, 4 millones de barridos por red): ⟨x²⟩ coincide con el valor exacto de la red dentro de 2σ | a=0.125: 0.49864±0.00046 vs 0.49903; a=0.25: 0.49608±0.00023 vs 0.49614; a=0.5: 0.48511±0.00013 vs 0.48507 |
| 132 | Y | P3 | Límite continuo (a → 0): la energía del vacío del oscilador cuántico sale E₀ = ħω/2, la energía de punto cero | E₀ extrapolada = 0.4997 ħω (exacto 0,5) |
| 133 | Y | P3 | La brecha E₁ − E₀ medida en el correlador de la integral de caminos coincide con ħω (dentro de 1 %) | a=0.125: 1.0010; a=0.25: 0.9972; a=0.5: 0.9898 |
| 134 | Y | P3 | Teoría de gauge U(1) en red (el término −¼F² de la ecuación): la plaqueta coincide con el resultado exacto I₁(β)/I₀(β) dentro de 2σ | β=1: 0.44634±0.00009 vs 0.44639; β=2: 0.69788±0.00007 vs 0.69778; β=4: 0.86348±0.00004 vs 0.86352; β=8: 0.93524±0.00002 vs 0.93524 |
| 135 | Y | P3 | QED a cinco lazos (12 672 diagramas de Feynman): con α del cesio el cálculo reproduce el valor publicado por Aoyama, Kinoshita y Nio (2019), 1 159 652 181,606 × 10⁻¹² | calculado: 1159652181.606 × 10⁻¹² |
| 136 | Y | P3 | Con α del rubidio, el factor g/2 calculado y el medido en 2023 (Fan y otros) coinciden en 12 cifras: la diferencia es de 0,3 partes por billón | teoría 1159652180.254 vs medida 1 159 652 180,59(13) × 10⁻¹²; diferencia -0.336 × 10⁻¹² (≈ 2σ) |
| 137 | Z | P3 | Energía de Planck: √(ħc⁵/G) = 1,22 × 10¹⁹ GeV, unas 10¹⁵ veces más que el LHC (13,6 TeV): por eso la gravedad cuántica es tan difícil de probar | E_P = 1.2209e+19 GeV; cociente con el LHC: 9.0e+14 |
| 138 | Z | P3 | GW170817: con 1,74 s de retraso en 26 Mpc, la velocidad de la gravedad difiere de la de la luz en menos de 7 × 10⁻¹⁶ | /v_g − c//c ≤ 6.5e-16 (LIGO, Virgo y Fermi publicaron −3 × 10⁻¹⁵ < Δv/c < 7 × 10⁻¹⁶) |
| 139 | Z | P3 | Neutrones que «rebotan» sobre un espejo: la ecuación de Schrödinger con la gravedad de la Tierra da niveles cuánticos de 1,41 peV y 13,7 µm, los que se midieron desde 2002 | E₁ = 1.407 peV; z₁ = 13.72 µm (cero de Airy a₁ = 2.3381) |
| 140 | Z | P3 | La S actual pasa los 4 filtros experimentales; dos modelos de control que los violan son rechazados: el filtro distingue | Teoría Central + Relatividad General (la S actual): pasa; modelo de prueba con gravitón masivo de 10⁻²⁰ eV: rechazada; modelo de prueba con violación lineal de Lorentz en 0,1 E_P: rechazada |
| 141 | Z | P3 | Forma simplificada de la Línea I: 𝔏[⟨Ω/e^(−iĤT)/α⟩] es equivalente a la integral de caminos (ver Y: Trotter converge con cociente 4,00). Cuando se conozca la gravedad cuántica, entra en Ĥ y la línea no cambia |  |
| 142 | AA | P3 | Regularidad medida: la entropía actual del universo (~10¹⁰⁴ k) es 10¹⁸ veces menor que la máxima que cabría en su horizonte (~10¹²² k) | S_máx/S_actual = 7.3e+17 |
| 143 | AA | P3 | Con la medida de Penrose (volumen del espacio de fases, que es una elección y no una medición), un estado como el nuestro tendría un peso relativo de e^(−10¹²²): sin especificar una medida no hay probabilidad (N4) | exponente ≈ −2.27e+122 |
| 144 | AA | P2 | Orden dentro del caos: las bifurcaciones de la ecuación logística convergen a la constante universal de Feigenbaum δ = 4,6692…, la misma en todos los sistemas de ese tipo | δ calculada = 4.669201108 (exacta 4,669201609…) |
| 145 | AA | P2 | Lógica: del orden solo no se deduce el propósito (Z3 encuentra un modelo): quien lo afirme debe declararlo como axioma |  |
| 146 | AA | P2 | Con los axiomas de fe de Juan 1:3 y Colosenses 1:16, Z3 deduce que todo, incluido el universo, tiene propósito |  |
| 147 | AA | P2 | Imperfección en la ecuación: en la Línea II, λ < 1 para toda vida finita (ninguna persona llega sola a la perfección), y λ(Ω) = 1 solo en la venida de Cristo |  |
| 148 | AB | P3 | Cada prueba anterior queda clasificada por lo que demuestra. Solo las P3 comparan con observaciones independientes; las P1 y P2 prueban que el cálculo y la deducción son correctos, no que las premisas sean verdaderas | P1 aritmética: 39 · P2 formalización: 41 · P3 correspondencia empírica: 50 · P4 interpretación: 17 |
| 149 | AB | P2 | Dos efemérides independientes (Meeus y astropy/ERFA) dan las mismas lunas nuevas en los años 26-36, con diferencias menores de 1 hora | diferencia máxima: 0.9 minutos en 44 conjunciones |
| 150 | AB | P2 | Auditoría sin suponer el resultado: de los años 26-36, solo algunos permiten una crucifixión en viernes en algún escenario de calendario; 30 y 33 están entre ellos, pero no son los únicos | años compatibles: 27, 28, 30, 31, 33, 34, 35 · 27: 2 escenario(s) / 28: 1 escenario(s) / 30: 2 escenario(s) / 31: 1 escenario(s) / 33: 1 escenario(s) / 34: 3 escenario(s) / 35: 1 escenario(s) |
| 151 | AB | P2 | Sensibilidad: solo un inicio entre 458 y 454 a. C. lleva las 69 semanas (483 años) a la ventana 26-30 d. C.; si la fecha del decreto cambiara fuera de esa franja, la conclusión cae | inicios compatibles: 454 a. C., 455 a. C., 456 a. C., 457 a. C., 458 a. C. |
| 152 | AB | P2 | Bajo 81 escenarios razonables, la razón de verosimilitud de Daniel 9 va de 1 a ~15: solo el escenario más favorable llega a «fuerte» (>10) y la mediana (~2) es débil. El resultado depende del modelo: queda como N4 | mínimo 1.0 · mediana 2.1 · máximo 15.4 |
| 153 | AB | P2 | Anti-trivialidad: sin Colosenses 1:16 no se deduce el propósito, y sin Juan 1:3 tampoco; cada axioma restringe algo y ninguno es decorativo |  |
| 154 | AB | P2 | Los axiomas no son tautologías: existe un modelo donde Juan 1:3 es falso (Z3 lo encuentra), así que afirmarlo es una tesis real, no una verdad lógica |  |
| 155 | AB | P4 | Modelo nulo: las afirmaciones físicas y matemáticas (N1-N2) son compatibles con los cuatro marcos; no distinguen entre teísmo, deísmo, panteísmo y naturalismo. Lo que distingue es la historia de Jesús (N3) y la interpretación (N4-N5) | 15 afirmaciones físicas y matemáticas compatibles con los 4 marcos |
| 156 | AB | P2 | Criterios de refutación registrados de antemano: 6 tesis con la condición que las haría retirar; hoy ninguno está activado | Viernes de la crucifixión: se retira si ningún año entre 26 y 36 admite viernes en ningún escenario · Daniel 9: se retira si la fecha del séptimo año de Artajerjes cae fuera de 458-454 a. C. · Línea 0 (𝔏 = ιx H(x)): se r |
| 157 | AB | P2 | Dos ejes: las 38 afirmaciones tienen nivel (N1-N5) y tipo de fundamento asignados uno por uno, sin que falte ni sobre ninguna |  |
| 158 | AB | P2 | Ninguna afirmación con fundamento teológico, hermenéutico o filosófico está en N1 o N2: ninguna conclusión hereda la certeza de un cálculo |  |
| 159 | AC | P2 | Gemini, no colapso: existe un modelo con toda la física (N1-N2) y sin el Logos (Z3: sat). La física no obliga a la fe; el marco no es una petición de principio |  |
| 160 | AC | P2 | Gemini, anti-degeneración: no puede haber un modelo que acepte todo y a la vez diga distinguir (Z3: unsat) |  |
| 161 | AC | P1 | Bayes con el prior escéptico de Gemini, Beta(1, 20), media 4,8 %: con la mediana de los escenarios la confianza sube solo a ~8 %, y aun en el escenario más favorable no pasa de la mitad. Daniel 9 no convence a un escéptico; es N4 | mínimo: 4.8% · mediana: 9.0% · máximo: 35.9% |
| 162 | AC | P4 | Matriz de compatibilidad (no es una tabla de probabilidades): con las mismas cuatro reglas para cada año, solo 30, 31 y 33 son compatibles con todas sin supuestos extra. 31 exige la lectura sinóptica con un mes intercalado | 27: Pilato compatible, Lucas solo con cómputo minoritario, Juan problemático, Pablo compatible / 28: Pilato compatible, Lucas solo con cómputo minoritario, Juan solo con cómputo minoritario, Pablo compatible / 30: Pilato |
| 163 | AC | P3 | Honestidad sobre la independencia: la Luna de astropy 'builtin' (ERFA moon98) y la serie de fases de Meeus salen de la misma tradición (Meeus 1998 / ELP2000-82). Coinciden en 0,9 minutos, pero eso es consistencia numérica, no dos verificaciones independientes |  |
| 164 | AC | P3 | Cuatro incertidumbres separadas: la mayor es histórica (± 1 mes) y observacional (± 1 día), no la numérica. Los 0,9 minutos no son precisión histórica | numérica (entre implementaciones): ≈ 1 minuto · astronómica (ΔT de la rotación terrestre en el año 30): del orden de minutos a decenas de minutos · observacional (cuándo se vio la luna creciente): ± 1 día · histórica (in |
| 165 | AC | P1 | Inventario de dependencias (por sección): varias pruebas comparten la misma función. No son confirmaciones independientes, sino consecuencias de un mismo código; un error ahí, como el del calendario, afectaría a todas | años sin cero (a_astro): 68 pruebas · Z3 (valido): 56 pruebas · calendario juliano (jdn, desde_jdn): 44 pruebas · luna nueva (luna_nueva): 32 pruebas · constantes CODATA/Planck: 29 pruebas |
| 166 | AC | P1 | Cada criterio de refutación declara su tipo (revisión, restricción, retirada o abandono). Gemini tiene razón: ninguno toca el núcleo de fe (N5), que por su naturaleza no es falsable empíricamente; solo pueden caer los módulos empíricos | Viernes de la crucifixión: retirada · Daniel 9: retirada · Línea 0 (𝔏 = ιx H(x)): abandono del ancla histórica · Salud adventista: retirada · Física de S: revisión de S (la tesis de fe no cambia) · Profecía de 1844: rest |
| 167 | AC | P2 | Respuesta honesta: sin las premisas bíblicas y teológicas, el sistema no produce ninguna predicción física nueva, y ningún resultado N1-N2 distingue este marco del naturalismo. Clasificación final: marco filosófico-teológico apoyado en resultados científicos y matemáticos; no es una teoría física nueva |  |

## Fase 5 · Informe

Para cada prueba, el verificador informa: herramienta usada, fuente de datos, resultado, coincidencia (sí/no) y, si difiere, la causa. Tienen que coincidir también los valores intermedios (fechas julianas, instantes, satisfacibilidad), no solo las conclusiones. Al final, el verificador indica dónde termina el dato y empieza la interpretación (R6) y qué resultados cambian al modificar una premisa (R7).
