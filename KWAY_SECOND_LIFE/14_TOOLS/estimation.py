"""Estimation de charge, sans extrapolation du cube de diagnostic."""
import argparse
import math

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--secondes", type=float, default=78)
p.add_argument("--minutes", type=float, nargs="+", default=[5,20,60])
p.add_argument("--mio", type=float, default=120, help="Mio par image EXR")
p.add_argument("--marge", type=float, default=0.25, help="fraction à recalculer")
a = p.parse_args()
if any(not math.isfinite(x) or x <= 0 for x in [a.secondes, a.mio, *a.minutes]) or not math.isfinite(a.marge) or a.marge < 0:
    p.error("Valeurs positives et marge non négative requises.")
n = math.ceil(a.secondes * 24)
print(f"{n} images à 24 i/s, une version de {n*a.mio/1024:.2f} Gio hors caches")
for m in a.minutes:
    h = n*m/60
    print(f"{m:g} min/image : {h:.1f} h brutes, {h*(1+a.marge):.1f} h avec reprises, soit {h*(1+a.marge)/24:.1f} j continus")
