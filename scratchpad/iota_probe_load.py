import json, hashlib, importlib.util, sys
from pathlib import Path

def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

mod_path = Path("search/d972_b345_seedspan_triple4_v1.py")
print("seedspan sha", sha_file(mod_path), mod_path.stat().st_size)

spec = importlib.util.spec_from_file_location("seedspan_triple4_v1", mod_path)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
try:
    spec.loader.exec_module(mod)
    print("loaded OK")
except Exception as e:
    print("LOAD FAILED:", repr(e))
    raise
