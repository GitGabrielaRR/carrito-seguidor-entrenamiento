# Corrida #23: lecturas crudas alrededor del FINAL de la maniobra de la V (pedido del desktop)

Registro completo: `registros_pi/20261201_172212_corrida023_predictivo.csv`. Calibración en uso (14:51): izq blanco 14,3 /
negro 2655; der blanco 17,3 / negro 2898. Columnas tal cual el registro; `bif` = lado de la maniobra (−1 = derecha) mientras
está activa, 0 cuando ya manda el conductor normal. Se marca con ▶ el primer paso del conductor normal.

## V1: amarillo pidiendo DERECHA en t = 149.825 s — FALLÓ (se fue a la izquierda)

Maniobra de t = 149.825 a t = 152.524 s (54 pasos). Pasos 2808..2863 (25 antes del final y 30 después):

| | t | crudo izq | crudo der | izq | der | error | perdida | lado | estado | acción | bif | color |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 151.262 | 17 | 15 | 0.001 | 0.0 | 0.001 | 1 | 1 | 90 | adelante-der | -1 | AMARILLO |
|  | 151.315 | 18 | 27 | 0.001 | 0.003 | -0.002 | 1 | 1 | 90 | adelante-der | -1 | AMARILLO |
|  | 151.369 | 15 | 16 | 0.0 | 0.0 | 0.0 | 1 | 1 | 90 | adelante-der | -1 | AMARILLO |
|  | 151.423 | 37 | 80 | 0.009 | 0.022 | -0.013 | 1 | 1 | 90 | adelante-der | -1 | AMARILLO |
|  | 151.473 | 31 | 38 | 0.006 | 0.007 | -0.001 | 1 | 1 | 96 | adelante-der | -1 | BLANCO |
|  | 151.523 | 46 | 84 | 0.012 | 0.023 | -0.011 | 1 | 1 | 96 | girando-quieto | -1 | BLANCO |
|  | 151.575 | 20 | 27 | 0.012 | 0.023 | -0.011 | 1 | 1 | 96 | girando-quieto | -1 | BLANCO |
|  | 151.626 | 18 | 22 | 0.012 | 0.023 | -0.011 | 1 | 1 | 96 | atras-izq | -1 | BLANCO |
|  | 151.676 | 16 | 20 | 0.001 | 0.001 | -0.0 | 1 | 1 | 101 | atras-izq | -1 | BLANCO |
|  | 151.73 | 16 | 16 | 0.001 | 0.0 | 0.001 | 1 | 1 | 101 | atras-izq | -1 | BLANCO |
|  | 151.784 | 16 | 14 | 0.001 | 0.0 | 0.001 | 1 | 1 | 101 | atras-izq | -1 | BLANCO |
|  | 151.838 | 17 | 19 | 0.001 | 0.001 | 0.0 | 1 | 1 | 101 | atras-izq | -1 | BLANCO |
|  | 151.891 | 19 | 21 | 0.002 | 0.001 | 0.0 | 1 | 1 | 101 | atras-izq | -1 | BLANCO |
|  | 151.944 | 33 | 44 | 0.007 | 0.009 | -0.002 | 1 | 1 | 101 | atras-izq | -1 | BLANCO |
|  | 151.998 | 23 | 35 | 0.003 | 0.006 | -0.003 | 1 | 1 | 107 | atras-izq | -1 | BLANCO |
|  | 152.051 | 31 | 46 | 0.006 | 0.01 | -0.004 | 1 | 1 | 107 | atras-izq | -1 | BLANCO |
|  | 152.104 | 41 | 71 | 0.01 | 0.019 | -0.009 | 1 | 1 | 107 | atras-izq | -1 | BLANCO |
|  | 152.156 | 41 | 62 | 0.01 | 0.016 | -0.005 | 1 | 1 | 107 | atras-izq | -1 | BLANCO |
|  | 152.207 | 31 | 47 | 0.006 | 0.01 | -0.004 | 1 | 1 | 107 | atras-izq | -1 | BLANCO |
|  | 152.257 | 42 | 82 | 0.01 | 0.022 | -0.012 | 1 | 1 | 107 | atras-izq | -1 | AMARILLO |
|  | 152.307 | 28 | 44 | 0.005 | 0.009 | -0.004 | 1 | 1 | 107 | atras-izq | -1 | AMARILLO |
|  | 152.363 | 20 | 29 | 0.002 | 0.004 | -0.002 | 1 | 1 | 107 | atras-izq | -1 | AMARILLO |
|  | 152.417 | 18 | 25 | 0.001 | 0.003 | -0.001 | 1 | 1 | 107 | atras-izq | -1 | AMARILLO |
|  | 152.47 | 17 | 20 | 0.001 | 0.001 | 0.0 | 1 | 1 | 107 | atras-izq | -1 | AMARILLO |
|  | 152.524 | 15 | 18 | 0.0 | 0.0 | 0.0 | 1 | 1 | 107 | atras-izq | -1 | AMARILLO |
| ▶ | 152.578 | 1822 | 2063 | 0.685 | 0.71 | -0.026 | 0 | 1 | 47 | girando-quieto | 0 | AMARILLO |
|  | 152.629 | 2260 | 105 | 0.685 | 0.71 | -0.026 | 0 | 1 | 47 | girando-quieto | 0 | BLANCO |
|  | 152.682 | 710 | 15 | 0.685 | 0.71 | -0.026 | 0 | 1 | 47 | adelante-izq | 0 | BLANCO |
|  | 152.737 | 60 | 22 | 0.017 | 0.002 | 0.016 | 1 | 1 | 92 | girando-quieto | 0 | BLANCO |
|  | 152.791 | 1247 | 18 | 0.017 | 0.002 | 0.016 | 1 | 1 | 92 | girando-quieto | 0 | BLANCO |
|  | 152.844 | 1153 | 19 | 0.017 | 0.002 | 0.016 | 1 | 1 | 92 | atras-izq | 0 | BLANCO |
|  | 152.897 | 64 | 18 | 0.019 | 0.0 | 0.019 | 1 | 1 | 95 | atras-izq | 0 | BLANCO |
|  | 152.951 | 16 | 17 | 0.001 | 0.0 | 0.001 | 1 | 1 | 95 | atras-izq | 0 | BLANCO |
|  | 153.005 | 16 | 16 | 0.001 | 0.0 | 0.001 | 1 | 1 | 95 | atras-izq | 0 | BLANCO |
|  | 153.058 | 16 | 16 | 0.001 | 0.0 | 0.001 | 1 | 1 | 101 | atras-izq | 0 | BLANCO |
|  | 153.11 | 16 | 14 | 0.001 | 0.0 | 0.001 | 1 | 1 | 101 | atras-izq | 0 | BLANCO |
|  | 153.163 | 19 | 18 | 0.002 | 0.0 | 0.002 | 1 | 1 | 101 | atras-izq | 0 | BLANCO |
|  | 153.216 | 15 | 17 | 0.0 | 0.0 | 0.0 | 1 | 1 | 101 | atras-izq | 0 | BLANCO |
|  | 153.269 | 16 | 16 | 0.001 | 0.0 | 0.001 | 1 | 1 | 101 | atras-izq | 0 | BLANCO |
|  | 153.322 | 15 | 16 | 0.0 | 0.0 | 0.0 | 1 | 1 | 101 | atras-der | 0 | BLANCO |
|  | 153.376 | 15 | 17 | 0.0 | 0.0 | 0.0 | 1 | 1 | 99 | atras-der | 0 | BLANCO |
|  | 153.431 | 16 | 20 | 0.001 | 0.001 | -0.0 | 1 | 1 | 99 | atras-der | 0 | BLANCO |
|  | 153.484 | 13 | 15 | 0.0 | 0.0 | 0.0 | 1 | 1 | 105 | atras-der | 0 | BLANCO |
|  | 153.538 | 15 | 16 | 0.0 | 0.0 | 0.0 | 1 | 1 | 105 | atras-der | 0 | BLANCO |
|  | 153.591 | 15 | 19 | 0.0 | 0.001 | -0.0 | 1 | 1 | 105 | atras-der | 0 | BLANCO |
|  | 153.645 | 16 | 17 | 0.001 | 0.0 | 0.001 | 1 | 1 | 105 | girando-quieto | 0 | BLANCO |
|  | 153.696 | 15 | 16 | 0.001 | 0.0 | 0.001 | 1 | 1 | 105 | girando-quieto | 0 | BLANCO |
|  | 153.746 | 17 | 17 | 0.001 | 0.0 | 0.001 | 1 | 1 | 105 | adelante-izq | 0 | BLANCO |
|  | 153.796 | 18 | 19 | 0.001 | 0.001 | 0.001 | 1 | 1 | 104 | girando-quieto | 0 | BLANCO |
|  | 153.847 | 16 | 18 | 0.001 | 0.001 | 0.001 | 1 | 1 | 104 | girando-quieto | 0 | BLANCO |
|  | 153.897 | 17 | 18 | 0.001 | 0.001 | 0.001 | 1 | 1 | 104 | atras-der | 0 | BLANCO |
|  | 153.946 | 16 | 17 | 0.001 | 0.0 | 0.001 | 1 | 1 | 105 | atras-der | 0 | BLANCO |
|  | 154.0 | 16 | 16 | 0.001 | 0.0 | 0.001 | 1 | 1 | 105 | atras-der | 0 | BLANCO |
|  | 154.054 | 13 | 16 | 0.0 | 0.0 | 0.0 | 1 | 1 | 105 | atras-der | 0 | BLANCO |
|  | 154.107 | 17 | 18 | 0.001 | 0.0 | 0.001 | 1 | 1 | 105 | atras-der | 0 | BLANCO |

## V2: amarillo pidiendo DERECHA en t = 377.812 s — BIEN (tomó la derecha)

Maniobra de t = 377.812 a t = 380.736 s (59 pasos). Pasos 7105..7160 (25 antes del final y 30 después):

| | t | crudo izq | crudo der | izq | der | error | perdida | lado | estado | acción | bif | color |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 379.471 | 244 | 30 | 0.087 | 0.004 | 0.083 | 1 | -1 | 108 | adelante-der | -1 | AMARILLO |
|  | 379.526 | 16 | 22 | 0.001 | 0.002 | -0.001 | 1 | -1 | 108 | adelante-der | -1 | AMARILLO |
|  | 379.582 | 18 | 24 | 0.001 | 0.002 | -0.001 | 1 | -1 | 108 | adelante-der | -1 | AMARILLO |
|  | 379.633 | 22 | 36 | 0.003 | 0.007 | -0.004 | 1 | -1 | 108 | adelante-der | -1 | AMARILLO |
|  | 379.683 | 22 | 26 | 0.003 | 0.003 | -0.0 | 1 | -1 | 114 | adelante-der | -1 | AMARILLO |
|  | 379.735 | 27 | 44 | 0.005 | 0.009 | -0.004 | 1 | -1 | 114 | girando-quieto | -1 | BLANCO |
|  | 379.787 | 18 | 18 | 0.005 | 0.009 | -0.004 | 1 | -1 | 114 | girando-quieto | -1 | BLANCO |
|  | 379.839 | 21 | 29 | 0.005 | 0.009 | -0.004 | 1 | -1 | 114 | atras-izq | -1 | BLANCO |
|  | 379.89 | 20 | 24 | 0.002 | 0.002 | -0.0 | 1 | -1 | 119 | atras-izq | -1 | BLANCO |
|  | 379.941 | 21 | 26 | 0.003 | 0.003 | -0.0 | 1 | -1 | 119 | atras-izq | -1 | BLANCO |
|  | 379.996 | 16 | 26 | 0.001 | 0.003 | -0.002 | 1 | -1 | 119 | atras-izq | -1 | BLANCO |
|  | 380.046 | 19 | 26 | 0.002 | 0.003 | -0.001 | 1 | -1 | 119 | atras-izq | -1 | BLANCO |
|  | 380.096 | 17 | 18 | 0.001 | 0.0 | 0.001 | 1 | -1 | 119 | atras-izq | -1 | BLANCO |
|  | 380.145 | 19 | 27 | 0.002 | 0.003 | -0.002 | 1 | -1 | 119 | atras-izq | -1 | BLANCO |
|  | 380.199 | 22 | 31 | 0.003 | 0.005 | -0.002 | 1 | -1 | 125 | atras-izq | -1 | BLANCO |
|  | 380.25 | 19 | 25 | 0.002 | 0.003 | -0.001 | 1 | -1 | 125 | atras-izq | -1 | BLANCO |
|  | 380.304 | 22 | 32 | 0.003 | 0.005 | -0.002 | 1 | -1 | 125 | atras-izq | -1 | BLANCO |
|  | 380.358 | 27 | 43 | 0.005 | 0.009 | -0.004 | 1 | -1 | 125 | atras-izq | -1 | BLANCO |
|  | 380.411 | 45 | 76 | 0.012 | 0.02 | -0.009 | 1 | -1 | 125 | atras-izq | -1 | BLANCO |
|  | 380.466 | 17 | 24 | 0.001 | 0.002 | -0.001 | 1 | -1 | 125 | atras-izq | -1 | BLANCO |
|  | 380.516 | 18 | 22 | 0.001 | 0.002 | -0.0 | 1 | -1 | 125 | atras-izq | -1 | BLANCO |
|  | 380.572 | 18 | 24 | 0.001 | 0.002 | -0.001 | 1 | -1 | 125 | atras-izq | -1 | AMARILLO |
|  | 380.628 | 15 | 22 | 0.0 | 0.002 | -0.001 | 1 | -1 | 125 | atras-izq | -1 | AMARILLO |
|  | 380.684 | 16 | 18 | 0.001 | 0.0 | 0.0 | 1 | -1 | 125 | atras-izq | -1 | AMARILLO |
|  | 380.736 | 16 | 20 | 0.001 | 0.001 | -0.0 | 1 | -1 | 125 | atras-izq | -1 | AMARILLO |
| ▶ | 380.787 | 24 | 2079 | 0.004 | 0.716 | -0.712 | 0 | -1 | 5 | girando-quieto | 0 | AMARILLO |
|  | 380.841 | 2291 | 2746 | 0.004 | 0.716 | -0.712 | 0 | -1 | 5 | girando-quieto | 0 | AMARILLO |
|  | 380.895 | 2488 | 2660 | 0.004 | 0.716 | -0.712 | 0 | -1 | 5 | adelante-der | 0 | AMARILLO |
|  | 380.946 | 2438 | 2348 | 0.918 | 0.809 | 0.109 | 0 | 1 | 66 | adelante-izq | 0 | AMARILLO |
|  | 380.999 | 2092 | 2445 | 0.787 | 0.843 | -0.056 | 0 | 1 | 38 | adelante-centro | 0 | AMARILLO |
|  | 381.052 | 22 | 2410 | 0.003 | 0.831 | -0.828 | 0 | -1 | 1 | adelante-der | 0 | AMARILLO |
|  | 381.101 | 15 | 48 | 0.0 | 0.011 | -0.01 | 1 | -1 | 108 | girando-quieto | 0 | AMARILLO |
|  | 381.158 | 16 | 21 | 0.0 | 0.011 | -0.01 | 1 | -1 | 108 | girando-quieto | 0 | AMARILLO |
|  | 381.214 | 17 | 26 | 0.0 | 0.011 | -0.01 | 1 | -1 | 108 | atras-izq | 0 | AMARILLO |
|  | 381.266 | 20 | 26 | 0.002 | 0.003 | -0.001 | 1 | -1 | 113 | atras-izq | 0 | AMARILLO |
|  | 381.318 | 16 | 23 | 0.001 | 0.002 | -0.001 | 1 | -1 | 113 | atras-izq | 0 | AMARILLO |
|  | 381.369 | 20 | 31 | 0.002 | 0.005 | -0.003 | 1 | -1 | 113 | atras-izq | 0 | AMARILLO |
|  | 381.419 | 20 | 109 | 0.002 | 0.032 | -0.03 | 1 | -1 | 119 | atras-izq | 0 | AMARILLO |
|  | 381.472 | 30 | 2105 | 0.006 | 0.725 | -0.719 | 0 | -1 | 5 | girando-quieto | 0 | AMARILLO |
|  | 381.524 | 2176 | 2603 | 0.006 | 0.725 | -0.719 | 0 | -1 | 5 | girando-quieto | 0 | AMARILLO |
|  | 381.574 | 2277 | 2804 | 0.006 | 0.725 | -0.719 | 0 | -1 | 5 | adelante-der | 0 | AMARILLO |
|  | 381.629 | 33 | 2721 | 0.007 | 0.939 | -0.931 | 0 | -1 | 0 | adelante-der | 0 | AMARILLO |
|  | 381.682 | 16 | 240 | 0.001 | 0.077 | -0.077 | 1 | -1 | 108 | adelante-der | 0 | AMARILLO |
|  | 381.734 | 17 | 22 | 0.001 | 0.002 | -0.001 | 1 | -1 | 108 | adelante-der | 0 | AMARILLO |
|  | 381.785 | 22 | 34 | 0.003 | 0.006 | -0.003 | 1 | -1 | 108 | adelante-der | 0 | AMARILLO |
|  | 381.837 | 19 | 26 | 0.002 | 0.003 | -0.001 | 1 | -1 | 108 | adelante-der | 0 | AMARILLO |
|  | 381.887 | 19 | 28 | 0.002 | 0.004 | -0.002 | 1 | -1 | 114 | adelante-der | 0 | AMARILLO |
|  | 381.938 | 24 | 35 | 0.004 | 0.006 | -0.002 | 1 | -1 | 114 | girando-quieto | 0 | AMARILLO |
|  | 381.988 | 18 | 25 | 0.004 | 0.006 | -0.002 | 1 | -1 | 114 | girando-quieto | 0 | AMARILLO |
|  | 382.04 | 19 | 29 | 0.004 | 0.006 | -0.002 | 1 | -1 | 114 | atras-izq | 0 | AMARILLO |
|  | 382.092 | 22 | 26 | 0.003 | 0.003 | -0.0 | 1 | -1 | 119 | atras-izq | 0 | BLANCO |
|  | 382.142 | 23 | 25 | 0.003 | 0.003 | 0.001 | 1 | -1 | 119 | atras-izq | 0 | BLANCO |
|  | 382.196 | 19 | 30 | 0.002 | 0.004 | -0.003 | 1 | -1 | 119 | atras-izq | 0 | AMARILLO |
|  | 382.246 | 21 | 28 | 0.003 | 0.004 | -0.001 | 1 | -1 | 119 | atras-izq | 0 | AMARILLO |
|  | 382.301 | 22 | 29 | 0.003 | 0.004 | -0.001 | 1 | -1 | 119 | atras-izq | 0 | AMARILLO |
