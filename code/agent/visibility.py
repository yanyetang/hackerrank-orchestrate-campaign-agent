"""What the agent is allowed to know on the decision date (`as_of`).

Dates are ISO strings (YYYY-MM-DD), so they compare correctly as text.
"""


def visible(reports: list[dict], as_of: str) -> list[dict]:
    """Rows published on or before as_of (reported_on <= as_of)."""
    raise NotImplementedError


def latest_visible(reports: list[dict], as_of: str) -> dict | None:
    """Of the visible rows for one delivery and metric, the most recently reported; None if none."""
    raise NotImplementedError


def outcome_value(report: dict | None, as_of: str) -> tuple[int | None, str]:
    """(count, "confirmed") | (None, "pending") if it settles after as_of | (None, "unavailable")."""
    raise NotImplementedError


def secondary_value(report: dict | None, as_of: str) -> tuple[float | None, str]:
    """Rate in percent rounded to 2 places, with the same statuses as outcome_value.

    A zero denominator is "unavailable".
    """
    raise NotImplementedError


def active_ad_limit(limits: list[dict], as_of: str) -> dict | None:
    """For one scope+ad: the limit already reported and already effective by as_of, latest effective_on wins."""
    raise NotImplementedError


def meets_limit(value: float | None, operator: str, limit: float) -> bool | None:
    """Check value against "<=" or ">=" limit; None when value is None."""
    raise NotImplementedError
