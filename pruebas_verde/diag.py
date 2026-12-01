import sys, os
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prueba_verde as T
import config_carro as C

VARS = sys.argv[1].split("|")
N = int(sys.argv[2]); BASE = int(sys.argv[3]); ESC = sys.argv[4] if len(sys.argv) > 4 else "azar"


def motivo(r):
    if r["ok"]:
        return "ok"
    if r["pasos"] >= C.PASOS_MAX:
        return "tiempo"
    dt = r["pasos"] - r.get("verde_t0", -1)
    return ("durante" if 0 <= dt <= 70 else ("tras<10s" if 0 <= dt <= 200 else "despues")) if r.get("verde_activa") else "antes"


if __name__ == "__main__":
    with Pool(os.cpu_count()) as pool:
        out = {}
        for v in VARS:
            R = pool.map(T.uno, [(v, s, ESC, False) for s in range(BASE, BASE + N)], chunksize=10)
            out[v] = [motivo(r) for r in R]
            cnt = {}
            for m in out[v]:
                cnt[m] = cnt.get(m, 0) + 1
            print(v, cnt, "fin_perdida", sum(bool(r.get("verde_fin_perdida")) for r in R), flush=True)
        a, b = VARS[0], VARS[-1]
        pares = {}
        for x, y in zip(out[a], out[b]):
            if x != y:
                pares[(x, y)] = pares.get((x, y), 0) + 1
        print("cambios", a, "->", b, sorted(pares.items(), key=lambda kv: -kv[1]))
