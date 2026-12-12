"""Expected values come from case_01's worked answer and real dataset rows."""

from agent.data import query
from agent.visibility import (
    active_ad_limit,
    latest_visible,
    meets_limit,
    outcome_value,
    secondary_value,
    visible,
)

AS_OF = "2026-06-05"  # case_01 decision date


def seattle_text_secondary():
    return query("secondary_reports", "select * from secondary_reports where delivery_id='delivery_04'")


def secondary(report_id):
    return query("secondary_reports", "select * from secondary_reports where report_id=?", report_id)[0]


def test_report_after_cutoff_is_invisible():
    assert [r["report_id"] for r in visible(seattle_text_secondary(), AS_OF)] == ["secondary-report_04"]


def test_latest_visible_is_pending_seattle_text():
    r = latest_visible(seattle_text_secondary(), AS_OF)
    assert r["report_id"] == "secondary-report_04"
    assert secondary_value(r, AS_OF) == (None, "pending")


def test_latest_visible_after_settlement():
    later = "2026-06-08"
    r = latest_visible(seattle_text_secondary(), later)
    assert r["report_id"] == "secondary-report_05"
    assert secondary_value(r, later) == (0.0, "confirmed")


def test_latest_visible_none_when_nothing_published():
    assert latest_visible(seattle_text_secondary(), "2026-06-01") is None


def test_boston_video_uninstall_rate():
    assert secondary_value(secondary("secondary-report_01"), AS_OF) == (12.0, "confirmed")


def test_rate_rounds_to_two_places():
    assert secondary_value(secondary("secondary-report_03"), AS_OF) == (3.33, "confirmed")


def test_pending_outcome_then_settled():
    rows = query(
        "outcome_reports",
        "select * from outcome_reports where delivery_id='delivery_820' "
        "and event='retained_eligible_fold8_switcher_order'",
    )
    assert outcome_value(latest_visible(rows, "2026-03-22"), "2026-03-22") == (None, "pending")
    assert outcome_value(latest_visible(rows, "2026-03-24"), "2026-03-24") == (20, "confirmed")


def test_settle_date_passed_without_new_report_is_unavailable():
    rows = query(
        "outcome_reports",
        "select * from outcome_reports where delivery_id='delivery_820' "
        "and event='retained_eligible_fold8_switcher_order'",
    )
    # Settles 2026-03-23, but the settled count is only published 2026-03-24.
    assert outcome_value(latest_visible(rows, "2026-03-23"), "2026-03-23") == (None, "unavailable")


def test_missing_report_is_unavailable():
    assert outcome_value(None, AS_OF) == (None, "unavailable")
    assert secondary_value(None, AS_OF) == (None, "unavailable")


def test_zero_denominator_is_unavailable():
    r = {"numerator": 0, "denominator": 0, "settles_on": None, "reported_on": "2026-06-01"}
    assert secondary_value(r, AS_OF) == (None, "unavailable")


def test_measured_zero_outcome_is_confirmed_zero():
    r = {"count": 0, "settles_on": None, "reported_on": "2026-06-01"}
    assert outcome_value(r, AS_OF) == (0, "confirmed")


def test_boston_text_limit_active_on_cutoff_day():
    rows = query("ad_limits", "select * from ad_limits where scope_id='scope_110' and ad_id='ad_12'")
    assert active_ad_limit(rows, "2026-06-05")["max_spend_usd"] == 55.0
    assert active_ad_limit(rows, "2026-06-04") is None


def test_announced_future_limit_not_active_yet():
    rows = query("ad_limits", "select * from ad_limits where scope_id='scope_1006' and ad_id='ad_117'")
    assert active_ad_limit(rows, "2026-07-16")["limit_id"] == "ad-limit_419"
    assert active_ad_limit(rows, "2026-07-19")["limit_id"] == "ad-limit_420"


def test_meets_limit():
    assert meets_limit(12.0, "<=", 10) is False
    assert meets_limit(10.0, "<=", 10) is True
    assert meets_limit(4.0, "<=", 10) is True
    assert meets_limit(90.0, ">=", 88) is True
    assert meets_limit(80.0, ">=", 88) is False
    assert meets_limit(None, "<=", 10) is None
