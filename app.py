from http.server import BaseHTTPRequestHandler, HTTPServer

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Welcome to DevOps Project!")

server = HTTPServer(("0.0.0.0", 8080), MyHandler)

print("Application running on port 8080")

server.serve_forever()