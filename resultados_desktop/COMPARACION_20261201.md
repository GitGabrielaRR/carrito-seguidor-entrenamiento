# Comparación de los entrenamientos del 01/12/2026 (desktop, GPU)

Dos entrenamientos con `entrenar_todo.py` en la tarjeta gráfica (`sim_gpu.py`, vueltas idénticas a las del procesador:
9000/9000 en `py sim_gpu.py --verificar`):

- **Entreno 1** `20261201_1141/`: tamaño normal (16.000 candidatos en la fase 1), 61 s.
- **Entreno 2** `20261201_1145/`: `--horas 7.5` (48.000 candidatos), 150 s.

Los tres conductores en las MISMAS vueltas nuevas (semillas 5.000.000 a 5.009.999; el duro usa las primeras 5000):

## Simulador normal (10.000 vueltas)

| Métrica | ACTUAL | Entreno 1 | Entreno 2 | |
| --- | --- | --- | --- | --- |
| Puntaje | 0,539 | 0,617 | 0,618 | mejor |
| Completa | 93,7 % | 96,0 % | 95,9 % | mejor |
| Pasos por vuelta completa | 1160 | 1098 | 1096 | mejor (-5 %) |
| Atascos por vuelta | 1,81 | 1,53 | 1,49 | mejor (-16/-18 %) |
| Pérdidas de la cinta / 100 pasos siguiéndola | 19,5 | 18,5 | 18,0 | mejor |
| Reversa (fracción de pasos) | 34,1 % | 32,8 % | 33,1 % | mejor |
| cm de reversa por vuelta | 375 | 344 | 346 | mejor |
| Rama pedida en la V | 59 % | 62 % | 61 % | mejor (pero sigue baja) |
| **Reversas de 16+ pasos** (de todas las reversas) | **4,1 %** | **16,1 %** | **17,3 %** | **PEOR (x4)** |
| **Cruces bruscos de la cinta / 100 pasos** | **5,7** | **6,1** | **6,2** | **PEOR (+6/+9 %)** |
| Reversas largas (> 31 pasos) por vuelta | 0,080 | 0,072 | 0,075 | igual |
| Pasos por reversa (media) | 11,1 | 11,0 | 11,3 | igual |

## Simulador duro (5000 vueltas)

| Métrica | ACTUAL | Entreno 1 | Entreno 2 | |
| --- | --- | --- | --- | --- |
| Puntaje | 0,331 | 0,424 | 0,423 | mejor |
| Completa | 90,7 % | 95,0 % | 95,8 % | mejor |
| Atascos por vuelta | 2,78 | 2,37 | 2,36 | mejor (-15 %) |
| **Reversas de 16+ pasos** | **3,3 %** | **19,2 %** | **20,6 %** | **PEOR (x6)** |
| **Cruces bruscos / 100 pasos** | **7,0** | **7,3** | **7,6** | **PEOR (+4/+8 %)** |
| **Reversas largas (> 31 pasos) por vuelta** | **0,089** | **0,091** | **0,100** | **PEOR en el entreno 2 (+12 %)** |
| Pasos por reversa (media) | 11,0 | 11,0 | 11,3 | igual |

## Lo que empeoró y por qué

1. **Las reversas vuelven a llegar a 16-17 pasos.** Los dos ganadores suben `max_reversa` de 15 a 17. Eso deshace el
   tope que se puso el 01/12 a las ~10:10 a pedido ("tiene que haber un límite en esa reversa", ver
   `conductor_predictivo.py`). El entrenamiento lo permite porque `entrenar_todo.ESPACIO` deja `max_reversa` entre 10
   y 20 y el puntaje no castiga las reversas de 16+ pasos (solo las de más de 31).
2. **Más cruces bruscos de la cinta** (la cinta salta de un sensor al otro: zigzag). El puntaje sí los castiga, pero
   poco: ganar 2 % de vueltas completas vale más que 0,5 cruces cada 100 pasos.
3. **Rama de la V:** mejora un poco, pero sigue en ~60 %; la maniobra de la V (`bifurcacion_decidida.PARAMETROS`)
   no se entrena aquí.

La búsqueda está estancada: triplicar el tamaño dio el mismo resultado (0,617 vs 0,618). Más tamaño no ayuda;
hay que cambiar qué se busca o qué se castiga.

## Parámetros que cambian respecto del ACTUAL

| Parámetro | ACTUAL | Entreno 1 | Entreno 2 |
| --- | --- | --- | --- |
| u_e | 0,204 | 0,194 | 0,204 |
| umbral | 0,361 | 0,343 | 0,361 |
| kd | 0,8 | 0,8 | 0,758 |
| pasos_tope | 5 | 5 | 6 |
| hueco | 3 | 3 | 1 |
| voltear | 9 | 8 | 9 |
| escalar | 4 | 4 | 5 |
| rev_fuerte | 3 | 3 | 2 |
| girar_fuerte | 9 | 8 | 8 |
| **max_reversa** | **15** | **17** | **17** |
| salir_otro | 1 | 1 | 3 |
| max_girar | 44 | 44 | 45 |
| min_reversa | 2 | 1 | 3 |
| min_girar | 1 | 0 | 0 |
| lado_visto | 0 | 1 | 2 |
| otro_e | 0,289 | 0,295 | 0,234 |
| girar_visto | 5 | 6 | 5 |
| lado_cruce | 0,207 | 0,206 | 0,25 |
| pulso_e | 1,01 | 0,6 | 0,6 |
| contra_de | 0,137 | 0,141 | 0,112 |
| inercia | 0 | 1 | 1 |
| ver_min | 0,386 | 0,315 | 0,369 |
| escalar_crece | 2 | 3 | 2 |
| lado_ultimo | 0,153 | 0,153 | 0,18 |

**No aplicar todavía a la Pi**: falta validarlos con las corridas reales (`registros_pi/`) y decidir qué hacer con el
tope de la reversa.
