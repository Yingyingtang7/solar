#!/usr/bin/env python3
"""Minimal static server for local preview (avoids os.getcwd in sandboxed spawn)."""
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5173

handler = partial(SimpleHTTPRequestHandler, directory=ROOT)
server = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
print(f"serving {ROOT} on http://127.0.0.1:{PORT}", flush=True)
server.serve_forever()
