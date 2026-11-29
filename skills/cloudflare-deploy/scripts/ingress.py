import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z")


def build(routes):
    if not isinstance(routes, list) or not routes:
        raise ValueError("supply at least one route")
    rules = []
    seen = set()
    for route in routes:
        hostname = route["hostname"].lower()
        port = route["port"]
        if (len(hostname) > 253 or "." not in hostname or
                not all(LABEL.fullmatch(label) for label in hostname.split(".")) or hostname in seen):
            raise ValueError("hostnames must be unique fully qualified DNS names")
        if type(port) is not int or not 1 <= port <= 65535:
            raise ValueError("invalid loopback port")
        seen.add(hostname)
        rules.append({"hostname": hostname, "service": f"http://127.0.0.1:{port}"})
    return {"ingress": [*rules, {"service": "http_status:404"}]}


def match(fragment, url):
    host = urlsplit(url).hostname
    return next(rule["service"] for rule in fragment["ingress"] if "hostname" not in rule or rule["hostname"] == host)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Build a loopback Cloudflare Tunnel ingress fragment")
    p.add_argument("plan", nargs="?", type=Path)
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    try:
        if a.demo:
            fragment = build([{"hostname": "alpha.example.com", "port": 8000},
                              {"hostname": "beta.example.com", "port": 8001}])
            assert match(fragment, "https://alpha.example.com") == "http://127.0.0.1:8000"
            assert match(fragment, "https://beta.example.com") == "http://127.0.0.1:8001"
            assert match(fragment, "https://unknown.example.com") == "http_status:404"
        elif a.plan:
            fragment = build(json.loads(a.plan.read_text(encoding="utf-8")))
        else:
            p.error("supply a plan or --demo")
        print(json.dumps(fragment, indent=2))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        p.error(str(err))
