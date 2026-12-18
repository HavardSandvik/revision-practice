"""Shared helpers for the checking scripts: repo paths, a local web server, and a headless browser that
serves KaTeX locally and blocks every other outside request (so tests work offline and never touch Firebase)."""
import contextlib, functools, http.server, json, os, shutil, socketserver, subprocess, threading

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(REPO, "tools", "checks", "out")  # scratch output, git-ignored
KATEX_DIR = os.environ.get("KATEX_DIR", os.path.join(OUT, "katex", "node_modules", "katex", "dist"))
os.makedirs(OUT, exist_ok=True)


def load_questions(path="physics-questions.js"):
    s = open(os.path.join(REPO, path)).read()
    return json.loads(s[s.index("["):s.rstrip().rindex("]") + 1])


def ensure_katex():
    """KaTeX normally comes from a CDN; install a local copy once so pages render offline."""
    if not os.path.exists(os.path.join(KATEX_DIR, "katex.min.js")):
        subprocess.run(["npm", "install", "--silent", "--prefix", os.path.join(OUT, "katex"), "katex@0.16.11"], check=True)


@contextlib.contextmanager
def serve(port=0):
    """Serve the repo root on localhost; yields the base URL."""
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=REPO)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", port), handler) as httpd:
        t = threading.Thread(target=httpd.serve_forever, daemon=True); t.start()
        try:
            yield f"http://127.0.0.1:{httpd.server_address[1]}"
        finally:
            httpd.shutdown()


def route(r):
    url = r.request.url
    if "cdn.jsdelivr.net/npm/katex" in url:
        rel = url.split("/dist/")[1].split("?")[0]
        path = os.path.join(KATEX_DIR, rel)
        ct = "text/css" if rel.endswith(".css") else "application/javascript" if rel.endswith(".js") else None
        return r.fulfill(path=path, content_type=ct) if os.path.exists(path) else r.abort()
    if url.startswith("http://127.0.0.1") or url.startswith("http://localhost") or url.startswith("file:") or url.startswith("data:"):
        return r.continue_()
    return r.abort()  # Firebase, fonts, analytics: not needed for these checks


def launch(p):
    ensure_katex()
    exe = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    return p.chromium.launch(executable_path=exe, args=["--no-sandbox"]) if exe else p.chromium.launch(args=["--no-sandbox"])


def watch_errors(pg, errors):
    """Collect page errors and console errors, ignoring the outside requests that route() blocks on purpose."""
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and "Failed to load resource" not in m.text and "firebase" not in m.text.lower() and errors.append(m.text))
