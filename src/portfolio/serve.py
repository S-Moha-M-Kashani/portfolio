"""A development server that rebuilds on every reload.

The rebuild runs in a **subprocess**, not in this process. That is deliberate:
the content lives in Python modules, and a long-running server that imported
them once would keep serving the version it imported at start-up — edit
`content/projects.py`, reload, see nothing, and lose ten minutes wondering why.
A fresh interpreter per rebuild costs a few hundred milliseconds and cannot go
stale.
"""
from __future__ import annotations

import http.server
import subprocess
import sys
from pathlib import Path

from .build import build


def rebuild(out_dir: Path) -> tuple[bool, str]:
    """Run `portfolio build` in a new interpreter. Returns (ok, output)."""
    finished = subprocess.run(
        [sys.executable, '-m', 'portfolio', 'build', '--out', str(out_dir)],
        capture_output=True, text=True)
    return finished.returncode == 0, (finished.stdout + finished.stderr).strip()


def serve(out_dir: Path, port: int = 8000, host: str = '127.0.0.1',
          auto_rebuild: bool = True) -> None:
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(out_dir), **kwargs)

        def do_GET(self):  # noqa: N802 — the stdlib spells it this way
            if auto_rebuild and self.path.split('?')[0] in ('/', '/index.html'):
                ok, output = rebuild(out_dir)
                print(f'  rebuild: {output}')
                if not ok:
                    self.send_response(500)
                    self.send_header('Content-Type', 'text/plain; charset=utf-8')
                    self.end_headers()
                    self.wfile.write(output.encode('utf-8'))
                    return
            super().do_GET()

        def end_headers(self):
            # A development server that lets the browser cache is a development
            # server that shows yesterday's page.
            self.send_header('Cache-Control', 'no-store')
            super().end_headers()

        def log_message(self, fmt, *args):
            print(f'  {self.address_string()} {fmt % args}')

    build(out_dir)
    try:
        server = http.server.ThreadingHTTPServer((host, port), Handler)
    except OSError as error:
        # Something else already owns the port. Say so in one line rather than
        # in a traceback the reader has to decode.
        raise SystemExit(
            f'port {port} on {host} is already in use ({error.strerror}). '
            f'Pick another: portfolio serve --port {port + 1}') from None
    print(f'serving {out_dir} on http://{host}:{port} — ctrl-c to stop')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nstopped')
    finally:
        server.server_close()


__all__ = ['rebuild', 'serve']
