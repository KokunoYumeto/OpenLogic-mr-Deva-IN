"""Synchronize generated review input surfaces from durable translation state."""
from pathlib import Path
import shutil

import os
state = Path(os.environ.get("OLP_MR_STATE", Path(__file__).resolve().parents[2] / "openlogic-mr-Deva-IN"))
repo = Path(__file__).resolve().parents[1]
(repo / "provenance").mkdir(parents=True, exist_ok=True)
shutil.copyfile(state / "SEGMENT_CANON_USE.jsonl", repo / "provenance" / "SEGMENT_CANON_USE.jsonl")
print((repo / "provenance" / "SEGMENT_CANON_USE.jsonl").stat().st_size)
