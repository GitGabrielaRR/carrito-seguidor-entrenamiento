import sys, os
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prueba_verde as T, diag as D
if __name__ == "__main__":
    V = sys.argv[1]; N = int(sys.argv[2]); B = int(sys.argv[3])
    with Pool(os.cpu_count()) as pool:
        R = pool.map(T.uno, [(V, s, "azar", False) for s in range(B, B + N)], chunksize=10)
    for s, r in zip(range(B, B + N), R):
        if D.motivo(r) == "tras<10s":
            print(s, "t0", r["verde_t0"], "fin", r["pasos"] - r["verde_t0"], "fin_perdida", r["verde_fin_perdida"],
                  "fin_off %.3f" % r.get("verde_fin_off", -1), "offmax %.3f" % r["verde_off_max"], "avance %.2f" % r["avance"])
