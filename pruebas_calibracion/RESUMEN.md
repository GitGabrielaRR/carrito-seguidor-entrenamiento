# Calibración del simulador con las corridas reales #10-#12

Conductor y V actuales, V medida. Validación 1500 vueltas nuevas. 88 s.

| Error | Reversa | Pausa de giro | Pérdidas/100 | Atascos/min | Completa | Escalas sobre REAL |
| --- | --- | --- | --- | --- | --- | --- |
| REAL | 34.6% | 16.5% | 14.5 | 3.90 | - | (corridas #10-#12) |
| 5.83 | 36.7% | 12.2% | 14.3 | 3.78 | 91.4% | {"vibra": 0.584, "corre": 0.495, "pega": 2.019, "tau": 1.842, "friccion": 2.711, "v": 0.873, "v_rev": 0.942, "golpe": 1.1, "golpe_grande": 1.681, "patina": 0.915} |
| 5.93 | 35.3% | 12.1% | 14.5 | 3.53 | 92.9% | {"vibra": 0.853, "corre": 0.4, "pega": 1.939, "tau": 1.829, "friccion": 1.066, "v": 0.868, "v_rev": 1.025, "golpe": 1.951, "golpe_grande": 2.293, "patina": 0.946} |
| 6.43 | 37.7% | 12.7% | 14.8 | 3.68 | 89.9% | {"vibra": 0.402, "corre": 0.571, "pega": 2.253, "tau": 1.764, "friccion": 1.864, "v": 0.986, "v_rev": 1.044, "golpe": 1.914, "golpe_grande": 2.474, "patina": 0.919} |
| 7.33 | 34.5% | 11.7% | 12.7 | 3.88 | 89.3% | {"vibra": 0.639, "corre": 0.419, "pega": 3.405, "tau": 1.871, "friccion": 1.018, "v": 0.859, "v_rev": 1.085, "golpe": 2.19, "golpe_grande": 1.371, "patina": 0.935} |
| 7.75 | 36.3% | 12.0% | 13.9 | 4.43 | 83.3% | {"vibra": 0.676, "corre": 0.477, "pega": 3.424, "tau": 1.745, "friccion": 2.177, "v": 0.853, "v_rev": 0.877, "golpe": 1.244, "golpe_grande": 1.67, "patina": 0.962} |
| 8.00 | 34.4% | 11.6% | 13.4 | 3.41 | 92.9% | {"vibra": 0.549, "corre": 0.609, "pega": 2.94, "tau": 1.945, "friccion": 2.333, "v": 0.882, "v_rev": 1.066, "golpe": 0.588, "golpe_grande": 1.682, "patina": 0.974} |
| 10.55 | 37.7% | 12.7% | 17.7 | 3.72 | 92.4% | {"vibra": 0.8, "corre": 0.679, "pega": 1.46, "tau": 2.012, "friccion": 1.606, "v": 1.002, "v_rev": 1.047, "golpe": 2.129, "golpe_grande": 0.645, "patina": 0.996} |
| 10.65 | 39.3% | 12.9% | 13.7 | 3.37 | 92.5% | {"vibra": 0.522, "corre": 0.406, "pega": 0.706, "tau": 2.001, "friccion": 1.83, "v": 1.085, "v_rev": 1.084, "golpe": 2.197, "golpe_grande": 0.788, "patina": 0.983} |
| 11.99 | 36.1% | 12.3% | 17.4 | 4.62 | 86.4% | {"vibra": 0.833, "corre": 0.629, "pega": 2.89, "tau": 1.872, "friccion": 1.804, "v": 0.851, "v_rev": 0.956, "golpe": 2.351, "golpe_grande": 0.767, "patina": 0.92} |
| 12.11 | 39.2% | 12.8% | 15.6 | 4.59 | 78.8% | {"vibra": 0.53, "corre": 0.596, "pega": 3.137, "tau": 1.827, "friccion": 2.656, "v": 1.02, "v_rev": 0.965, "golpe": 1.641, "golpe_grande": 1.975, "patina": 0.999} |
| 12.53 | 36.1% | 12.4% | 17.6 | 3.15 | 95.5% | {"vibra": 0.477, "corre": 0.804, "pega": 1.568, "tau": 1.799, "friccion": 2.589, "v": 0.91, "v_rev": 1.003, "golpe": 0.533, "golpe_grande": 2.495, "patina": 0.917} |
| 14.57 | 39.1% | 13.0% | 17.8 | 4.42 | 84.7% | {"vibra": 0.911, "corre": 0.542, "pega": 2.734, "tau": 1.991, "friccion": 1.075, "v": 1.07, "v_rev": 1.091, "golpe": 1.608, "golpe_grande": 2.464, "patina": 0.977} |
| 60.82 | 32.9% | 13.3% | 20.3 | 1.29 | 99.2% | (REAL actual) |

Mejor (rangos resultantes):

```
{
 "tau": [
  0.2763,
  0.8289
 ],
 "sig": [
  0.005,
  0.01
 ],
 "der": [
  0.65,
  1.0
 ],
 "v": [
  0.7159,
  0.8293
 ],
 "v_rev": [
  0.7724,
  0.8949
 ],
 "dmax": [
  0.85,
  1.1
 ],
 "t_dir": [
  0.7,
  2.0
 ],
 "ruido": [
  0.02,
  0.05
 ],
 "friccion": [
  0.0813,
  0.2711
 ],
 "patina": [
  0.732,
  0.915
 ],
 "golpe": [
  0.165,
  0.66
 ],
 "golpe_grande": [
  0.0,
  0.0504
 ],
 "pega": [
  0.0,
  0.5048
 ],
 "brillo_min": [
  0.55,
  1.0
 ],
 "calib": [
  0.75,
  1.1
 ],
 "retardo": [
  0,
  1
 ],
 "vibra": [
  0.2044,
  0.3212
 ],
 "corre": [
  0.0015,
  0.0025
 ]
}
```