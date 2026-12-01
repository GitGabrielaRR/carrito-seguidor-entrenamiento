# Conductor con reversa corta (simulador realista, freno calibrado)

Validación en 1500 vueltas nuevas. 2631 s.

| Conductor | Puntaje | Completa | Pasos | Reversa | Media rev | Rev 16+ | cm atrás/vuelta | Atascos | Cruces/100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| finalista | -0.0076 | 84% | 1201 | 30% | 9.7 | 4% | 328 | 2.23 | 6.2 |
| finalista | -0.0179 | 87% | 1209 | 30% | 9.7 | 4% | 334 | 2.39 | 6.0 |
| finalista | -0.0296 | 83% | 1178 | 30% | 9.8 | 4% | 322 | 2.38 | 6.2 |
| finalista | -0.0297 | 84% | 1255 | 34% | 9.3 | 3% | 386 | 1.80 | 5.6 |
| finalista | -0.0335 | 89% | 1212 | 34% | 9.5 | 3% | 380 | 2.04 | 5.9 |
| finalista | -0.0352 | 83% | 1150 | 34% | 9.9 | 4% | 354 | 2.11 | 6.0 |
| finalista | -0.0362 | 86% | 1173 | 34% | 9.8 | 3% | 366 | 2.16 | 5.9 |
| finalista | -0.038 | 86% | 1189 | 34% | 9.6 | 3% | 367 | 2.12 | 5.9 |
| finalista | -0.0404 | 83% | 1147 | 34% | 10.0 | 4% | 349 | 2.19 | 5.9 |
| finalista | -0.0412 | 82% | 1152 | 34% | 9.9 | 4% | 354 | 2.06 | 6.1 |
| actual con tope 12 | -0.0613 | 85% | 1211 | 34% | 9.9 | 3% | 379 | 2.09 | 5.5 |
| actual con tope 10 | -0.1247 | 70% | 1254 | 34% | 8.7 | 3% | 363 | 2.10 | 5.4 |
| ACTUAL (tope 17) | -0.1554 | 96% | 1141 | 34% | 11.5 | 18% | 371 | 1.60 | 5.9 |
| tope 12, volver lo avanzado +4 | -0.2102 | 40% | 1205 | 34% | 8.8 | 3% | 308 | 1.90 | 5.6 |
| tope 12, volver lo avanzado +2 | -0.2316 | 33% | 1206 | 33% | 7.6 | 2% | 291 | 1.92 | 5.5 |
| tope 12, volver lo avanzado +1 | -0.2466 | 25% | 1230 | 32% | 6.8 | 2% | 272 | 1.80 | 5.8 |
| actual con tope 6 | -0.2927 | 17% | 1230 | 31% | 6.0 | 2% | 231 | 2.03 | 5.8 |
| actual con tope 8 | -0.3042 | 34% | 1272 | 34% | 7.5 | 3% | 315 | 2.29 | 5.5 |

Mejor:

```
{
 "u_e": 0.204,
 "umbral": 0.361,
 "kd": 0.737,
 "busqueda": 5,
 "pasos_agudo": 2,
 "pasos_tope": 6,
 "hueco": 3,
 "voltear": 9,
 "prep": 2,
 "prep_max": 1,
 "escalar": 4,
 "rev_fuerte": 3,
 "girar_fuerte": 10,
 "max_reversa": 12,
 "salir_otro": 1,
 "max_girar": 44,
 "min_reversa": 1,
 "min_girar": 1,
 "extra_reversa": 0,
 "salir_girar": 1,
 "lado_visto": 0,
 "otro_e": 0.269,
 "girar_visto": 5,
 "lado_cruce": 0.229,
 "atras_recto": 0,
 "pulso_e": 0.592,
 "pulso_n": 2,
 "contra_de": 0.133,
 "inercia": 0,
 "inercia_ad": 0,
 "ver_min": 0.386,
 "pico_min": 0.3,
 "escalar_crece": 1,
 "lado_ultimo": 0.153,
 "espera_giro": 3,
 "margen_reversa": 0
}
```