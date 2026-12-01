# Variantes A, B y C del 01/12/2026 (desktop, GPU)

Las tres con `entrenar_todo.py --horas 7.5 --tope-reversa 15 --entrenar-v --premio-rama 0.15 --partir <ganadores 1141 y
1145>` (48.000 candidatos, ~3 min cada una). Cambia solo el castigo:

| Variante | `--castigo-rev16` | `--castigo-cruces` | Carpeta |
| --- | --- | --- | --- |
| A equilibrada | 0,01 | 3 | `20261201_1158_A_equilibrada/` |
| B anti-reversa | 0,03 | 3 | `20261201_1201_B_anti_reversa/` |
| C anti-zigzag | 0,01 | 8 | `20261201_1203_C_anti_zigzag/` |

Los ganadores, el ACTUAL y los dos entrenamientos anteriores en las MISMAS vueltas nuevas (semillas 6.000.000 a
6.009.999; el duro usa las primeras 5000). "Puntaje" es el de siempre (`sim_realista.puntaje`), igual para todos.

## Simulador normal (10.000 vueltas)

| Conductor | Completa | Pasos | Atascos/vuelta | Rev 16+ | Rev > 31/vuelta | Cruces/100 | Pérdidas/100 | cm reversa/vuelta | **Rama** | Puntaje |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACTUAL | 93,3 % | 1159 | 1,83 | 4,2 % | 0,080 | 5,75 | 19,5 | 373 | **59,4 %** | 0,534 |
| A equilibrada | **99,4 %** | 1086 | 1,08 | 2,5 % | 0,011 | 6,12 | 18,5 | 336 | **54,5 %** | 0,718 |
| B anti-reversa | 97,8 % | **1078** | **1,03** | 2,6 % | 0,008 | 6,00 | 18,5 | **329** | **55,0 %** | **0,722** |
| C anti-zigzag | 99,0 % | 1111 | 1,11 | **2,1 %** | **0,003** | **5,67** | 19,5 | 344 | **52,5 %** | 0,712 |
| entreno 1141 | 95,2 % | 1098 | 1,55 | 16,3 % | 0,071 | 6,08 | 18,5 | 343 | 61,2 % | 0,608 |
| entreno 1145 | 95,4 % | 1096 | 1,49 | 17,2 % | 0,075 | 6,22 | 18,0 | 345 | 61,6 % | 0,614 |

## Simulador duro (5000 vueltas)

| Conductor | Completa | Pasos | Atascos/vuelta | Rev 16+ | Rev > 31/vuelta | Cruces/100 | Pérdidas/100 | **Rama** | Puntaje |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACTUAL | 90,5 % | 1332 | 2,80 | 3,3 % | 0,093 | 6,97 | 24,0 | **57,2 %** | 0,329 |
| A equilibrada | **97,9 %** | 1268 | 2,10 | 2,2 % | 0,018 | 7,38 | 22,9 | **53,1 %** | 0,488 |
| B anti-reversa | 96,7 % | 1267 | **2,00** | 2,2 % | 0,014 | 7,16 | 23,0 | **52,6 %** | **0,501** |
| C anti-zigzag | 97,2 % | 1291 | 2,16 | **1,9 %** | **0,008** | **6,71** | 24,0 | **51,4 %** | 0,485 |

## Qué mejoró

- Completa: 93 % -> 98-99 % (duro 90 % -> 97-98 %).
- Atascos: -39 a -44 %. Reversas de más de 31 pasos: -86 a -96 %.
- Reversas de 16+ pasos: 4,2 % -> 2,1-2,6 % (el tope de 15 funciona; los entrenamientos 1141/1145 estaban en 16-17 %).
- C es la única con MENOS cruces bruscos que el ACTUAL (5,67 vs 5,75; duro 6,71 vs 6,97).

## Qué EMPEORÓ

1. **La rama en la V empeora en las tres**: 59 % -> 52-55 % (duro 57 % -> 51-53 %). El premio por la rama (0,15)
   fue demasiado chico: la búsqueda encontró que completar la vuelta paga más que acertar la rama. Parte de la
   mejora en "completa" viene de eso: la maniobra de la V ahora pasa más fácil aunque sea por la rama equivocada.
2. **Las tres apagan `comprometido`** (1 -> 0) en la maniobra de la V. Es el "tiene que comprometerse con la ruta"
   pedido en la pista real: con 0, si la cinta se le corre hacia adentro corrige hacia el centro (y puede volver al
   tronco y a la otra rama). Las tres también activan `cortar` (deja de forzar el giro en cuanto queda sobre el borde).
3. **Cruces bruscos**: A (6,12) y B (6,00) tienen más zigzag que el ACTUAL (5,75); duro 7,38 y 7,16 vs 6,97.
4. **C es la más lenta de las tres** (1111 pasos vs 1078-1086), aunque sigue siendo más rápida que el ACTUAL (1159).
5. **Pérdidas de la cinta**: C no mejora (19,5 / 100 pasos, igual que el ACTUAL); A y B bajan a 18,5.

## Cambios en la maniobra de la V (respecto de `bifurcacion_decidida.PARAMETROS`)

| Parámetro | Actual | A | B | C |
| --- | --- | --- | --- | --- |
| buscar_atras | 33 | 34 | 33 | 29 |
| reversa | 11 | 8 | 8 | 6 |
| giro_reversa | 1 | 1 | 1 | 0 |
| avance_min | 1 | 2 | 1 | 1 |
| avance | 15 | 11 | 15 | 11 |
| **cortar** | **0** | **1** | **1** | **1** |
| ventana | 42 | 41 | 42 | 39 |
| busca | 3 | 2 | 3 | 3 |
| busca_atras | 13 | 13 | 13 | 12 |
| umbral | 0,36 | 0,337 | 0,372 | 0,343 |
| **comprometido** | **1** | **0** | **0** | **0** |

**No aplicar a la Pi todavía**: antes hay que decidir qué pesa más, completar la vuelta o acertar la rama, y validar
con las corridas reales (`registros_pi/`).
