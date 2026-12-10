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
# SPEC v1 — q230-phase-fabric

## 1. Formato Q2.30
- Tipo: entero con signo de 32 bits (`int32`).
- Escala: `2^-30` (`~9.313225746e-10`).
- Rango: `[-2.0, 2.0 - 2^-30]`.
- Redondeo: al par mas cercano en referencia y RTL.
- Saturacion: recorte explicito a `[INT32_MIN, INT32_MAX]`.

## 2. Modos (`mode_sel`, 2 bits)

| Codigo | Operacion | Dominio |
| --- | --- | --- |
| `00` | `sin(x), cos(x)` | `[-pi, pi]`, reduccion a `[0, pi/4]` |
| `01` | `atan2(y, x)` | `[-pi, pi]` |
| `10` | `tan(x)` | saturacion cerca de `+-pi/2` |
| `11` | `sinh(x), cosh(x)` | acotado a salida `Q2.30` |
## 3. Banderas y latencia
- `overflow_flag`: `1` si hay saturacion en salida.
- `range_err`: `1` en `atan2(0, 0)` o dominio invalido.
- Latencia: declarada en ciclos de reloj, nunca `0.00 ns`.
- Referencia STA: `1 ciclo` a `250 MHz` son `4.000 ns`.

## 4. Capa GPT y malla discreta
- GPT: `P(dtheta) = cos^2(dtheta)`; comprobar marginales.
- Malla base: `64 x 64` (`400 x 400` en corrida extendida).
- Paso `dt` fijo, contorno periodico y orden sincrono.
- Ablacion obligatoria: `c_cpl = 0` frente a `c_cpl > 0`.

## 5. Criterios de fallo
- Error maximo `> 2 ULP` frente a `float64` cuantizado.
- Divergencia bit a bit entre `model/` y `rtl/`.
- `NaN`, `Inf` o norma no acotada en `T` pasos.
- `R_H` se mide en pruebas; no multiplica ecuaciones.
<!-- Bloque M1 -->
# SYMBOLS v1 — q230-phase-fabric

Regla: redactar en ASCII y convertir a LaTeX al final.
Prohibido usar `#` como simbolo matematico o multiplicador.

| ASCII | LaTeX | Tipo | Unidades | Rol |
| --- | --- | --- | --- | --- |
| `q2_30` | `X_{Q2.30}` | `int32` | `2^-30` | Punto fijo |
| `mode_sel` | `\mathrm{mode}` | `2 bits` | adim. | Modo `00`..`11` |
| `overflow_flag` | `\mathrm{ovf}` | `1 bit` | adim. | Saturacion |
| `range_err` | `\mathrm{err}` | `1 bit` | adim. | Dominio invalido |
| `R_H` | `R_H` | `float` | adim. | Diagnostico |
| `c_cpl` | `c_{\mathrm{cpl}}` | `float` | adim. | Acoplamiento |
| `T_layer` | `T_{\mathrm{layer}}` | operador | segun capa | Paso entre capas |
| `p1` | `p_1` | `float` | adim. | Coherencia |
| `p2` | `p_2` | `float` | adim. | Amortiguacion |
<!-- Bloque M2 -->
## Reglas de uso

| ASCII | LaTeX | Tipo | Unidades | Rol |
| --- | --- | --- | --- | --- |
| `dt` | `\Delta t` | `float` | pasos | Paso fijo |
| `mesh_n` | `N` | `int` | celdas | Lado `64` o `400` |
| `sigma_ref` | `\sigma_{\mathrm{ref}}` | `float` | adim. | Calibracion |

- `R_H = A_ciclo / (H * L)`; solo se evalua en pruebas.
- Tolerancia base de `R_H`: `abs(R_H - 1.0) <= 1e-6`.
- Contorno de malla: periodico en ambos ejes.
- `c_cpl = 0.0` define la linea base de ablacion.
- `sigma_ref = 1.6625` es referencia, no constante fisica.
- Si cambia un simbolo aqui, se actualiza `model/` y `rtl/`.
