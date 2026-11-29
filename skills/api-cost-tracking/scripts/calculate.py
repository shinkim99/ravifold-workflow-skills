"""Evaluate supplied per-million token rates and observed usage with Decimal."""

import argparse
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path


def price(value):
    if not isinstance(value, str):
        raise ValueError("rates must be decimal strings")
    result = Decimal(value)
    if not result.is_finite() or result < 0:
        raise ValueError("rates must be finite and nonnegative")
    return result


def token_count(value):
    if type(value) is not int or value < 0:
        raise ValueError("token count must be a nonnegative integer")
    return value


def calculate(rates, usage):
    date.fromisoformat(rates["as_of"])
    currency = rates["currency"]
    if not isinstance(currency, str) or len(currency) != 3 or not currency.isascii() or not currency.isalpha():
        raise ValueError("currency must be a three-letter code")
    if not isinstance(usage, list):
        raise ValueError("usage must be an array")
    pricebook = {model: (price(rate["input"]), price(rate["output"])) for model, rate in rates["rates"].items()}
    providers, stages = defaultdict(Decimal), defaultdict(Decimal)
    missing = []
    for index, row in enumerate(usage, 1):
        provider, model, stage = row["provider"], row["model"], row["stage"]
        if any(not isinstance(value, str) or not value.strip() for value in (provider, model, stage)):
            raise ValueError("provider, model, and stage must contain text")
        incoming, outgoing = token_count(row["input_tokens"]), token_count(row["output_tokens"])
        key = f"{provider}/{model}"
        if key not in pricebook:
            missing.append({"row": index, "model": key})
            continue
        input_price, output_price = pricebook[key]
        cost = (incoming * input_price + outgoing * output_price) / 1_000_000
        providers[provider] += cost
        stages[stage] += cost
    return {"currency": currency.upper(), "as_of": rates["as_of"], "unpriced": missing,
            "priced_total": str(sum(providers.values(), Decimal())),
            "by_provider": {key: str(value) for key, value in providers.items()},
            "by_stage": {key: str(value) for key, value in stages.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rates", type=Path)
    parser.add_argument("usage", type=Path)
    args = parser.parse_args()
    try:
        result = calculate(json.loads(args.rates.read_text(encoding="utf-8")),
                           json.loads(args.usage.read_text(encoding="utf-8")))
    except (OSError, KeyError, ValueError, TypeError, AttributeError, InvalidOperation) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result))
    return int(bool(result["unpriced"]))


if __name__ == "__main__":
    raise SystemExit(main())
