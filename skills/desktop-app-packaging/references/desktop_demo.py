import argparse
import json
from statistics import mean


parser = argparse.ArgumentParser(description="Summarize sample temperatures")
parser.add_argument("--temperature", action="append", type=float, required=True)
args = parser.parse_args()
print(json.dumps({"count": len(args.temperature), "mean": mean(args.temperature)}))
