"""Serve Drive Lakewood locally so the saved page can load its map files."""

import http.server
import os
import socket
import socketserver
import sys
import webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8000
LAN_PORT = 8001
PAGE = "/Drive%20Lakewood.html"


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".download": "application/javascript",
        ".json": "application/json",
        ".webp": "image/webp",
        ".hdr": "application/octet-stream",
        ".jpg": "image/jpeg",
        ".png": "image/png",
        ".css": "text/css",
    }

    def guess_type(self, path):
        if path.endswith("css2"):
            return "text/css"
        return super().guess_type(path)

    def end_headers(self):
        # Phones otherwise keep an old HTML/JS mix for the IP address.
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def do_GET(self):
        for key in ("If-Modified-Since", "If-None-Match"):
            try:
                del self.headers[key]
            except KeyError:
                pass
        return super().do_GET()

    def do_HEAD(self):
        for key in ("If-Modified-Since", "If-None-Match"):
            try:
                del self.headers[key]
            except KeyError:
                pass
        return super().do_HEAD()


def lan_ip():
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]
        sock.close()
        return ip
    except OSError:
        return None


def page_url(host, port):
    return f"http://{host}:{port}{PAGE}"


def main():
    lan = "--lan" in sys.argv
    host = "0.0.0.0" if lan else "127.0.0.1"
    port = LAN_PORT if lan else PORT
    local_url = page_url("127.0.0.1", port)

    os.chdir(ROOT)
    socketserver.ThreadingTCPServer.allow_reuse_address = False
    try:
        httpd = socketserver.ThreadingTCPServer((host, port), Handler)
    except OSError as err:
        print(f"Could not start the server on port {port}: {err}", flush=True)
        print("Close the other program using that port, then run this script again.", flush=True)
        sys.exit(1)

    print(f"Drive Lakewood is running at {local_url}", flush=True)
    if lan:
        ip = lan_ip()
        if ip:
            print(f"On this network: {page_url(ip, port)}", flush=True)
        else:
            print("Could not detect this computer's network IP.", flush=True)
        print("Other devices on the same Wi-Fi or LAN can open that address.", flush=True)
    print("Leave this window open while you play. Press Ctrl+C to stop.", flush=True)
    if "--no-browser" not in sys.argv:
        webbrowser.open(local_url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.", flush=True)
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
