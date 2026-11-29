# Rehearse the next policy change

The synthetic HTTP service exposes `/status`, `/search`, `/` and a 404. The first two share a JSON wire-format contract. The baseline encodes JSON separately in `status_api.py` and `search_api.py`. The candidate moves that policy to `response_policy.py`.

Run `python -B scripts/rehearsal.py` from the skill directory. It checks status, media type, content length and body for each of the four routes. With the refactor verified, it rehearses adding one trailing LF to JSON in two isolated copies. Two policy files change in the baseline. One policy file changes in the candidate. HTML and 404 responses remain byte-identical in both rehearsals. The server binds an ephemeral loopback port and temporary directories are cleaned up when the script exits.
