# Verde: reversa de 3 s SEGUIDOS (desktop, 01/12/2026)

Pedido: que la reversa del verde (3 s, `rl` lenta) salga **seguida** y no en pedazos como en las corridas #13 y #18.

## Qué se hizo

- `retroceso_camino.py` → `RetrocesoCamino(historial)`: misma interfaz que `RetrocesoVerde`
  (`paso(perc, n, tiempo_acabado) -> (accion, lenta, extra)` o `None`). **Deshace las últimas acciones ejecutadas**
  (mismo giro, sentido contrario; cada paso adelante = `V / (V_REVERSA·0,8)` ≈ 2,2 pasos de reversa lenta; los
  pasos que ya eran reversa se descuentan) y **nunca avanza** durante los 3 s. Si ve la cinta con |error| < 0,6
  (`CORRIGE_E`) la sigue en reversa; si no, manda el plan. `al_terminar(conductor, perc)` reinicia el conductor
  normal al terminar (el verde lo cortaba a mitad de una búsqueda en modo «reversa» y al volver seguía retrocediendo).
  Opciones probadas y apagadas: `FIN_EXTRA` (seguir en reversa si a los 3 s no ve la cinta) y `VOLVER_FIN` (volver
  adelante hasta el último negro después de los 3 s).
- `pi_conducir.py`: buffer `hist_acciones` (últimas 120 acciones ejecutadas: sin pausas de giro ni frenos; con la
  reversa lenta y el empujón), `VERDE_MODO = "retroceso" | "camino"`, evento en el resumen con el largo del plan, y la
  llamada a `al_terminar` si la acción la tiene. **Por defecto queda `"retroceso"` (RetrocesoVerde)**.
- `sim_realista.py` (solo con `verde` ≠ None): historial de órdenes ejecutadas, la fábrica recibe el historial si
  tiene `USA_HISTORIAL`, `verde[0]` puede ser una función `(t, perc) -> bool` (para empezar el verde recién perdida
  la cinta), llamada a `al_terminar`, y claves nuevas: `verde_t0`, `verde_pasos`, `verde_seguidas_max`,
  `verde_adelante`, `verde_tramos`, `verde_fin_off`. Con `verde=None` no cambia nada (no toca el `rng`).
- `verificar_funciones.py`: F2e (modo válido y la clase disponible), F2f (58 pasos seguidos atrás y lentos aunque
  cruce la cinta como en la #18), F2g (deshace el giro). TODO OK.

## Resultados (sim_realista CPU, V nueva, `FRENO 0,6`, aviso −9 a −3 cm, `PARAR_AVISO`; mismas semillas por variante)

Escenarios de llegada al verde: **azar** (paso 100-700, como `validar_candidato.py`), **perdida** (recién perdida la
cinta, 1-3 pasos, yendo adelante: la #18), **cruzando** (cinta en un borde |e| > 0,4 yendo adelante; solo tanda r2).
«Seguidos» = la racha más larga de pasos de reversa durante la acción (máximo posible 58: 60 pasos menos la pausa de
giro de 2). Tanda r3 (2000 vueltas por variante, `CORRIGE_E` 0,6, con reinicio del conductor):

| Rango | Llegada | Variante | Seguidos (media) | ≥ 55 de 60 | Tramos | Completa | Termina viendo la cinta | Se sale |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| normal | sin verde | — | — | — | — | 91,0 % | — | — |
| normal | azar | viejo (RetrocesoVerde) | 41,9 | 43 % | 2,07 | **89,4 %** | 88,9 % | 0 % |
| normal | azar | **camino** | **58,6** | **99,8 %** | **1,00** | 88,0 % | 90,2 % | 0 % |
| normal | perdida | viejo | 41,2 | 41 % | 1,99 | **89,7 %** | 87,3 % | 0 % |
| normal | perdida | **camino** | **58,0** | **100 %** | **1,00** | 89,1 % | 89,6 % | 0 % |
| duro | sin verde | — | — | — | — | 89,2 % | — | — |
| duro | azar | viejo | 37,8 | 33 % | 2,28 | **87,3 %** | 82,0 % | 0 % |
| duro | azar | **camino** | **58,6** | **99,8 %** | **1,00** | 85,0 % | 83,5 % | 0 % |
| duro | perdida | viejo | 37,1 | 29 % | 2,31 | **87,5 %** | 82,5 % | 0 % |
| duro | perdida | **camino** | **58,0** | **100 %** | **1,00** | 85,5 % | 83,7 % | 0 % |

Tanda r2 (3000 vueltas, sin reinicio del conductor), llegada **cruzando**: normal viejo 89,7 % / camino 87,7 %;
duro viejo 88,3 % / camino 86,3 %; seguidos 43,7 → 58,0. Desvío máximo de la cinta durante el verde: igual (3-4 cm).
Variantes: `razon` 1,73 vs 2,2 → igual; `CORRIGE_E` 0 → termina viendo la cinta 6-8 pts menos; `FIN_EXTRA` 10 →
termina viendo la cinta 96-97 % pero no completa más; `VOLVER_FIN` 30 → peor (−0,5 a −1 pt); el reinicio del conductor
→ +0,3 pt para «camino», nada para el viejo. Archivos: `r2_3000vueltas.txt`, `r3_2000vueltas_reinicio.txt`, `r*.json`.

## Por qué completa menos

Las vueltas que «camino» pierde de más se pierden casi todas en los 6 s siguientes al verde: el carro termina los 3 s
a 3-6 cm de la cinta, con la cinta ADELANTE, y el conductor predictivo, al verse perdido, entra en su búsqueda en
reversa (reversa 15 → girar → reversa...) y se aleja hasta `LOST_MAX` (ver `traza.py`, semillas 400130 y 500272).
El viejo no tiene ese problema porque, si pasa la cinta, vuelve adelante al último negro antes de soltar el mando.

## Recomendación

- **Continuidad: «camino» cumple** (≥ 55 de 60 en el 99,8-100 % de los verdes vs 29-43 % del viejo; un solo tramo).
- **Completa: 0,6-2,5 pts menos** que el viejo en todos los escenarios → según la regla, **no queda por defecto**
  (`VERDE_MODO = "retroceso"`). Para probarlo en la pista basta `VERDE_MODO = "camino"` en `pi_conducir.py`.
- Si la usuaria prefiere la reversa seguida aunque cueste ~1-2 pts de vueltas completas en el simulador, activarlo y
  anotar la fila en `VERSIONES.md` (v15). Lo que falta para que no empeore es la salida del verde: que el conductor
  sepa que la cinta quedó adelante (p. ej. `forzar_lado`/búsqueda hacia adelante al soltar el mando) — eso toca
  `conductor_predictivo.py`, que esta tarea no podía cambiar.
