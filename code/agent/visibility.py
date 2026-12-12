"""What the agent is allowed to know on the decision date (`as_of`).

Dates are ISO strings (YYYY-MM-DD), so they compare correctly as text.
"""


def visible(reports: list[dict], as_of: str) -> list[dict]:
    """Rows published on or before as_of (reported_on <= as_of)."""
    return [r for r in reports if r["reported_on"] <= as_of]


def latest_visible(reports: list[dict], as_of: str) -> dict | None:
    """Of the visible rows for one delivery and metric, the most recently reported; None if none."""
    rows = visible(reports, as_of)
    return max(rows, key=lambda r: r["reported_on"]) if rows else None


def outcome_value(report: dict | None, as_of: str) -> tuple[int | None, str]:
    """(count, "confirmed") | (None, "pending") if it settles after as_of | (None, "unavailable")."""
    if report is None:
        return None, "unavailable"
    if report["count"] is not None:
        return report["count"], "confirmed"
    if report["settles_on"] and report["settles_on"] > as_of:
        return None, "pending"
    return None, "unavailable"


def secondary_value(report: dict | None, as_of: str) -> tuple[float | None, str]:
    """Rate in percent rounded to 2 places, with the same statuses as outcome_value.

    A zero denominator is "unavailable".
    """
    if report is None:
        return None, "unavailable"
    num, den = report["numerator"], report["denominator"]
    if num is not None:
        if not den:
            return None, "unavailable"
        return round(num / den * 100, 2), "confirmed"
    if report["settles_on"] and report["settles_on"] > as_of:
        return None, "pending"
    return None, "unavailable"


def active_ad_limit(limits: list[dict], as_of: str) -> dict | None:
    """For one scope+ad: the limit already reported and already effective by as_of, latest effective_on wins."""
    active = [l for l in limits if l["reported_on"] <= as_of and l["effective_on"] <= as_of]
    return max(active, key=lambda l: l["effective_on"]) if active else None


def meets_limit(value: float | None, operator: str, limit: float) -> bool | None:
    """Check value against "<=" or ">=" limit; None when value is None."""
    if value is None:
        return None
    return value <= limit if operator == "<=" else value >= limit
