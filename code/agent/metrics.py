"""Primary metric for each request objective, computed in code so the model never does the arithmetic."""


def primary_metric(objective, spend, outcomes, outcome_status, value_usd=None, incentive_usd=None) -> dict:
    """Primary metric for one delivery (or pooled arm).

    objective: cost_per_outcome | max_confirmed_outcomes | net_value (from the request row).
    net_value = outcomes * value - spend - outcomes * incentive; needs a value per outcome.
    """
    unit = "count" if objective == "max_confirmed_outcomes" else "USD"
    metric = {"name": objective, "value": None, "unit": unit, "status": outcome_status}
    if outcomes is None:
        return metric
    if objective == "max_confirmed_outcomes":
        metric["value"] = outcomes
    elif objective == "cost_per_outcome":
        if outcomes == 0:
            metric["status"] = "unavailable"
        else:
            metric["value"] = round(spend / outcomes, 2)
    elif objective == "net_value":
        if value_usd is None:
            metric["status"] = "unavailable"
        else:
            metric["value"] = round(outcomes * value_usd - spend - outcomes * (incentive_usd or 0), 2)
    return metric
