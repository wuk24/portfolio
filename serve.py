"""serve.py — Local preview server for the built portfolio site."""

import http.server
import os
import sys
import webbrowser
from pathlib import Path

DOCS_DIR = Path(__file__).parent / "docs"
DEFAULT_PORT = 8000


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    """Static file handler that disables browser caching for local previews."""

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")
        super().end_headers()


def main() -> None:
    """Serve docs/ on localhost."""
    port = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PORT

    if not DOCS_DIR.exists():
        sys.exit("Error: docs/ directory not found. Run 'python build.py' first.")

    os.chdir(DOCS_DIR)
    url = f"http://localhost:{port}"
    print(f"Serving portfolio at {url} (Press Ctrl+C to stop)")

    with http.server.HTTPServer(("", port), NoCacheHandler) as httpd:
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
