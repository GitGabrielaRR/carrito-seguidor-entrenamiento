import sys
for l in sys.stdin:
    k,_,d=l.partition(' {')
    if not d: print(l.strip(), flush=True); continue
    d=eval('{'+d)
    print(f"{k:58} ok {d['completa']:.3f} pierde {d.get('pierde',0):.3f} gana {d.get('gana',0):.3f} seg {d.get('seg_media',0):5.1f} >=55 {d.get('seg_55',0):.3f} p10 {d.get('seg_p10',0):3} adel {d.get('adelante',0):5.2f} tramos {d.get('tramos',0):.2f} fin_cinta {d.get('fin_cinta',0):.3f} salio {d.get('salio',0):.3f} off {d.get('off_max_cm',0):.2f} pasos {d['pasos']:.0f} rev {d['reversa']:.3f} atas {d['atascos']:.2f}", flush=True)
