from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Hello from Docker! My first Python application is running successfully.")

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()