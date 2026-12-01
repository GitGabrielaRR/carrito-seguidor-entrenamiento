import sys, os, inspect, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prueba_verde as T
S = T.S
src = inspect.getsource(S.correr)
src = src.replace("        t += 1\n", "        t += 1\n        if TR[0] <= t <= TR[1]: print(t, 'R' if retro is not None else ' ', cmd, '%.3f' % env.off, 'L' if env.perc.is_lost else ' ', '%+.2f' % env.perc.e, env.perc.side, getattr(pol.base, 'modo', '?') if hasattr(pol,'base') else '', pol.activo)\n", 1)
ns = dict(S.__dict__); ns["TR"] = (0, 0)
exec(src, ns)
S.correr = ns["correr"]
if __name__ == "__main__":
    var, s = sys.argv[1], int(sys.argv[2])
    t0 = random.Random(s).randint(100, 700)
    ns["TR"] = (t0 - 40, t0 + int(sys.argv[3]))
    r = T.uno((var, s, "azar", False))
    print({k: r[k] for k in ("ok", "pasos", "verde_t0", "verde_fin_perdida")})
