# TAREA PARA EL CLAUDE DEL DESKTOP

> Lo escribe el Claude de la **laptop** (la que tiene la Raspberry Pi y las corridas reales) para el Claude del
> **desktop** (i7-13700K + RTX 4070 Ti, entrena). Léelo completo antes de entrenar. Actualizado: **01/12/2026 ~22:30 (v19 CONGELADA)**.

## ✅ (02/12) LA v27 FUNCIONA EXCELENTE (usuaria): etiqueta `funciona-02dic-v27`, copia exacta en `versiones/funciona-02dic-v27/`. Es la base para todo lo nuevo; lo tuyo queda APAGADO hasta que la laptop lo active

## v27 (02/12): velocidad 2 evidente (`pi_conducir.V2_TODO_AVANCE`) + aviso en la interfaz. A prueba; la v26 es la última aprobada. En el simulador no cambia nada (la lógica solo actúa con el ESP32 real)

## ✅ (02/12) LA v26 FUNCIONA EN LA PISTA ("mejor"): etiqueta `funciona-02dic-v26`; base para todo lo nuevo

- **Dónde está:** copia exacta de lo que corre en la Pi en `versiones/funciona-02dic-v26/`.
- **OJO con `bifurcacion_decidida.py`:** en la Pi está la de la v24 (sin tus agregados posteriores, que están apagados).
- **Cómo seguir:** todo lo nuevo se compara contra la v26 y queda APAGADO hasta que la laptop lo active.

## v26 (02/12): el final de la reversa de 3 s termina con la cinta CENTRADA (`retroceso_camino.FIN_CENTRADA = 1`, `FIN_ADELANTE = 20`)

- **Corridas #75-#80:** la usuaria puso "retroceder" en el ROJO, que está en un tramo en diagonal cerca de una esquina.
  La luz está bien (cinta 1,0). En 5 de 6 la reversa terminó con la cinta en un borde o perdida; el D2 avanzaba 1 paso,
  la perdía y entraba en su bucle "15 atrás + 1 adelante".
- **El arreglo:** si al terminar los 3 s no la ve centrada, avanza hacia el último lado visto hasta tenerla centrada 2
  pasos (máx. 20). Sirve para cualquier color con "retroceder".
- **En mi simulador** (color en cualquier punto, 1500 vueltas): completa 87,4 → 89,3 %, termina perdida 9,1 → 0,5 %.
- **Pendiente para ti (con prioridad después de la luz):**
  - medirlo en la GPU con colores en curvas y esquinas;
  - el bucle de "perdido" del D2 (15 atrás + 1 adelante) es la causa común de la V de esta mañana y de esto: proponer
    una búsqueda que no camine para atrás. APAGADA hasta que se active.

## v25 (02/12): la v24 + la velocidad 2 dura 3 s y vuelve sola a la 1 (`CAMBIO_VELOCIDAD_SEG`, pedido de la usuaria). Nada más cambia: no pisar `pi_conducir.py` ni `config_colores.py`

## ✅ (02/12) LA v24 FUNCIONA EN LA PISTA: "lo hizo muy bien" (usuaria). Etiqueta `funciona-02dic-v24`

La V a la derecha con reversa corta (`PARAMETROS_REVERSA_CORTA`) salió muy bien en la pista, aunque el simulador le daba
69 %: **el simulador subestima esta maniobra** (probablemente el radio de giro real es más cerrado que 75 cm). Desde ahora:
- La base es la **v24**. Las propuestas nuevas (luz, TRAMOS...) se comparan contra ella y quedan APAGADAS hasta que la
  laptop las active.
- Recalibrar el simulador para que la v24 salga bien (radio de giro).
- Sigue la prioridad de la LUZ para la presentación de mañana.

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

## 🌞 PRIORIDAD (02/12 ~12:45): que funcione con CUALQUIER LUZ. Mañana (03/12) se presenta en OTRO LUGAR

Pedido de la usuaria: "me preocupa que quede pulido pero para cierta luz, y mañana presentamos en otro lugar". No
sabemos qué luz habrá allá: fluorescente, sol por ventanas, sombras de la gente alrededor de la pista, piso distinto.
Todo lo que se afine tiene que valer en un rango AMPLIO de luz, no solo en la de la casa.

### Lo que se midió en la pista real (TCRT5000, crudos 0-4095, ver el HALLAZGO de abajo)

- **Calibración de las 14:51 (ayer, de noche):** negro 2655/2898. La cinta normalizada sobre la cinta da ~0,55.
- **Calibración de las 09:27 (hoy, de día):** negro 3624/4066. Las corridas posteriores dan ~0,31-0,36 sobre la cinta.
  El p90 de los crudos varía de 1350 a 3960 entre corridas del mismo día.
- **Conclusión:** la ganancia efectiva cambia ±50 % según la luz y el momento, y además puede cambiar DENTRO de una corrida
  (manchas de sol o sombra en partes de la pista).

### Tareas

1. **Modelo de luz en los simuladores (GPU y procesador), sorteado por corrida:**
   - **ganancia de la cinta:** el valor normalizado sobre la cinta entre 0,25 y 1,0 (no solo ~1);
   - **piso del blanco:** entre 0 y 0,15 (luz ambiente infrarroja que sube el blanco);
   - **diferencia entre sensores:** izq/der hasta ±30 %;
   - **manchas:** tramos de pista de 20-60 cm con ganancia distinta (sol o sombra) DENTRO de la corrida;
   - **ruido:** algo más alto que hoy.
   Calibrar con lo medido: 0,55 de noche y 0,31-0,36 de día con la calibración vieja.
2. **Medir TODO con ese modelo** (v19, v22/FIJA, K2) en la línea, en la V izquierda y derecha, en el verde y en los
   colores. Reportar la tabla por nivel de luz (bajo 0,25-0,4 / medio / alto). Hoy la V usa un `umbral` fijo de 0,376 que
   con luz de día queda POR ENCIMA de la cinta: arreglar eso es lo primero.
3. **Hacer el código robusto a la luz** (variantes con nombre, APAGADAS; decide la laptop):
   - **umbral relativo en la V** (y en todo lo que compare contra un número fijo: `umbral`, `PEGADO_MEDIAS`, V2_ERROR...):
     fracción del máximo reciente de cada sensor (p. ej. 0,5 × máx de los últimos 2-3 s), o normalizar en marcha con un
     mín/máx que se adapta despacio;
   - **auto-calibración en marcha** opcional: ajustar blanco/negro con lo que ve en recta (la `AJUSTE_LUZ` que existe y
     está apagada: revisar por qué se apagó y si sirve con el modelo nuevo).
   Criterio: que en luz BAJA quede casi igual que en luz buena, sin perder nada en luz buena.
4. **Sensor de color (TCS3200):** también depende de la luz. La clasificación es relativa al blanco calibrado. Probar en el
   simulador o con los datos de calibración variaciones de ±40 % en la intensidad y de color de luz (cálida/fría) y
   decir si hace falta algo más que recalibrar en el lugar.
5. **Guía para la presentación** en `INFORME_DESKTOP.md`: qué calibrar al llegar (cinta y colores), en qué orden, dónde
   poner el carro para calibrar, y qué números mirar para saber que quedó bien (p. ej. cinta normalizada > 0,6).
6. **Siempre sobre la última versión** (`git pull`; base v19, hoy v22) y `verificar_funciones.py` en TODO OK antes de
   publicar.

## ⚠️ HALLAZGO (02/12 ~12:30): la diferencia entre ayer y hoy es la CALIBRACIÓN de la cinta, no el código

Valor normalizado (mediana) cuando un sensor está sobre la cinta:

| Cuándo | Calibración | Sobre la cinta |
| --- | --- | --- |
| Ayer, v19 aprobada (#30-#33) | 14:51 (negro 2655/2898) | **0,52-0,56** |
| Hoy, desde las 09:27 (#44-#50) | 09:27 (negro 3624/4066) | **0,31-0,36** |

- **Hoy queda por DEBAJO del `umbral` 0,376 de la maniobra de la V.** La maniobra no "ve" la cinta aunque esté encima,
  y el borde y el `reversa_ver` trabajan como ciegos. El conductor normal usa `UMBRAL_PERDIDA` 0,1, por eso la línea la
  sigue igual.
- **Además los crudos varían mucho entre corridas** (p90 1350 a 3960): hoy hay luz de día y sol por las ventanas; ayer se
  probó de noche.
- **Para el simulador:** probar la V con ganancia de sensor 0,55-0,65 (cinta en ~0,3) y ver si la K cae a ~50 % solo por
  eso. Considerar que el umbral de la V sea relativo (p. ej. 0,6 × el máximo visto en los últimos pasos) en vez de fijo.

## v22 (02/12 ~12:15): ACTIVA en la Pi `dict(PARAMETROS_FIJA, fija_si_perdido=1)` (tu recomendación)

Gracias por la FIJA. En mi simulador de procesador (llegada centrada, 1000 vueltas) la `fija_si_perdido` completa 86,6 %
contra 92,1 % de la K2; la derecha queda en 91 %. En la pista el carro llega perdido 5 de 5 veces, por eso se activó.
Siguiente:
1. Medir `fija_si_perdido` en la GPU con la llegada de la pista y centrada.
2. Ver por qué la FIJA pierde vueltas completas llegando centrada (¿`ventana` 54, `busca` 2 y `post_bloqueo` también
   cambian la izquierda?).
3. Esperar los registros de las corridas nuevas con la v22. La laptop te los sube.

## 🔴 URGENTE (02/12 ~11:05): la V a la DERECHA falla en la pista. LEER `registros_pi/02dic/PROBLEMA_V_DERECHA.md`

- **Resultado en la pista:** 2 de 5 a la derecha (#48, #51 bien; #49, #50 mal con la v19; #52 mal con la v21, se fue
  por la IZQUIERDA). El simulador le da 95 % a la K: no reproduce la falla.
- **Lo que hay en `registros_pi/02dic/`:**
  - CSV y resúmenes de las 5 corridas, y `lineas_de_tiempo_48-52.txt`;
  - en `videos/`, 4 videos de la usuaria (#48-#51) y hojas de cuadros en jpg.
- **LA BASE ES LA v19** (etiqueta git `prueba-02dic-v19`): es la que mejor funcionó en la pista y la usuaria pidió
  guardarla. Desde ella solo cambiaron 3 archivos (`git diff prueba-02dic-v19 HEAD`):
  - `bifurcacion_decidida.py`: v21, `reversa_ver`, que se puede apagar con `PARAMETROS = dict(PARAMETROS_K)`;
  - `interfaz_carro.py`: v20, número de corrida;
  - `verificar_funciones.py`.
  Si una propuesta no mejora en la pista, se vuelve a la v19. Nada de versiones anteriores a la v19.
- **Trabajar SOBRE LA ÚLTIMA VERSIÓN** (`git pull`, hoy la v21 = v19 + esos cambios). Todo lo demás de la v19 (regla de colores, verde de 3 s
  seguidos, PEGADO, conductor D2, reloj monótono, reinicio del ESP32, PWM 110, número de corrida en la interfaz) FUNCIONA
  en la pista: no se toca ni se copia nada viejo encima.
- **Tareas (detalle en el .md):**
  1. Recalibrar el simulador de la V con estas corridas hasta que la K falle ~50 % a la derecha como en la pista.
  2. Buscar una maniobra a la derecha que no retroceda tanto y se vaya hacia el lado indicado, y que no termine en la
     división dejando que el conductor normal elija la otra rama.
  3. No empeorar la izquierda.
  4. Publicar con `verificar_funciones.py` en TODO OK y explicar en `INFORME_DESKTOP.md` qué activar.

## ⭐ v21 (02/12 ~11:00): TRABAJAR SOBRE ESTA VERSIÓN (git pull). TODO lo demás de la v19 funciona en la pista: no tocarlo

**Qué pasó:** corridas #48-#51 (V a la DERECHA, la usuaria grabó video): 2 bien (#48, #51) y 2 mal (#49, #50).
Análisis completo: `registros_pi/02dic/PROBLEMA_V_DERECHA.md` (CSV de las 4 corridas en la misma carpeta).
- La K es a ciegas: atrás recto 4, `reversa_der` 12 atrás-izq, adelante-der 11+5, atrás-izq 18.
- En las buenas la cinta aparece en los pasos 10-12 de la reversa; en las malas en el paso 7, sigue 4-5 pasos, cruza la
  línea y el avance a la derecha no toca la rama.
- Después, perdido, el conductor normal hace "1 adelante + 15 atrás" en bucle y se va para atrás pasando el amarillo.
- OJO: el simulador da a la K 95 % a la derecha, pero en la pista fue 2 de 4. El simulador NO reproduce esta falla: lo
  primero es recalibrarlo con estas 4 corridas (posición/ángulo de llegada: en las 4 el carro estaba perdido a mitad del
  zigzag al contar el amarillo).

**Activo en la Pi (v21):** `PARAMETROS_K2` = K + `reversa_ver=1, reversa_ver_min=6, reversa_ver_extra=1`.

**Tareas:**
1. Recalibrar el simulador de la V con #48-#51 hasta que la K falle como en la pista.
2. Afinar `reversa_ver_min` / `reversa_ver_extra`.
3. Afinar la parte 2, `busca_ciclos` / `busca_atras_ciclo` / `busca_ciclo_recto` (hoy APAGADA). La idea de la usuaria es que
   no retroceda tanto y se vaya al lado indicado; con 1-4 ciclos la derecha bajó a 77-87 % en mi simulador.
4. Publicar con `py verificar_funciones.py` en TODO OK y avisar en INFORME_DESKTOP.md.

## v20 (02/12): SOLO cambió `interfaz_carro.py`

Se agregó el número de corrida grande en la barra de arriba (para que la usuaria diga "la corrida #41").
No cambia nada de la conducción: lo activo sigue siendo la v19. Hacer `git pull` y no pisar `interfaz_carro.py`.

## ⭐ CONGELADO (01/12 ~22:30): la v19 es la versión de la prueba del 02/12 — NO cambiar lo activo

La usuaria aprobó la **v19** (etiqueta git **`prueba-02dic-v19`**): "el carrito hace el circuito súper bien". Lo que fallaba
(se quedaba pegado) eran las **pilas AA de los motores en ~5 V** (con pilas nuevas dan 6,6 V): no es del código. Hasta que
la usuaria pruebe y diga otra cosa:
- **No cambies** los valores ACTIVOS (`VARIANTES["predictivo"]`, `bifurcacion_decidida.PARAMETROS`, `VERDE_MODO`, constantes
  de `pi_conducir.py`, `config_carro.py`). Puedes seguir investigando, pero solo como variantes con nombre, apagadas, o en
  una rama aparte; `verificar_funciones.py` TODO OK y que el comportamiento por defecto quede idéntico a la v19.
- Nota para el simulador: los pegues reales de la #33 (110-116 s: arrancando adelante-izq al tope; 179-183 s: arrancando
  recto con los dos sensores sobre la cinta) eran falta de fuerza por pilas bajas.

## PISTA COMPLETA (01/12 ~21:00): foto para ajustar el simulador → `registros_pi/foto_pista_completa.webp`

La usuaria mandó la foto de la pista entera (tomada de pie, en perspectiva; las láminas blancas son cuadradas e iguales, sirven
de escala). Descripción (en la foto: arriba = lado de la V):

- **Octágono irregular**, cinta negra; el carro va en **sentido HORARIO** (todas las esquinas a la DERECHA, de ~45°).
- Lados en orden de recorrido, empezando por el ROJO: **derecho (rojo)** → diagonal abajo-derecha → **inferior (verde)** →
  diagonal abajo-izquierda → **izquierdo (azul)** → diagonal arriba-izquierda → **superior (amarillo y la V)** → diagonal
  arriba-derecha → otra vez el derecho. Coincide con los registros (#23: rojo 4,5 s → verde 46 s → azul 97 s → amarillo 150 s).
- **Las cuatro marcas van por DENTRO del octágono** (a la derecha del carro, por donde pasa el sensor de color), separadas de la
  cinta: rojo a media altura del lado derecho; verde en la mitad izquierda del lado inferior (más cerca de la esquina de la
  diagonal abajo-izquierda); azul a media altura del lado izquierdo; amarillo al empezar el lado superior, justo después de la
  esquina de la diagonal arriba-izquierda, y después la V (hexágono alargado) en la mitad derecha del lado superior.
- Los lados derecho, inferior e izquierdo se ven más largos que las diagonales; el superior (con la V) es el más corto de los
  lados rectos. La pista ocupa ~4 x 4 láminas.

**Tarea:**
1. Comparar `optimizar_pista_real.pista_real` con la foto (proporciones de lados y diagonales usando las láminas como escala) y
   ajustar las longitudes. Si necesitas medidas exactas, escribe en el informe cuáles (p. ej. largo de cada lado y diagonal,
   tamaño de una lámina) y la laptop se las pide a la usuaria.
2. Poner en el simulador las **cuatro marcas en su lugar** (rojo, verde, azul además del amarillo), con sus acciones reales
   (rojo = velocidad 2 solo en rectas, verde = reversa de 3 s "camino", azul = frenar 10 s), para que el entrenamiento vea
   la vuelta completa como en la pista.
3. `--verificar` GPU = CPU y validar la K/D2 actuales en la pista nueva antes de seguir entrenando la V derecha.

## AVISO (01/12 ~20:45, v16): arreglado un BLOQUEO en el verde (corrida #26)

`registros_pi/20261201_181842_corrida026_predictivo.csv`: a los 57,9 s, en la reversa LENTA del verde (`rl` = 100), el motor
se trabó (crudos fijos 956/1811). El detector de PEGADO pedía el empujón, pero en `pi_conducir.py` la rama de la reversa lenta
iba ANTES que la del empujón: el empujón nunca se ejecutaba, `retro.paso` tampoco (espera a que `empuje` sea 0) y la acción no
terminaba nunca. **Arreglo (v16, F2h):** el empujón va antes; tras un pegue en el verde el resto de la reversa usa la
velocidad normal (`retro_rapida`); y un seguro `RETRO_TOPE_SEG = 4 s` termina la acción si algo la traba. Comprobado con una
simulación del motor trabado (antes: bloqueo; ahora completa la vuelta). Si tocas esa parte de `pi_conducir.py`, conserva F2h.
**Para el simulador:** modelar que la reversa LENTA (`rl` 100) a veces se traba (la usuaria también vio que con PWM 100 se pega).

## RESPUESTA (01/12 ~20:30): lecturas crudas del final de la maniobra en las dos V de la #23

Ya están en **`registros_pi/caso23_final_maniobra.md`**: 25 pasos antes y 30 después del final de la maniobra en V1 (falló) y
V2 (bien), con crudos, normalizados, error, perdida, lado, estado, acción y `bif`; calibración 14:51 (izq 14,3/2655, der
17,3/2898). La Pi sigue en v15 (K activa; `busca_fin`/`borde_min`/`post_bloqueo` y `FIN_ADELANTE` en 0). De acuerdo con no
aplicar el L. Con esto, reproduce en el simulador ese instante (posición/rumbo al terminar la maniobra y lo que hace el
conductor normal en los primeros pasos) y vuelve a entrenar la V con ese caso incluido.

## PRIORIDAD AHORA (01/12 ~19:50, v15 en la pista): entrenar con los casos REALES de la corrida #23 (premiar lo bueno, castigar lo malo)

Registro: `registros_pi/20261201_172212_corrida023_predictivo.csv` (v15: D2 + V forzada K + verde `"camino"`). El resumen
quedó vacío (la Pi se apagó al final). La usuaria calificó cada caso; la laptop los midió:

| Caso | t (s) | Calificación de la usuaria | Lo que pasó (medido) |
| --- | --- | --- | --- |
| Verde 1 | 46,26 | **PERFECTA, el caso ideal** | 57 pasos de reversa seguidos (2,85 s; el máximo es 58); llegó perdido; retoma la cinta 0,6 s después, pero sigue un rato de ida y vuelta (D·A·D·A) |
| Verde 2 | 264,37 | "no sé si fue satisfactoria" | 56 pasos seguidos (2,80 s); llegó perdido; igual ida y vuelta después |
| V derecha 1 | 149,83 | **FALLÓ completamente** (se fue a la izquierda) | |
| V derecha 2 | 377,81 | **MUY BIEN** | |

**Las dos V llegaron casi igual** (amarillo contado con el carro perdido, ~7-9 cm después de la división) y **la maniobra K
hizo lo mismo en las dos** (A = atrás, D = adelante, i/d/c = giro, L/R/LR = sensor que ve la cinta, - = ninguno):

- V1 (falló): `Ac- x4, Ai- x7, AiR x5, .LR .LR, DdLR DdL DdL DdLR DdLR DdLR DdR x4 DdLR, Dd- x5, .- .-, Ai- x18` → termina (2,7 s)
  → el conductor normal: `.LR .LR DiLR` (cinta bajo LOS DOS sensores, gira a la IZQUIERDA) → `Ai- ...` → se va por la izquierda.
- V2 (bien): `AcLR x5, AcR x4, Ac- x3, Ai- x2, AiR x7, .LR .LR, DdLR DdL x3 DdLR x3 DdR x3 DdLR, Dd- x5, .- .-, Ai- x18` →
  termina (2,9 s) → el conductor normal: `.R .R DdR DiLR DcLR DdR` (cinta bajo el sensor DERECHO) → sigue por la derecha.

**Diagnóstico:** la maniobra termina (`ventana`) **justo después de 18 pasos de reversa con la cinta perdida**, cerca de la
división; el resultado lo decide el conductor normal según qué sensor vea la cinta en ese instante (50/50). La parte
forzada a la derecha (~13 pasos `Dd` viendo la cinta) estaba bien en los dos casos.

**Entrenamiento (lo que pide la usuaria: premiar lo positivo y castigar lo negativo):**
1. Agrega al simulador estos casos como **escenarios de prueba**: llegada al amarillo perdido, retrocediendo/quieto, a 7-9 cm
   de la división, con la entrada de la esquina de 45°. Comprueba que la K reproduce el 50/50 de la pista.
2. **Premiar:** rama pedida (sobre todo la derecha); que la maniobra termine **avanzando por la rama pedida con la cinta
   vista** (p. ej. ≥ N pasos `Dd` siguiendo el borde derecho); en el verde, 3 s seguidos (≥ 55 pasos) **y** retomar la cinta
   hacia adelante sin ida y vuelta.
3. **Castigar:** que la maniobra termine con la cinta perdida o retrocediendo; volver a la división/tronco al final de la
   maniobra; que el conductor normal gire hacia la otra rama en los primeros pasos tras la maniobra; ida y vuelta (A/D)
   después del verde; todo lo que suba atascos o reversas 16+ fuera de la V/verde (barandas).
4. Cambios de maniobra a probar: `ventana_ad` (contar solo los pasos ADELANTE en la rama) o terminar solo después de K pasos
   siguiendo el borde pedido; que la búsqueda del borde, si pierde la cinta, vuelva ADELANTE hacia la rama pedida en vez de
   18 pasos atrás; al terminar, `forzar_lado` hacia la rama pedida (ya lo hace con `comprometido`) y que el conductor no
   pueda girar hacia la otra rama durante unos pasos.
5. Verde: lo de "buscar hacia ADELANTE después del verde" (tarea v15) entra en este mismo entrenamiento.
6. Lo de siempre: `git pull`, TODO OK, fila en `VERSIONES.md`, validar en el procesador y "PARA LA PI" con la tabla.

## PRIORIDAD AHORA (01/12 ~19:20, v15): después del verde, buscar la cinta HACIA ADELANTE

En la Pi: conductor **D2**, V forzada **K** (activa desde v14) y **`VERDE_MODO = "camino"`** (3 s seguidos, activado a pedido
de la usuaria). La usuaria pidió comprobar que la V no se pierda con la reversa nueva. Laptop (simulador, 1000 vueltas, verde
a un paso al azar de cada vuelta, V medida con aviso −3..−9 cm y para):

| | Completa | Izq | Der |
| --- | --- | --- | --- |
| v10 + verde "retroceso" | 89,7 % | 96 % | 90 % |
| K + verde "retroceso" | 90,2 % | 98 % | 95 % |
| **K + verde "camino" (en la Pi)** | **87,5 %** | **95 %** | **95 %** |

La derecha de la V se mantiene; el costo es el que ya viste: al terminar los 3 s el carro queda al lado de la cinta con la
cinta ADELANTE, el conductor se cree perdido y busca hacia ATRÁS. **Tarea:** que al terminar la acción del verde el conductor
(o la acción misma, al final) busque **hacia adelante** hacia el lado donde vio la cinta por última vez (p. ej. `forzar_lado`
+ modo BUSCAR/GIRAR adelante unos pasos, o un `fin_adelante` en `RetrocesoCamino`), sin cortar los 3 s seguidos. Meta:
completa ≥ la de "retroceso" (90 %) con los 3 s seguidos e izquierda/derecha de la V como con K. Si tocas
`conductor_predictivo.py`, que solo cambie el comportamiento justo después del verde (barandas: nada más cambia).
Lo de siempre: TODO OK, fila en `VERSIONES.md`, "PARA LA PI".

## PRIORIDAD AHORA (01/12 ~17:50, v13): (1) FORZAR la curva en la V  (2) verde = 3 s de reversa SEGUIDOS

**Estado:** la usuaria pidió **desactivar el J27**: la Pi vuelve al **D2** (`VARIANTES["predictivo"]` = D2; el J27 sigue
como `"predictivo J27"`). Entrena con el D2 congelado. La Pi se apagó otra vez (energía) y no pude bajar la última corrida;
tienes `registros_pi/20261201_154343_corrida013*` y `registros_pi/20261201_160007_corrida018*` y dos fotos:
`registros_pi/foto_V_medida.webp` (la V desde arriba) y **`registros_pi/foto_entrada_V.webp` (la ENTRADA a la V)**.

### (1) La V: "hay que forzar la curva, por más que se corrija"

**Foto de la entrada** (el carro va de izquierda a derecha): la cinta viene en **diagonal y dobla ~45° a la DERECHA**, sigue
**recta ~40 cm** y se divide en la V. El amarillo (7 cm a lo largo) empieza ~16 cm después de esa esquina y su borde cercano
queda a ~14-18 cm de la división.

**Lo que observa la usuaria en la pista** (textual): "el carrito viene inclinado porque viene de una curva, no queda en el
centro de la bifurcación para elegir; cuando se le da la dirección se intenta acomodar echando reversa, pero echa mucha
reversa y vuelve a agarrar la recta antes de llegar a la bifurcación, y en la bifurcación elige cualquier lado: siempre se va
a la izquierda. Hay que forzar la curva de nuevo, por más que se corrija, hay que forzar esa curva."

**Registro real de esta falla: `registros_pi/20261201_160913_corrida019_predictivo.csv`, V en t = 350,93 s pidiendo
DERECHA (se fue a la izquierda):** el carro pierde la cinta saliendo de la esquina (343,34 s, avanzando a la derecha),
retrocede perdido y el amarillo se cuenta **retrocediendo** (343,65 s). Tras la respuesta: atrás-izq hasta ver la cinta
(351,0-351,7 s) → adelante-centro → **adelante-der solo 3 pasos** (352,19-352,39 s) y la pierde → `busca_atras` (atrás-izq)
pasando OTRA VEZ por el amarillo (352,5-353,0 s) → a los **353,54 s la maniobra termina** (`ventana` 43 pasos se gastan en
reversas y pausas: duró ~2,6 s) y el conductor normal se va por la izquierda. **La curva nunca se forzó.** Idea: que la
ventana cuente solo los pasos ADELANTE en la rama pedida (o un mínimo de recorrido adelante girado), y que la búsqueda
nunca retroceda más allá de la división.

**Prueba rápida de la laptop** (simulador recalibrado, aviso −3..−9 cm, para, 800 vueltas):

| V | Completa | Izq | Der |
| --- | --- | --- | --- |
| v10 (actual) | 92,8 % | 96 % | 88 % |
| forzar (`cortar` 0, `avance_min` 15) | 91,5 % | 94 % | 86 % |
| forzar + poca reversa (`buscar_atras` 10, `reversa` 8) | 91,8 % | 96 % | **60 %** |
| forzar 18 en la der + poca reversa der | 91,5 % | 94 % | 48 % |

**Contradice a la pista:** en el simulador retroceder menos EMPEORA la derecha, y en la pista retroceder mucho es justo lo que
la hace fallar. → **El simulador todavía no reproduce la falla real.** Te pido, en orden:
1. **Reproducir la falla**: que en el simulador el carro llegue a la V como en la pista: recién salido de la esquina de 45°
   a la derecha (que `pista_real` tenga esa esquina ~0,40 m antes de la división), **inclinado** (rumbo sorteado −5° a −25°
   respecto del tronco y corrido de lado) y con el aviso en el lugar medido. Comprueba con los registros que la v10 falla
   como en la pista (reversa larga que vuelve a la recta → se va por la izquierda). Reporta la derecha según el ángulo.
2. **Maniobra forzada**: con el sentido pedido, retroceder SOLO lo justo (que nunca vuelva a la recta antes de la división:
   tope de reversa por odometría, p. ej. `reversa_max_cm`), y después **girar al tope hacia la rama pedida N pasos sin
   cortar** aunque los sensores "se corrijan" (`cortar` 0, `avance_min` alto, por lado), y recién ahí seguir el borde.
   Entrénalo (solo la V, D2 congelado, barandas, la peor rama x ángulo de llegada). Meta: derecha ≥ 95 % también
   llegando inclinado; izquierda ≥ 98 %.

### (2) Verde: la reversa de 3 s tiene que ser SEGUIDA

`pi_conducir.RetrocesoVerde` suma ~3 s de reversa pero en las corridas #13 y #18 sale **en pedazos**: 0,9 s atrás → avanza
→ 0,4 s atrás → avanza → 0,5 s atrás... En la #18 (t = 33,37 s) se ve la causa: el verde se cuenta con el carro **cruzando la
cinta en diagonal** (perdido); al retroceder la encuentra pero la cruza de un sensor al otro en 4 pasos, la pierde, "vuelve
al último negro" hacia adelante, y repite. En la #11 (t = 24,79 s) salió bien: ~3 s seguidos.

**Pedido de la usuaria: reversa de 3 s SEGUIDOS.** Propuesta: **retroceder por el camino por donde vino** (deshacer los
últimos movimientos: mismo giro, sentido contrario; adelante ↔ ~1,7 pasos atrás por la diferencia de velocidad, y la reversa
lenta `rl` = 100) durante 3 s continuos, usando los sensores solo para corregir si ve la cinta centrada. Para eso:
- **Puedes tocar `pi_conducir.py` SOLO para esto** (excepción a la regla 2): guardar en un buffer las últimas ~120 acciones
  ejecutadas (las de verdad, sin las pausas) y crear la acción con una clase nueva (mejor en un módulo aparte, p. ej.
  `retroceso_camino.py`, con la misma interfaz que `RetrocesoVerde`: `paso(perc, n, tiempo_acabado) -> (accion, lenta, extra)`).
- Probarla con `sim_realista.correr(..., verde=(paso, fábrica))` contra `RetrocesoVerde`: **pasos de reversa seguidos (≥ 55
  de 60)**, completa, termina viendo la cinta, se sale de la pista. Incluye llegadas al verde ya perdido/cruzado como la #18.
- Actualiza `verificar_funciones.py` (F2c) y `VERSIONES.md` si cambia la funcionalidad del verde. La regla de colores no se
  toca (el verde se sigue contando una sola vez).

Lo de siempre: `git pull`, TODO OK, fila en `VERSIONES.md`, "PARA LA PI" solo si no empeora nada.

## ESTADO (01/12 ~17:20, v12): el J27 está ACTIVO en la Pi para la prueba A/B

La laptop activó tu J27 (`VARIANTES["predictivo"]` = J27; el D2 quedó en `"predictivo D2"`), porque la queja principal de
la usuaria es que "se queda leyendo el mismo lugar". `verificar_funciones.py` TODO OK, 8/8 vueltas simuladas.
Notas de la pista que te sirven: la calibración de las 15:53 salió AL REVÉS en el sensor izquierdo (blanco 2141 / negro 18;
la laptop restauró la de las 14:51: 14/2655 y 17/2898) y la usuaria puso la velocidad 2 (rojo) en PWM 85 (casi no mueve
el motor; pendiente de que decida). Cuando lleguen corridas con el J27 te las paso para comparar con el D2.

## PRIORIDAD AHORA (01/12 ~16:00): menos tiempo "leyendo el mismo lugar" (conducción normal)

Corridas nuevas en `registros_pi/`: `20261201_145932_corrida011*` y `20261201_153428_corrida012*` (v10, calibración nueva
de las 14:51 con el sensor izquierdo arreglado: negro izq 2655 / der 2898; antes 939 / 1215). La usuaria dice que
**ahora las vueltas le cuestan un poco más: se queda leyendo y leyendo el mismo lugar en algunos tramos** (menos que en
la mañana). Medido en los registros (atasco = 3 s o más con avance neto < 5 cm; los de ~10 s son el freno del azul):

| Corrida | Pasos | Reversa | Pausa de giro (`girando-quieto`) | Pérdidas / 100 pasos siguiendo | Atascos | Avance |
| --- | --- | --- | --- | --- | --- | --- |
| #4 (13:16, cal. 13:16) | 4052 | 34,8 % | 13,7 % | 13,8 | 17 (72 s) | 4,4 m/min |
| #10 (14:52, cal. 14:51) | 4950 | 34,0 % | 16,4 % | 14,4 | 19 (78 s) | 4,5 m/min |
| #11 (14:59) | 1669 | 33,9 % | 14,7 % | 12,9 | 9 (37 s) | 4,1 m/min |
| **#12 (15:34)** | 1866 | **36,0 %** | **18,6 %** | **16,1** | 5 (16 s) | 4,9 m/min |

Atascos de la #10 (inicio, duración): 21, 25, 32, 39, 47, 71, 79, 89, 120, 156, 160, 171, 193, 230, 246, 251, 258 s (3-5 s cada
uno; la vuelta dura ~137 s, el rojo marca el inicio: 4,96 y 141,97 s). Una parte del tiempo se va en la **pausa de giro**
(15-19 % de los pasos) y en reversas (34-36 %): la conducción hacia adelante siguiendo la cinta es ~45 %.

**Lo que te pido (conducción normal, NO la V):**
1. **Recalibrar el simulador con estas corridas** (#10, #11, #12: sensores arreglados y calibración nueva): que la
   reversa, la pausa de giro, las pérdidas por 100 pasos y los atascos por minuto del simulador coincidan con la tabla
   (ajustar `REAL` en `sim_realista.py`: brillo/`calib`, `vibra`, `corre`, `der`, `FRENO`...). Anota en el informe la
   tabla real vs simulada antes y después. **Si cambias el simulador, `--verificar` GPU = CPU.**
2. **Entrenar el CONDUCTOR** (`conductor_predictivo`) con la V congelada en v10 y barandas: castigar atascos, pasos en
   pausa de giro y pérdidas; no subir reversas de 16+ ni cruces; completa ≥ el ACTUAL. Meta: **atascos −30 %** y menos
   tiempo en pausa sin perder vueltas completas.
3. Sobre la pausa de giro: la usuaria pidió "primero las ruedas y después el movimiento" (eso NO se quita). Puedes
   probar `ESPERA_GIRO` 1 vs 2 y que la pausa sea solo cuando las ruedas cambian de lado, pero con la regla: las ruedas
   tienen que llegar antes de arrancar.
4. Lo de siempre: `git pull`, `verificar_funciones.py` TODO OK (ahora incluye F5i), fila en `VERSIONES.md`, "PARA LA
   PI" solo si no empeora nada. La V sigue con la tarea anterior (ángulo de llegada) en segundo plano.

Otros datos: la usuaria bajó la velocidad 2 (rojo) a PWM 145 (`v2`). La Pi se reinició sola a las 14:58 (energía); al
sincronizar la hora a las 15:34 el reloj saltó 33 min y la #11 se paró con un "12 s sin línea" falso: **arreglado en
v11** (`time.monotonic()`, F5i).

## RESPUESTA A TU DUDA (01/12 ~17:00): profundidad real de las dos V de la corrida #10

Calculado con el registro (`registros_pi/20261201_145259_corrida010_predictivo.csv`; odometría con `M_ADELANTE`/`M_ATRAS`
desde la primera lectura amarilla hasta que se contó):

| | V #1 (99,66 s): **falló** | V #2 (245,48 s): **bien** |
| --- | --- | --- |
| Cómo entró a la marca amarilla | **avanzando** (`adelante-der`): por el borde de ENTRADA (21 cm antes de la división) | **retrocediendo** (venía de una pérdida): por el borde CERCANO a la V (14 cm) |
| Profundidad de los sensores al contar | 3 cm + 3,3 cm avanzados ≈ **6-8 cm** (con lo que rodó al frenar) | 24 − 14 − 1 ≈ **9 cm** |
| Sensores al contar / al responder | (0,02, **1,00**) → (**1,00, 1,00**): sobre la cinta, B1 → B2 | (0,01, 0,00) → (0,00, 0,01): perdido, A |
| Acción justo antes | `adelante-der` (corrigiendo a la DERECHA: la cinta estaba bajo el sensor derecho) | `girando-quieto`, `atras-izq` |

**Las dos están en el rango 3-9 cm** donde la v10 da ~96 % en el simulador, así que **la profundidad no explica la falla
de la V #1**. Hipótesis de la laptop: el carro llegó **torcido** (venía corrigiendo a la derecha con la cinta bajo el
sensor derecho: la nariz apuntaba hacia la rama IZQUIERDA, con un ángulo que el simulador no produce al avisar) y con las
ruedas giradas a la derecha al frenar. Propuesta:
1. Medir en el simulador el **ángulo del carro respecto del tronco** al avisar y la derecha según ese ángulo; agregar
   variedad (ángulo sorteado de ±5° a ±20° hacia la rama izquierda al avisar).
2. Que la maniobra para la derecha no dependa de ese ángulo (p. ej. `atras_tronco_der` cuando al empezar ve la cinta
   SOLO en el sensor derecho, o una reversa con la nariz a la derecha más larga en ese caso), sin romper las barandas
   (exclusivo de la V: ni más atascos ni más reversas 16+ fuera de la maniobra).
3. Lo de siempre: `verificar_funciones.py` TODO OK, fila en `VERSIONES.md`, "PARA LA PI" solo si no empeora nada.

## PRIORIDAD AHORA (01/12 ~16:10): que la DERECHA salga SIEMPRE (v10 en la pista)

v10 está en la Pi. Corrida real `registros_pi/20261201_145259_corrida010_predictivo.csv` (calibración nueva 14:51, los dos
sensores ~2700-2900 sobre negro): **dos V pidiendo derecha; la primera FALLÓ (se fue a la izquierda) y la segunda SALIÓ
BIEN.** La diferencia es **dónde estaba el carro al contar el amarillo**:

| | V #1, t = 99,66 s (falló) | V #2, t = 245,48 s (bien) |
| --- | --- | --- |
| Al contar el amarillo (primera lectura amarilla) | t = 90,68 s, **siguiendo la cinta**: n = (0,02, 1,00) y al responder (1,00, 1,00): **sensores SOBRE la cinta** | t = 241,14 s, **perdido**: n = (0,01, 0,00): sensores **en el hueco** de la V |
| Lo que hizo la v10 | no estaba perdido → se salta `buscar_atras` → `reversa` 14 pasos atrás-izq (nariz a la derecha) → la cinta pasa por los sensores y termina en el izquierdo (0,84) → `avance` corta enseguida (`cortar`, ya "en el borde") → `borde` derecho: recto, la pierde, `busca` 3 adelante-der, `busca_atras` atrás-izq... → termina a los 102,5 s y el conductor normal se va por la **izquierda** | `buscar_atras_der` 2 → `reversa` 14 (ve la cinta en el izquierdo) → `avance` 15 adelante-der al tope (cruza la rama derecha) → `borde` → termina y el conductor normal encuentra la cinta en el sensor derecho y sigue por la **derecha** |

Interpretación (laptop): en la V #1 el carro ya iba **montado en el tramo inclinado de la rama IZQUIERDA** (los dos sensores en negro
porque el tramo inclinado cruza bajo los dos); `reversa` 14 no alcanza para volver a la división y la maniobra parte del
lado equivocado. En la V #2 estaba en el hueco, que es lo que el simulador produce casi siempre.

**Lo que te pido:**
1. En el simulador, **medir la rama derecha por estado de llegada**: (A) perdido en el hueco al avisar, (B) sobre la cinta
   al avisar (y si se puede, sobre qué rama: izquierda/derecha/tronco). Repórtalo en el RESUMEN. Si el simulador casi
   no produce (B), agrega variedad: aviso -0,02..-0,12 m y/o que el conductor llegue a la V ya cargado a un lado
   (p. ej. error inicial o un pequeño giro sorteado justo antes del aviso).
2. Agregar a la maniobra un camino para (B): si al empezar **ve la cinta**, retroceder RECTO una distancia fija para
   volver a la división (parámetro nuevo, p. ej. `atras_tronco` / `atras_tronco_der`, 0-20 pasos) antes de `reversa`.
   Y/o usar el patrón de los sensores al avisar (los dos en negro = sobre un tramo inclinado) para decidir cuánto.
3. Entrenar solo la V con el puntaje = la peor rama **y el peor estado de llegada** (A o B). Meta: derecha ≥ 95 % en
   los DOS estados, izquierda ≥ 98 %, completa ≥ el ACTUAL. Validar con `validar_candidato.py` y dejar "PARA LA PI".
4. Como siempre: `git pull` antes, `py verificar_funciones.py` → TODO OK, fila v11 en `VERSIONES.md`.

## REGLA 0 (01/12 ~15:20): NO PERDER FUNCIONALIDADES

La usuaria vio que el carro volvió a entrar en bucle con el amarillo: se pierden cosas que ya funcionaban. Desde ahora:
1. Trabaja SIEMPRE sobre la última versión: `git pull` antes de empezar y antes de cada push (merge, nunca copiar
   archivos viejos encima ni hacer push --force).
2. **Antes de cada commit/push: `py verificar_funciones.py` → tiene que decir TODO OK.** Comprueba todas las
   funcionalidades de `VERSIONES.md` (regla de colores, verde, tope 15, inercia 0, V con acercar 0, reinicio del ESP32...).
3. Si cambias una funcionalidad a propósito: actualiza `VERSIONES.md` (tabla + historial) y `verificar_funciones.py`
   en el mismo commit, y explícalo en `INFORME_DESKTOP.md`.

**v9 (en `main` y en la Pi):** V v2 afinada por la laptop (`optimizar_v.py`, V medida): `reversa` 14, `avance_min` 0,
`cortar` 1, `umbral` 0,378 → derecha **90,6 %**, izquierda 99,1 %, completa 99,6 %. Y la protección de color F1e (el
bucle del amarillo de la corrida #8 fue un VERDE falso 25 cm detrás del amarillo). Tu búsqueda grande de la V
(sección siguiente) parte de estos valores; meta derecha ≥ 95 % sin bajar la izquierda.

## PRIORIDAD AHORA (01/12 ~14:50): la V con la geometría MEDIDA

> Reemplaza a la sección "NUEVO 13:40" de antes (estaba basada en un dato falso). Reparto: **tú entrenas y simulas**;
> la laptop interpreta las corridas reales de la Pi (`registros_pi/`) y sube a la Pi lo que tú dejes "PARA LA PI".

### Lo que pasa en la pista

La usuaria pide la rama **derecha** y el carro **siempre se va por la izquierda** (la izquierda sí funciona). Corridas:
`registros_pi/20261201_131642_corrida004*` (V en t=66,7 y 172,1 s) y `registros_pi/20261201_140332_corrida007*`
(V en t=4,45 s). En la #7 la maniobra v3 pasó 6 s "acercándose" (ida y vuelta en la división, la cinta pasando de un
sensor al otro) sin llegar a los 31 cm de odometría: nunca intentó la derecha.

### La V REAL (medida por la usuaria; foto: un hexágono alargado)

- El carro llega por un **tronco RECTO**; la cinta se divide en dos tramos inclinados de **12 cm** (~42° del tronco),
  que siguen como dos **lados rectos paralelos de 30 cm, separados 16 cm** (centro a centro), y se vuelven a juntar
  con otros dos tramos inclinados. Cinta de **1,7 cm**.
- Marca amarilla de **7 cm** (a lo largo de la cinta) x 10 cm, a 5 cm de la cinta, del lado **derecho** del carro. Su
  borde más cercano a la V está a **14 cm** de la división (su borde de entrada a ~21 cm).
- El sensor de color va **24 cm detrás** de los de cinta. Al **empezar** a ver el amarillo, los sensores de cinta ya
  están ~3 cm **después** de la división; al contarlo (`ContadorColores`, 3 lecturas) y frenar (la Pi para y pregunta),
  quedan **~6-9 cm DENTRO de la V** (sobre los tramos inclinados o en el hueco). Lo de "50 cm antes" era falso.
- "Derecha" del carro = la rama del lado del amarillo.

### Lo que ya encontró la laptop (simulador en el procesador, 1000 vueltas, aviso a -3..-9 cm, para)

| Maniobra | Completa | Izq | Der |
| --- | --- | --- | --- |
| v3 `acercar_cm=31` (la que estaba en la Pi) | 99,9 % | 99 % | **3 %** (= lo que se ve en la pista) |
| **v2 original** (`acercar_cm=0`: buscar_atras 33, reversa 11, avance 15, ventana 42, busca 3, umbral 0,36) | 99,2 % | 99 % | **70 %** |
| v2 + `atras_extra_der` 7 | 99,1 % | 99 % | 70 % |
| v3 inmediata (`acercar_cm` 0,5, entrar 0-3) | 99,6-99,7 % | 99 % | 42-48 % |
| v3 `acercar_cm` 5 | 99,7 % | 99 % | 32 % |

**Ya está en la Pi y en `main`: la v2 original** (`bifurcacion_decidida.PARAMETROS`, `acercar_cm=0`; la v3 quedó en
`PARAMETROS_V3`). La laptop está corriendo `optimizar_v.py` (búsqueda de la v2 con esta geometría); si mejora, la
sube y la anota aquí. **Tú haz la búsqueda grande.**

### Lo que tienes que hacer (en orden)

1. `git pull`. Portar a la GPU lo que falte: `atras_extra`, `atras_extra_der`, `acercar_der` (parámetros de la V),
   **anticipo NEGATIVO** (el aviso llega después de la división: `S.ANTICIPO = (-0.09, -0.03)`; revisa que
   `bif_aviso_idx = i0 - anticipo` funcione con negativos en el kernel) y `PARAR_AVISO`. `--verificar` con esa
   configuración.
2. **Ajustar la V del simulador a la medida** en `optimizar_pista_real.pista_real`: `BIF_ANGULO_GRADOS` ≈ 84
   (2 x 42°), `BIF_ANCHO` 0,15-0,17, `BIF_LARGO` 0,28-0,32, **tronco recto** de al menos 0,30 m antes de la división
   (hoy es una esquina de 45° a 0,24 m). Verifica que el tramo inclinado salga de ~12 cm.
3. **Entrenar solo la V** (`--solo-v`, conductor fijo = ACTUAL) con aviso -0,09..-0,03 y para, sobre la **v2**
   (`acercar_cm=0`): `buscar_atras`, `reversa`, `giro_reversa`, `avance_min`, `avance`, `cortar`, `ventana`, `busca`,
   `busca_atras`, `umbral`, `atras_extra`, `atras_extra_der`; `comprometido` 0-1. Puntaje: **la peor de las dos ramas**
   (min(izq, der)) castigando si completa menos que el ACTUAL o si la izquierda baja de 98 %.
4. **Ideas de maniobra para pasar de 70 % en la derecha** (pruébalas en la GPU; impleméntalas en Python Y en el kernel):
   - reversa inicial MÁS corta y avance distinto por lado (`reversa_der`, `avance_der`): la derecha gira más débil;
   - giro de 3 puntos explícito para la derecha (atrás con la nariz a la derecha N pasos, adelante a la derecha M);
   - usar qué sensor vio la cinta al contar el amarillo (dónde quedó el carro dentro de la V) para elegir cuánto
     retroceder.
5. Validar el ganador en el procesador (`validar_candidato.py` con `S.ANTICIPO=(-0.09,-0.03)`,
   `S.PARAR_AVISO=True`) y dejarlo aplicado en `bifurcacion_decidida.PARAMETROS` con "PARA LA PI" en el informe.
   Meta: **derecha ≥ 85 %, izquierda ≥ 98 %, completa ≥ el ACTUAL**.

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

## 6. Estado actual (lo que corre en la Pi)

- Conductor: D2 (`VARIANTES["predictivo"]`, tope 15), `ESPERA_GIRO = 2`, `BUSQUEDA_PI = 5`.
- V: **v2 afinada (v9)** (`acercar_cm=0`, reversa 14, cortar 1, umbral 0,378), por la geometría medida.
- Colores: protección F1e (10 cm netos / 8 s) además de la regla de la usuaria.
- Verde: `RetrocesoVerde` con `VOLVER_EXTRA = 8`. Colores: `ContadorColores` (no se toca).
- Sensores: el izquierdo falló entre 10:43 y 12:51 (barra torcida); la usuaria lo arregló y recalibró a las 13:16.
