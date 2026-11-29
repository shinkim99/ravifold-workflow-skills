from wsgiref.util import setup_testing_defaults


def guard(app, verify_session, public_routes=()):
    public = frozenset(public_routes)

    def wrapped(environ, start_response):
        route = (environ["REQUEST_METHOD"], environ["PATH_INFO"])
        if route not in public:
            identity = verify_session(environ)
            if not isinstance(identity, str) or not identity:
                start_response("401 Unauthorized", [("Content-Type", "text/plain"), ("Cache-Control", "no-store")])
                return [b"Sign in required"]
            environ = environ.copy()
            environ["ravifold.verified_identity"] = identity
        return app(environ, start_response)

    return wrapped


def demo():
    def endpoint(environ, reply):
        reply("200 OK", [("Content-Type", "text/plain")])
        return [environ.get("ravifold.verified_identity", "public").encode()]

    adapter_marker = object()
    app = guard(endpoint, lambda env: "demo-user" if env.get("test.verified_marker") is adapter_marker else None,
                {("GET", "/health")})

    def request(path, method="GET", **fields):
        request_data = {"PATH_INFO": path, "REQUEST_METHOD": method, **fields}
        setup_testing_defaults(request_data)
        response = []
        body = b"".join(app(request_data, lambda status, headers: response.append(status)))
        return response[0], body

    assert request("/health") == ("200 OK", b"public")
    assert request("/health", "POST")[0].startswith("401")
    assert request("/actual")[0].startswith("401")
    assert request("/actual", HTTP_X_VERIFIED_IDENTITY="attacker")[0].startswith("401")
    assert request("/actual", **{"test.verified_marker": adapter_marker}) == ("200 OK", b"demo-user")
    print("Verified a public route, protected methods, denied forged identity, and accepted a trusted session")


if __name__ == "__main__":
    demo()
