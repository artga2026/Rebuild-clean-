import argparse, sys
from .core import make_spec
p = argparse.ArgumentParser(prog="rebuild-clean")
p.add_argument("name"); p.add_argument("features", nargs="+", help="public characteristics, one per argument")
p.add_argument("--out")
a = p.parse_args()
try:
    spec = make_spec(a.name, a.features)
except ValueError as e:
    print(e); sys.exit(2)
if a.out:
    open(a.out, "w", encoding="utf-8").write(spec); print(f"wrote {a.out}")
else:
    print(spec)
