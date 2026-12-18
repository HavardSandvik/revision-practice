"""Real R output for the Statistics and R questions, cached so the build doesn't need R.

    out, v = R("key", setup, show, vals={"p": "t$p.value"})

- `setup`: R code run silently first (data generation, fitting); not shown to the student.
- `show`:  R code whose printed output the question displays, exactly as R prints it.
- `vals`:  name -> R expression, read back as floats so questions can compute keys from R's own numbers.

Results are cached in tools/stats_r_out.json, keyed by id and checked against the code. If the code has changed,
or the id is new, R is run (Rscript must be installed: apt-get install r-base-core r-cran-car r-cran-mass
r-cran-emmeans). Without R, the build stops and names the snippets that need refreshing.
"""
import json, os, subprocess, tempfile

_here = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(_here, "stats_r_out.json")
_cache = json.load(open(CACHE_PATH)) if os.path.exists(CACHE_PATH) else {}
_used = set()
_dirty = False

PRE = "options(width = 64, digits = 7, warn = 1); suppressPackageStartupMessages({library(stats)})\n"


def _run(setup, show, vals):
    v = vals or {}
    script = PRE + "set.seed(1)\n" + setup + "\n" + \
        'cat("@@OUT@@\\n")\n' + \
        "invisible(source(textConnection(" + json.dumps(show) + "), echo = FALSE, print.eval = TRUE))\n" + \
        'cat("@@VALS@@\\n")\n' + \
        "".join(f'cat({json.dumps(k)}, "=", format({e}, digits = 15), "\\n", sep = "")\n' for k, e in v.items())
    with tempfile.NamedTemporaryFile("w", suffix=".R", delete=False) as f:
        f.write(script)
    try:
        r = subprocess.run(["Rscript", "--vanilla", f.name], capture_output=True, text=True, timeout=120)
    finally:
        os.unlink(f.name)
    if r.returncode or "@@VALS@@" not in r.stdout:
        raise RuntimeError("R failed:\n" + r.stdout[-2000:] + r.stderr[-2000:])
    pre, rest = r.stdout.split("@@OUT@@\n", 1)
    out, vtxt = rest.split("@@VALS@@\n", 1)
    # warnings go to stderr; show them after the output, as the console would
    warn = [l for l in r.stderr.splitlines() if l.strip()]
    vals_out = {}
    for line in vtxt.splitlines():
        if "=" in line:
            k, x = line.split("=", 1)
            vals_out[k] = float(x) if x.strip() not in ("TRUE", "FALSE") else (x.strip() == "TRUE")
    return out.rstrip() + ("\n" + "\n".join(warn) if warn else ""), vals_out


def R(key, setup, show, vals=None):
    global _dirty
    assert key not in _used, f"R snippet {key} used twice"
    _used.add(key)
    sig = {"setup": setup, "show": show, "vals": vals or {}}
    c = _cache.get(key)
    if not c or c["sig"] != sig:
        try:
            out, v = _run(setup, show, vals)
        except FileNotFoundError:
            raise SystemExit(f"R snippet '{key}' is new or changed and Rscript is not installed. Install R (see tools/stats_r.py) and rebuild.")
        _cache[key] = {"sig": sig, "out": out, "vals": v}
        _dirty = True
        c = _cache[key]
    return c["out"], c["vals"]


def save():
    """Write the cache, dropping snippets no longer used."""
    for k in list(_cache):
        if k not in _used:
            del _cache[k]
    json.dump(_cache, open(CACHE_PATH, "w"), indent=1, sort_keys=True)
