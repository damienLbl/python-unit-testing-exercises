"""Internal setting: grade.py reruns your tests against the reference code."""
import os
import sys
from pathlib import Path

if os.environ.get("USE_SOLUTIONS") == "1":
    sys.path.insert(0, str(Path(__file__).parent / "solutions"))
