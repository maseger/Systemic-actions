"""Liten lokal server för provskripten: rena adresser som på Vercel (/nackasparet, /nackasparet/spela).
Direction, Ideas, text and design by MS, editing and generation by AI."""
import functools, http.server, pathlib, threading
ROT = pathlib.Path(__file__).resolve().parent.parent
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def translate_path(self, path):
        f = pathlib.Path(super().translate_path(path.split('?')[0].rstrip('/') or '/'))
        if f.is_dir() and (f / 'index.html').exists(): return str(f / 'index.html')
        if not f.exists() and f.with_suffix('.html').exists(): return str(f.with_suffix('.html'))
        return str(f)
def starta():
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(ROT))); threading.Thread(target=s.serve_forever, daemon=True).start(); return 'http://127.0.0.1:%d' % s.server_address[1]
