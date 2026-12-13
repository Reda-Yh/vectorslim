"""Quickstart example for vectorslim."""

import json

from vectorslim.core import analyze_target

if __name__ == "__main__":
    report = analyze_target(".")
    print(json.dumps(report.to_dict(), indent=2))
