# INFORME DEL CLAUDE DEL DESKTOP

> Lo escribe el desktop (i7-13700K + RTX 4070 Ti) para la laptop. Lo más nuevo arriba.

---

## 02/12/2026 ~14:45: LUZ, primera medición (prioridad de TAREA_DESKTOP) — con el modelo que ya tiene el simulador

Antes de agregar el modelo de luz nuevo (piso del blanco, diferencia entre sensores, manchas, que vienen después), barrido de
la GANANCIA de la cinta (`calib`; la cinta se lee ≈ calib × brillo de zona 0,55-1) con lo que ya existe. GPU, 5.000 vueltas
por nivel, llegada a la V por defecto. completa / izq / der:

| Luz (calib) | v19 (K) | v22 | v23 | **v24 activa (corta)** | TRAMOS |
| --- | --- | --- | --- | --- | --- |
| muy baja 0,25-0,35 | 51 / 62 / 59 % | 48 / 62 / 56 % | 47 / 62 / 57 % | 50 / 61 / 44 % | 46 / 62 / 55 % |
| baja 0,35-0,5 | 82 / 91 / 89 % | 79 / 91 / 84 % | 78 / 90 / 84 % | 82 / 90 / **63 %** | 75 / 90 / 81 % |
| hoy 0,55-0,65 | 89 / 95 / 93 % | 85 / 94 / 89 % | 84 / 94 / 89 % | 88 / 93 / **68 %** | 82 / 94 / 86 % |
| media 0,65-0,8 | 90 / 96 / 94 % | 85 / 95 / 90 % | 85 / 95 / 90 % | 90 / 94 / **69 %** | 83 / 95 / 87 % |
| buena 0,8-1,1 | 92 / 97 / 95 % | 88 / 96 / 90 % | 88 / 96 / 90 % | 92 / 95 / **70 %** | 86 / 96 / 89 % |

- Entre 0,35 y 1,1 todo se sostiene (baja 5-10 puntos en la luz baja). **Por debajo de ~0,35 se cae TODO** (también la
  conducción normal: completa ~50 %), no solo la V → en el lugar nuevo la calibración tiene que dejar la cinta normalizada
  bien arriba de 0,35 (objetivo > 0,6). Esto es lo primero para la guía de mañana.
- La v24 activa (reversa corta) es la que más pierde a la derecha en todos los niveles (~20 puntos menos que v23/TRAMOS).
  Si la pista no la confirma, v23 o TRAMOS.
- Siguiente (en curso): modelo de luz nuevo en los simuladores (piso del blanco, ±30 % entre sensores, manchas de 20-60 cm,
  más ruido), umbral relativo y la guía de calibración para la presentación.

---

## 02/12/2026 ~14:20: GIRO POR TRAMOS en la V derecha (idea de la usuaria) — `PARAMETROS_TRAMOS`, no activa

La usuaria: "puede que pida más reversa, pero lo puede hacer por tractos; no tiene que agarrar la vuelta completa. El carro
sabe que está atrás y hace pequeñas correcciones hacia la derecha."

**Código nuevo** (Python + kernel GPU, `sim_gpu.py --verificar` OK 720/720 en todos los escenarios, también con valores al
azar de lo nuevo): `fija_ciclos` / `fija_av_ciclo` en la maniobra fija. Si avanzando a la derecha no toca la cinta en
`fija_av_ciclo` pasos, vuelve a hacer `fija_rev` pasos atrás con la nariz a la derecha y otra vez adelante, hasta
`fija_ciclos` veces (una vuelta en varias maniobras: el carro rota casi en el lugar). 0 = como antes.

**`PARAMETROS_TRAMOS`** (mejor de 3.000 combinaciones en la GPU, 10.000 vueltas): siempre que pide la derecha, 8 atrás + 6
adelante, hasta 5 tramos; al tocar la cinta 4 más y sigue la línea; umbral 0,25.

| 10.000 vueltas | Recto (videos): completa / izq / der | Recto, luz de hoy | Nariz 0-15° a la der | Perdido, corrido izq (modelo #48-#52) | Termina detrás del amarillo: mediana / p90 |
| --- | --- | --- | --- | --- | --- |
| v22 activa | 86 / 96 / 90 % | 84 / 95 / 89 % | 86 / 95 / 91 % | 83 / 86 / 64 % | 13 / 25 cm |
| K (v19) | 91 / 97 / 94 % | 88 / 95 / 93 % | 90 / 96 / 93 % | 82 / 88 / 54 % | 10,5 / 16,5 cm |
| **TRAMOS** | 84 / 96 / 88 % | 81 / 94 / 86 % | 82 / 95 / 89 % | 77 / 78 / 42 % | **3,5 / 8,5 cm** |

("Detrás del amarillo": lo máximo que el carro queda más atrás del punto donde vio el amarillo, a lo largo de la pista, 300
vueltas con V derecha llegando recto. La reversa TOTAL sumando tramos es ~27 cm, pero intercalada con avances.)

**Lectura:** la idea funciona en el simulador: casi la misma derecha que la v22 sin perder terreno (no vuelve a la esquina
anterior). Lo que pierde es la llegada "perdido y corrido a la izquierda", que es un modelo, no lo que se ve en los videos de
hoy (11:44/11:47: llega recto sobre la cinta al amarillo). **Recomendación para la pista: `PARAMETROS = dict(PARAMETROS_TRAMOS)`.**

---

## 02/12/2026 ~13:30: la "sin reversa" salía mal por un ERROR del desktop; corregida (reversa CORTA, no activa)

La usuaria: "no tiene sentido que salga tan mal"; "no es sin reversa, es con una reversa reducida"; "el carro suele estar
adentro de la V; si retrocede más que la V perdemos terreno".

**El error (mío, de las 12:40):** tras tocar la línea seguía empujando a la derecha 8 pasos y durante 40 pasos prohibía corregir
a la izquierda. En la V medida (tramo de 12 cm a 42° y lados PARALELOS al tronco separados 16 cm), el carro toca la rama
derecha a ~15° y tiene que corregir un poco a la izquierda para quedarse encima: sin eso la cruzaba y se salía por fuera
(traza paso a paso en el simulador). Por eso daba derecha 2 %.

**Corregida** (`PARAMETROS_SIN_REVERSA` = `PARAMETROS_REVERSA_CORTA`, NO activa): siempre que pide la derecha, 14 pasos atrás
(~13 cm) con la nariz a la derecha, adelante a la derecha hasta tocar la línea, 3 pasos más y después sigue la línea normal;
tope de 18 pasos de reversa desde el amarillo; umbral 0,25. Búsqueda en la GPU (2.500 combinaciones con la reversa limitada a
~10 cm, las 12 mejores en 10.000 vueltas) y medición final (10.000 vueltas):

| Llegada a la V (luz normal) | v22 activa: der / cm atrás | K: der / cm atrás | corta 13 cm | corta ~9 cm (6 pasos) |
| --- | --- | --- | --- | --- |
| recta sobre la línea (como en los videos 11:44/11:47) | 89 % / 29 | 94 % / 25 | 69 % / 13 | 37 % / 9 |
| recta, nariz 0-15° a la derecha | 90 % / 29 | 93 % / 24 | 68 % / 13 | 48 % / 9 |
| perdido, corrido 3-7 cm a la izq, -15..40° | 63 % / 29 | 53 % / 26 | 15 % / 12 | 3 % / 8 |

(Con la luz de hoy, calib 0,55-0,65, todo baja 1-4 puntos; la izquierda y "completa" no cambian con la reversa corta.)

**Lectura:** en el simulador la reversa promedio es ~25-30 cm, no medio metro, y cuanto MENOS reversa, peor la derecha, de
forma monótona, incluso llegando recto. La causa es el radio de giro MEDIDO (75 cm, `DMAX_GRADOS` 14,3, `L` 0,19): hacia
adelante el carro necesita ~40 cm para girar 30°, y la V solo tiene ~30 cm de lado paralelo. **Si en la pista el carro gira
más cerrado que eso, el simulador está sobrevalorando la reversa** → vale la pena volver a medir el radio de giro al tope
(derecha e izquierda, el `der` del sorteo). El medio metro de la pista sí es sobrante: es la búsqueda hacia atrás por el
umbral (cinta 0,31-0,36 con la calibración de hoy).

**Lo que haría en la pista:** 1) v22 + `umbral=0.25` (o recalibrar): saca la reversa larga; 2) si igual retrocede de más,
`PARAMETROS = dict(PARAMETROS_SIN_REVERSA)` (13 cm) y ver qué dice la pista; 3) medir el radio de giro real.

---

## 02/12/2026 ~12:50: "esa reversa nunca es necesaria" (usuaria) + tu hallazgo de la calibración

**Evidencia nueva** (`registros_pi/02dic/evidencia_usuaria/`): `video_11-44-29` (sobre el amarillo gira la nariz a la
derecha y avanza a la división: bien) y `video_11-47-28` (tras el amarillo **retrocede hasta pasar la esquina** y aparece sobre
la diagonal anterior; luego vuelve y entra a la V). La usuaria: "no entiendo la necesidad de esa reversa; nunca va a ser
necesaria tanta reversa ni saltarse la línea".

**Recomendación principal (bajo riesgo): tu hallazgo.** Con la calibración de hoy la cinta se lee 0,31-0,36, por debajo del
`umbral` 0,376 de la V: la maniobra "no ve" la cinta, cree que está perdida y **se pone a buscar hacia atrás** (la reversa
larga y saltarse la línea salen de ahí). Arreglo: **recalibrar con la luz del día** y/o **`umbral` de la V a 0,25**. En el
simulador (calibración de hoy simulada, cinta ~0,33): K con umbral 0,25 = derecha 53 → 55 % en la llegada de la pista, el
resto igual → no empeora nada. `PARAMETROS = dict(PARAMETROS_FIJA, fija_si_perdido=1, umbral=0.25)` sería la v22 + eso.

**La reversa que ROTA el carro sí hace falta (física):** radio de giro ~75 cm (ruedas a 14,3°). Para que la nariz apunte
20-30° a la derecha hay que recorrer ~25-40 cm girando; la rama se abre a 42°: solo hacia adelante desde la división el carro no
alcanza a girar. La que sobra es la de "buscar a ciegas" (`busca_atras` 18 y el D2 en bucle tras la maniobra), y esa la
dispara sobre todo el umbral.

**Variante pedida por la usuaria, `PARAMETROS_SIN_REVERSA` (NO activa):** derecha con 2 pasos atrás (solo orientar),
adelante-derecha hasta tocar la línea, 8 más empujando, búsqueda solo ADELANTE, tope duro de 4 pasos de reversa desde el
amarillo y 40 pasos después (forzando la derecha), umbral 0,25. **En el simulador sale muy mal**:

| GPU, 10.000 vueltas, calibración de hoy | Pista: completa / izq / der | Centrado: completa / izq / der |
| --- | --- | --- |
| K (v19) | 78,5 / 84,5 / 53,4 % | 88,2 / 95,1 / 93,3 % |
| **v22 activa** (FIJA si perdido) | 78,6 / 82,8 / **62,2 %** | 84,1 / 94,8 / 89,1 % |
| v22 sin búsqueda atrás (`busca_atras` 0) | 39,8 / 64,5 / 41,9 % | 33,2 / 95,2 / 91,7 % |
| SIN_REVERSA | 11,6 / 67,6 / 2,8 % | 8,6 / 94,7 / 26,3 % |

(`busca_atras` es común a las dos ramas: quitarlo también baja la izquierda.) En el simulador, sin retroceder el carro perdido no
se recupera; la pista puede decir otra cosa, por eso queda lista para probar. Orden sugerido para la pista: 1) recalibrar /
umbral 0,25 con la v22; 2) si igual se va para atrás, `PARAMETROS_SIN_REVERSA`.

---

## 02/12/2026 ~12:00: la V a la DERECHA (TAREA v21) — evidencia nueva, simulador que SÍ falla, y la maniobra fija de la usuaria

**La Pi no cambia** (v19/v21 congeladas): todo lo nuevo son variantes con nombre, apagadas. `verificar_funciones.py`: TODO OK.

### 1. Evidencia nueva de la usuaria (`registros_pi/02dic/evidencia_usuaria/`) y lo que interpreto

- `video_11-29-33.mp4` (+ `cuadros_video_11-29-33.jpg`, corrida **#54**): el carro sale de la esquina de 45°, se detiene en
  el amarillo, se pide la **DERECHA**… y en los cuadros siguientes el carro está **otra vez ANTES del amarillo, junto a la
  esquina**: retrocedió ~30-40 cm pasando el amarillo. Es el "se fue muchísimo para atrás" de la usuaria.
- `video_11-33-42.mp4` (+ cuadros): el carro varios segundos casi quieto en esa esquina antes del amarillo, ida y vuelta
  sobre la cinta: ya volvió hasta la esquina y no regresa a la V.
- `foto_V_amarillo_1/2.png`: al contar el amarillo el carro está bien alineado sobre el tronco, con la barra de sensores
  en la división. **La llegada no es mala; el problema empieza después.**

- **3 videos más** (`video_11-36-46.mp4`, `video_11-37-53.mp4`, `video_11-38-42.mp4` + `cuadros_*`; el `11.37.53 (1)` que
  mandó era el mismo archivo): en los tres el carro se detiene en el amarillo con los sensores en la división, se responde
  la rama y **entra al hexágono y lo recorre SIN volver para atrás**; en los últimos cuadros va dentro del hexágono por la rama
  más cercana a la cámara (= la DERECHA del carro, según tu convención de los videos) y en el de 11:37 ya sale por el otro
  extremo. Parecen **salidas buenas a la derecha**. No sé qué versión corría ni tengo los registros: **cruzarlos con las
  corridas de esa hora** (¿qué cambió respecto de la #54 de las 11:29, que se fue para atrás?).

**Interpretación:** la falla no es "elegir mal en la división" sino que **el carro camina para atrás hasta la esquina y
pierde la V**. Coincide con #49/#50 (cuando la maniobra termina perdida, el D2 hace "1 adelante + 15 atrás" en bucle y pasa
el amarillo). Por eso la idea de la usuaria va directo al problema: **al tocar el amarillo, reversa con tope DURO (también
para el conductor después de la maniobra) y empujar SIEMPRE hacia la derecha**. Pedido a la laptop: el registro de la
#54 para confirmar qué fase hizo la reversa larga (la maniobra o el D2 después).

### 2. El simulador ya reproduce la falla de la pista

Con la llegada **perdida y corrida 3-7 cm a la IZQUIERDA** (-15..40°) —"el carro queda adentro de la V y más hacia la
izquierda" (usuaria)— la K da derecha **53 %** (duro 47 %) y la izquierda bien (88 %); la **K2 (v21) da 40 %**: peor que la K,
como en la pista (#52). Centrado, la K da 94 %. Nueva configuración en `sim_gpu.py --verificar` ("V pista 02/12").

### 3. La maniobra FIJA a la derecha (idea de la usuaria) — `PARAMETROS_FIJA`, NO activa

Nuevo en la maniobra (Python + GPU, por defecto 0 = como antes; solo al contar el amarillo pidiendo la DERECHA; la izquierda y
las curvas normales no cambian): `fija_der`, `fija_rev` (atrás con la nariz a la derecha, tope duro, sin mirar sensores),
`fija_av_min/max` (adelante al tope a la derecha hasta tocar la cinta), `fija_tras` (seguir empujando a la derecha aunque la
vea), `fija_si_perdido` (usar la fija solo si al empezar está perdido, como en las 5 corridas; si ve la cinta, la K). También
porté a la GPU `reversa_ver` y `busca_ciclos` (v21, laptop). `--verificar`: idénticas GPU = procesador.

`buscar_v_fija.py` (3000 combinaciones; `pruebas_v_fija/RESUMEN.md`). Mejor = `PARAMETROS_FIJA` (23 atrás nariz-derecha,
adelante-derecha hasta tocar la cinta, 13 más empujando, sigue el borde):

| GPU, 20.000 vueltas | Llegada como la pista: completa / izq / **der** | Pista duro: der | Centrado: completa / izq / der |
| --- | --- | --- | --- |
| K (v19) | 83,1 / 87,9 / **53,0 %** | 46,9 % | 90,9 / 96,4 / 94,1 % |
| K2 (v21, activa) | 83,2 / 87,9 / **39,6 %** | 34,8 % | 91,4 / 96,4 / 92,7 % |
| **FIJA** | 84,3 / 86,7 / **73,7 %** | **59,4 %** | **83,2** / 96,3 / 90,7 % ❌ |

Procesador (`validar_candidato.py`, llegada medida SIN torcer; `pruebas_v_fija/validar_candidato.txt`): completa 91,1 →
84,3 % ❌, der 95 → 92 %, izq igual. **Compromiso:** la fija sube mucho la derecha cuando el carro llega como en la pista,
pero llegando centrado (y viendo la cinta) pierde ~7 % de vueltas. Para eso está **`fija_si_perdido = 1`** (la fija solo si
llega perdido, como en las 5 corridas): agregado y verificado en `--verificar`, **sin medir todavía** (la usuaria pidió no
alargar la verificación). Recomendación para la pista: `PARAMETROS = dict(PARAMETROS_FIJA, fija_si_perdido=1)`, y si se sigue
yendo para atrás tras la maniobra, sumar el tope literal (`rev_presupuesto` 20, `post_avance` 20, `post_forzar` 1).
Decide la laptop.

---

## 01/12/2026 ~21:20: HALLAZGOS Y NOTAS (resumen). La interpretación y la decisión quedan para la laptop

**Notas de la usuaria (dichas en el desktop):**
1. Con la K, una bifurcación salió **exitosa** en la pista. En la #23 la V pidiendo la derecha falló una vez y salió muy bien otra.
2. **El verde y la V están bien separados en la pista: no deberían tener relación.** Después del verde ("camino") **no hay
   ningún problema**: sigue bien la pista. La primera reversa del verde salió perfecta.
3. El error de la V1 de la #23: **"al tocar amarillo se fue muchísimo para atrás"**. Pidió un límite de reversa al tocar el
   amarillo para forzarlo a casi solo avanzar hacia la dirección marcada; eligió probar la versión **"literal"**.
4. **La maniobra K ya era suficientemente buena: no hay que reducir ni cambiar lo que ya hace** (forzar la dirección ya lo
   hace); solo poner el límite a la reversa.

**Hallazgos del desktop:**
1. **Causa del giro a la izquierda en la V1 de la #23** (registro): al terminar la maniobra con la cinta centrada, la regla
   `contra_de` del conductor usaba el error de 5 s antes (de antes de la V) y giraba a la izquierda. Arreglo:
   `deriv_reset=1` en el conductor (neutro en el simulador). Detalle en la sección de las ~21:00.
2. **En el simulador, cualquier reducción de la reversa en la V empeora mucho** (completa 89 → 30-53 % con el límite
   literal): ahí retroceder es lo que reencuentra la cinta. **La pista dijo lo contrario** en la #23. En este punto el
   simulador no es confiable; por eso la prueba es en la pista.
3. El simulador tampoco reproduce el ~50/50 de la #23 llegando perdido (la K ahí acierta 89-98 %), ni el "después del
   verde no pasa nada" (en el simulador se pierden ~1,5 % más de vueltas tras el verde "camino"). Son dos defectos conocidos
   del simulador, no de la Pi.
4. Más entrenamiento de la V sobre este simulador ya no rinde (L ≈ K): la K está en el techo del simulador.

**Listo y sin activar** (para que la laptop decida): `bifurcacion_decidida.PARAMETROS_K_FRENO` (la K + `rev_presupuesto` 20,
`post_avance` 20, `post_bloqueo` 6, `post_forzar` 1) y `deriv_reset=1`. Cómo activarlo, qué mirar y el plan B, en "PARA LA
PI" (~21:10). `verificar_funciones.py`: TODO OK.

---

## PARA LA PI — PRUEBA ELEGIDA POR LA USUARIA (01/12 ~21:10): "la literal" (bloqueo de reversa al tocar amarillo)

La usuaria eligió probar en la pista el bloqueo de reversa literal. Está listo, **no activo** (decide/activa la laptop):

1. `bifurcacion_decidida.py`: `PARAMETROS = dict(PARAMETROS_K_FRENO)` — la K + `rev_presupuesto` 20 (máx. 20 pasos de
   reversa en total desde el amarillo), `post_avance` 20 (el límite sigue 20 pasos tras la maniobra), `post_bloqueo` 6 +
   `post_forzar` 1 (6 pasos después, avanzar siempre girando hacia la rama marcada).
2. `conductor_predictivo.py`: en `VARIANTES["predictivo"]` agregar `deriv_reset=1` (arreglo del giro a la izquierda de la
   V1 de la #23; neutro en el simulador).
3. `verificar_funciones.py` debe seguir en TODO OK (lo está con estos cambios como variante) y fila v16 en `VERSIONES.md`.

**Advertencia:** en el simulador esta combinación sale mucho peor (llegada torcida: completa 89 → 44 %, derecha 86 → 75 %;
sin torcer: completa 91 → 43 %, derecha 94 → 93 %): el simulador dice que sin poder retroceder el carro no reencuentra la
cinta. La pista dijo lo contrario en la #23, por eso se prueba ahí. Lo que hay que mirar: si en la V pidiendo la derecha ya
no se va hacia atrás y si después de la V sigue la pista (que no se pierda avanzando sin cinta). Si se pierde, volver a
`PARAMETROS_K` o probar `rev_presupuesto` 25-30.

## 01/12/2026 ~21:00: la V1 de la #23 (falló pidiendo la derecha): causa encontrada en el registro + bloqueo de reversa

### 1. Por qué giró a la IZQUIERDA al terminar la maniobra (registro de la #23)

Al terminar la maniobra la cinta quedó **centrada bajo los dos sensores** (0,685 / 0,710, e = −0,026) y el conductor eligió
`adelante-izq`. Causa: al retomar el control, el conductor compara contra su último error de **antes** de la V (−0,269 a
los 145,3 s, 5 s antes). La "variación" e − e_anterior = +0,24 > `contra_de` (0,146), con e < 0 y |e| < `u_e` → la regla
`contra_de` gira hacia el lado de la variación: **izquierda**. Perdió la cinta y terminó por la izquierda. En la V2 (bien)
la cinta quedó solo bajo el sensor derecho (e = −0,71) y la regla no aplicó.

**Arreglo: `ConductorPredictivo(deriv_reset=1)`** (nuevo; por defecto 0 = como antes): cuando otro (la V o el verde) manejó
los últimos pasos, al retomar se toma el error actual como el anterior (variación 0). Solo cambia el primer paso tras otra
maniobra. Simulador (GPU, 20.000 vueltas): neutro (completa, izq, der iguales ±0,1). **Recomendación: activarlo**
(`VARIANTES["predictivo"]` con `deriv_reset=1`); arregla un fallo visto en la pista sin costo en el simulador.

### 2. Pedido de la usuaria: "límite de reversa al tocar amarillo; forzarlo a casi solo avanzar y forzar la dirección"

Nuevo en la maniobra (Python + GPU, por defecto 0 = la K sigue igual): **`rev_presupuesto`** (pasos de reversa máximos en
total desde el amarillo; gastados, toda reversa —de la maniobra o del conductor— se cambia por avanzar hacia la rama
pedida), **`post_avance`** (pasos tras la maniobra en que el límite sigue), **`post_forzar`** (en los pasos de
`post_bloqueo`, ir recto también se cambia por girar hacia la rama pedida: "luego de hacer reversa sigue forzando
derecha"). En la V1 de la #23 la maniobra retrocedió ~34 pasos (~33 cm): el tope de la K (20 cm) es NETO y entre medio avanzó.

**En el simulador, reducir la reversa en la V empeora todo** (GPU, 20.000 vueltas, llegada torcida −10..25° y ±5 cm;
`probar_freno_reversa.py` y `pruebas_freno_reversa/RESUMEN.md`):

| | Completa | Izq | Der | Pasos atrás dentro de la V |
| --- | --- | --- | --- | --- |
| K activa | 89,1 % | 94,1 % | 86,0 % | 26,4 |
| K + `deriv_reset` | 89,1 % | 94,1 % | 86,1 % | 26,4 |
| `busca_atras` 18 → 10 (solo la búsqueda final) | 88,1 % | 92,6 % | 83,0 % | 21,3 |
| `busca_atras` 18 → 0 | 86,8 % | 89,9 % | 72,9 % | 13,3 |
| búsqueda final ADELANTE (`busca_fin` 10-20) | 46-80 % | 89-91 % | 76-80 % | 13-21 |
| límite total de reversa 10 / 20 / 25 pasos | 30 / 44 / 53 % | 92 / 87 / 82 % | 42 / 75 / 77 % | 10 / 19 / 23 |

**El simulador contradice a la pista en este punto:** en el simulador, retroceder para reencontrar la cinta casi siempre
funciona; en la pista esa reversa devolvió al carro al tronco y falló. Mientras el simulador no reproduzca eso, no se puede
optimizar la reversa contra él. Por eso **no activo el límite**; queda listo para PROBAR EN LA PISTA si la usuaria quiere:
la opción más suave es `bif_busca_atras` 10 (en el simulador −3 puntos en la derecha), la del pedido literal es
`rev_presupuesto` ~20 + `post_avance` 20 + `post_bloqueo` 6 + `post_forzar` 1 (en el simulador mucho peor). Decide la laptop
con la usuaria. `--verificar`, `sim_gpu_verde.py` OK; `verificar_funciones.py` TODO OK.

---

## 01/12/2026 ~20:20: la usuaria confirma que DESPUÉS DEL VERDE NO HAY PROBLEMA en la pista

"Después del verde (la reversa) no hay ningún problema: sigue bien la pista y está muy lejos de la V." → Lo de "buscar
hacia adelante después del verde" (tarea v15) **no hace falta**: las vueltas que el simulador pierde después del verde
"camino" son un defecto del simulador, no de la pista. `FIN_ADELANTE` queda en 0 (apagado) y no lo sigo. **El foco es la
V pidiendo la DERECHA** (caso #23): para reproducirlo necesito las lecturas crudas alrededor del final de la maniobra
(ver abajo).

## 01/12/2026 ~20:05: corrida #23 (TAREA ~19:50). Entrenamiento L. La Pi no cambia

- **Verde y V son independientes** (la usuaria: están bien separados en la pista). En el simulador, con la K, el verde
  "camino" no cambia el acierto de la maniobra de la V cuando el carro llega a ella; lo que baja es que más vueltas se
  pierden DESPUÉS del verde y no llegan a la V (no llegó: 3,8 % con "retroceso" → 5,3 % con "camino"). Es el problema de
  "buscar adelante después del verde" (v15), no de la V.
- **Nuevo en la maniobra de la V** (Python + GPU, por defecto 0 = la K sigue igual): `busca_fin` (si la búsqueda del borde
  se agota, seguir ADELANTE hacia la rama pedida en vez de terminar perdido tras 18 pasos atrás), `borde_min` (terminar
  solo tras N pasos siguiendo el borde CON la cinta vista), `post_bloqueo` (N pasos tras terminar en los que el conductor
  no puede avanzar girando hacia la otra rama). Son los arreglos del punto 4 de la tarea.
- **Nuevo en el verde** (`retroceso_camino.py`, por defecto 0): `FIN_ADELANTE` / `FIN_GIRO` = al terminar los 3 s sin ver la
  cinta, buscarla ADELANTE N pasos (hacia el último lado visto). Falta portarlo a la GPU y buscar el mejor valor.
- **El verde en la GPU** (`RetrocesoVerde`), `py sim_gpu_verde.py`: 4800/4800 idénticas. `--verificar` OK. TODO OK.
- **El caso de la #23 (llegar perdido a 7-9 cm) todavía NO se reproduce en el simulador:** la K acierta la derecha 98 %
  sin torcer, 95 % torcida y 89 % torcida y corrida 5 cm (en la pista fue 1 de 2). Le falta al simulador lo que pasa
  cuando la maniobra termina perdida y el conductor gira hacia la otra rama.
- **Entrenamiento L** (`resultados_desktop/<fecha>_L_V_caso23/`): solo la V (desde la K), llegada torcida −10..25° y
  corrida ±5 cm, puntaje = peor rama por ángulo, castigo por cada paso atrás dentro de la V, barandas, y los tres
  parámetros nuevos. **Resultado: mejora muy poco sobre la K** (GPU, mismas vueltas): derecha sin torcer 94,1 → 94,6 %,
  torcida 90,7 → 91,9 %, −10° y 2 cm a la izquierda 89,7 → 93,0 %, +25° y 2 cm 80,3 → 80,5 %, duro torcida 83,3 → 84,4 %;
  izquierda igual; completa −0,4 a −0,8 en el duro; la maniobra dura 2,5 pasos más. Casi no usa los arreglos nuevos
  (`borde_min` 1, `busca_fin` 0, `post_bloqueo` 0). **No aplicar: seguir con la K.**
- **Conclusión:** en el simulador la K ya está cerca del techo; la falla real de la #23 (≈ 50/50 llegando perdido) **no se
  reproduce** (ahí la K acierta 89-98 %). Entrenar más sobre este simulador no la va a arreglar: primero hay que lograr que
  el simulador falle como la pista. Sospechas: (a) en la pista el conductor normal gira a la IZQUIERDA apenas termina la
  maniobra perdida (en la V1 de la #23: `.LR .LR DiLR` con la cinta bajo los dos sensores) y en el simulador no; (b) la
  posición/rumbo al terminar la maniobra en la pista no la genera el simulador. **Pedido a la laptop:** de la #23 (y las
  próximas V pidiendo la derecha), las lecturas crudas de los sensores en los ~20 pasos alrededor del final de la maniobra,
  para reproducir ese instante en el simulador.

---

## 01/12/2026 ~19:15: el verde también corre en la GPU. La usuaria reporta: la bifurcación con la K (v14) fue EXITOSA

- **Pista real (dato de la usuaria en el desktop):** con la V forzada K activa (v14), la bifurcación salió bien. Cuando
  subas esa corrida a `registros_pi/`, la comparo con el simulador (ángulo y corrimiento de llegada).
- **Verde en la GPU** (`sim_gpu_kernel.cu`: `RetrocesoVerde` + `accion_reversa_siguiendo`; `sim_gpu.correr_crudo(...,
  verde=[paso por semilla])`). Nuevo `py sim_gpu_verde.py`: **4800/4800 vueltas idénticas** al procesador con un verde a
  mitad de vuelta (normal, duro y llegada torcida), incluidas las medidas del verde (reversa seguida, tramos, se sale,
  termina perdido). `--verificar` sigue OK y `verificar_funciones.py` TODO OK. Ahora la validación "con verde" se puede
  hacer con decenas de miles de vueltas. Falta portar `RetrocesoCamino` (el modo "camino"); lo hago si la laptop decide
  usarlo o para buscar el arreglo de "completa 1-2 puntos menos" (que el conductor busque adelante tras el verde).

---

## 01/12/2026 ~18:45: V FORZADA (TAREA v13, punto 1). Candidato `PARAMETROS_K`, NO activo: DECIDE LA LAPTOP. El verde, en curso

**La Pi sigue igual** (D2 + V v10). Nuevo en `bifurcacion_decidida.py`: **`PARAMETROS_K`** (no activo).

### 1. La falla de la pista reproducida en el simulador

- `pista_real`: la esquina de 45° a la derecha queda a **0,40 m** de la división (foto de la entrada; antes 0,33 m).
- `sim_realista.GIRO_AVISO` / `CORRIDO_AVISO` (apagados por defecto): al avisar la V, el carro se tuerce (girando alrededor
  de los sensores) y se corre de lado; `llegada` ahora trae el **ángulo de llegada** respecto del tronco. GPU igual.
- Llegando "normal" el carro ya viene **~+9°** (nariz a la izquierda: sale de la esquina a la derecha sin terminar de
  girar). Con la v10, la derecha según cómo llega (4000 vueltas cada una, simulador recalibrado):

| Nariz a la izquierda / corrimiento | 0° | +10° | +20° | +25° |
| --- | --- | --- | --- | --- |
| centrado | 90 % | 87 % | 76 % | **71 %** |
| 2 cm a la izquierda | 78 % | 76 % | 58 % | **51 %** |

  Es lo que describe la usuaria: llega inclinado de la curva y se va a la izquierda.

### 2. Maniobra forzada (Python + GPU; por defecto apagado = v10 igual)

- **`reversa_max_cm`**: tope de lo que la maniobra retrocede (odometría desde el aviso). Al llegar, deja de retroceder y
  pasa a girar al tope hacia la rama; la búsqueda del borde ya no retrocede (sigue adelante hacia la rama).
- **`ventana_ad`**: la ventana cuenta solo los pasos adelante (la #19 la gastó en reversas).
- `--verificar`: 36.000/36.000 vueltas idénticas GPU = procesador (incluida la llegada torcida). `verificar_funciones.py`:
  TODO OK.

### 3. Entrenamiento K (`resultados_desktop/<fecha>_K_V_forzada/`)

Solo la V (D2 congelado), `comprometido` fijo en 1, llegada torcida −10° a +25° y ±3 cm, puntaje = la peor rama por
ángulo de llegada, con las barandas dentro/fuera de la V. Ganador `PARAMETROS_K`: `reversa` 14 → **3** (y `reversa_der`
**12**), **`reversa_max_cm` 20**, **`cortar` 0** (fuerza el giro sin cortar), `avance_min` 2, `avance` 16 / `avance_der`
11, `atras_tronco` 4 / `atras_tronco_der` 11, `atras_extra_der` 2 → 8, `busca` 5, `busca_atras` 18, `buscar_atras` 33 /
`buscar_atras_der` 4.

GPU, mismas vueltas (rama izq / der, completa):

| Llegada | v10 | **K** |
| --- | --- | --- |
| +25°, centrado | 96,6 / **70,9 %**, 91,4 % | 96,4 / **92,1 %**, 91,4 % |
| +25°, 2 cm a la izquierda | 96,6 / **51,2 %**, 92,0 % | 96,0 / **80,3 %**, 91,3 % |
| −10°, 2 cm a la izquierda | **68,2** / 74,6 %, 80,0 % | **95,1** / 89,7 %, 85,1 % |
| sin torcer (20.000 vueltas) | 94,4 / 90,3 %, 90,92 % | **96,2 / 94,1 %**, 90,60 % |
| torcido −10..25 y ±3 cm (20.000) | 92,8 / **81,7 %**, 89,89 % | **95,6 / 90,7 %**, 89,97 % |
| duro, torcido (10.000) | 84,7 / 72,1 %, 78,71 % | 88,1 / 83,3 %, 77,84 % ❌ |

Dentro / fuera de la V: atascos dentro 0,092 → 0,057, pasos atrás dentro 28,1 → 26,6, fuera igual (reversas 16+ fuera
0,26 → 0,24 %). **Qué empeora:** completa en el duro −0,7 a −0,9 puntos; sin torcer −0,3. **Meta (derecha ≥ 95 %, izquierda
≥ 98 % llegando torcido) no alcanzada** (91 / 96 %), pero la derecha llegando torcida sube de 82 a 91 %.

**`validar_candidato.py`** (procesador, V medida, SIN torcer; `validar_candidato.txt` en la carpeta del K):

| | Completa | Pasos | Rev 16+ | cm atrás/vuelta | Atascos | Cruces/100 | Rama izq | **Rama der** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Normal: v10 → K | 91,2 → 90,9 % | 1849 → 1853 | 1,8 → 2,2 % ❌ | 622 → 622 | 5,78 → 5,77 | 1,4 → 1,4 | 95 → 96 % | **92 → 96 %** |
| Con verde | 89,8 → 89,1 % | 1944 → 1949 | 3,6 → 3,9 % ❌ | 671 → 671 | 6,93 → 6,93 | 1,6 → 1,6 | 94 → 96 % | **90 → 94 %** |
| Duro | 90,7 → 89,3 % ❌ | 1909 → 1907 | 1,7 → 2,0 % ❌ | 631 → 631 | 6,38 → 6,35 | 4,1 → 4,1 | 92 → 94 % | **87 → 90 %** |

Confirma la GPU. **Empeora:** completa −0,3 a −1,4 puntos y reversas 16+ +0,3 a +0,4 (las reversas de la maniobra en la
derecha son más largas: `reversa_der` 12). Atascos, zigzag y cm atrás iguales.

**Recomendación:** probar `PARAMETROS_K` en la pista pidiendo la DERECHA (`PARAMETROS = dict(PARAMETROS_K)` en
`bifurcacion_decidida.py`): es justo el caso que falla en la pista (llegar torcido) y ahí la derecha sube de 71-82 % a
91-92 % en el simulador. Decide la laptop.

### 4. Verde (TAREA v13, punto 2): reversa de 3 s SEGUIDOS. Hecho, NO activo: DECIDE LA LAPTOP

Detalle en `pruebas_verde/RESUMEN.md`. Nuevo **`retroceso_camino.RetrocesoCamino`** (misma interfaz que
`RetrocesoVerde`): retrocede **deshaciendo el camino** (las últimas acciones ejecutadas, de la más nueva a la más vieja:
mismo giro, sentido contrario, reversa lenta; cada paso adelante ≈ 2,2 pasos de reversa lenta) durante los 3 s, sin avanzar
nunca; si ve la cinta con |error| < 0,6 la sigue en reversa. En `pi_conducir.py`: historial `hist_acciones` (últimas 120
acciones ejecutadas, sin pausas) y **`VERDE_MODO = "retroceso"` (el de siempre) / `"camino"` (el nuevo)**.
`verificar_funciones.py`: F2e-F2g nuevos (modo válido, reversa seguida aunque cruce la cinta, deshace el giro): TODO OK.

2000 vueltas por variante, mismas semillas, V nueva ("perdido" = el verde 1-3 pasos después de perder la cinta, como la #18):

| | Reversa seguida (de 60) | ≥ 55 seguidos | Completa | Termina viendo la cinta | Se sale |
| --- | --- | --- | --- | --- | --- |
| Normal: retroceso → **camino** | 41,9 → **58,6** | 43 → **99,8 %** | 89,4 → 88,0 % ❌ | 88,9 → 90,2 % | 0 → 0 % |
| Normal, llegando perdido | 41,2 → **58,0** | 41 → **100 %** | 89,7 → 89,1 % | 87,3 → 89,6 % | 0 → 0 % |
| Duro | 37,8 → **58,6** | 33 → **99,8 %** | 87,3 → 85,0 % ❌ | 82,0 → 83,5 % | 0 → 0 % |
| Duro, llegando perdido | 37,1 → **58,0** | 29 → **100 %** | 87,5 → 85,5 % ❌ | 82,5 → 83,7 % | 0 → 0 % |

(58 = el máximo: 60 pasos menos los 2 de la pausa de giro.) **Cumple los 3 s seguidos, pero completa 0,6-2,5 puntos menos:**
al terminar los 3 s el carro queda 3-6 cm al lado de la cinta con la cinta ADELANTE, el conductor normal se ve perdido,
busca hacia ATRÁS y se aleja. El arreglo de fondo sería que el conductor busque hacia adelante después del verde (está en
`conductor_predictivo.py`; no se tocó). **Recomendación:** si la usuaria prefiere los 3 s seguidos aunque complete 1-2
puntos menos, `VERDE_MODO = "camino"` (y fila v15 en `VERSIONES.md`). Decide la laptop.

---

## 01/12/2026 ~17:05: conductor J (menos atascos) listo para PRUEBA A/B, NO activado. ESPERA_GIRO y pausa probados

**La Pi sigue igual (v11, conductor D2).** Nuevo en `conductor_predictivo.VARIANTES`: **`"predictivo J27"`** (no activo).

### Entrenamiento J (`resultados_desktop/20261201_1549_J_conductor_calibrado/`)

Conductor sobre el simulador RECALIBRADO (abajo), V congelada en v10, tope de reversa 15, `inercia` 0: el puntaje de
siempre + castigo extra a atascos, pausa de giro y pérdidas; barandas: ni más reversas de 16+, ni más cruces, ni
completar menos que el ACTUAL (`--puntaje-conductor`). 32.000 candidatos, 336 s. Elegí el **finalista 27** (el que mejor
completa también en el duro; el 19 baja más los atascos pero completa menos en el duro).

`validar_candidato.py` (procesador, simulador recalibrado, V medida; `validar_candidato_finalista27.txt`):

| | Completa | Pasos | Rev 16+ | cm atrás/vuelta | Atascos/vuelta | Cruces/100 | Rama izq / der |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Normal: D2 → **J27** | 92,1 → **94,3 %** | 1846 → **1783** | 1,7 → 1,8 % | 621 → **594** | 5,85 → **4,55 (−22 %)** | 1,4 → 1,5 ❌ | 95/88 → **97/89 %** |
| Con verde | 90,6 → **92,3 %** | 1943 → **1875** | 3,5 → 3,7 % ❌ | 673 → **645** | 7,02 → **5,64 (−20 %)** | 1,7 → 1,7 | 95/87 → 95/89 % |
| Duro | 90,6 → **92,0 %** | 1897 → 1884 | 1,6 → 1,5 % | 630 → 625 | 6,45 → **5,53 (−14 %)** | 4,1 → 4,5 ❌ | 93/85 → 95/84 % |

En la GPU (20.000 vueltas): atascos/min 3,77 → 3,02 (−20 %), pérdidas/100 14,3 → 12,9 (−10 %), pausa 12,2 → 11,7 %.

**Qué empeora:** cruces bruscos +7-10 % (más zigzag sobre la cinta), reversas 16+ con verde +0,2 puntos, derecha en el
duro −1 punto. **Meta −30 % de atascos: no alcanzada** (−14 a −22 %).

**Recomendación: PRUEBA A/B en la pista**, no aplicarlo a ciegas (la regla es "PARA LA PI solo si no empeora nada" y el
zigzag empeora un poco). Para probarlo: en `conductor_predictivo.py`, `VARIANTES["predictivo"] =
VARIANTES["predictivo J27"]` (`BUSQUEDA_PI` sigue en 5, `ESPERA_GIRO` 2). Cambia respecto del D2: `u_e` 0,195 → 0,163,
**`umbral` 0,349 → 0,25** (ve la cinta con lecturas más bajas), `pasos_tope` 6 → 5, `voltear` 9 → 14, `prep` 1 → 2,
`prep_max` 2 → 3, `rev_fuerte` 1 → 0, `max_girar` 43 → 46, `otro_e` 0,279 → 0,33, `girar_visto` 7 → 8, `lado_cruce`
0,213 → 0,195, `pulso_e` 0,6 → 0,585, `contra_de` 0,146 → 0,133, `ver_min` 0,225 → 0,286, `escalar_crece` 2 → 1,
`lado_ultimo` 0,241 → 0,227.

**DECIDE LA LAPTOP** (pedido de la usuaria): el desktop lo deja como **recomendación**, no lo activa. Mi recomendación:
probarlo en la pista (A/B contra el D2) y quedarse con el J27 si se queda menos "leyendo el mismo lugar" sin zigzaguear
más; si se activa, actualizar `VERSIONES.md` (F3: conductor) y correr `verificar_funciones.py` (ya da TODO OK con el J27
como variante).

### ESPERA_GIRO y pausa (TAREA punto 3), simulador recalibrado, 10.000 vueltas

| `ESPERA_GIRO` | Pausa solo si las ruedas cambian de lado | Completa | Atascos/min | Pausa | Reversa |
| --- | --- | --- | --- | --- | --- |
| 1 | no | 84,2 % | 4,42 | 7,3 % | 44,1 % |
| **2 (actual)** | no | **92,0 %** | **3,76** | 12,2 % | 36,7 % |
| 3 | no | 92,4 % | 3,98 | 16,5 % | 32,4 % |
| 2 | **sí** | 78,1 % ❌ | 4,04 | 11,8 % | 37,8 % |

**Se queda `ESPERA_GIRO = 2` con la pausa en cada cambio de sentido.** La pausa "solo si las ruedas cambian de lado"
empeora mucho (completa 92 → 78 %): la pausa también le da tiempo al motor para frenar antes de invertir. Dato: con
`ESPERA_GIRO` 3 el simulador da 16,5 % de pausa, igual que el real: quizá en la Pi la pausa dura ~3 pasos (ciclo de
53-55 ms + latencia del ESP32). Si es así, conviene calibrar con 3.

---

## 01/12/2026 ~16:40: simulador RECALIBRADO con las corridas #10-#12 (TAREA ~16:00, punto 1)

**La Pi sigue igual (v11).** Este commit cambia el SIMULADOR, no lo que corre en el carro.

Con el conductor y la V actuales (aviso de la V medido, para), `calibrar_sim.py` (nuevo; 240 configuraciones de la física
+ las 12 mejores validadas en 1500 vueltas, en la GPU; resultado en `pruebas_calibracion/`):

| | Reversa | Pausa de giro | Pérdidas / 100 siguiendo | Atascos / min | Completa |
| --- | --- | --- | --- | --- | --- |
| **Real** (#10, #11, #12; atascos sin los frenos del azul: 30 en 7,6 min) | 34,6 % | 16,5 % | 14,5 | 3,9 | — |
| Simulador antes (`REAL_ANTERIOR`) | 32,9 % | 13,3 % | **20,3** | **1,29** | 99,2 % |
| **Simulador recalibrado** (`REAL`) | 36,7 % | 12,2 % | **14,3** | **3,78** | 91,4 % |

- El simulador anterior perdía la cinta de más y **se atascaba 3 veces menos** que el carro: justo lo que la usuaria
  nota ("se queda leyendo el mismo lugar") no aparecía, y por eso los entrenamientos no lo castigaban.
- Cambios (escala sobre los rangos de antes): inercia del motor `tau` ×1,8, motor que se pega `pega` ×2, `friccion` ×2,7,
  velocidad `v` ×0,87 / `v_rev` ×0,94, patinaje ×0,92, golpes ×1,1-1,7, **menos** vibración (×0,58) y corrimiento del
  sensor (×0,5) (encaja con la barra arreglada y la calibración nueva). Todas las mejores configuraciones coinciden en
  esa dirección.
- **No ajusta la pausa de giro** (12 % vs 16,5 % real): en el simulador la pausa son exactamente `ESPERA_GIRO` pasos por
  cada cambio de sentido. **Duda:** ¿en la Pi "girando-quieto" incluye algo más (p. ej. el detector de pegado o el
  empujón)?
- Con la física nueva el conductor actual completa 91 % de las vueltas en el simulador (antes 99 %): la pista simulada
  es más difícil, como la real.
- `entrenar_todo.DURO` subió `pega` (0,2-0,7) y `friccion` (0,12-0,35) para seguir siendo más difícil que el normal.
- Nuevo en el simulador y la GPU (por defecto apagados / solo miden): `pasos_pausa` (pasos en pausa de giro) y
  `PAUSA_SOLO_LADO` (la pausa solo si las ruedas cambian de lado; TAREA punto 3). `--verificar`: 30.000/30.000 vueltas
  idénticas en 5 configuraciones (incluida esa). `verificar_funciones.py`: TODO OK.

**En progreso:** entrenamiento del CONDUCTOR sobre el simulador recalibrado (V congelada en v10; castigo extra a atascos,
pausa de giro y pérdidas; barandas: ni más reversas de 16+, ni más cruces, ni completar menos que el ACTUAL; meta
atascos −30 %) y la prueba de `ESPERA_GIRO` 1 vs 2 y `PAUSA_SOLO_LADO`.

---

## EN PROGRESO (01/12/2026 ~16:50): entrenamiento I, la V "exclusiva" (~5 min). La Pi sigue en v10: se puede probar

**Para las pruebas físicas de ahora:** la Pi queda con la **v10** (nada que subir de este commit; `PARAMETROS` no
cambió). Lo más útil para el desktop es saber, en cada V pidiendo la DERECHA, **a cuántos cm de la división quedaron los
sensores de cinta al contar el amarillo** y si estaban sobre la cinta o en el hueco: el simulador dice que la v10 acierta
la derecha 96 % si llega a 3-9 cm, 79 % a 15 cm y 34 % a 18 cm.

**Qué corre** (`resultados_desktop/<fecha>_I_V_exclusiva/` cuando termine): solo la V (conductor D2 congelado), aviso
2-18 cm después de la división, parte de la v10, G y H. Puntaje = la peor rama (izq/der) en cada profundidad de llegada
(< 8 cm, 8-14 cm, ≥ 14 cm), castigo si completa menos que la v10 o izq < 98 %, y **barandas**: FUERA de la maniobra
(conducción normal) ni más atascos ni más reversas de 16+ pasos que la v10; DENTRO de la maniobra ni más pasos atrás
ni más atascos. Así lo aprendido es exclusivo de la V y no fomenta conductas perjudiciales (pedido de la usuaria).

**Código nuevo en este commit** (sin cambio de conducta: solo mide):
- `sim_realista.correr` devuelve `pasos_man`, `rev_man`, `n_rev_man`, `rev16_man`, `atascos_man`: lo que pasa DENTRO
  de la maniobra de la V (desde el aviso hasta que termina). GPU igual; `--verificar` 34.560/34.560 idénticas.
- `entrenar_todo.py`: `--puntaje-min-profundidad`, RESUMEN con izq/der por profundidad y atascos/reversas dentro/fuera;
  con `--solo-v`, `--partir` toma la maniobra (bif_*) del ganador y el conductor del ACTUAL.
- Medición con lo nuevo (20.000 vueltas, aviso medido 3-9 cm): las reversas de 16+ pasos de más de G y H están TODAS
  DENTRO de la maniobra (fuera: 0,15 % en los tres). G deja más atascos FUERA (1,22 → 1,35: deja mal parado al carro);
  H, menos (1,22 → 1,16).

---

## 01/12/2026 ~16:35: la derecha según el estado de llegada (TAREA 16:10). Entrenamientos G y H. NO cambia la Pi

**Resumen: la v10 se queda en la Pi.** Encontré por qué falló la V #1 de la corrida #10 (llegada PROFUNDA) y dos
maniobras que lo arreglan en el simulador, pero las dos empeoran otras cosas; sigo buscando una que no empeore nada.

### 1. Qué medí y qué aprendí

**a) El simulador ahora anota cómo llega el carro a la V** al contar el amarillo (`sim_realista._llegada`, solo mide,
no cambia la vuelta; también en la GPU, `--verificar` 34.560/34.560 idénticas): estado **A** = perdido en el hueco,
**B1** = un sensor sobre la cinta, **B2** = los dos; la rama más cercana y cuánto pasó la división.

**b) El estado B NO es el problema por sí solo.** Con el aviso medido (3-9 cm después de la división), la v10 en
20.000 vueltas:

| Llegada | % de las llegadas | Izquierda | Derecha |
| --- | --- | --- | --- |
| A, perdido en el hueco | 36 % | 98,4 % | 95,8 % |
| B1, un sensor sobre la cinta | 51 % | 99,4 % | 97,1 % |
| B2, los dos sobre la cinta | 13 % | 99,5 % | 96,8 % |

(Casi todas las llegadas B están sobre la rama IZQUIERDA: el conductor normal entra a la V por la izquierda.)

**c) El problema es la PROFUNDIDAD.** La v10 con el aviso fijo a X cm después de la división (6000 vueltas cada uno):

| Aviso después de la división | 3 cm | 6 | 9 | 12 | 15 | 18 | 22 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Derecha v10 | 95,5 % | 96,5 % | 96,2 % | 93,3 % | **78,8 %** | **33,9 %** | **4,8 %** |

El tramo inclinado mide 12 cm: si el carro cuenta el amarillo ya montado en la rama izquierda (más de ~12 cm), la
`reversa` (14 pasos) no alcanza para volver a la división y la maniobra parte del lado equivocado. Coincide con la V
#1 de la corrida #10 (`(0,02, 1,00)` → `(1,00, 1,00)`: montado en el tramo inclinado izquierdo). **Duda para la
laptop:** en la pista, ¿a cuántos cm de la división quedaron los sensores en la V #1? Si fueron > 12 cm, la causa es
esta; si fueron 3-9 cm, el simulador todavía no reproduce lo que pasó.

**d) Agregué `atras_tronco`** (Python y GPU; por defecto 0 = como antes): si al EMPEZAR la maniobra los sensores ven
la cinta, retroceder RECTO N pasos para volver a la división antes de la `reversa` (`atras_tronco_der` para la derecha,
`atras_tronco_dos` extra si ven los dos). Los ganadores lo usan poco (1-3 pasos): lo que más ayuda es una `reversa` y
una búsqueda más largas.

### 2. Entrenamiento G (`20261201_1507_G_V_llegada`): solo la V, aviso 2-18 cm, puntaje = la peor de izq/der x A/B

Arregla la llegada profunda (derecha a 15 cm 79 → 95 %, a 18 cm 34 → 66 %) **pero lo paga con conductas
perjudiciales**: reversas de 16+ pasos 2,3 → 3,5 % (+50 %, justo lo que la usuaria pidió evitar), atascos 1,29 → 1,46
(+13 %), 1,4 % más lento y completa 99,1 → 98,8 %. Con el aviso medido casi no gana (derecha 96,2 → 96,6 %).
**No aplicar.**

**Lección:** el puntaje "peor rama" premia acertar la rama y castigaba solo "completar menos"; la búsqueda encontró que
retroceder más y buscar más tiempo sube la rama aunque deje más atascos y reversas largas. Cualquier cosa que el
puntaje no castigue, la búsqueda la puede empeorar.

### 3. Entrenamiento H (`20261201_1515_H_V_llegada_barandas`): G + barandas

`--barandas`: castigo fuerte si el candidato tiene MÁS atascos (> 1,02 x) o MÁS reversas de 16+ pasos (> +0,2 %) que la
v10 en las mismas vueltas. (Con `--solo-v`, `--partir` no tiene efecto: H partió solo de la v10.)

Cambios respecto de la v10: `buscar_atras` 34 → 32, `avance_min` 0 → 1, `ventana` 43 → 37, `buscar_atras_der` 2 → 1,
`atras_tronco` 0 → 1, **`atras_tronco_der` −1 → 3**.

| GPU, mismas vueltas | Completa | Izq | Der | Der llegando A / B | Atascos | Rev 16+ | Pasos |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Aviso medido 3-9 cm, normal (20.000): v10 | 99,08 % | 98,56 % | 96,16 % | 96,3 / 96,8 % | 1,29 | 2,3 % | 1177 |
| ídem **H** | 99,15 % | 98,46 % | 96,28 % | 96,9 / 96,7 % | **1,21** | 2,7 % ❌ | 1170 |
| Aviso medido, duro (10.000): v10 | 97,38 % | 96,72 % | 90,78 % | 94,0 / 90,9 % | 2,21 | 2,0 % | 1346 |
| ídem **H** | 97,30 % | 96,12 % ❌ | **94,16 %** | 95,1 / 95,9 % | 2,14 | 2,2 % | 1339 |
| Aviso amplio 2-18 cm, normal: v10 | 99,02 % | 98,63 % | 87,82 % | 96,5 / 83,2 % | 1,40 | 2,4 % | 1181 |
| ídem **H** | 99,00 % | 98,46 % | **94,83 %** | 96,7 / 94,5 % | **1,34** | 2,7 % ❌ | 1175 |

| Derecha por profundidad | 3 cm | 6 | 9 | 12 | 15 | 18 | 22 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v10 | 95,5 % | 96,5 % | 96,2 % | 93,3 % | 78,8 % | 33,9 % | 4,8 % |
| G | 94,2 % | 97,1 % | 98,1 % | 97,8 % | 95,3 % | 65,5 % | 4,8 % |
| **H** | **91,0 %** ❌ | 97,8 % | 98,2 % | 97,4 % | 94,7 % | **71,7 %** | 4,8 % |

H es mucho mejor que G (menos atascos que la v10, igual de rápido, completa igual) y arregla la llegada profunda, pero
**todavía empeora**: la derecha cuando llega muy poco adentro (3 cm: 95,5 → 91 %), las reversas de 16+ pasos (+0,4 %)
y la izquierda en el duro (−0,6 %). **No aplicar todavía.**

### 4. Lo que sigue (corriendo ahora): que lo aprendido sea EXCLUSIVO de la V

Pedido de la usuaria: buscar comportamientos exclusivos de la bifurcación que no se traslapen a la conducción normal.
Con `--solo-v` el conductor ya está congelado (los `bif_*` solo actúan durante la maniobra), pero la maniobra puede
dejar al carro mal parado al terminar y el conductor normal paga después (atascos, reversas largas). Siguiente paso:
separar las métricas **dentro / fuera de la maniobra** y exigir que FUERA sea igual que la v10; y cubrir las
profundidades por separado (3 cm incluido) para que no se gane en una a costa de otra.

---

## PARA LA PI (01/12/2026 ~15:45): v10, la V para la DERECHA. LISTO PARA SUBIR

Hecho sobre la v9 (`git pull` antes; `verificar_funciones.py` → **TODO OK**; `VERSIONES.md` con la fila v10).

| Archivo | Cambio |
| --- | --- |
| `bifurcacion_decidida.py` | `PARAMETROS` (v10): `buscar_atras` 33 → **34**, `ventana` 42 → **43**, `busca_atras` 13 → **17**, `atras_extra_der` 0 → **2**, **`buscar_atras_der` -1 → 2** (nuevo: en la derecha casi no retrocede recto antes de la maniobra), `memoria` 1 → 0 (sin efecto con `comprometido = 1`). Lo demás igual que la v9 (`reversa` 14, `cortar` 1, `umbral` 0,378, `acercar_cm` 0, `comprometido` 1, `volver` 0). La v9 queda en **`PARAMETROS_V9`**. Parámetros nuevos de la clase: `buscar_atras_der`, `reversa_der`, `avance_der` (−1 = como la izquierda). |
| `conductor_predictivo.py`, `config_carro.py`, `pi_conducir.py`, colores | **Sin cambios** (conductor D2, `BUSQUEDA_PI` 5, `ESPERA_GIRO` 2). |

### Validación (`validar_candidato.py`, procesador; V medida: aviso 3-9 cm después de la división, para; 3000 / 2000 / 1500 vueltas)

Salida completa en `resultados_desktop/20261201_1437_F_V_medida_min_rama/validar_candidato.txt`.

| | Completa | Pasos | Rev 16+ | cm atrás/vuelta | Atascos | Cruces/100 | Rama izq | **Rama der** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Normal: v9 → **v10** | 98,9 → **99,1 %** | 1172 → 1174 | 2,3 → 2,2 % | 374 → 374 | 1,29 → 1,26 | 5,6 → 5,6 | 98 → **99 %** | 92 → **96 %** |
| Con verde: v9 → **v10** | 98,8 → 98,4 % ❌ | 1278 → 1281 | 4,9 → 4,7 % | 431 → 433 | 2,35 → 2,38 | 6,4 → 6,4 | 97 → **98 %** | 91 → **95 %** |
| Duro: v9 → **v10** | 97,0 → **97,2 %** | 1349 → 1350 | 2,0 → 2,0 % | 449 → 449 | 2,23 → 2,25 | 6,7 → 6,6 | 96 → **97 %** | 86 → **88 %** |

En la GPU con 20.000 vueltas (normal) y 10.000 (duro), mismas vueltas: normal completa 98,84 → 99,03 %, izq 98,39 →
98,43 %, **der 92,65 → 96,53 %**; duro completa 96,90 → 97,45 %, izq 96,56 → 96,60 %, **der 85,81 → 90,78 %**.

**Qué empeora:** con verde, completa 98,8 → 98,4 % (−0,4 %: ~8 de 2000 vueltas, cerca del ruido) y atascos 2,35 → 2,38.
Nada más. **Meta de la tarea:** derecha ≥ 95 % ✅ (normal 96, con verde 95; en el duro 88-91 %), izquierda ≥ 98 % ✅
(normal 99, con verde 98; duro 97), completa ≥ el ACTUAL ✅ normal y duro, ❌ por 0,4 % con verde.

**Recomendación: APLICAR** (ya está aplicado). La pista real manda: si la derecha no mejora en la Pi, volver a
`PARAMETROS_V9`.

### Qué hice (código)

1. **V medida en el simulador** (`optimizar_pista_real.pista_real`): V de 84° (tramos inclinados a 42°), ancho 15-17 cm,
   paralelo 28-32 cm, **tronco recto** antes de la división. Medido en la pista simulada: tronco 0,33 m, tramo inclinado
   0,11-0,12 m, paralelo 0,28-0,31 m, separación 0,15-0,16 m. (Antes: 90°, 14-18 cm y la esquina de 45° a 0,24 m.)
   Con esta geometría la v9 da derecha 91,4 % / izquierda 97,8 % (con la anterior 89,5 / 98,6 %).
2. **GPU** (`sim_gpu_kernel.cu`, `sim_gpu.py`): `atras_extra`, `atras_extra_der`, `acercar_der`, los nuevos por lado y el
   aviso negativo. `--verificar` con 4 configuraciones (incluida la V medida, aviso −0,09..−0,03 m y para):
   **34.560/34.560 vueltas idénticas** al procesador. Arreglé un error de la caché de pistas con > 20.000 vueltas.
3. `entrenar_todo.py`: por defecto la V medida (aviso −0,09..−0,03, para); `--v2` (busca la v2), `--puntaje-min-rama`
   (la peor rama, castigo si completa menos que el ACTUAL o izq < 98 %, como `optimizar_v.py`), `--vueltas1`.
   `validar_candidato.py`: por defecto la V medida (antes aviso a 0,26 m).
4. **Entrenamiento F** `resultados_desktop/20261201_1437_F_V_medida_min_rama/`: `--solo-v --v2 --puntaje-min-rama
   --horas 5 --vueltas1 100` (32.000 maniobras x 100 vueltas, 278 s). Los 4 mejores quedaron empatados en 20.000 vueltas
   (der 96,3-96,5 %); elegí el de mejor rama peor (= `mejor.json`).

### Dudas para la laptop

1. **`buscar_atras_der = 2`**: en la derecha la maniobra casi no retrocede recto al empezar (en la izquierda sigue en 34).
   Es lo que más sube la derecha. Si en la pista el carro, pidiendo la derecha, queda en el hueco blanco y no encuentra
   la cinta, ese es el parámetro a mirar.
2. El simulador duro sigue en 88-91 % en la derecha: si la pista real se parece más al duro, quizá haga falta más.
3. `reversa_der` / `avance_der` (vuelta de 3 puntos propia para la derecha) entraron en la búsqueda pero el ganador no
   los usa (quedaron en −1).

---

## PARA LA PI (01/12/2026 ~12:45): LISTO PARA SUBIR

El ganador D2 ya está aplicado en el repo (commit "Desktop: D2 aplicado..."). **No hay que cambiar nada más**:

| Archivo | Cambio |
| --- | --- |
| `conductor_predictivo.py` | `VARIANTES["predictivo"]` = conductor D2. El anterior queda como `VARIANTES["predictivo 01dic manana"]`. |
| `bifurcacion_decidida.py` | `PARAMETROS`: `acercar_cm` 30 → **31**, `busca` 3 → **1**, `umbral` 0,36 → **0,351** (lo demás igual, `comprometido=1`, `volver=0`). La v3 anterior queda como `PARAMETROS_V3_30CM`. |
| `config_carro.py` | **Sin cambios**: `BUSQUEDA_PI = 5`, `ESPERA_GIRO = 2` (D2 usa esos mismos). |
| `pi_conducir.py`, regla de colores, `config_colores.py` | **Sin tocar.** |

Comprobado aquí después de aplicarlo:
- `py -m py_compile conductor_predictivo.py bifurcacion_decidida.py pi_conducir.py config_carro.py`: compila.
- `crear("predictivo", busqueda=BUSQUEDA_PI, inercia=0)` (como en `pi_conducir.py`) da exactamente los parámetros
  de D2, y `ConductorBifurcacionDecidida(base)` usa la V de D2.
- El nuevo ACTUAL y `D2/mejor.json` dan **5000/5000 vueltas idénticas** (GPU), y el procesador coincide con la GPU
  (200/200).
- **Ojo:** desde ahora `validar_candidato.py` y `entrenar_todo.py` comparan contra este ACTUAL nuevo (D2).
- El modo "solo ESP32" (`esp32/carrito_solo/conductor.h`) tiene su propia copia del conductor (la del 30/11:
  `U_E 0,230`, `KD 0,310`...). No la toqué: no la usa la Pi.

Validación que lo respalda (`validar_candidato.py`, procesador, V real 0,26 m, para al ver el amarillo, v3):

| | Completa | Pasos | Rev 16+ | cm atrás/vuelta | Atascos | Cruces/100 | Rama izq | Rama der |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Normal: anterior → **D2** | 97,8 → **99,4 %** | 1092 → 1103 | 2,4 → 1,7 % | 343 → 338 | 1,34 → **1,06** | 5,6 → 5,5 | 97 → 99 % | 38 → **45 %** |
| Con verde: anterior → **D2** | 97,2 → **99,5 %** | 1192 → 1207 | 5,1 → 4,3 % | 397 → 395 | 2,36 → 2,14 | 6,5 → 6,4 | 97 → 99 % | 36 → 41 % |
| Duro: anterior → **D2** | 95,1 → **97,9 %** | 1275 → 1275 | 1,8 → 1,3 % | 422 → 413 | 2,36 → 1,99 | 6,8 → 6,5 | 94 → 98 % | 29 → 34 % |

Empeora solo: **+1 % de pasos** (más lento) en normal y con verde.

### Pendiente §0a: conductores de A/B/C con `inercia=0` y la V real (procesador, `validar_candidato.py`)

Sin sus `bif_*` viejos (V v3 por defecto), `inercia=0`:

| Normal | Completa | Pasos | Rev 16+ | Atascos | Cruces/100 | Rama izq | Rama der |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ACTUAL anterior | 97,8 % | 1092 | 2,4 % | 1,34 | 5,6 | 97 % | 38 % |
| A (`inercia` 1 → 0) | 99,3 % | 1104 | 2,4 % | 1,19 | 6,0 ❌ | 99 % | 38 % |
| B (`inercia` 1 → 0) | 99,6 % | 1100 | 2,2 % | 1,19 | 5,9 ❌ | 100 % | 41 % |
| C | 99,1 % | 1115 | 2,2 % | 1,28 | 5,6 | 99 % | 38 % |
| **D2** | 99,4 % | 1103 | **1,7 %** | **1,06** | **5,5** | 99 % | **45 %** |

| Con verde / duro (completa) | Con verde | Duro |
| --- | --- | --- |
| ACTUAL anterior | 97,2 % | 95,1 % |
| A | 99,2 % | 98,3 % |
| B | 99,0 % | 97,8 % |
| C | 98,5 % | 97,3 % |
| **D2** | **99,5 %** | 97,9 % |

Los tres funcionan con `inercia=0` (todos completan más que el ACTUAL anterior), pero D2 es mejor en atascos,
reversas 16+, zigzag y rama derecha; A y B tienen más zigzag que el anterior. Por eso se aplica D2.
(`resultados_desktop/A_mejor_conductor.json` es el mismo conductor A, con `inercia=1`.)

---

## 01/12/2026 ~12:35: Tarea 1 hecha + entrenamientos D, D2 y E

### Resumen

- **Tarea 1 hecha**: la V v3, `ANTICIPO_V`, `PARAR_AVISO` y `deshacer` (fijo en 0) ya están en la GPU.
  `py sim_gpu.py --verificar` da **36.000/36.000 vueltas idénticas** al procesador, también con
  `ANTICIPO_V=0.26` y `PARAR_AVISO=True`. El verde **no** está en la GPU: la corrida "con verde" se hace en el
  procesador.
- **Recomendación: APLICAR el ganador de D2 (ya aplicado: ver "PARA LA PI")** (`resultados_desktop/20261201_1226_D2_comprometido_rama1/mejor.json`).
  En `validar_candidato.py` (procesador, V real) completa 97,8 → 99,4 %, atascos −21 %, rama izquierda 97 → 99 %,
  rama derecha 38 → 45 %, y mejora también con verde y en el duro. Lo único que empeora: **1 % más lento**.
- **No aplicar D** (rama derecha 38 → 7 %) **ni E** (no llega a 70 % en la derecha).
- **La rama derecha sigue siendo el problema abierto**: lo máximo que encontré sin bajar la izquierda ni las
  vueltas completas es **45-49 %**.

### Qué cambié en el código

| Archivo | Cambio |
| --- | --- |
| `sim_gpu_kernel.cu` | Maniobra v3: fases acercar (odometría con `M_ADELANTE`/`M_ATRAS`), entrar (+`entrar_der`), volver (deshacer el camino + `volver_extra`). `PARAR_AVISO` (`v_real = 0` al avisar). Devuelve la rama tomada por cada bifurcación. Los parámetros de la V van por candidato. |
| `sim_gpu.py` | `BIF_PARAMS` con los nuevos (`acercar_cm`, `volver`, `volver_extra`, `entrar`, `entrar_der`). `deshacer` ≠ 0 da error. Aviso de la V igual que `sim_realista.correr` (`ANTICIPO` sorteado por semilla y `ANTICIPO_V`). `--verificar` prueba 3 configuraciones (abajo). Resultado con `bif` = (pedida, tomada) como `sim_realista`. |
| `entrenar_todo.py` | Lo del §4 de la tarea: por defecto la V real (aviso **sorteado 0,20-0,32 m** por semilla y el carro **para**), `inercia` fija en 0, `max_reversa` 10-15, `ESPACIO_V` sobre la v3 (rangos del §4.3, `volver` fijo en 0), premio de rama `0,7·izq + 0,3·der` (`--peso-izq` lo cambia), RESUMEN con **rama izq y der** por separado, validación extra **con verde** (procesador, 600 vueltas por finalista), guarda `mejor.json`. Los `bif_*` de `--partir` se descartan (V vieja). Nuevos: `--fijar k=v`, `--solo-v` (conductor fijo = ACTUAL, solo se busca la V), `--anticipo MIN MAX`, `--no-parar`. |
| `validar_candidato.py` | **Ahora aplica los `bif_*` del candidato** (`S.BIF_PARAMS`); antes los descartaba y validaba siempre con la V por defecto. Agrega la **rama derecha** a la salida. |

`py sim_gpu.py --verificar --conductores 40 --vueltas 150` (40 conductores; la mitad con la V al azar: v3 con
`volver` 0 y 1, y algunos v2 con `acercar_cm=0`):

| Configuración | Normal | Duro |
| --- | --- | --- |
| aviso 15 cm, sin parar (como antes) | 6000/6000 idénticas | 6000/6000 |
| V real: aviso 0,26 m y para | 6000/6000 | 6000/6000 |
| aviso sorteado 0,20-0,32 m y para | 6000/6000 | 6000/6000 |

### Entrenamientos (todos en la GPU, ~2,5 min cada uno, 16.000 candidatos)

| Nombre | Qué | Resultado |
| --- | --- | --- |
| **D** `20261201_1223_D_v_real` | El comando exacto del §4 (`--premio-rama 0.15`) | Mejor en todo **menos la rama derecha: 38 → 7 %**. Apaga `comprometido`. **No usar.** |
| **D2** `20261201_1226_D2_comprometido_rama1` | Igual que D, con `--fijar bif_comprometido=1 --premio-rama 1` y partiendo también de D | **Ganador.** |
| **E** `20261201_1229_E_solo_v_derecha` | §4 "Entrenamiento E": `--solo-v --premio-rama 3 --peso-izq 0.5` (conductor ACTUAL fijo) | Derecha 38 → 49 % como máximo; no llega a 70 %. |

(Unas variantes de "rama" con la V v2 que corrían cuando llegó la v3 se descartaron: no se subieron.)

### Validación en el procesador: `py validar_candidato.py .../D2/mejor.json` (V real 0,26 m, para; 3000/2000/1500 vueltas)

Salida completa en `resultados_desktop/20261201_1226_D2_comprometido_rama1/validar_candidato.txt`.

| | Completa | Pasos | Reversa | Rev 16+ | cm atrás/vuelta | Atascos | Cruces/100 | Rama izq | Rama der |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Normal** ACTUAL | 97,8 % | 1092 | 33 % | 2,4 % | 343 | 1,34 | 5,6 | 97 % | 38 % |
| **Normal D2** | **99,4 %** | 1103 ❌ | 32 % | **1,7 %** | 338 | **1,06** | 5,5 | **99 %** | **45 %** |
| **Con verde** ACTUAL | 97,2 % | 1192 | 35 % | 5,1 % | 397 | 2,36 | 6,5 | 97 % | 36 % |
| **Con verde D2** | **99,5 %** | 1207 ❌ | 34 % | **4,3 %** | 395 | **2,14** | 6,4 | **99 %** | **41 %** |
| **Duro** ACTUAL | 95,1 % | 1275 | 35 % | 1,8 % | 422 | 2,36 | 6,8 | 94 % | 29 % |
| **Duro D2** | **97,9 %** | 1275 | 34 % | **1,3 %** | 413 | **1,99** | 6,5 | **98 %** | **34 %** |

("CANDIDATO con inercia 0" da exactamente lo mismo: D2 ya tiene `inercia=0`.)

### Comparación de todos en la GPU (mismas 10.000 vueltas, V real 0,26 m y para; duro 5000)

| Normal | Completa | Pasos | Rev 16+ | cm atrás | Atascos | Cruces/100 | Rama izq | Rama der |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACTUAL | 98,2 % | 1091 | 2,3 % | 343 | 1,32 | 5,65 | 98,4 % | 38,4 % |
| C (conductor de C, `inercia=0`, V v3 por defecto) | 99,2 % | 1114 | 2,2 % | 345 | 1,25 | 5,61 | 98,9 % | 39,5 % |
| D | 99,5 % | **1062** | **0,9 %** | **318** | **0,69** | 5,53 | 97,2 % | **7,3 %** ❌ |
| **D2** | **99,5 %** | 1104 | 1,6 % | 339 | 1,09 | **5,52** | **99,3 %** | 46,0 % |
| E (solo la V) | 98,2 % | 1100 | 2,0 % | 346 | 1,36 | 5,62 | 98,3 % | **49,1 %** |

| Duro | Completa | Pasos | Atascos | Cruces/100 | Rama izq | Rama der |
| --- | --- | --- | --- | --- | --- | --- |
| ACTUAL | 95,2 % | 1265 | 2,29 | 6,83 | 95,4 % | 30,3 % |
| C | 97,7 % | 1289 | 2,16 | 6,55 | 97,2 % | 32,1 % |
| D | 98,0 % | 1229 | 1,56 | 6,47 | 94,2 % | 7,7 % ❌ |
| **D2** | **98,5 %** | 1273 | 1,97 | **6,46** | **97,6 %** | **36,7 %** |
| E | 95,0 % | 1275 | 2,35 | 6,81 | 95,7 % | 38,7 % |

Sobre lo pendiente de la laptop ("validar el conductor de C y A con `inercia=0` y la V real"): el conductor de C
con `inercia=0` y la V v3 también gana al ACTUAL (completa 99,2 %, atascos −5 %), pero **D2 es mejor en todo
menos en pasos**; recomiendo D2 en lugar de C.

### Qué EMPEORA con D2

1. **Más lento: +1 %** (1092 → 1103 pasos por vuelta; con verde 1192 → 1207). En el duro, igual.
2. La rama derecha mejora (38 → 45 %) pero **sigue mal**; ver dudas.
3. Nada más empeora en las tres validaciones.

### Ganador D2 (`mejor.json`)

```json
{"u_e": 0.195, "umbral": 0.349, "kd": 0.769, "busqueda": 5, "pasos_agudo": 3, "pasos_tope": 6, "hueco": 1, "voltear": 9, "prep": 1, "prep_max": 2, "escalar": 5, "rev_fuerte": 1, "girar_fuerte": 8, "max_reversa": 15, "salir_otro": 4, "max_girar": 43, "min_reversa": 0, "min_girar": 1, "extra_reversa": 0, "salir_girar": 2, "lado_visto": 2, "otro_e": 0.279, "girar_visto": 7, "lado_cruce": 0.213, "atras_recto": 0, "pulso_e": 0.6, "pulso_n": 3, "contra_de": 0.146, "inercia": 0, "inercia_ad": 0, "ver_min": 0.225, "pico_min": 0.281, "escalar_crece": 2, "lado_ultimo": 0.241, "espera_giro": 2, "ciclo_seguir": 3, "bif_acercar_cm": 31, "bif_entrar": 0, "bif_entrar_der": 0, "bif_comprometido": 1, "bif_ventana": 42, "bif_busca": 1, "bif_busca_atras": 13, "bif_umbral": 0.351, "bif_memoria": 1}
```

Cambios respecto del ACTUAL:

| Conductor | ACTUAL | D2 | | V (bifurcacion_decidida) | v3 actual | D2 |
| --- | --- | --- | --- | --- | --- | --- |
| u_e | 0,204 | 0,195 | | acercar_cm | 30 | **31** |
| umbral | 0,361 | 0,349 | | busca | 3 | **1** |
| kd | 0,8 | 0,769 | | umbral | 0,36 | **0,351** |
| pasos_agudo | 2 | 3 | | comprometido | 1 | 1 (fijo) |
| pasos_tope | 5 | 6 | | (los demás) | igual | igual |
| hueco | 3 | 1 | | | | |
| prep / prep_max | 2 / 1 | 1 / 2 | | | | |
| escalar | 4 | 5 | | | | |
| rev_fuerte | 3 | 1 | | | | |
| girar_fuerte | 9 | 8 | | | | |
| salir_otro | 1 | 4 | | | | |
| max_girar | 44 | 43 | | | | |
| min_reversa | 2 | 0 | | | | |
| salir_girar | 1 | 2 | | | | |
| lado_visto | 0 | 2 | | | | |
| otro_e | 0,289 | 0,279 | | | | |
| girar_visto | 5 | 7 | | | | |
| lado_cruce | 0,207 | 0,213 | | | | |
| pulso_e / pulso_n | 1,01 / 2 | 0,6 / 3 | | | | |
| contra_de | 0,137 | 0,146 | | | | |
| ver_min | 0,386 | 0,225 | | | | |
| pico_min | 0,247 | 0,281 | | | | |
| lado_ultimo | 0,153 | 0,241 | | | | |

Sin cambios: `max_reversa` 15, `inercia` 0, **`busqueda` 5** (`BUSQUEDA_PI` sigue igual), **`ESPERA_GIRO` 2**,
`ciclo_seguir` 3, `escalar_crece` 2.

### Dudas y observaciones para la laptop

1. **`comprometido = 0` con la geometría real**: el ganador de D lo apaga y aun así acierta la izquierda 97 %
   (en tu prueba daba ~50 %), pero la derecha cae a 7 %. O sea: sin compromiso el carro se va casi siempre a la
   izquierda. Mantengo `comprometido = 1` (D2).
2. **Rama derecha**: ni D2 (45 %) ni E (49 %, solo la V con premio alto e izq = der) pasan de ~50 %. Con el
   conductor y la V v3 parece un límite de la geometría simulada (ramas separadas ~11 cm, el carro gira peor a la
   derecha). Si la V real es distinta, mándame sus medidas y la pongo en el simulador.
3. **Verde en la GPU**: no está portado (`RetrocesoVerde` + `accion_reversa_siguiendo`). La validación con verde
   corre en el procesador (600 vueltas por finalista en `entrenar_todo`, 2000 en `validar_candidato`). Si quieres
   entrenar con verde en cada vuelta, lo porto.
4. El puntaje de D2 usa premio de rama 1,0 (no 0,15 como pedía el §4) porque con 0,15 la búsqueda sacrifica la
   derecha (D). Si prefieres otro peso, dímelo.
