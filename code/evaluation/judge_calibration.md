# Judge calibration on the official worked plans

37 worked plans from `dataset/sample_output.csv`, graded with the evidence our tools return for each case. A trustworthy judge should pass almost all of them.

Automated checks on the same plans: 37/37 pass all three areas (failures by area: none).

| Judge | Effort | Evidence pass | Reasoning pass | Decision pass | All three pass | No area fails | Cost (USD) |
|---|---|---|---|---|---|---|---|
| `claude-haiku-5-5` | high | 33/37 | 20/37 | 26/37 | 10/37 | 35/37 | 0.103 |
| `claude-sonnet-5-5` | low | 33/37 | 24/37 | 22/37 | 15/37 | 22/37 | 0.984 |
