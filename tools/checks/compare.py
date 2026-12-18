"""Compare solver answers with the key and list every disagreement and flag.

  python3 tools/checks/compare.py ROUND solver1.json [solver2.json ...]   (paths relative to tools/checks/out/ROUND/)

Solver JSON: {"P35-401": {"answer": "B", "confidence": "high|medium|low", "flag": null or "reason"}, ...}
Every disagreement and every flag must be investigated before the questions ship.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OUT

d = os.path.join(OUT, sys.argv[1])
key = json.load(open(os.path.join(d, "key.json")))
bad = 0
for f in sys.argv[2:]:
    s = json.load(open(os.path.join(d, f)))
    miss = sorted(set(key) - set(s))
    wrong = [(i, key[i], s[i]["answer"]) for i in key if i in s and s[i]["answer"] != key[i]]
    flags = [(i, s[i].get("confidence"), s[i]["flag"]) for i in key if i in s and s[i].get("flag")]
    print(f"\n{f}: {len(key) - len(miss) - len(wrong)}/{len(key)} agree with the key")
    for i, k, a in wrong: print(f"  DISAGREES {i}: key {k}, solver {a}")
    for i, c, fl in flags: print(f"  FLAG {i} ({c}): {fl}")
    if miss: print("  MISSING:", ", ".join(miss))
    bad += len(wrong) + len(miss)
sys.exit(1 if bad else 0)
