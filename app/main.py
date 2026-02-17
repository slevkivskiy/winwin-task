import http.server
import socketserver
import json
import os
import sys

PORT = 5678

class JSONHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"Received request from {self.client_address[0]}")
        
        response_data = {
            "status": "ok",
            "service": "app",
            "env": os.environ.get("ENV_NAME", "local")
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        
        self.wfile.write(json.dumps(response_data).encode('utf-8'))

if __name__ == "__main__":
    with socketserver.TCPServer(("0.0.0.0", PORT), JSONHandler) as httpd:
        print(f"Serving at port {PORT}")
        httpd.serve_forever()