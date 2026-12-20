"""Acrescenta a info/fila/fila.json as entradas de um lote. Uso: python3 fila_lote.py <modulo> <commit>"""
import sys, json, os, importlib
from plano_comum import entradas
mod, commit = sys.argv[1], sys.argv[2]
m = importlib.import_module(mod)
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fila", "fila.json")
d = json.load(open(f))
novas = entradas(m.P, commit)
ex = {(p["data"], p["ficheiros"][0]) for p in d["pecas"]}
assert not any((e["data"], e["ficheiros"][0]) in ex for e in novas), "entradas já existem"
ts = [e["scheduledAt_utc"] for e in novas]; assert len(ts) == len(set(ts)), "colisão de minuto"
d["pecas"] += novas
json.dump(d, open(f, "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(novas), novas[0]["scheduledAt_utc"], novas[-1]["scheduledAt_utc"], Counter(e["tipo"] for e in novas), Counter(e["data"] for e in novas))
