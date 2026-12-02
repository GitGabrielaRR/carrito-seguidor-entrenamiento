# Versiones y funcionalidades del carrito

> **Regla para los dos Claude (laptop y desktop):** trabajar SIEMPRE sobre la última versión de `main` (`git pull`
> antes de empezar; nunca copiar archivos viejos encima). Antes de cada commit/push, y antes de subir a la Pi:
>
> ```powershell
> py verificar_funciones.py
> ```
>
> Tiene que terminar en **TODO OK**. Si una funcionalidad de esta tabla se pierde, la prueba falla: no se publica.
> Si se cambia una funcionalidad a propósito (con permiso de la usuaria), se actualizan esta tabla y
> `verificar_funciones.py` en el MISMO commit, y se agrega una fila al historial.

## ✅ VERSIONES QUE FUNCIONAN EN LA PISTA (aprobadas por la usuaria). Para volver a una: `git checkout <etiqueta> -- <archivo>`

| Versión | Etiqueta git | Aprobada | Qué tiene | md5 de los archivos en la Pi |
| --- | --- | --- | --- | --- |
| **v28** ⭐ | `funciona-02dic-v28` | 02/12: "funcionó perfecto" | la v27 + la interfaz solo con las tres acciones del proyecto. **Copia EXACTA en `versiones/funciona-02dic-v28/`** | `interfaz_carro.py` ad1362ac…, el resto = v27 |
| **v27** | `funciona-02dic-v27` | 02/12 tarde: "funciona excelente" | la v26 + velocidad 2 evidente (todo avance al PWM de v2 por 3 s) + aviso "VELOCIDAD 2" en la interfaz. **Copia EXACTA en `versiones/funciona-02dic-v27/`** | `pi_conducir.py` 6e622643…, `interfaz_carro.py` 48a7586c…, el resto = v26 |
| **v26** | `funciona-02dic-v26` | 02/12 tarde: "mejor, guarda ahora este código" | la v24 + velocidad 2 dura 3 s (v25) + la reversa de 3 s termina con la cinta centrada (v26). **Copia EXACTA de los archivos de la Pi en `versiones/funciona-02dic-v26/`** (ver su LEEME.md) | `retroceso_camino.py` 303c83e3…, `pi_conducir.py` bb84acd0…, `config_colores.py` 21b80102…, `bifurcacion_decidida.py` ba40c903… |
| **v24** | `funciona-02dic-v24` | 02/12 tarde: "lo hizo muy bien" | la v19 + V a la derecha con **reversa corta** (`PARAMETROS_REVERSA_CORTA`: ~13 cm atrás con la nariz a la derecha, adelante hasta tocar la línea, tope 18 pasos, umbral 0,25) + número de corrida en la interfaz | `bifurcacion_decidida.py` ba40c903…, `interfaz_carro.py` 49c0b754…, el resto = v19 |
| **v19** | `prueba-02dic-v19` | 01/12 noche: "el circuito súper bien" | conductor D2, V forzada K, verde 3 s seguidos, PEGADO con calibración | `bifurcacion_decidida.py` edef73c2…, `pi_conducir.py` a633557c… |

Cualquier cambio nuevo se hace SOBRE la última que funciona (hoy la **v28**) y si en la pista sale peor se vuelve a ella.

## ⭐ VERSIÓN PARA LA PRUEBA DEL 02/12 (primera hora): **v19** — etiqueta git `prueba-02dic-v19`

La usuaria la aprobó el 01/12 en la noche: "el carrito hace el circuito súper bien". Lo único que fallaba (se quedaba
pegado) eran las pilas AA de los motores en ~5 V: se cambian. **No cambiar NADA de lo activo hasta después de esa prueba.**
Contenido: conductor **D2** (sin `deriv_reset`), V forzada **K** (`acercar_cm` 0, `comprometido` 1, sin límite literal),
verde **3 s seguidos** (`VERDE_MODO = "camino"`) con la protección de bloqueo (F2h), regla de colores con protección de
10 cm / 8 s, detector de PEGADO con la calibración (v19), reloj monótono, reinicio del ESP32, PWM 110.
md5 en la Pi: `pi_conducir.py` a633557c…, `bifurcacion_decidida.py` edef73c2…, `conductor_predictivo.py` 4acd0dc3…,
`retroceso_camino.py` 2495d344…. Para volver a ella: `git checkout prueba-02dic-v19 -- <archivo>`.

## Funcionalidades que NO se pueden perder

| # | Funcionalidad | Dónde | Por qué / pedido | Desde |
| --- | --- | --- | --- | --- |
| F1 | **Regla de colores**: un color se cuenta SIEMPRE (adelante, en reversa, perdido, en maniobra) y el **mismo color no se vuelve a contar hasta contar otro distinto** | `pi_conducir.ContadorColores` | Pedido explícito de la usuaria (no cambiarla) | 30/11 |
| F1d | El color se decide por **marca completa** (el más leído): el borde rojo de la marca amarilla no cuenta como rojo | `ContadorColores` (`MARCA_*`) | Bucle de preguntas de rama (corrida 08:54) | 01/12 |
| F1e | Un color **distinto** solo cuenta si el carro avanzó ≥ 10 cm netos desde la marca anterior (solo en los 8 s siguientes) | `COLOR_DIST_MIN`, `COLOR_DIST_PASOS` | Verde falso junto a la V → el amarillo volvía a contar (corrida #8) | 01/12 |
| F2 | **Verde**: retrocede 3 s siguiendo la cinta, con la reversa lenta (`rl = 100`) | `RetrocesoVerde`, `config_colores.RETROCEDER_SEG = 3.0` | Requisito del proyecto | 30/11 |
| F2c | v15: la reversa del verde son **3 s SEGUIDOS deshaciendo el camino** por donde vino (`VERDE_MODO = "camino"`, `retroceso_camino.RetrocesoCamino`); el modo anterior (`"retroceso"`: vuelve al último negro si pasa la cinta) sigue disponible | `pi_conducir.VERDE_MODO`, `RetrocesoCamino`, `RetrocesoVerde` | "Que vuelva al último lugar negro" (corrida 10:33) | 01/12 |
| F3 | Conductor **D2** (v13: el J27 desactivado a pedido, queda en `VARIANTES["predictivo J27"]`), **tope de reversa 15**, `inercia = 0` en la Pi, pausa de giro `ESPERA_GIRO = 2` | `conductor_predictivo.VARIANTES["predictivo"]`, `config_carro` | "Tiene que haber un límite en esa reversa"; "primero las ruedas y después el movimiento" | 01/12 |
| F4 | **V v2 afinada** con la geometría MEDIDA (`acercar_cm = 0`): al contar el amarillo los sensores ya están dentro de la V. **V forzada K** (v18 = v16: el límite literal `PARAMETROS_K_FRENO` de la v17 quedó sin activar a pedido de la usuaria) | `bifurcacion_decidida.PARAMETROS` | Derecha 3 % con la v3 → 90,6 % (v9) → 96 % (v10) en el simulador | 01/12 |
| F4d | v24: V derecha con reversa CORTA (`PARAMETROS_REVERSA_CORTA`). Antes, v22: maniobra FIJA si llega perdido (`PARAMETROS_FIJA`, `fija_si_perdido = 1`). Antes, v21: en la V, la reversa (nariz hacia la rama) **para al ver la cinta** (+1 paso) en vez de 12 pasos fijos (`reversa_ver`, `PARAMETROS_K2`). Los ciclos de búsqueda (`busca_ciclos`) existen pero APAGADOS | `bifurcacion_decidida` | Corridas #48-#51 con video: 2 bien / 2 mal a la derecha | 02/12 |
| F5a | Si el ESP32 deja de mandar lecturas: **pulso de reinicio** y espera 1 s antes de parar | `pi_hardware.ESP.reiniciar_esp`, `ESPERA_REINICIO_SEG` | El ESP32 se quedó colgado (corrida 08:44) | 01/12 |
| F5i | Los tiempos se miden con **`time.monotonic()`** (no saltan si la Pi sincroniza la hora por internet) | `pi_conducir`, `pi_hardware`, `interfaz_carro` | La corrida #11 se paró por un "12 s sin línea" falso: el reloj saltó 33 min | 01/12 |
| F5b | Sin límite de tiempo (se para con Detener); para tras **12 s** sin línea | `config_carro` | Pedido | 30/11 |
| F2h | Si se **pega durante la reversa del verde**: el empujón se ejecuta (va antes que la reversa lenta), el resto de la reversa sigue a la velocidad normal (`retro_rapida`) y la acción tiene un seguro de tiempo (`RETRO_TOPE_SEG`) | `pi_conducir` | Corrida #26: el motor se trabó con `rl` = 100 y quedó en bloqueo infinito | 01/12 |
| F5d | Detector de **PEGADO** + empujón al otro sentido; desde v19 decide "a medias sobre la cinta" con la **calibración** (`PEGADO_MEDIAS`), no con números fijos | `PEGADO_*`, `EMPUJE_PASOS` | El motor se quedaba pegado; corrida #32: avisos falsos en rectas | 30/11, 01/12 |
| F5e | Velocidad 2 (rojo) **solo en rectas** | `V2_PASOS`, `V2_ERROR` | Se pasaba de las curvas | 30/11 |
| F6 | **PWM 110** avance y reversa (con 100 se pega en la pista), impulso 170/60 ms, `rl = 100` | ajustes del ESP32 (NVS) | Pedido de la usuaria | 30/11-01/12 |
| F7 | Firmware: clasificador de color por mezcla (rojo vs amarillo); **flashear solo la app en 0x10000** | `esp32/carrito_esp32` | El borde del rojo se leía amarillo; flashear el merged borró la NVS | 30/11 |

Lo que NO hay que reintentar (empeora en el simulador): `ciclo_seguir > 3`, `deshacer = 1`, topes de reversa < 15,
`margen_reversa`, `volver = 1` en la V, la V v3 con `acercar_cm` > 0 (geometría real), PWM 100 en avance.

## Historial de versiones

| Versión | Fecha y hora | Quién | Qué cambió | Commit / dónde |
| --- | --- | --- | --- | --- |
| v1 | 30/11 noche | laptop | Conductor "ronda4", pausa de giro, regla de colores, reversa del verde con pulsos | (antes del repo) |
| v2 | 01/12 ~08:00 | laptop | Conductor del entrenamiento realista nocturno (F1, ESPERA_GIRO 2, BUSQUEDA_PI 5) | (antes del repo) |
| v3 | 01/12 ~09:00 | laptop | Reinicio del ESP32 (F5a), colores por marca completa (F1d) | primer commit |
| v4 | 01/12 ~10:10 | laptop | Tope de reversa 15 | primer commit |
| v5 | 01/12 ~11:00 | laptop | Verde vuelve al último negro (F2c), V v3 (después revertida) | `928f97f` |
| v6 | 01/12 ~12:40 | desktop | Conductor D2 (GPU), V v3 afinada | `76e8bf5` |
| v7 | 01/12 ~13:40-14:10 | laptop | V: `atras_extra_der` (rama derecha) | `6559093`, `45e3c8f` |
| v8 | 01/12 ~14:40 | laptop | V medida: vuelve la v2 (`acercar_cm = 0`) | commit "V: vuelve la v2" |
| v9 | 01/12 ~15:20 | laptop | V v2 afinada (#21: der 90,6 %), protección de color 10 cm / 8 s (F1e), `verificar_funciones.py` y esta tabla | `c1ea8b7` |
| v10 | 01/12 ~15:45 | desktop | V medida en el simulador (V de 84°, tronco recto 0,33 m) y búsqueda grande de la V en la GPU: `buscar_atras_der` 2, `atras_extra_der` 2, `busca_atras` 17 (der 92 → 96 %, izq 98 → 99 %). La v9 queda en `PARAMETROS_V9` | `d74e715` |
| v11 | 01/12 ~16:00 | laptop | Reloj monótono (F5i): arregla el paro falso de la corrida #11. La V sigue en v10 | `c976f7c` |
| v12 | 01/12 ~17:20 | desktop + laptop | Simulador recalibrado con las corridas #10-#12 (desktop) y conductor J27 ACTIVO para la prueba A/B (atascos −14 a −22 % en el simulador; zigzag +7-10 %). El D2 queda en `"predictivo D2"` | v12 |
| v13 | 01/12 ~17:50 | laptop | J27 desactivado a pedido de la usuaria: vuelve el D2. Tareas al desktop: forzar la curva en la V y verde con 3 s de reversa seguidos | `f105504` |
| v14 | 01/12 ~18:55 | desktop + laptop | V forzada K activa (desktop: llegada torcida reproducida en el simulador; derecha torcida 82 -> 91 %). La v10 en `PARAMETROS_V10` | `52c9e8a` |
| v15 | 01/12 ~19:20 | desktop + laptop | Verde: 3 s de reversa SEGUIDOS deshaciendo el camino (`VERDE_MODO = "camino"`, desktop), activado a pedido de la usuaria | `d760cc0` |
| v16 | 01/12 ~20:45 | laptop | Arreglo del bloqueo de la corrida #26 (se pegó en la reversa lenta del verde y el empujón nunca se ejecutaba): F2h | `8966a89` |
| v17 | 01/12 ~21:30 | desktop + laptop | Prueba elegida por la usuaria: V con límite literal de reversa (`PARAMETROS_K_FRENO`) y `deriv_reset=1` en el conductor (arregla el giro a la izquierda de la V1 de la #23). En el simulador el límite sale peor: decide la pista | `75b87b6` |
| v18 | 01/12 ~21:45 | laptop | La usuaria pidió volver a la versión anterior: V = K (sin el límite literal) y conductor D2 sin `deriv_reset` (= v16) | v18 |
| **v19 ⭐** | **01/12 ~22:10** | laptop | **Detector de PEGADO con la calibración: quita los frenazos falsos en rectas (corrida #32) y sigue detectando los pegues reales (#26)** | este commit |
| v20 | 02/12 | laptop | Solo la interfaz: número de corrida grande arriba a la derecha ("Corrida #N" mientras corre; "Última: #N  Próxima: #N+1" detenido). La conducción sigue siendo la v19 | este commit |
| v21 | 02/12 ~11:00 | laptop | V: K2 = K + `reversa_ver` (la reversa para al ver la cinta). Pedido de la usuaria para probar en la pista. Volver a v19: `PARAMETROS = dict(PARAMETROS_K)` | este commit |
| v22 | 02/12 ~12:15 | desktop + laptop | V derecha: maniobra FIJA (idea de la usuaria: atrás nariz-derecha con tope duro, adelante a la derecha hasta tocar la cinta y seguir empujando) solo si llega perdido (`fija_si_perdido`). Simulador recalibrado con la pista: der 40 % (v21) -> 74 %. Volver: v21 `dict(PARAMETROS_K2)`, v19 `dict(PARAMETROS_K)` | este commit |
| v23 | 02/12 ~13:45 | desktop + laptop | v22 + `umbral` 0,25 en la V (con la luz/calibración de hoy la cinta se lee 0,31-0,36 y la V no la veía). Lista sin activar: `PARAMETROS_SIN_REVERSA` (reversa corta ~13 cm) | este commit |
| **v24 ✅** | 02/12 | desktop + laptop | V derecha con **reversa corta** (APROBADA en la pista, etiqueta `funciona-02dic-v24`) (`PARAMETROS_REVERSA_CORTA`: ~13 cm atrás nariz-derecha, adelante hasta tocar la línea, tope 18 pasos, umbral 0,25), a pedido de la usuaria. Simulador der 69 %. Volver: v23 `dict(PARAMETROS_V23)`, v19 `dict(PARAMETROS_K)` | este commit |
| v25 | 02/12 | laptop | v24 + "cambiar velocidad" dura 3 s y vuelve sola a la velocidad 1 (`config_colores.CAMBIO_VELOCIDAD_SEG = 3.0`; 0 = como antes). Nada más cambia | este commit |
| **v26 ✅** | 02/12 | laptop | (APROBADA, etiqueta `funciona-02dic-v26`) v25 + al terminar la reversa de 3 s (cualquier color con "retroceder"), si la cinta no está centrada, avanza hacia donde la vio (máx. 20 pasos) hasta tenerla centrada 2 pasos (`retroceso_camino.FIN_CENTRADA`). Corridas #75-#80 (reversa en el rojo): 5 de 6 terminaban torcidas y el conductor se iba para atrás. Simulador (1500 vueltas, color en cualquier lugar): completa 87,4 -> 89,3 %, termina perdida 9,1 -> 0,5 %. Volver a v25: `FIN_CENTRADA = 0` | este commit |
| **v27 ✅** | 02/12 | laptop | (APROBADA, etiqueta `funciona-02dic-v27`) v26 + velocidad 2 EVIDENTE: mientras dura (3 s) TODO avance va al PWM de v2 (la Pi sube temporalmente el ajuste v1 del ESP32 al valor de v2 y lo devuelve; si se corta, se restaura al empezar la siguiente corrida con `registros/v1_normal.txt`) + aviso grande "VELOCIDAD 2" en la interfaz. En #70-#74 la velocidad 2 no se aplicó nunca (solo en rectas de 6 pasos y el ESP32 solo la usa con ruedas rectas). Volver: `V2_TODO_AVANCE = False` | este commit |
| **v28 ✅** | 02/12 | laptop | (APROBADA, etiqueta `funciona-02dic-v28`) Solo la interfaz: se quitan las columnas "Tomar ruta" y "Preguntar" de la tabla color - acción (no se usaban); si una configuración guardada vieja tenía una, el color recibe una de las tres acciones libres. La conducción es la v27 | este commit |
