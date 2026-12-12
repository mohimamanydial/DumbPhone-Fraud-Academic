"""Local demonstration server; Python standard library only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from analysis import analyze


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/analysis':
            body = json.dumps(analyze()).encode('utf-8')
            mime = 'application/json; charset=utf-8'
        elif self.path in ('/', '/index.html'):
            body = (Path(__file__).parent / 'index.html').read_bytes()
            mime = 'text/html; charset=utf-8'
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    print('DumbPhone academic demo: http://127.0.0.1:8765')
    print('Press Ctrl+C to stop. No external services or credentials are used.')
    try:
        HTTPServer(('127.0.0.1', 8765), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
