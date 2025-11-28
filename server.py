from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
import os

PORT = 8080
DATA_FILE = "logins.txt"

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        try:
            with open(self.path.lstrip('/'), 'rb') as f:
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(f.read())
        except FileNotFoundError:
            self.send_error(404, 'File Not Found')

    def do_POST(self):
        if self.path == '/save_login':
            length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(length)
            data = urllib.parse.parse_qs(post_data.decode())

            phone = data.get('phone', [''])[0]
            pin = data.get('pin', [''])[0]

            # store locally
            with open(DATA_FILE, 'a', encoding='utf-8') as f:
                f.write(f"Phone: {phone}, PIN: {pin}\n")

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")

server = HTTPServer(('0.0.0.0', PORT), MyHandler)
print(f"Server running at http://localhost:{PORT}")
server.serve_forever()
