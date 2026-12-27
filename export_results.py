"""Runs the tests and writes their results to public/results.json."""
import json
import shutil
import sys

from datetime import datetime, timezone
from grade import HERE, run_tests


def main():
    results = run_tests(HERE / "tests", use_solutions=False)

    #if results is None, the tests could not be loaded: return 1
    if results is None:
        return 1

    #build the report
    report = {"success":sum(results.values()),
              "failed":len(results) - sum(results.values()),
              "total":len(results),
              "test": results,
              "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds")
              }

    #create the public folder, then write report in public/results.json
    folder = HERE / "public"
    folder.mkdir(exist_ok=True)
    (folder / "results.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    #add the web page that displays results.json
    shutil.copy(HERE / "site" / "index.html", folder)

    return 0


if __name__ == "__main__":
    sys.exit(main())