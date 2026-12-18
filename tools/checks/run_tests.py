"""Run every site test against a local server: python3 tools/checks/run_tests.py
Needs: pip install playwright (plus a Chrome/Chromium; set CHROME=/path if not found) and npm (for a local KaTeX copy)."""
import glob, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO, serve, ensure_katex

ensure_katex()
failed = []
with serve() as site:
    for t in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "tests", "test_*.py"))):
        r = subprocess.run([sys.executable, t, site], capture_output=True, text=True, timeout=600)
        name = os.path.basename(t)
        last = (r.stdout.strip().splitlines() or [""])[-1]
        print(("PASS " if r.returncode == 0 else "FAIL ") + name + ("" if r.returncode == 0 else "\n" + (r.stdout + r.stderr)[-1500:]))
        if r.returncode: failed.append(name)
r = subprocess.run(["node", os.path.join(REPO, "tools", "progress_test.js")], capture_output=True, text=True)
print(("PASS " if r.returncode == 0 else "FAIL ") + "progress_test.js" + ("" if r.returncode == 0 else "\n" + (r.stdout + r.stderr)[-1500:]))
if r.returncode: failed.append("progress_test.js")
sys.exit(1 if failed else 0)
