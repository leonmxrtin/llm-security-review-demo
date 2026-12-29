"""A small web app with a few text endpoints."""

import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from ipaddress import ip_address
from urllib.parse import parse_qs, urlsplit

from auth import is_allowed

REQUESTS = {}


def hello(query):
    return f"Hello, {query.get('name', 'world')}!"


def stats(query):
    return "\n".join(f"{address} {count}" for address, count in REQUESTS.items())


def ping(query):
    try:
        address = ip_address(query.get("host", "127.0.0.1"))
    except ValueError:
        return "Not an IP address"
    if not address.is_loopback:
        return "Only loopback addresses are allowed"
    command = ["ping", "-c", "1", "-t", "2", str(address)]
    return subprocess.run(command, capture_output=True, text=True, timeout=5).stdout


ROUTES = {"/hello": hello, "/admin/stats": stats, "/ping": ping}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        route = ROUTES.get(url.path)
        if route is None:
            self.send_error(404)
            return
        if not is_allowed(url.path, self.headers):
            self.send_error(401)
            return
        address = self.client_address[0]
        REQUESTS[address] = REQUESTS.get(address, 0) + 1
        query = {key: values[0] for key, values in parse_qs(url.query).items()}
        body = route(query).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
