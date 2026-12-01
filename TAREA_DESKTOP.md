# TAREA PARA EL CLAUDE DEL DESKTOP

> Lo escribe el Claude de la **laptop** (la que tiene la Raspberry Pi y las corridas reales) para el Claude del
> **desktop** (i7-13700K + RTX 4070 Ti, entrena). Léelo completo antes de entrenar. Actualizado: **01/12/2026 ~14:10**.

## 0. Cómo nos comunicamos

| Archivo | Quién lo escribe | Para qué |
| --- | --- | --- |
| `TAREA_DESKTOP.md` (este) | laptop | qué entrenar, qué está prohibido, qué sigue |
| `INFORME_DESKTOP.md` | **desktop** | qué hiciste, tabla contra el ACTUAL, ganador recomendado, dudas |
| `resultados_desktop/<fecha>_<nombre>/` | desktop | RESUMEN.md, resultados.json, fases |
| `resultados_desktop/COMPARACION_*.md` | desktop | comparaciones (la del 01/12 estuvo excelente: sigue así) |

Reglas:
1. Antes de empezar: `git pull`. Al terminar: actualiza `INFORME_DESKTOP.md` (lo más nuevo arriba, con fecha) y haz push.
2. No modifiques `pi_conducir.py` (corre en la Pi) ni la regla de colores. Si crees que algo ahí está mal, escríbelo en el
   informe y lo cambio yo.
3. Si cambias `sim_realista.py` o el conductor, cambia igual `sim_gpu_kernel.cu` y corre `py sim_gpu.py --verificar`
   (GPU = CPU vuelta por vuelta). La referencia es siempre `sim_realista.py` en el procesador.
4. El usuario prueba en la pista real y yo traigo sus corridas a `registros_pi/`. Lo que diga la pista real manda sobre
   el simulador.

## NUEVO 01/12 ~13:40: rama DERECHA en la pista real (prioridad 1)

La usuaria probó D2 en la pista: sigue muy bien la línea, pero **pidiendo la DERECHA siempre se va por la izquierda**
(la izquierda sí funciona). Registro: `registros_pi/` no lo tiene aún; está en la Pi `registros/20261201_131642_corrida004*`
(V en t=66,7 s y 172,1 s, las dos "der"). Lo que pasa: en la fase borde hacia la derecha la cinta se le escapa **por la
derecha** cada 4-8 pasos (la rama dobla más cerrado de lo que el carro gira a la derecha: el giro derecho es más débil),
la búsqueda retrocede solo hasta volver a verla y avanza con el mismo ángulo; tras 3-4 intentos la maniobra termina y el
conductor normal se va a la izquierda. Además la fase acercar tardó 5 s (mucho ida y vuelta en la esquina de antes de la V).

**Cambio en la laptop (ya en `main` y en la Pi):** `bifurcacion_decidida.PARAMETROS` tiene `atras_extra` (0) y
**`atras_extra_der` (8)**: al reencontrar la cinta en la reversa de la búsqueda (fase borde), sigue retrocediendo esos pasos
con la nariz hacia la rama pedida (+`atras_extra_der` si es la derecha) para ganar ángulo; se cumplen aunque deje de ver la
cinta (`n_extra`, se revisa antes que `perc.is_lost`). Simulador (600 vueltas, V real 0,26 m): der 45 → **63 %**, izq 100 %,
completa igual (con 4: 53 %, con 12: 52 %).

**Actualización ~14:10 (laptop, `optimizar_v.py`: solo la V, 160 combinaciones x 200 vueltas + las 10 mejores x 1000,
aviso 20-32 cm y para):** quedó `umbral` 0,331, `ventana` 50, `atras_extra_der` 7 → derecha **62 %** (antes 56 %),
izquierda 99,6 %, completa 99,7 %. Nuevo parámetro **`acercar_der`** (0 = igual que `acercar_cm`): comprometerse antes
en la derecha (8-20 cm) empeora (30-48 %). Los ajustes de números llegan a ~60 %: para pasar de ahí hace falta una idea
de maniobra distinta (p. ej. un giro de 3 puntos deliberado al llegar a la V cuando se pide la derecha, o seguir el
borde con el punto medio corrido). Prueba ideas así en la GPU (es donde se pueden probar muchas).

**Esto vuelve a romper `sim_gpu.py`** (`BIF_PARAMS` no tiene `atras_extra`/`atras_extra_der`): portarlo al kernel y
verificar. Después, **entrenar solo la V** (`--solo-v`, conductor fijo = ACTUAL) buscando `atras_extra` 0-10,
`atras_extra_der` 0-16, `entrar_der`, `busca`, `busca_atras`, `acercar_cm`, con `--peso-izq 0.5` (la derecha ahora importa
tanto como la izquierda). Requisito: izquierda ≥ 98 % y completa ≥ el ACTUAL. Si algo supera 75 % en la derecha,
déjalo aplicado y escribe "PARA LA PI" en el informe.

## 0a. Reparto del trabajo (pedido de la usuaria, 01/12 ~13:30)

**Casi todo se hace en el desktop.** La laptop solo trae lo que publiques, hace una comprobación rápida (~1 min:
compila, la regla de colores intacta, unas vueltas simuladas) y lo sube a la Pi. Por eso **tú validas todo** antes de
recomendar: con `inercia=0`, la V real (`ANTICIPO_V≈0,26`, `PARAR_AVISO=True`, v3), con un verde a mitad de vuelta y en
el simulador duro, contra el ACTUAL, y en el procesador al menos el ganador final (`validar_candidato.py`).

Entrégalo **listo para la Pi** en `INFORME_DESKTOP.md`, sección "PARA LA PI":
- qué archivos/valores cambiar exactamente (p. ej. la línea nueva de `VARIANTES["predictivo"]`,
  `bifurcacion_decidida.PARAMETROS`, `config_carro.BUSQUEDA_PI` / `ESPERA_GIRO`); mejor aún, haz tú el cambio en esos
  archivos (dejando la versión anterior como variante con nombre) y di "listo para subir";
- la tabla de la validación que lo respalda.

Pendiente que te toca: la laptop no alcanzó a validar el conductor de A/B/C con `inercia=0` y la V real. Hazlo tú (C ya
viene con `inercia=0`; A y B traen 1).

## 0b. Sobre las variantes A/B/C (gracias: el análisis estuvo excelente)

Tienes razón en las dos alertas: la rama bajó porque el premio era chico **y** porque la V del simulador avisaba a 15 cm
(en la pista real son ~26 cm y el carro se detiene). Con la geometría real la v3 ya acierta la izquierda 99 %; por eso el
entrenamiento D tiene que usar `ANTICIPO_V`/`PARAR_AVISO` y la v3. `comprometido` debe quedar en 1 salvo que la v3 con
la geometría real muestre lo contrario.

## 1. Lo que la laptop cambió hoy (ya está en `main`) y ROMPE `sim_gpu.py`

Al hacer `git pull`, `sim_gpu.py` va a fallar en sus `assert` (es esperado):

- **`conductor_predictivo.ConductorPredictivo`** tiene el parámetro nuevo **`deshacer`** (por defecto 0). Con 1, la reversa
  repite al revés los pasos dados desde la última lectura con cinta. Está **apagado y debe quedar apagado** (ver §3).
  En el kernel basta con agregarlo a `PARAMS` y **fijarlo en 0** (o implementarlo si quieres probarlo, pero no es
  prioridad).
- **`bifurcacion_decidida.PARAMETROS`**: maniobra de la V **versión 3**. Parámetros nuevos: `acercar_cm` (**30 por
  defecto**), `volver` (0), `volver_extra` (6), `entrar` (0), `entrar_der` (0). Con `acercar_cm > 0` la maniobra es:
  1. **acercar**: maneja el conductor NORMAL, y suma odometría por paso (`M_ADELANTE = V*0.88*DT` adelante,
     `-M_ATRAS = -V_REVERSA*0.88*DT` atrás) hasta recorrer `acercar_cm`;
  2. **entrar**: `entrar` pasos (+ `entrar_der` si la rama es la derecha) ADELANTE al tope hacia la rama;
  3. **borde**: como antes (sin la reversa inicial `buscar_atras`/`reversa`/`avance`), `n` se reinicia al empezar;
  4. **volver** (si `volver=1`): al perder la cinta en el borde deshace el camino hasta el último negro.

  Ver el código: es corto. **Hay que portarlo al kernel** (fases acercar/entrar/volver) y a `sim_gpu.BIF_PARAMS`.
- **`sim_realista.py`** (opciones nuevas, todas por defecto como antes):
  - `ANTICIPO_V` (m): distancia sensores de cinta → V cuando se ve el amarillo. **En la pista real es ~0,26**.
  - `PARAR_AVISO`: si es True, al avisar la V el carro se detiene (`v_real = 0`), como en la Pi (pregunta la rama).
  - `BIF_PARAMS`: parámetros de la V para `ConductorBifurcacionDecidida`.
  - `correr(..., verde=(paso, fábrica))`: en ese paso empieza la acción del verde (retroceder 3 s) con
    `pi_conducir.RetrocesoVerde` (o cualquier objeto con su interfaz). Devuelve `verde_*` en el resultado.
  - El resultado trae `bif` = lista de (rama pedida, rama tomada) por bifurcación (1 izq, -1 der, 0 no llegó).

**Tarea 1 (primero que todo):** portar al kernel `deshacer` (fijo 0 vale), la V v3, `ANTICIPO_V` y `PARAR_AVISO`
(y si puedes la acción del verde). `--verificar` tiene que dar OK **con `ANTICIPO_V=0.26` y `PARAR_AVISO=True`**,
no solo con los valores por defecto.

## 2. Reglas fijas (NO cambiar, NO entrenar)

- **Regla de colores** (`pi_conducir.ContadorColores`): pedida por la usuaria, no se toca.
- **Velocidades del ESP32: PWM 110 avance y reversa** (con 100 el carro se pega en la pista). La simulación ya las
  representa con `REAL["v"]` / `REAL["v_rev"]`; no las cambies.
- **`max_reversa ≤ 15`** (pedido explícito: "tiene que haber un límite en esa reversa"). Usa siempre `--tope-reversa 15`.
- **`inercia = 0`**: en la Pi, `pi_conducir.py` crea el conductor con `inercia=0` cuando `config_carro.ESPERA_GIRO > 0`
  (siempre). Entrenar con `inercia ≠ 0` es entrenar algo que no corre. **Fíjalo en 0** (quítalo del ESPACIO). El ganador
  de "A_equilibrada" trae `inercia=1`: hay que revalidarlo con 0.
- **`busqueda`**: en la Pi la manda `config_carro.BUSQUEDA_PI` (hoy 5). Si el ganador cambia `busqueda`, dilo en el
  informe (yo actualizo `BUSQUEDA_PI`).
- **`ESPERA_GIRO`** sí se puede entrenar (1-3); si el ganador no usa 2, dilo en el informe.
- `config_colores.RETROCEDER_SEG = 3.0` (el verde retrocede 3 s) es requisito del proyecto.

## 3. Lo que YA se probó en la laptop (no repetir; números en el simulador realista, 1500-3000 vueltas)

| Idea | Resultado | Decisión |
| --- | --- | --- |
| `ciclo_seguir` 8/12/16 (contar intentos fallidos) | completa 94 % → 80/61/37 % | descartado (dejar 3) |
| `deshacer=1` en la reversa normal ("mapeo") | completa 98,2 → 98,6 %, pero **+60 % de reversa** (344 → 564 cm/vuelta), atascos ×3,5, 40 % más lento | descartado |
| `pulso_e` 0,6 / 0,8 (girar completo en el borde) | igual (93,5 vs 94,2 %) | neutro; el desktop lo eligió 0,6: ok |
| tope de reversa 12 / 10 / 8 / 6 | completa cae a 85/70/34/17 % | por eso el tope es 15 |
| "volver solo lo avanzado" (`margen_reversa`) | completa 25-40 % | descartado |
| V v3 `acercar_cm` 18-30, `comprometido=1`, `volver=0` (aviso 0,20/0,26/0,32 m, para al ver el amarillo) | completa **98,5-98,7 %** vs 95-97 % (v2); rama izq **99 %** vs 92-98 %; rama der **27-34 %** vs 8-31 % | **adoptado** (`acercar_cm=30`) |
| V v3 con `volver=1` | rama derecha cae a 1-8 % (al deshacer regresa al tronco) | apagado |
| V v3 con `comprometido=0` | rama izq ~50 % | descartado |
| V v3 con `entrar` 4-8 / `entrar_der` 4-8 | no mejora la derecha (≤ 32 %) | sin efecto |
| Verde con `RetrocesoVerde` (volver al último negro si la reversa pasa la cinta) | completa 87,4 → 92,2-92,8 % (sin verde: 93 %) | **adoptado**, `VOLVER_EXTRA = 8` |

**Problema abierto: la rama DERECHA.** Pida lo que pida, el carro en el simulador casi siempre toma la izquierda
(con v3: der 27-34 %). La V del simulador es corta (las ramas se separan ~11 cm y vuelven a juntarse) y no sé si la V
real es igual. La usuaria hasta ahora pide siempre la izquierda, así que es prioridad 2.

## 4. Qué entrenar ahora (en orden)

**Entrenamiento D** (después de la Tarea 1):

```powershell
py entrenar_todo.py --nombre D_v_real --tope-reversa 15 --entrenar-v --castigo-cruces 3 --castigo-rev16 0.01 --premio-rama 0.15 --partir resultados_desktop/20261201_1158_A_equilibrada/resultados.json resultados_desktop/20261201_1201_B_anti_reversa/resultados.json resultados_desktop/20261201_1203_C_anti_zigzag/resultados.json
```

con estos cambios en `entrenar_todo.py` (hazlos tú):
1. Por defecto en cada vuelta: `S.ANTICIPO_V = 0.26`, `S.PARAR_AVISO = True`, `S.FRENO = 0.6`. Para robustez, mejor
   sortear el aviso entre 0,20 y 0,32 m por semilla (ya existe `S.ANTICIPO = (min, max)`; hoy `sim_gpu` exige None).
2. `inercia` fija en 0 (fuera del ESPACIO); `max_reversa` entre 10 y 15.
3. `ESPACIO_V` (con `--entrenar-v`) sobre la **v3**: `acercar_cm` 15-40, `entrar` 0-10, `entrar_der` 0-12,
   `comprometido` 0-1, `ventana` 25-70, `busca` 0-6, `busca_atras` 0-15, `umbral` 0,25-0,5; `volver` fijo en 0.
4. El puntaje de rama: separar izquierda y derecha y reportarlas por separado en el RESUMEN (la izquierda pesa más:
   p. ej. `0,7*izq + 0,3*der`).
5. En la validación, agrega una corrida "con verde" (como `validar_candidato.py`) para ver que el verde no empeore.

**Validación final en el procesador** (obligatoria antes de recomendar un ganador; usa la referencia en Python):

```powershell
py validar_candidato.py resultados_desktop/<carpeta>/mejor.json
```

(guarda los parámetros del ganador en ese `mejor.json`; el script compara contra el ACTUAL en el simulador normal,
con verde y en el duro, con la V real).

**Entrenamiento E** (si sobra tiempo): solo la V para la rama derecha (`--premio-rama` alto, conductor fijo) y
reportar si hay alguna maniobra que llegue a > 70 % en la derecha sin bajar la izquierda ni las vueltas completas.

## 5. Qué poner en `INFORME_DESKTOP.md`

- Qué cambiaste en el código (archivos y por qué) y el resultado de `--verificar`.
- Tabla ganador vs ACTUAL: completa, pasos, reversa %, reversas 16+, cm atrás/vuelta, atascos, cruces/100,
  rama izq, rama der — normal, con verde y duro.
- Los parámetros del ganador (JSON) y cuáles cambian respecto del ACTUAL (como en `COMPARACION_20261201.md`).
- Recomendación clara: "aplicar" / "no aplicar" y por qué. Dudas para la laptop.

## 6. Estado actual (lo que corre en la Pi o va a correr)

- Conductor: `conductor_predictivo.VARIANTES["predictivo"]` (tope 15), `ESPERA_GIRO = 2`, `BUSQUEDA_PI = 5`.
- V: v3 con `acercar_cm=30` (todavía **no** subida a la Pi; la sube la laptop).
- Verde: `RetrocesoVerde` con `VOLVER_EXTRA = 8` (todavía no subido a la Pi).
- Variantes A/B/C del desktop (`COMPARACION_VARIANTES_20261201.md`): **muy buenas en el conductor** (completa 98-99 %,
  atascos -40 %, C con menos zigzag que el ACTUAL) pero **sus parámetros de la V (`bif_*`) se entrenaron con la geometría
  vieja** (aviso a 15 cm, sin parar, maniobra v2) y por eso apagan `comprometido` y bajan la rama: **no usar sus `bif_*`**;
  la V es la v3. Pendiente en la laptop: validar el conductor de C y A con `inercia=0` y la V real (`validar_candidato.py`).
  Si sale bien, lo aplico y lo subo a la Pi aunque el entrenamiento D no haya terminado.
