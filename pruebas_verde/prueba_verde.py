"""Compara la acción del verde: RetrocesoVerde (viejo) vs RetrocesoCamino (nuevo), en sim_realista (CPU)."""
import os, sys, random, json, statistics
from multiprocessing import Pool
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
os.chdir(REPO)
import sim_realista as S, pi_conducir as P
import retroceso_camino as RC

DURO = dict(S.REAL, vibra=(0.45, 0.70), golpe=(0.3, 0.9), golpe_grande=(0.01, 0.05), patina=(0.70, 0.95),
            brillo_min=(0.45, 0.9), pega=(0.1, 0.35), calib=(0.65, 1.15), friccion=(0.05, 0.15))


class FabCamino:
    USA_HISTORIAL = True

    def __init__(self, **kw):
        self.kw = kw

    def __call__(self, hist):
        return RC.RetrocesoCamino(hist, **self.kw)


class Perdida:
    """Empieza el verde recién perdida la cinta (1-3 pasos) yendo hacia adelante, desde el paso t0 (como la #18)."""
    def __init__(self, t0, k):
        self.t0, self.k = t0, k

    def __call__(self, t, perc):
        from comun import ACTIONS
        return t >= self.t0 and perc.is_lost and perc.n_lost == self.k and ACTIONS[perc.last_a][0] > 0


class Cruzando:
    """Empieza con la cinta en un borde (|e| > 0,4) yendo adelante: cruzándola en diagonal."""
    def __init__(self, t0):
        self.t0 = t0

    def __call__(self, t, perc):
        from comun import ACTIONS
        return t >= self.t0 and not perc.is_lost and abs(perc.e) > 0.4 and ACTIONS[perc.last_a][0] > 0


class ViejoReinicio(P.RetrocesoVerde):
    """RetrocesoVerde + el reinicio del conductor al terminar (control: separa el efecto del reinicio)."""
    def al_terminar(self, conductor, perc):
        RC.RetrocesoCamino.al_terminar(self, conductor, perc)


class FabCaminoSinReinicio(FabCamino):
    def __call__(self, hist):
        r = RC.RetrocesoCamino(hist, **self.kw)
        r.al_terminar = lambda c, p: None
        return r


def variante(nombre):
    if nombre == "sin":
        return None
    if nombre == "viejo":
        return P.RetrocesoVerde
    if nombre == "viejo_r":
        return ViejoReinicio
    kw = json.loads(nombre.split(":", 1)[1]) if ":" in nombre else {}
    return (FabCaminoSinReinicio if nombre.startswith("camino_sr") else FabCamino)(**kw)


def uno(a):
    var, s, escenario, duro = a
    S.FRENO = 0.6; S.ANTICIPO = (-0.09, -0.03); S.ANTICIPO_V = None; S.PARAR_AVISO = True; S.BIF_PARAMS = {}
    p = dict(S.conductor_actual(), espera_giro=2); eg = int(p.pop("espera_giro", 2))
    fab = variante(var)
    r = random.Random(s)
    t0 = r.randint(100, 700)
    if fab is None:
        v = None
    elif escenario == "azar":
        v = (t0, fab)
    elif escenario == "perdida":
        v = (Perdida(t0, r.randint(1, 3)), fab)
    else:
        v = (Cruzando(t0), fab)
    res = S.correr(p, s, rangos=DURO if duro else S.REAL, espera_giro=eg, verde=v)
    res.pop("llegada", None); res.pop("bif", None)
    return res


def tabla(var, R):
    m = S.resumen(R)
    A = [r for r in R if r.get("verde_activa") and r.get("verde_fin_perdida") is not None]
    act = [r for r in R if r.get("verde_activa")]
    d = dict(n=len(R), completa=m["completa"], pasos=m["pasos"], reversa=m["reversa"], atascos=m["atascos"],
             verdes=len(act), terminados=len(A))
    if act:
        sm = [r["verde_seguidas_max"] for r in act]
        d.update(seg_media=statistics.mean(sm), seg_55=sum(x >= 55 for x in sm) / len(sm),
                 seg_p10=sorted(sm)[len(sm) // 10],
                 adelante=statistics.mean(r["verde_adelante"] for r in act),
                 tramos=statistics.mean(r["verde_tramos"] for r in act),
                 salio=sum(r["verde_salio"] for r in act) / len(act),
                 off_max_cm=100 * statistics.mean(r["verde_off_max"] for r in act),
                 ok_con_verde=sum(r["ok"] for r in act) / len(act))
    if A:
        d.update(fin_cinta=sum(not r["verde_fin_perdida"] for r in A) / len(A))
    return d


if __name__ == "__main__":
    variantes = sys.argv[1].split("|")
    escenarios = sys.argv[2].split(",")
    n = int(sys.argv[3])
    base = int(sys.argv[4]) if len(sys.argv) > 4 else 260000
    out = {}
    with Pool(os.cpu_count()) as pool:
        for duro in (False, True):
            base_ok = None
            for esc in escenarios:
                for var in variantes:
                    R = pool.map(uno, [(var, s, esc, duro) for s in range(base, base + n)], chunksize=10)
                    d = tabla(var, R)
                    if var == "sin":
                        base_ok = [r["ok"] for r in R]
                    elif base_ok is not None:
                        d["pierde"] = sum(b and not r["ok"] for b, r in zip(base_ok, R)) / len(R)
                        d["gana"] = sum(r["ok"] and not b for b, r in zip(base_ok, R)) / len(R)
                    key = f"{'duro' if duro else 'normal'} | {esc} | {var}"
                    out[key] = d
                    print(key, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in d.items()}, flush=True)
    json.dump(out, open(sys.argv[5] if len(sys.argv) > 5 else "NUL", "w"), indent=1)
