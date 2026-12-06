#!/usr/bin/env python3
"""Smoke test: headless Firefox in the image must report H.264 + AAC as playable (canPlayType and MSE)."""
import http.server, json, os, subprocess, sys, tempfile, threading

HERE = os.path.dirname(os.path.abspath(__file__))
result = {}
done = threading.Event()

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=HERE, **kw)
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        result.update(json.loads(body))
        self.send_response(204); self.end_headers(); done.set()
    def log_message(self, *a):
        pass

srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_address[1]}/smoke.html'
with tempfile.TemporaryDirectory() as prof:
    log = open(os.path.join(prof, 'firefox.log'), 'w+')
    env = dict(os.environ, HOME=prof, MOZ_HEADLESS='1')  # a bare `docker run` may leave HOME unset or unwritable
    ff = subprocess.Popen(['firefox', '--headless', '--no-remote', '--profile', prof, url],
                          stdout=log, stderr=subprocess.STDOUT, env=env)
    ok = done.wait(90)
    ff.kill(); ff.wait()
    if not ok:
        log.seek(0); print(log.read()[-4000:])
print(json.dumps(result, indent=1))
if not ok:
    sys.exit('FAIL: Firefox did not report back')
bad = [t for t, r in result.items() if r['canPlayType'] != 'probably' or not r['mse']]
if bad:
    sys.exit(f'FAIL: not playable: {bad}')
print('OK: H.264 and AAC playable')
