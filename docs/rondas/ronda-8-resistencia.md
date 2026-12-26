# Ronda 8 · La ecuación puesta a prueba (26 de diciembre de 2026)

Pedido de Antonio: mejorar lo que hay, calcular más y hacer más robustas las teorías y la ecuación. Se buscaron los puntos
más débiles y se atacaron con cálculos que podían salir en contra. Pruebas en la sección BD del verificador; programas en `robustez/`.

## Qué se debilita, qué se confirma y qué se refuerza

| Punto | Antes | Ahora | Nivel |
|---|---|---|---|
| Sumar evidencias | Se advertía que no se podían multiplicar sin más | Se sabe cuánto garantizan: cinco evidencias de Λ = 2 solo aseguran entre 0 y 1,11, según sus probabilidades. El producto (32) no está garantizado. **Se debilita** | N1 |
| Más testimonios de la resurrección | La red admitía dependencias, sin decir su efecto máximo | Si todos pasan por la convicción temprana C, el factor tiene un techo, P(C\|T₁)/P(C\|N), por muchos testimonios que se añadan. **Se debilita** la acumulación y **se aclara** qué dato falta | N1 la cota; N4 la estructura |
| Rivales no considerados | N₅ figuraba en la tabla, sin efecto en la cuenta | Aun con un factor de 10⁶ frente a los rivales nombrados, un 2/21 sin considerar deja P(T₁\|E) entre 33 % y 99,998 %. **Se debilita** la forma por parejas | N1 |
| Red de la resurrección | Envolvente por muestreo; faltaban los extremos globales | Extremos exactos: 0,24 a 4,24 donde el muestreo daba 0,84 a 1,25 (parámetros de 0,3 a 0,7). **Se corrige** | N1 |
| Λ_física = 1 | Estipulación sin margen de error | Si T y N difieren como máximo en un factor e^±δ, Λ_física queda en ese mismo margen. **Se refuerza**, salvo con previas de distinto truncamiento | N1 |
| Daniel 9, coincidencia | Probabilidad supuesta: 27 % | Medida con tres controles: 31 %, 23 % y 26 %. **Se confirma**: Λ de 3,2 a 4,3 como máximo | N1; N4 la lectura |
| Daniel 9, número 69 | — | Con la misma libertad aciertan también 67, 68, 70 y 78-82 semanas. **Se debilita** como argumento aritmético | N1 |
| Daniel 9 continuo | BF ≈ 8,7 con Δt = 0 | ≈ 5,0 calibrado con los controles; con otras previas, de 1,04 a 181. El valor alto (181) exige que la lectura se hubiera fijado antes de mirar el resultado. **Se debilita** | N1 el cálculo; N4 las previas |
| Daniel 9, rival | El azar | La lectura macabea también tiene un acierto (605 a. C. + 434 años = 171 a. C.) y un fallo (490 años desde 587 a. C. terminan 67 años tarde). Falta comparar T con ella, no solo con el azar | N3-N4 |
| El verificador | «359 de 359» sin medir cuánto vigilaba | De 120 números de entrada alterados un 5 % al azar, notó 76 (63 %, IC 95 % 54-71 %). Con seis pruebas nuevas contra referencias externas nota 7 de los 44 que se le escapaban. **Se debilita** la lectura de «todas correctas» como «todo comprobado» | N1 |

Entre los 37 errores que aún se escapan hay algunos inofensivos (número de pasos de una simulación, tolerancias) y otros que no lo son
tanto: la distancia a Sagitario A*, el término de apareamiento de los núcleos, la profundidad de la termoclina o la entropía del universo
pueden cambiar un 5 % sin que ninguna prueba lo note. La lista completa está en `robustez/resultados_mutantes_tras_reforzar.json`.

## Propuesta para la ecuación (pendiente de la decisión de Antonio; TESIS.md no cambia la fórmula)

La forma actual compara H con un rival a la vez. Se propone añadir, junto a ella, la probabilidad final como intervalo:

  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j + π_∅)  ≤  P(H | E)  ≤  π_H·ℓ_H / (π_H·ℓ_H + Σ_j π_j·ℓ_j)

- π son las probabilidades previas (suman 1), ℓ = P(E₁…E_k | hipótesis) calculada con la regla de la cadena, j recorre los
  rivales nombrados y π_∅ es la previa de «modelos no considerados».
- No contradice la forma actual: con un solo rival y π_∅ = 0 los dos extremos coinciden y se recupera O = O₀ · Λ.
- Ventaja: ningún resultado puede parecer más seguro de lo que permite lo que no se ha pensado. Costo: el resultado pasa a ser
  un intervalo, y hay que declarar π_∅.

## Qué queda abierto

1. Estimar P(C | N): con qué frecuencia surge una convicción así sin que el suceso haya ocurrido. Necesita especialistas y casos comparables.
2. Un factor de Daniel 9 frente a la lectura macabea, con la misma regla de acierto para las dos.
3. Los extremos exactos valen para las opciones por defecto de la red; con los enlaces `--h-e4`, `--h-sp` o `--fb-e1` hay que ampliar el cálculo.

## Límites

Los controles de Daniel 9 dependen de la ventana (8 años) y del rango de números elegidos: con otros rangos la tasa va de 20 % a 36 %.
Las obras marcadas con † no se leyeron en el original.
