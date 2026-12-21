from http.server import BaseHTTPRequestHandler, HTTPServer


def get_response(path):
    if path == "/":
        return 200, "Welcome to DevOps Project!"

    if path == "/health":
        return 200, "healthy"

    return 404, "Not Found"


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        status, message = get_response(self.path)

        self.send_response(status)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(message.encode())


if __name__ == "__main__":

    server = HTTPServer(("0.0.0.0", 8080), MyHandler)

    print("Application running on port 8080")

    server.serve_forever()