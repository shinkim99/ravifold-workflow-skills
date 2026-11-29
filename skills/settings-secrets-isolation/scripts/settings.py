"""Validate public settings and construct a separate redacted credential."""

import argparse
from dataclasses import dataclass, field
import json
import ssl


@dataclass(frozen=True)
class Settings:
    timeout_seconds: int
    ca_bundle: str | None = None

    def tls_context(self):
        context = ssl.create_default_context()
        if self.ca_bundle:
            context.load_verify_locations(cafile=self.ca_bundle)
        return context


@dataclass(frozen=True)
class Credential:
    token: str = field(repr=False)


def load(environment):
    seconds = int(environment.get("APP_TIMEOUT_SECONDS", "15"))
    if not 1 <= seconds <= 300:
        raise ValueError("APP_TIMEOUT_SECONDS must be between 1 and 300")
    token = environment.get("APP_ACCESS_TOKEN", "").strip()
    if not token:
        raise ValueError("APP_ACCESS_TOKEN is required")
    return Settings(seconds, environment.get("APP_CA_BUNDLE") or None), Credential(token)


def diagnostics(settings, credential):
    return {"timeout_seconds": settings.timeout_seconds, "has_custom_ca": settings.ca_bundle is not None,
            "has_credential": bool(credential.token)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", required=True)
    parser.parse_args()
    sample = "synthetic-value"
    settings, credential = load({"APP_ACCESS_TOKEN": sample, "APP_TIMEOUT_SECONDS": "30"})
    output = json.dumps(diagnostics(settings, credential))
    context = settings.tls_context()
    assert context.check_hostname and context.verify_mode == ssl.CERT_REQUIRED
    assert sample not in repr(credential) and sample not in output
    print(output)
