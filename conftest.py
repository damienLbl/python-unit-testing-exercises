"""Internal setting: corriger.py reruns your tests against the corrected code."""
import os
import sys
from pathlib import Path

if os.environ.get("EXERCICES_CORRIGES") == "1":
    sys.path.insert(0, str(Path(__file__).parent / "solutions"))
