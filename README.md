<!-- Bloque M1 -->
# q230-phase-fabric

Núcleo determinista en punto fijo **Q2.30** con emulador de
correlaciones angulares **GPT** y malla discreta de fase.

## Alcance
- Aritmética `Q2.30` (`int32`, paso `2^-30`) frente a `float64`.
- Correlación angular `P(dtheta) = cos^2(dtheta)` con control de
  marginales.
- Malla discreta de fase con paso `dt` fijo y ablación (`c_cpl = 0`
  frente a `c_cpl > 0`).
- Control **RTL** medido en ciclos de reloj y frecuencia real.

## Fuera de alcance
- Cúbits físicos y operación criogénica.
- Latencia nula, rendimiento perfecto o invariantes infalibles.
- Gráficas usadas como prueba en lugar de baterías automáticas.
<!-- Bloque M2 -->
## Estructura
- `docs/SPEC.md`: rangos, redondeo, saturación y banderas.
- `docs/SYMBOLS.md`: diccionario cerrado en ASCII antes de LaTeX.
- `model/`: referencia bit-exacta, capa GPT y malla discreta.
- `rtl/`: implementación sintetizable y bancos de prueba.
- `tests/`: auditoría con semilla fija y cota `<= 2 ULP`.

## Símbolos base
- `R_H`: cociente `A_ciclo / (H * L)`, solo diagnóstico.
- `c_cpl`: acoplamiento entre capas (`0` en línea base).
- `T_layer`: transformación explícita entre capas.

## Criterios de cierre v1
- Error `<= 2 ULP` frente a `float64` cuantizado a `Q2.30`.
- Igualdad bit a bit entre `model/` y `rtl/`.
- Marginales equilibradas en GPT y malla acotada sin `NaN`.
