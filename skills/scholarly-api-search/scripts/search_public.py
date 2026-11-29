"""Capture a bounded Crossref and Europe PMC query for replay comparison."""

import argparse
import json
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

from check_search_replay import normalize_doi


def crossref_rows(payload):
    message = payload["message"]
    for item in message.get("items", [message]):
        doi = item["DOI"]
        yield {"doi": doi, "source_id": doi, "source_url": f"https://api.crossref.org/works/{quote(doi, safe='')}"}


def europe_pmc_rows(payload):
    for item in payload["resultList"]["result"]:
        source = item["source"]
        identifier = item["id"]
        yield {"doi": item.get("doi"), "source_id": f"{source}:{identifier}",
               "source_url": f"https://europepmc.org/article/{quote(source, safe='')}/{quote(identifier, safe='')}"}


def collect(original, fallback, limit, opener=urlopen):
    crossref_endpoint = "https://api.crossref.org/works"
    crossref_params = {"query.bibliographic": original, "rows": limit}
    try:
        doi = normalize_doi(original)
    except ValueError:
        pass
    else:
        crossref_endpoint += "/" + quote(doi, safe="")
        crossref_params = {}
    requests = (
        ("Crossref", crossref_endpoint, crossref_params, original, crossref_rows),
        ("Europe PMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
         {"query": fallback, "format": "json", "pageSize": limit}, fallback, europe_pmc_rows),
    )
    attempts = []
    for index, (provider, endpoint, params, query, parse) in enumerate(requests):
        url = f"{endpoint}?{urlencode(params)}" if params else endpoint
        request = Request(url, headers={"Accept": "application/json", "User-Agent": "Ravifold Scholarly Replay/0.1"})
        with opener(request, timeout=20) as response:
            records = list(parse(json.load(response)))
        attempts.append({"attempt": "initial" if index == 0 else "fallback", "provider": provider,
                         "source_url": url, "original_query": original, "executed_query": query, "results": records})
    return {"schema": "scholarly-search-replay/1", "attempts": attempts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("fallback", nargs="?")
    parser.add_argument("--limit", type=int, choices=range(1, 21), default=5)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        if not args.query.strip() or (args.fallback is not None and not args.fallback.strip()):
            raise ValueError("queries must contain text")
        if args.output.exists():
            raise FileExistsError(args.output)
        data = collect(args.query, args.fallback or args.query, args.limit)
        with args.output.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Search capture failed: {error}\n")


if __name__ == "__main__":
    main()
