"""Entrenamiento completo del conductor para correr en una computadora potente (desktop).

    py entrenar_todo.py --rapido        # 1-2 min: comprobar que todo funciona
    py entrenar_todo.py                 # ~2-3 h con 24 hilos (i7-13700K); en una laptop de 8 hilos ~3 veces más
    py entrenar_todo.py --horas 6       # más grande (escala el número de candidatos)
    py entrenar_todo.py --cpu           # sin la tarjeta gráfica (por defecto usa la GPU si hay CuPy y CUDA)

Con la GPU (sim_gpu.py, RTX 4070 Ti) el tamaño normal tarda unos minutos en vez de horas; las vueltas son
IDÉNTICAS a las del procesador (py sim_gpu.py --verificar). Con GPU, --horas 25 busca 10 veces más candidatos.

Usa el SIMULADOR REALISTA (sim_realista.py): emula el ciclo de la Pi (pausa de giro antes de cambiar de sentido),
fricción, patinaje, relieves, reflejos, motor que se pega, vibración y el freno calibrado con las corridas reales
(FRENO = 0,6). Busca los parámetros del conductor predictivo, ESPERA_GIRO y `ciclo_seguir` (cuántos pasos tiene que
seguir la cinta para que una maniobra cuente como buena; con 3 el carro daba 20 s de idas y vueltas en una curva).

Fases (cada una guarda su resultado, así un corte no pierde todo):
  1. muchos candidatos x pocas vueltas      (vecinos del actual + sorteados)
  2. los mejores + vecinos x más vueltas
  3. los mejores otra vez, vecinos más finos
  4. validación: finalistas + el ACTUAL x muchas vueltas NUEVAS (+ la versión "dura" del simulador)
Resultado en resultados_desktop/<fecha>/: RESUMEN.md (tabla) y resultados.json. Hay que hacer commit y push de esa
carpeta; Claude la revisa en la laptop, la valida con las corridas reales y la sube a la Pi.
"""
import argparse
import json
import os
import random
import sys
import time
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import optimizar_pista_real as O  # noqa: E402
import sim_realista as S  # noqa: E402

S.FRENO = 0.6
ESPACIO = dict(O.ESPACIO, lado_ultimo=("real", 0.0, 0.3), espera_giro=("ent", 1, 3), ciclo_seguir=("ent", 3, 16),
               max_reversa=("ent", 10, 20))
# maniobra de la V (bifurcacion_decidida.PARAMETROS) que se busca con --entrenar-v; en los candidatos van con el
# prefijo "bif_" (volver queda en 0: no está en el kernel de la GPU)
ESPACIO_V = dict(buscar_atras=("ent", 10, 45), reversa=("ent", 0, 20), giro_reversa=("ent", 0, 1),
                 avance_min=("ent", 0, 5), avance=("ent", 5, 25), cortar=("ent", 0, 1), ventana=("ent", 20, 60),
                 busca=("ent", 0, 8), busca_atras=("ent", 0, 25), memoria=("ent", 0, 1), umbral=("real", 0.25, 0.6),
                 comprometido=("ent", 0, 1), atras_recto=("ent", 0, 3))
# pesos del puntaje. Con estos valores es igual a sim_realista.puntaje (el de siempre):
#   cruces = castigo por cruces bruscos / pasos siguiendo la cinta, rev16 = castigo por cada reversa de 16+ pasos
#   (hasta 10 por vuelta), rama = premio por fracción de bifurcaciones por la rama pedida
PESOS = dict(cruces=1.0, rev16=0.0, rama=0.0)
DURO = dict(S.REAL, vibra=(0.45, 0.70), golpe=(0.3, 0.9), golpe_grande=(0.01, 0.05), patina=(0.70, 0.95),
            brillo_min=(0.45, 0.9), pega=(0.1, 0.35), calib=(0.65, 1.15), friccion=(0.05, 0.15))


def puntaje(res, pesos=None):
    p = dict(PESOS, **(pesos or {}))
    n = len(res)
    s = S.puntaje(res)
    s -= (p["cruces"] - 1.0) * sum(r["cruces"] / max(1, r["seguir"]) for r in res) / n
    s -= p["rev16"] * sum(min(r["rev16"], 10) for r in res) / n
    s += p["rama"] * sum(r["rama"] / max(1, r["n_bif"]) for r in res) / n
    return s


def _correr(args):
    import sim_gpu
    params, semilla, duro = args
    p, eg, bif = sim_gpu.separar(params)
    S.FRENO = 0.6
    S.BIF_PARAMS = bif
    try:
        return S.correr(p, semilla, rangos=DURO if duro else S.REAL, espera_giro=eg)
    finally:
        S.BIF_PARAMS = {}


def evaluar(args):
    params, semillas, duro = args[:3]
    pesos = args[3] if len(args) > 3 else None
    res = [_correr((params, s, duro)) for s in semillas]
    out = S.resumen(res); out["puntaje"] = round(puntaje(res, pesos), 4); out["params"] = params
    return out


def sortear(rng):
    return {k: (round(rng.uniform(a, b), 3) if t == "real" else rng.randint(a, b)) for k, (t, a, b) in ESPACIO.items()}


def vecino(base, rng, fuerza):
    c = dict(base)
    for k, (t, a, b) in ESPACIO.items():
        if k not in c:
            c[k] = round(rng.uniform(a, b), 3) if t == "real" else rng.randint(a, b)
        c[k] = min(b, max(a, c[k]))
        if rng.random() < 0.35:
            if t == "real":
                c[k] = round(min(b, max(a, c[k] + rng.gauss(0, fuerza * (b - a)))), 3)
            else:
                paso = max(1, round(fuerza * (b - a)))
                c[k] = min(b, max(a, c[k] + rng.randint(-paso, paso)))
    return c


def linea(r):
    return (f"| {r.get('nombre', '')} | {r['puntaje']} | {r['completa']:.1%} | {r['pasos']:.0f} | {r['reversa']:.0%} | "
            f"{r['rev_media']:.1f} | {r['rev_tope']:.1%} | {r['atascos']:.2f} | {r['cruces_100']:.1f} | {r['rama']:.0%} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rapido", action="store_true", help="prueba de 1-2 min")
    ap.add_argument("--horas", type=float, default=2.5, help="tamaño aproximado (con 24 hilos)")
    ap.add_argument("--hilos", type=int, default=os.cpu_count())
    ap.add_argument("--cpu", action="store_true", help="no usar la tarjeta gráfica aunque esté (modo de antes)")
    ap.add_argument("--nombre", default="", help="se agrega al nombre de la carpeta de resultados")
    ap.add_argument("--tope-reversa", type=int, default=None, help="max_reversa no puede pasar de esto")
    ap.add_argument("--entrenar-v", action="store_true", help="buscar también la maniobra de la V (bif_*)")
    ap.add_argument("--castigo-cruces", type=float, default=PESOS["cruces"])
    ap.add_argument("--castigo-rev16", type=float, default=PESOS["rev16"])
    ap.add_argument("--premio-rama", type=float, default=PESOS["rama"])
    ap.add_argument("--partir", nargs="*", default=[], help="resultados.json de entrenamientos anteriores: su "
                    "ganador entra como punto de partida")
    a = ap.parse_args()
    import bifurcacion_decidida as BD
    pesos = dict(cruces=a.castigo_cruces, rev16=a.castigo_rev16, rama=a.premio_rama)
    if a.tope_reversa is not None:
        ESPACIO["max_reversa"] = ("ent", ESPACIO["max_reversa"][1], a.tope_reversa)
    if a.entrenar_v:
        for k, v in ESPACIO_V.items():
            ESPACIO["bif_" + k] = v
    import sim_gpu
    gpu = not a.cpu and sim_gpu.disponible()
    k = 0.02 if a.rapido else a.horas / 2.5
    N1, P1 = max(40, int(16000 * k)), 50 if not a.rapido else 8
    K2, N2, P2 = max(4, int(60 * k ** 0.5)), 12, 300 if not a.rapido else 16
    K3, N3, P3 = max(3, int(20 * k ** 0.5)), 20, 300 if not a.rapido else 16
    KF, PV = max(3, int(25 * k ** 0.5)), 3000 if not a.rapido else 40
    fecha = time.strftime("%Y%m%d_%H%M")
    carpeta = os.path.join(AQUI, "resultados_desktop", fecha + (f"_{a.nombre}" if a.nombre else "")
                           + ("_rapido" if a.rapido else ""))
    os.makedirs(carpeta, exist_ok=True)
    rng = random.Random(int(time.time()))
    actual = dict(S.conductor_actual(), espera_giro=2)
    actual.setdefault("ciclo_seguir", 3)
    manos = {"ACTUAL": actual,
             "actual + ciclo 10": dict(actual, ciclo_seguir=10),
             "actual + pulsos solo |e|<0,6": dict(actual, pulso_e=0.6),
             "actual + ciclo 10 + pulsos <0,6": dict(actual, ciclo_seguir=10, pulso_e=0.6)}
    for ruta in a.partir:
        r0 = json.load(open(ruta, encoding="utf-8"))["validacion"][0]["params"]
        manos["ganador " + os.path.basename(os.path.dirname(os.path.abspath(ruta)))] = dict(r0)

    def ajustar(c):
        """Dentro del espacio de búsqueda (tope de la reversa) y con la V actual si no la trae."""
        c = dict(c)
        if a.entrenar_v:
            for k in ESPACIO_V:
                c.setdefault("bif_" + k, BD.PARAMETROS[k])
        for k, (t, lo, hi) in ESPACIO.items():
            if k in c:
                c[k] = min(hi, max(lo, c[k]))
        return c
    manos = {n: ajustar(c) for n, c in manos.items()}
    base = int(rng.random() * 1e6) * 10
    A = list(range(base, base + P1)); B = list(range(base + 100000, base + 100000 + P2))
    B2 = list(range(base + 200000, base + 200000 + P3)); V = list(range(base + 300000, base + 300000 + PV))
    t0 = time.time()

    def guardar(nombre, datos):
        json.dump(datos, open(os.path.join(carpeta, nombre), "w"), indent=1)

    motor = "GPU (sim_gpu.py)" if gpu else f"{a.hilos} hilos"
    config = dict(pesos=pesos, tope_reversa=a.tope_reversa, entrenar_v=a.entrenar_v, partir=a.partir)
    print(f"{motor}. {a.nombre} {config}", flush=True)
    print(f"Fase 1: {N1} candidatos x {P1} vueltas", flush=True)
    pfn = lambda res: puntaje(res, pesos)  # noqa: E731
    with Pool(a.hilos) as pool:
        def ev(cs, sems, duro):
            if gpu:
                return sim_gpu.evaluar(cs, sems, DURO if duro else S.REAL, pool, puntaje=pfn)
            return pool.map(evaluar, [(c, sems, duro, pesos) for c in cs], chunksize=1)

        cands = list(manos.values()) + [vecino(rng.choice(list(manos.values())), rng, 0.15) for _ in range(N1 // 3)] \
            + [sortear(rng) for _ in range(N1 - N1 // 3)]
        r1 = []
        if gpu:
            paso = max(1, len(cands) // 20)
            for i in range(0, len(cands), paso):
                r1 += sim_gpu.evaluar(cands[i:i + paso], A, S.REAL, pool, puntaje=pfn)
                m = max(r1, key=lambda x: x["puntaje"])
                print(f"  {len(r1)}/{len(cands)} mejor {m['puntaje']} completa {m['completa']:.2f} "
                      f"({time.time() - t0:.0f} s)", flush=True)
        else:
            for i, r in enumerate(pool.imap_unordered(evaluar, [(c, A, False, pesos) for c in cands], chunksize=4), 1):
                r1.append(r)
                if i % max(1, N1 // 20) == 0:
                    m = max(r1, key=lambda x: x["puntaje"])
                    print(f"  {i}/{len(cands)} mejor {m['puntaje']} completa {m['completa']:.2f} "
                          f"({time.time() - t0:.0f} s)", flush=True)
        r1.sort(key=lambda x: -x["puntaje"]); guardar("fase1.json", r1[:300])
        sem = [x["params"] for x in r1[:K2]]
        c2 = sem + [vecino(s, rng, 0.08) for s in sem for _ in range(N2)]
        print(f"Fase 2: {len(c2)} x {P2} ({time.time() - t0:.0f} s)", flush=True)
        r2 = sorted(ev(c2, B, False), key=lambda x: -x["puntaje"])
        guardar("fase2.json", r2[:100])
        sem = [x["params"] for x in r2[:K3]]
        c3 = sem + [vecino(s, rng, 0.04) for s in sem for _ in range(N3)]
        print(f"Fase 3: {len(c3)} x {P3} ({time.time() - t0:.0f} s)", flush=True)
        r3 = sorted(ev(c3, B2, False), key=lambda x: -x["puntaje"])
        guardar("fase3.json", r3[:100])
        fin = []
        for x in r2[:KF // 2] + r3[:KF]:
            if x["params"] not in fin:
                fin.append(x["params"])
        nombres = [f"finalista {i + 1}" for i in range(len(fin))] + list(manos)
        fin += list(manos.values())
        print(f"Validación: {len(fin)} x {PV} vueltas nuevas, normal y dura ({time.time() - t0:.0f} s)", flush=True)
        rv = ev(fin, V, False)
        rd = ev(fin, V[: PV // 2], True)
    for n, r, d in zip(nombres, rv, rd):
        r["nombre"] = n; d["nombre"] = n; r["duro"] = {k: v for k, v in d.items() if k != "params"}
    rv.sort(key=lambda x: -(x["puntaje"] + 0.5 * x["duro"]["puntaje"]))
    guardar("resultados.json", dict(validacion=rv, segundos=round(time.time() - t0), hilos=a.hilos, gpu=gpu, config=config,
                                    tamaños=dict(N1=N1, P1=P1, P2=P2, P3=P3, PV=PV)))
    enc = ["| Conductor | Puntaje | Completa | Pasos | Reversa | Media rev | Rev 16+ | Atascos | Cruces/100 | Rama |",
           "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    lin = ["# Entrenamiento en el desktop", "", f"{fecha}, {motor}, {time.time() - t0:.0f} s. "
           f"Validación en {PV} vueltas nuevas (simulador normal) y {PV // 2} en el duro.", "",
           f"Variante: {a.nombre or '-'}. Configuración: `{json.dumps(config, ensure_ascii=False)}`", "",
           "## Simulador normal", ""] + enc + [linea(r) for r in rv] + \
          ["", "## Simulador duro (más golpes, reflejos, vibración y pegues)", ""] + enc + \
          [linea(dict(r["duro"], nombre=r["nombre"])) for r in rv] + \
          ["", "Mejor (orden: puntaje normal + la mitad del duro):", "", "```", json.dumps(rv[0]["params"], indent=1), "```"]
    open(os.path.join(carpeta, "RESUMEN.md"), "w", encoding="utf-8").write("\n".join(lin))
    print("\n".join(lin))
    print(f"\nListo. Ahora: git add resultados_desktop && git commit -m \"Entrenamiento {fecha}\" && git push")


if __name__ == "__main__":
    main()
