# Entrenar el carrito en el desktop

> **Claude del desktop: lee primero `TAREA_DESKTOP.md`** (qué entrenar ahora, reglas fijas y qué ya se probó) y
> al terminar escribe `INFORME_DESKTOP.md`.

El entrenamiento corre en el procesador (un núcleo por vuelta simulada). Con un i7-13700K (24 hilos) va unas 3 veces
más rápido que en la laptop (8 hilos). Con CuPy instalado usa la tarjeta gráfica (ver abajo), ~100 veces más rápido.

## 1. Preparar (una sola vez)

1. Instalar **Python 3.12 o más nuevo** desde https://www.python.org/downloads/ (marcar *Add python.exe to PATH*).
2. Instalar **Git** desde https://git-scm.com/download/win.
3. En PowerShell:

```powershell
git clone <link del repositorio>
cd <carpeta del repositorio>
py -m pip install -r requirements.txt
```

### Con la tarjeta gráfica (opcional, ~100 veces más rápido)

Con una NVIDIA (probado en la RTX 4070 Ti) `entrenar_todo.py` usa la GPU solo (`sim_gpu.py`): el entrenamiento normal
tarda ~1 min en vez de ~2,5 h, y las vueltas son idénticas a las del procesador. Instalar una vez:

```powershell
py -m pip install "cupy-cuda12x[ctk]"
py sim_gpu.py --verificar
```

`--verificar` compara GPU contra procesador vuelta por vuelta y debe terminar con `VERIFICACIÓN OK`. Si se cambia el
conductor o el simulador en Python, hay que cambiar igual `sim_gpu_kernel.cu` y volver a verificar. `--cpu` obliga
a usar el procesador.

## 2. Comprobar que funciona (1-2 min)

```powershell
py entrenar_todo.py --rapido
```

Debe terminar con una tabla y la línea `Listo.`.

## 3. Entrenar

```powershell
py entrenar_todo.py
```

Tarda ~2-3 h con 24 hilos. Con `--horas 6` busca más (escala el número de candidatos). Conviene dejar la compu
sin otras tareas pesadas y con la suspensión desactivada mientras corre.

## 4. Publicar los resultados

```powershell
git pull
git add resultados_desktop
git commit -m "Entrenamiento en el desktop"
git push
```

En la laptop, Claude trae los resultados (`git pull`), los valida contra las corridas reales (`registros_pi/`), y si
mejoran los aplica al conductor y los sube a la Raspberry Pi.

## Qué hace el entrenamiento

- **Simulador**: `sim_realista.py`, una copia de la pista real (octágono, esquinas de 45° a la derecha, la V a la
  izquierda) con la física medida: pausa de giro de la Pi, fricción, patinaje, relieves, reflejos, motor que se pega,
  vibración y el freno calibrado con las reversas reales del 01/12/2026.
- **Busca**: los parámetros del conductor predictivo (`conductor_predictivo.py`), `ESPERA_GIRO` y `ciclo_seguir`.
- **Valida**: los mejores contra el conductor ACTUAL en 3000 vueltas nuevas y en una versión "dura" del simulador.
- **NO cambia**: la regla de colores (`pi_conducir.py`, `ContadorColores`) ni las velocidades del ESP32 (PWM 110).

## Archivos principales

| Archivo | Qué es |
| --- | --- |
| `pi_conducir.py` | el programa que corre en la Pi (conductor, colores, reversa del verde) |
| `conductor_predictivo.py` | el conductor (variantes y parámetros) |
| `bifurcacion_decidida.py` | la maniobra en la V |
| `sim_realista.py` | el simulador realista |
| `entrenar_todo.py` | el entrenamiento para el desktop |
| `registros_pi/` | corridas REALES del carro (CSV por paso), copiadas de la Pi |
| `registros/` | corridas del simulador hechas con pi_conducir.py --simulado |
| `esp32/` | firmware del ESP32 |
