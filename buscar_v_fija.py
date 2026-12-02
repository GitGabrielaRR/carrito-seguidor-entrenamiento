"""Busca los valores de la maniobra FIJA a la derecha (idea de la usuaria, `fija_der`) en la GPU.

    py buscar_v_fija.py            # ~3-5 min

Llegada a la V como en la pista del 02/12 (corridas #48-#52): perdido, corrido 3-7 cm a la IZQUIERDA y -15..40° (con eso
el simulador reproduce que la K falla ~50 % a la derecha y la izquierda sale bien). Parte de la K (PARAMETROS_K, la de la
v19) y prueba: fija_rev (tope duro de reversa), fija_av_min / fija_av_max (avance a la derecha hasta tocar la cinta),
fija_tras (seguir empujando), y cómo sigue después (busca, busca_atras, busca_fin, ventana, post_bloqueo, post_forzar).
Puntaje: la derecha llegando como en la pista, sin bajar la izquierda ni completar menos que la K (en las mismas vueltas),
y llegando CENTRADO tampoco puede completar menos ni bajar la derecha. Resultado en
pruebas_v_fija/.
"""
import json, os, random, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import bifurcacion_decidida as BD  # noqa: E402
import entrenar_todo as E  # noqa: E402
import sim_gpu  # noqa: E402
import sim_realista as S  # noqa: E402

PISTA = dict(GIRO_AVISO=(-15.0, 40.0), CORRIDO_AVISO=(0.03, 0.07))
ESPACIO = dict(fija_rev=(0, 30), fija_av_min=(0, 20), fija_av_max=(10, 60), fija_tras=(0, 25), busca=(0, 10),
               busca_atras=(0, 18), busca_fin=(0, 25), ventana=(25, 70), post_bloqueo=(0, 25), post_forzar=(0, 1))


def cand(rng, base_bif):
    c = dict(base_bif, fija_der=1)
    for k, (a, b) in ESPACIO.items():
        c[k] = rng.randint(a, b)
    return c


def con_bif(cond, bif):
    return dict(cond, **{"bif_" + k: v for k, v in bif.items()})


def medir(cs, sems, rangos):
    r = sim_gpu.evaluar(cs, sems, rangos, resumir=E.resumir)
    return [dict(completa=x["completa"], izq=x["rama_izq"], der=x["rama_der"], atras_dentro=x["rev_dentro"],
                 atascos_fuera=x["atascos_fuera"]) for x in r]


def puntaje(m, b):
    return m["der"] - 3 * max(0.0, b["izq"] - 0.005 - m["izq"]) - 3 * max(0.0, b["completa"] - 0.005 - m["completa"])


def main(n=3000):
    t0 = time.time()
    cond = dict(S.conductor_actual(), espera_giro=2)
    for k in [k for k in cond if k.startswith("bif_")]:
        cond.pop(k)
    k_bif = dict(BD.PARAMETROS_K); k2_bif = dict(BD.PARAMETROS_K2)
    rng = random.Random(202)
    bifs = [cand(rng, k_bif) for _ in range(n)]
    ref = [con_bif(cond, k_bif), con_bif(cond, k2_bif)]
    E.poner_sim(dict(E.SIM, **PISTA)); sim_gpu._cache.clear()
    r1 = medir(ref + [con_bif(cond, b) for b in bifs], list(range(51_000_000, 51_000_600)), S.REAL)
    # (02/12) también llegando CENTRADO: la maniobra no puede completar menos ni bajar la derecha ahí
    E.poner_sim(dict(E.SIM, GIRO_AVISO=None, CORRIDO_AVISO=None)); sim_gpu._cache.clear()
    r1c = medir(ref + [con_bif(cond, b) for b in bifs], list(range(51_100_000, 51_100_600)), S.REAL)
    bK, bKc = r1[0], r1c[0]

    def p_doble(i):
        m, c = r1[i + 2], r1c[i + 2]
        return (puntaje(m, bK) - 3 * max(0.0, bKc["completa"] - 0.01 - c["completa"])
                - 2 * max(0.0, bKc["der"] - 0.02 - c["der"]) - 2 * max(0.0, bKc["izq"] - 0.01 - c["izq"]))
    orden = sorted(range(n), key=lambda i: -p_doble(i))[:15]
    fin = [bifs[i] for i in orden]
    todos = [("K (v19)", k_bif), ("K2 (v21, activa)", k2_bif)] + [(f"fija #{j + 1}", b) for j, b in enumerate(fin)]
    cs = [con_bif(cond, b) for _, b in todos]
    sems = list(range(52_000_000, 52_020_000))
    res = {}
    for nom, extra, rangos, ss in (("pista", PISTA, S.REAL, sems), ("pista duro", PISTA, E.DURO, sems[:10000]),
                                   ("centrado", dict(GIRO_AVISO=None, CORRIDO_AVISO=None), S.REAL, sems[:10000]),
                                   ("torcido ±5 cm", dict(GIRO_AVISO=(-10, 25), CORRIDO_AVISO=(-0.05, 0.05)), S.REAL, sems[:10000])):
        E.poner_sim(dict(E.SIM, **extra)); sim_gpu._cache.clear()
        res[nom] = medir(cs, ss, rangos)

    def p_fin(j):
        c, c0 = res["centrado"][j], res["centrado"][0]
        return (puntaje(res["pista"][j], res["pista"][0]) + 0.5 * puntaje(res["pista duro"][j], res["pista duro"][0])
                - 3 * max(0.0, c0["completa"] - 0.01 - c["completa"]) - 2 * max(0.0, c0["der"] - 0.02 - c["der"]))
    orden2 = [0, 1] + sorted(range(2, len(todos)), key=lambda j: -p_fin(j))
    carpeta = os.path.join(AQUI, "pruebas_v_fija"); os.makedirs(carpeta, exist_ok=True)
    lin = ["# Maniobra FIJA a la derecha (idea de la usuaria) — búsqueda en la GPU", "",
           f"{n} combinaciones x 600 vueltas (llegada como en la pista: perdido, corrido 3-7 cm a la izquierda, -15..40°); las "
           f"15 mejores en 20.000 vueltas nuevas (pista), 10.000 en el duro, 10.000 centradas y 10.000 torcidas ±5 cm. "
           f"{time.time() - t0:.0f} s.", "",
           "| Maniobra | Pista: completa / izq / **der** | Pista duro: completa / izq / der | Centrado: completa / izq / der | Torcido ±5 cm: izq / der | Pasos atrás en la V |",
           "| --- | --- | --- | --- | --- | --- |"]
    for j in orden2:
        nom, b = todos[j]
        p, d, c_, t = res["pista"][j], res["pista duro"][j], res["centrado"][j], res["torcido ±5 cm"][j]
        lin.append(f"| {nom} | {p['completa']:.1%} / {p['izq']:.1%} / **{p['der']:.1%}** | {d['completa']:.1%} / {d['izq']:.1%} / "
                   f"{d['der']:.1%} | {c_['completa']:.1%} / {c_['izq']:.1%} / {c_['der']:.1%} | {t['izq']:.1%} / {t['der']:.1%} | {p['atras_dentro']:.1f} |")
    lin += ["", "Valores (solo lo que cambia respecto de la K):", ""]
    for j in orden2[2:]:
        nom, b = todos[j]
        lin.append(f"- {nom}: `{json.dumps({k: v for k, v in b.items() if k_bif.get(k) != v})}`")
    open(os.path.join(carpeta, "RESUMEN.md"), "w", encoding="utf-8").write("\n".join(lin))
    json.dump([dict(nombre=todos[j][0], bif=todos[j][1], **{k: res[k][j] for k in res}) for j in orden2],
              open(os.path.join(carpeta, "resultados.json"), "w"), indent=1)
    print("\n".join(lin))


if __name__ == "__main__":
    main()
