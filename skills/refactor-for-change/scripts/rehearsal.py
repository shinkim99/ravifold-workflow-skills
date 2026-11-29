"""Rehearse the same policy change before and after a behavior-preserving refactor."""

import http.client
import importlib.util
import json
from pathlib import Path
import tempfile
from threading import Thread


STATUS = '''import json

def render():
    return json.dumps({"ready": True}).encode("utf-8")
'''
SEARCH = '''import json

def render():
    return json.dumps({"hits": ["sample"]}).encode("utf-8")
'''
HTTP = '''from http.server import BaseHTTPRequestHandler
import status_api
import search_api

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        responses = {
            "/status": (200, "application/json", status_api.render()),
            "/search": (200, "application/json", search_api.render()),
            "/": (200, "text/html", b"<main>sample</main>"),
        }
        code, media, body = responses.get(self.path, (404, "text/plain", b"missing"))
        self.send_response(code)
        self.send_header("Content-Type", media)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
'''


def observe(folder, sources):
    from http.server import ThreadingHTTPServer
    import sys

    folder.mkdir()
    for name, code in sources.items():
        (folder / name).write_text(code, encoding="utf-8")
    sys.path.insert(0, str(folder))
    try:
        spec = importlib.util.spec_from_file_location("demo_entry", folder / "entry.py")
        entry = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(entry)
        with ThreadingHTTPServer(("127.0.0.1", 0), entry.Handler) as server:
            worker = Thread(target=server.serve_forever, daemon=True)
            worker.start()
            try:
                results = {}
                for path in ("/status", "/search", "/", "/missing"):
                    client = http.client.HTTPConnection(*server.server_address, timeout=3)
                    try:
                        client.request("GET", path)
                        response = client.getresponse()
                        results[path] = (response.status, response.getheader("Content-Type"),
                                         int(response.getheader("Content-Length")), response.read())
                    finally:
                        client.close()
                return results
            finally:
                server.shutdown()
                worker.join()
    finally:
        sys.path.pop(0)
        for module in ("status_api", "search_api", "response_policy"):
            sys.modules.pop(module, None)


def changed(left, right):
    return [name for name in left if left[name] != right[name]]


def main():
    baseline = {"entry.py": HTTP, "status_api.py": STATUS, "search_api.py": SEARCH}
    candidate = {"entry.py": HTTP,
                 "status_api.py": 'from response_policy import encode\n\ndef render():\n    return encode({"ready": True})\n',
                 "search_api.py": 'from response_policy import encode\n\ndef render():\n    return encode({"hits": ["sample"]})\n',
                 "response_policy.py": 'import json\n\ndef encode(payload):\n    return json.dumps(payload).encode("utf-8")\n'}
    old_rehearsal = baseline | {name: baseline[name].replace('.encode("utf-8")', '.encode("utf-8") + b"\\n"')
                                for name in ("status_api.py", "search_api.py")}
    new_rehearsal = candidate | {"response_policy.py": candidate["response_policy.py"].replace(
        '.encode("utf-8")', '.encode("utf-8") + b"\\n"')}
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        before = observe(root / "before", baseline)
        after = observe(root / "after", candidate)
        assert before == after
        old_change = observe(root / "old-rehearsal", old_rehearsal)
        new_change = observe(root / "new-rehearsal", new_rehearsal)
        assert old_change == new_change
        for path, original in before.items():
            actual = new_change[path]
            if original[1] == "application/json":
                assert actual == (*original[:2], original[2] + 1, original[3] + b"\n")
            else:
                assert actual == original
    print(json.dumps({"behavior_preserved": len(before), "rehearsal_agreement": len(new_change),
                      "before_files": changed(baseline, old_rehearsal),
                      "after_files": changed(candidate, new_rehearsal)}))


if __name__ == "__main__":
    main()
