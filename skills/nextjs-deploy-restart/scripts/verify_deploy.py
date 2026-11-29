"""Read a Next.js document and check its same-origin static dependencies."""

import argparse
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from threading import Thread
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag, urljoin, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, file, code, message, headers, new_url):
        return None


class AssetPaths(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script" and attrs.get("src"):
            self.paths.append(attrs["src"])
        if tag == "link" and attrs.get("href"):
            self.paths.append(attrs["href"])


def origin(url):
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username or parts.password:
        raise ValueError("expected a credential-free HTTP(S) URL")
    port = parts.port if parts.port is not None else (443 if parts.scheme == "https" else 80)
    return parts.scheme, parts.hostname, port


def fetch(opener, url, length):
    try:
        with opener.open(Request(url), timeout=5) as response:
            return response.status, response.headers.get_content_type(), response.read(length)
    except HTTPError as error:
        with error:
            return error.code, "", b""
    except (URLError, TimeoutError):
        return None, "", b""


def verify(url):
    authority = origin(url)
    opener = build_opener(NoRedirect)
    cap = 2 * 1024 * 1024
    status, media, body = fetch(opener, url, cap + 1)
    if status != 200 or media != "text/html" or not body or len(body) > cap:
        return {"passed": False, "document_status": status, "reason": "unusable_document", "assets": []}
    parser = AssetPaths()
    parser.feed(body.decode("utf-8", errors="replace"))
    urls = {}
    for raw in parser.paths:
        resolved = urldefrag(urljoin(url, raw)).url
        if "/_next/static/" in urlsplit(resolved).path:
            urls[resolved] = None
    rows = []
    for asset in urls:
        if origin(asset) != authority:
            rows.append({"url": asset, "passed": False, "reason": "other_origin"})
            continue
        code, kind, sample = fetch(opener, asset, 256)
        seems_html = sample.lstrip().lower().startswith((b"<!doctype html", b"<html"))
        rows.append({"url": asset, "status": code,
                     "passed": code == 200 and bool(sample) and kind != "text/html" and not seems_html})
    return {"passed": bool(rows) and all(row["passed"] for row in rows), "document_status": status, "assets": rows}


def demo():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            samples = {
                "/": (200, "text/html", b'<script src="/_next/static/app.js"></script>'),
                "/broken": (200, "text/html", b'<link href="/_next/static/missing.css" rel="stylesheet">'),
                "/empty-page": (200, "text/html", b'<main>no assets</main>'),
                "/_next/static/app.js": (200, "text/javascript", b"export {};"),
            }
            code, media, body = samples.get(self.path, (404, "text/plain", b"missing"))
            self.send_response(code)
            self.send_header("Content-Type", media)
            self.end_headers()
            self.wfile.write(body)

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        url = f"http://127.0.0.1:{server.server_port}"
        try:
            results = {route: verify(url + route)["passed"] for route in ("/", "/broken", "/empty-page")}
        finally:
            server.shutdown()
            worker.join()
    assert results == {"/": True, "/broken": False, "/empty-page": False}, results
    print(json.dumps(results))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument("--demo", action="store_true")
    options.add_argument("url", nargs="?")
    args = parser.parse_args()
    if args.demo:
        demo()
        return 0
    try:
        result = verify(args.url)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return int(not result["passed"])


if __name__ == "__main__":
    raise SystemExit(main())
