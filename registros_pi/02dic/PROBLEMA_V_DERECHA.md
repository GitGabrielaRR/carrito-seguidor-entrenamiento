# PROBLEMA: la V a la DERECHA falla en la pista (corridas #48-#52, 02/12)

En la pista, la rama **derecha** sale bien solo 2 de cada 5 veces. Las corridas #48-#51 son con la v19 (V = K) y la
#52 con la v21 (K2 = K + `reversa_ver`). El simulador le da a la K **95 % a la derecha**, así que **no reproduce esta
falla**. Lo primero es que el simulador falle como la pista; después, afinar la maniobra.

## Archivos (esta carpeta)

| Archivo | Qué es |
| --- | --- |
| `*_corrida048..052_predictivo.csv` | registro paso a paso (t, crudos, izq/der normalizados 0-1, perdida, acción, `bifurcacion` = -1 mientras dura la maniobra a la derecha, color, evento) |
| `*_resumen.txt` | resumen de cada corrida (ajustes del ESP32, calibración) |
| `lineas_de_tiempo_48-52.txt` | las 5 corridas compactadas: tramos de la misma acción con el rango de los sensores (lo más fácil de leer) |
| `videos/corrida048_derecha_BIEN.mp4`, `corrida051_derecha_BIEN.mp4` | videos de la usuaria, la V sale bien |
| `videos/corrida049_derecha_MAL.mp4`, `corrida050_derecha_MAL.mp4` | videos, la V sale mal |
| `videos/cuadros_*.jpg`, `videos/detalle_V_*.jpg` | 12-16 cuadros de cada video (por si no hay cómo abrir los mp4) |

- **Videos:** la usuaria pidió subirlos para el desktop. El emparejamiento video ↔ corrida lo hice por la duración
  después de responder la rama, que coincide en las 4; para la #52 no hay video.
- **Cómo se ve en los videos:** el carro va de izquierda a derecha y la cámara está dentro del octágono. La rama
  derecha del carro es la de ABAJO del hexágono (la más cercana a la cámara).
- **Cómo son las corridas:** la usuaria pone el carro un poco antes del amarillo. El carro lo cuenta y se detiene,
  ella responde "derecha" en la interfaz (5-6 s) y empieza la maniobra.

## La pista en la V (medida por la usuaria)

- **No es una V abierta:** es un hexágono. Las dos ramas se separan y se vuelven a juntar.
- **Medidas:**
  - el amarillo (7 × 10 cm) está a 5 cm de la cinta y termina 14 cm antes de la división;
  - tramos inclinados de 12 cm, separación entre ramas 16 cm, lados rectos de 30 cm;
  - cinta de 1,7 cm.
- **Al contar el amarillo** el sensor de color va 24 cm detrás de los de cinta, así que los sensores de cinta ya están
  ~6-8 cm pasada la división.
- **El carro llega perdido:** en las 5 corridas, al contar el amarillo el carro estaba **perdido a mitad del zigzag**
  (los dos sensores en blanco; ver los 5 pasos `adelante-der (perdido)` justo antes). Llega con ángulo y posición
  distintos cada vez. Eso es lo que hay que meter en el simulador.
- **El zigzag es normal en este carro:** ~60 % de los pasos "perdido", igual que en las corridas buenas de ayer.

## Qué hace la maniobra K, paso a paso (los registros lo muestran exacto)

1. `buscar_atras_der` = 4: atrás recto (`atras-centro`).
2. `reversa_der` = 12: atrás con la nariz hacia la derecha (`atras-izq`).
3. `avance_der` = 11: adelante al tope a la derecha (`adelante-der`).
4. Fase borde:
   - si está perdido: `busca` = 5 adelante-der, luego `busca_atras` = 18 atrás-izq, y termina;
   - si ve la cinta: la sigue hasta `ventana` = 43 pasos en total y termina.
5. Al terminar le pasa el mando al conductor normal (D2) con `forzar_lado(-1)`.

Antes de cada cambio de sentido hay 2 pasos `girando-quieto` (`ESPERA_GIRO`), que no cuentan en la maniobra.

## Lo que pasó en cada corrida

| Corrida | Versión | Resultado | Reversa (paso 2): cuándo aparece la cinta | Avance (paso 3) | Cómo termina |
| --- | --- | --- | --- | --- | --- |
| #48 | v19 K | ✅ derecha | pasos **11-12** de 12 (al final) | encuentra la cinta | ventana; el D2 sigue la rama derecha |
| #51 | v19 K | ✅ derecha | pasos **10-12** de 12 | la roza (izq 0,51, der 0,95) y la pierde | 18 atrás; termina junto a la cinta (der 0,76); el D2 toma la derecha |
| #50 | v19 K | ❌ | paso **7**, y sigue 4-5 pasos más | 16 pasos sin ver NADA | termina perdido, el D2 hace "1 adelante + 15 atrás" en bucle y se va hasta antes del amarillo (video) |
| #49 | v19 K | ❌ | pasos **7-11**, cruza de der a izq | 16 pasos sin ver nada | igual que #50 (video) |
| #52 | **v21 K2** | ❌ **izquierda** | paso 9: la reversa para ahí (`reversa_ver`), los dos sensores sobre la cinta (0,58 / 0,37) | cruza la cinta (izq hasta 0,69) pero no se engancha; se pierde a la derecha | 5 adelante + 9 atrás, la reencuentra con los DOS sensores (0,61 / 0,43: en el tronco o la división) y se acaba la `ventana`; el D2 ve la cinta en el sensor IZQUIERDO y se va por la rama izquierda |

## Conclusiones

1. **La maniobra es a ciegas y depende de cómo llegó el carro.** En las buenas, la cinta aparecía justo al final de la
   reversa de 12 pasos. En las malas, la reversa era demasiado larga.
2. **`reversa_ver` (v21) arregla la reversa, pero no basta.** En la #52 paró bien sobre la cinta, pero el avance al
   tope a la derecha cruzó la cinta sin engancharse a la rama derecha.
3. **Las 5 corridas terminan igual:** la maniobra se acaba (por `ventana` o por la búsqueda) con el carro en el tronco
   o la división, y el conductor normal decide la rama. Gana la que queda debajo del sensor que ve la cinta;
   `forzar_lado` no alcanza. Esto ya lo había visto el desktop con la corrida #23 ("50/50 al terminar").
4. **Cuando termina perdido, el D2 camina para atrás** (1 adelante + 15 atrás) y se aleja de la V.

## Qué pedimos al desktop (TAREA_DESKTOP.md, sección v21)

1. **Recalibrar el simulador de la V** con estas 5 corridas:
   - el carro llega perdido a mitad del zigzag (ángulo y desplazamiento variables);
   - con la K, la derecha tiene que fallar ~50 % como en la pista, por las mismas razones: reversa larga que cruza la
     línea, avance que no toca la rama, y fin de maniobra en la división.
2. **Con ese simulador, buscar la maniobra a la derecha.** La idea de la usuaria: **que no retroceda tanto y que se vaya
   para el lado que se le indica**. Pistas:
   - que la maniobra NO termine mientras el carro no tenga la cinta solo del lado de la rama pedida; o que tras
     terminar el D2 no pueda irse a la otra rama por un rato (`post_bloqueo` / `post_forzar` existen pero están en 0);
   - avance a la derecha que se detenga al tocar la cinta y la siga por el borde derecho (`cortar`);
   - si se pierde, buscar hacia la derecha sin caminar para atrás (`busca_ciclos` existe, apagado: en mi simulador
     bajaba la derecha a 77-87 %).
3. **No romper la izquierda** (en la pista sale bien) ni nada de la v19.
4. Correr `py verificar_funciones.py` (TODO OK), publicar y explicar en `INFORME_DESKTOP.md` qué activar.
