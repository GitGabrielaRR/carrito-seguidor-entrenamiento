# v28: código EXACTO que corre en la Pi (aprobado por la usuaria el 02/12: "funcionó perfecto")

- **Para restaurarlo en la Pi:** copiar estos archivos a `~/carrito/`.
- **Calibraciones:** las de cinta y colores (`*.json` de la Pi) no están aquí; se hacen en el lugar.
- **Ajustes del ESP32 en la última corrida antes de guardar:** v1 100, v2 175, vr 100, rl 100 (se cambian en la interfaz,
  "Ajustes del carro").

| Archivo | md5 en la Pi |
| --- | --- |
| bifurcacion_decidida.py | ba40c903… (v24: V derecha con reversa corta) |
| pi_conducir.py | 6e622643… (v27: velocidad 2 evidente, todo avance por 3 s) |
| interfaz_carro.py | ad1362ac… (v28: tabla solo con las tres acciones + aviso "VELOCIDAD 2" + número de corrida) |
| config_colores.py | 21b80102… (v25: la velocidad 2 dura 3 s) |
| retroceso_camino.py | 303c83e3… (v26: la reversa termina con la cinta centrada) |
| conductor_predictivo.py | 4acd0dc3… (v19: D2) |
| config_carro.py | 2465ba52… (v19) |
| pi_hardware.py | 8119326e… (v19) |
| comun.py | c3bc4cf5… (v19) |
