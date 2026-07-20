#!/usr/bin/env python3

import argparse
import mimetypes
import socket
import sys
import threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import quote

import qrcode


def main():
    parser = argparse.ArgumentParser(description="Serve a file to devices on the local network")
    parser.add_argument("file", type=Path, help="File to serve")
    parser.add_argument("-p", "--port", type=int, default=8088, help="Port to serve on (default: 8088)")
    parser.add_argument("-1", "--once", action="store_true", help="Quit after handling one request")
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"Error: {args.file} is not a file", file=sys.stderr)
        sys.exit(1)

    file_path = args.file.resolve()
    ip = get_local_ip()
    url = f"http://{ip}:{args.port}/{file_path.name}"

    print(f"Offering {file_path}\n")
    print(f"{file_path.name}")
    print(f"{url}\n")

    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_L, border=1)
    qr.add_data(url)
    qr.print_ascii(tty=sys.stdout.isatty())

    print(f"")

    handler = partial(SingleFileHandler, file_path, args.once)
    server = ThreadingHTTPServer(("0.0.0.0", args.port), handler)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()


class SingleFileHandler(SimpleHTTPRequestHandler):
    def __init__(self, file_path: Path, serve_once: bool, *args, **kwargs):
        self.file_path = file_path
        self.serve_once = serve_once
        super().__init__(*args, **kwargs)

    def do_GET(self):
        content_type = mimetypes.guess_type(self.file_path.name)[0] or "application/octet-stream"

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Disposition", f"attachment; filename*=UTF-8''{quote(self.file_path.name)}")
        self.send_header("Content-Length", str(self.file_path.stat().st_size))
        self.end_headers()

        try:
            with open(self.file_path, "rb") as f:
                while chunk := f.read(64 * 1024):
                    self.wfile.write(chunk)
            print(f"{self.requestline} completed")
        except Exception as e:
            print(f"{self.requestline} failed: {e}", file=sys.stderr)
        finally:
            if self.serve_once:
                threading.Thread(target=self.server.shutdown).start()

    def log_message(self, format, *args):
        print(f"{args[0]}")


def get_local_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    finally:
        s.close()


if __name__ == "__main__":
    main()
