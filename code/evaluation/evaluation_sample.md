# Evaluation

Run: `sample-haiku-v5` (37 requests). Each case is reviewed from evidence retrieval to the recommendation in two layers:

1. **Automated checks** (deterministic, from the trace): *Evidence*: brief, scopes and delivery metrics retrieved, A/B tests looked up when the case has them, a creative inspected when the question is about one, and every cited source actually returned by a tool at the cutoff. *Reasoning*: every metric in `decision_metrics` matches the tool-computed value for that ad and scope (and isn't called confirmed when the record is pending); analyzed comparisons use recorded test and arm IDs; proposed tests state what's held fixed and a decision rule. *Decision*: the plan checker (budget reconciles, eligible scopes and campaign ads only, scope caps and ad limits, secondary limit met for funded pairs, citations visible at `as_of`).
2. **LLM judge**: not run for this report.

**Overall verdict**: FAIL if the decision check fails; WEAK if any other automated check fails or the judge grades any area fail; otherwise PASS.

## Summary

- Overall: 37 pass, 0 weak, 0 fail.
- Automated check failures: evidence 0, reasoning 0, decision 0.

## Verdicts by case

### case_01: PASS

- Agent status: `ok`; steps: list_scopes → get_delivery_metrics → list_ab_tests → get_brief → get_video_segments → view_creative → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_13/scope_29 $110, ad_12/scope_110 $55; unallocated $15.0

### case_02: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_05/scope_54 $77, ad_04/scope_40 $77; unallocated $17

### case_03: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_06/scope_76 $73; unallocated $112.0

### case_04: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_16/scope_69 $81; unallocated $84.0

### case_05: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_21/scope_117 $87, ad_23/scope_88 $74; unallocated $21.0

### case_06: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_27/scope_02 $74, ad_27/scope_104 $86; unallocated $0

### case_07: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_31/scope_92 $65, ad_28/scope_48 $78; unallocated $57.0

### case_08: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_36/scope_119 $82; unallocated $49

### case_09: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_38/scope_118 $98, ad_40/scope_90 $66; unallocated $36.0

### case_10: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_41/scope_42 $103, ad_41/scope_36 $74; unallocated $0

### case_11: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_47/scope_17 $78, ad_48/scope_96 $66; unallocated $56.0

### case_12: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_53/scope_101 $75, ad_53/scope_46 $50; unallocated $0

### case_13: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: nothing funded; unallocated $200.0

### case_14: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_59/scope_57 $69, ad_60/scope_14 $88; unallocated $3.0

### case_15: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_63/scope_99 $70; unallocated $101

### case_16: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_69/scope_93 $30, ad_70/scope_121 $89, ad_70/scope_93 $45; unallocated $36

### case_17: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_73/scope_114 $69, ad_71/scope_63 $59; unallocated $0

### case_18: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_76/scope_12 $78, ad_75/scope_122 $68; unallocated $54.0

### case_19: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_82/scope_74 $81; unallocated $101

### case_20: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_87/scope_34 $94, ad_87/scope_09 $74; unallocated $23

### case_21: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_92/scope_68 $99, ad_94/scope_08 $55; unallocated $0

### case_22: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_99/scope_23 $78, ad_100/scope_109 $78; unallocated $44.0

### case_23: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_103/scope_59 $77; unallocated $60.0

### case_24: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_107/scope_38 $84, ad_108/scope_66 $93; unallocated $0

### case_25: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_113/scope_94 $65; unallocated $106.0

### case_26: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_120/scope_70 $25, ad_120/scope_113 $87, ad_117/scope_70 $50; unallocated $0

### case_27: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_124/scope_26 $84, ad_123/scope_07 $86; unallocated $27.0

### case_28: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_127/scope_81 $76, ad_128/scope_22 $78; unallocated $23.0

### case_29: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_132/scope_55 $96; unallocated $49.0

### case_30: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_135/scope_71 $71, ad_137/scope_27 $81; unallocated $36.0

### case_31: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_139/scope_82 $79, ad_139/scope_61 $72; unallocated $0

### case_32: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_102/scope_123 $40; unallocated $0

### case_33: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_85/scope_124 $50; unallocated $0

### case_34: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: nothing funded; unallocated $0

### case_35: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_76/scope_126 $50; unallocated $20

### case_636: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_139/scope_327 $90; unallocated $60

### case_637: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge not run
- **Reasoning**: checks pass. Judge not run
- **Decision**: checks pass. Judge not run
- Plan: ad_139/scope_328 $120; unallocated $30
