"""
Minecraft Web Server in Python
Serves the HTML5/WebGL voxel game and provides REST APIs for saving and loading worlds.
"""

import http.server
import socketserver
import json
import os
import sys
import webbrowser
import threading
import time

PORT = 8000
HOST = "127.0.0.1"
SAVE_FILE = "world_save.json"

class MinecraftHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Enable CORS and disable aggressive caching for game assets
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/load":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            if os.path.exists(SAVE_FILE):
                try:
                    with open(SAVE_FILE, "r", encoding="utf-8") as f:
                        data = f.read()
                    self.wfile.write(data.encode("utf-8"))
                except Exception as e:
                    self.wfile.write(json.dumps({"error": str(e), "exists": False}).encode("utf-8"))
            else:
                self.wfile.write(json.dumps({"exists": False}).encode("utf-8"))
            return

        # Default: serve index.html or static files
        if self.path == "/" or self.path == "":
            self.path = "/index.html"
            
        return super().do_GET()

    def do_POST(self):
        if self.path == "/api/save":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            try:
                payload = json.loads(post_data.decode("utf-8"))
                with open(SAVE_FILE, "w", encoding="utf-8") as f:
                    json.dump(payload, f, indent=2)
                response = {"status": "success", "message": "World saved successfully"}
                status_code = 200
            except Exception as e:
                response = {"status": "error", "message": str(e)}
                status_code = 500

            self.send_response(status_code)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode("utf-8"))
            return

        elif self.path == "/api/reset":
            if os.path.exists(SAVE_FILE):
                try:
                    os.remove(SAVE_FILE)
                except Exception:
                    pass
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "success", "message": "World reset"}).encode("utf-8"))
            return

        self.send_response(404)
        self.end_headers()

def open_browser():
    time.sleep(1.0)
    url = f"http://localhost:{PORT}"
    print(f"[*] Opening game in browser: {url}")
    webbrowser.open(url)

def run(auto_open=True):
    # Change working directory to directory of this script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer((HOST, PORT), MinecraftHandler) as httpd:
        print("=" * 60)
        print(f"  MINECRAFT (Python + HTML5 Voxel Engine)")
        print(f"  Server running at: http://localhost:{PORT}/")
        print("=" * 60)
        print("Press Ctrl+C to stop the server.")

        if auto_open:
            threading.Thread(target=open_browser, daemon=True).start()

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server...")
        finally:
            httpd.server_close()

if __name__ == "__main__":
    auto = "--no-browser" not in sys.argv
    run(auto_open=auto)
