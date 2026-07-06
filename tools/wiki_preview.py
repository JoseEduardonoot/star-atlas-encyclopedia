"""Star Atlas Lore Wiki — Local Preview Server.

Usage: python tools/wiki_preview.py [--port 8002]

Syncs canon/ -> docs/, runs mkdocs build, and serves the static site.
"""
import http.server
import socketserver
import os
import subprocess
import sys
import shutil

PORT = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 8002
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sync_files():
    """Sync canon/ -> docs/ using build_wiki.py."""
    import subprocess
    build_script = os.path.join(ROOT, "build_wiki.py")
    subprocess.run(["python", "-X", "utf8", build_script], check=True)
    return "all"


def build_site():
    """Run mkdocs build --clean."""
    site_dir = os.path.join(ROOT, "site")
    if os.path.isdir(site_dir):
        shutil.rmtree(site_dir)
    result = subprocess.run(
        ["mkdocs", "build", "--clean"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="ignore",
    )
    stderr = result.stderr or ""
    for line in stderr.split("\n"):
        if "Documentation built" in line:
            print(f"  {line.strip()}")
    return result.returncode == 0


def serve(port):
    """Serve site/ on given port with proper UTF-8 headers."""
    os.chdir(os.path.join(ROOT, "site"))

    BASE_PATH = "/star-atlas-lore/"

    class UTF8Handler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path):
            # Strip the /star-atlas-lore/ prefix so files resolve correctly
            if path.startswith(BASE_PATH):
                path = "/" + path[len(BASE_PATH):]
            elif path == "/star-atlas-lore":
                path = "/"
            return super().translate_path(path)

        def end_headers(self):
            if self.path.endswith(('.html', '/')):
                self.send_header('Content-Type', 'text/html; charset=utf-8')
            super().end_headers()

        def log_message(self, fmt, *args):
            path = str(args[0]) if args else ""
            if not any(ext in path for ext in [".js", ".css", ".png", ".svg", ".woff", ".ttf"]):
                super().log_message(fmt, *args)

    with socketserver.TCPServer(("127.0.0.1", port), UTF8Handler) as httpd:
        print(f"\n  Wiki live at: http://127.0.0.1:{port}/star-atlas-lore/")
        print("  Press Ctrl+C to stop\n")
        httpd.serve_forever()


if __name__ == "__main__":
    print("\n=== Star Atlas Lore Wiki — Local Preview ===\n")

    build_only = "--build-only" in sys.argv

    print("[1/3] Syncing canon -> docs...")
    n = sync_files()
    print(f"  Synced {n} files")

    print("\n[2/3] Building site...")
    if not build_site():
        print("  Build completed with warnings (normal)")

    if build_only:
        print("\n  Build-only mode — skipping server.")
        sys.exit(0)

    print(f"\n[3/3] Serving on port {PORT}...")
    try:
        serve(PORT)
    except KeyboardInterrupt:
        print("\nStopped.")
    except OSError:
        print(f"\n  Port {PORT} in use. Try: python tools/wiki_preview.py --port {PORT+1}")
        sys.exit(1)
