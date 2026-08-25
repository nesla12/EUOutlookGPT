"""Central path resolution. Everything is relative to the project root so the
pipeline runs identically from any working directory."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "research" / "raw"
NORMALIZED = ROOT / "research" / "normalized"
SOURCES = ROOT / "research" / "sources"
REPORTS = ROOT / "research" / "reports"
OUTPUTS = ROOT / "outputs"

for _p in (NORMALIZED, REPORTS, OUTPUTS):
    _p.mkdir(parents=True, exist_ok=True)
