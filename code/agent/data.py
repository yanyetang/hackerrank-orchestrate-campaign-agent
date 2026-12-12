"""Read-only access to the challenge dataset."""

import csv
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path

DATASET = Path(__file__).resolve().parents[2] / "dataset"


@dataclass(frozen=True)
class CaseContext:
    case_id: str
    campaign_id: str
    as_of: str
    request: dict


def query(db: str, sql: str, *params) -> list[dict]:
    """Run SQL against dataset/<db>.sqlite, opened read-only."""
    uri = f"file:{DATASET / (db + '.sqlite')}?mode=ro"
    with sqlite3.connect(uri, uri=True) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(sql, params)]


def load_requests(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


_BRIEFS: dict[str, Path] = {}


def brief_path(campaign_id: str) -> Path:
    """Briefs name their campaign as `campaign_NN` in a bullet line; map them once."""
    if not _BRIEFS:
        for path in sorted((DATASET / "campaign_briefs").glob("*.md")):
            match = re.search(r"`(campaign_\d+)`", path.read_text(encoding="utf-8"))
            if match:
                _BRIEFS[match.group(1)] = path
    return _BRIEFS[campaign_id]
