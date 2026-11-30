# /// script
# requires-python = ">=3.11"
# dependencies = ["jsonschema[format]>=4.23,<5", "referencing>=0.35"]
# ///
"""Check a producer's rated charges with the umbrella catalogue validator."""
import runpy
import sys
from pathlib import Path

checker = Path(__file__).resolve().parents[1] / "check.py"
paths = sys.argv[1:] or [str(checker.parent / "profiles/rated-charge@1.example.json")]
sys.argv = [str(checker), "rated-charge@1", *paths]
runpy.run_path(str(checker), run_name="__main__")
