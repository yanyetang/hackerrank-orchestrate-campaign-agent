# Evaluation

Run: `sample-haiku-v4` (37 requests). Each case is reviewed from evidence retrieval to the recommendation in two layers:

1. **Automated checks** (deterministic, from the trace): *Evidence*: brief, scopes and delivery metrics retrieved, A/B tests looked up when the case has them, a creative inspected when the question is about one, and every cited source actually returned by a tool at the cutoff. *Reasoning*: every metric in `decision_metrics` matches the tool-computed value for that ad and scope (and isn't called confirmed when the record is pending); analyzed comparisons use recorded test and arm IDs; proposed tests state what's held fixed and a decision rule. *Decision*: the plan checker (budget reconciles, eligible scopes and campaign ads only, scope caps and ad limits, secondary limit met for funded pairs, citations visible at `as_of`).
2. **LLM judge** (`claude-haiku-5-5`): reads the request, retrieved evidence, check notes and plan, and grades the same three areas pass / weak / fail with a reason.

**Overall verdict**: FAIL if the decision check fails; WEAK if any other automated check fails or the judge grades any area weak or fail; otherwise PASS.

## Summary

- Overall: 4 pass, 32 weak, 1 fail.
- Automated check failures: evidence 0, reasoning 0, decision 1.
- Judge grades: evidence {'pass': 25, 'weak': 12}; reasoning {'weak': 24, 'fail': 7, 'pass': 6}; decision {'fail': 10, 'weak': 16, 'pass': 11}.

## Verdicts by case

### case_01: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the brief, scopes, ad limit, delivery metrics, completed ab-test_01, video segments and the ad_13 creative, and cited specific IDs such as outcome-report_02, secondary-report_01, outcome-report_08 and secondary-report_04.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_13 Boston $6 with 12% uninstalls fails, ad_12 Boston $9 with 4% passes, Seattle ad_12 $10 pending uninstall), but the opening-shot claim that the phone frame is the strongest-retaining moment is not isolated by any test, and the 00:03-00:04 retention figure is a one-second segment mixed with CTA clicks, so the creative recommendation overreaches.
- **Decision**: checks pass. Judge fail: The plan allocates $110 to Seattle ad_13 (video) which is a 10-second video whose Seattle uninstall rate passed, but it also allocates $55 to Boston ad_12 capped correctly; however, it leaves $15 unallocated when the Boston scope cap is $70 and ad_12 cap is $55 with no other qualifying pair, and the proposed test's uninstall rule and 'both arms settle' timing ignore the June 7 deadline and do not state a test budget, cost or start timing as the request required.
- Plan: ad_13/scope_29 $110, ad_12/scope_110 $55; unallocated $15.0

### case_02: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics and cited the source delivery_20/scope_35 (30 confirmed requests, 18.92% rejection) plus the NYC and Chicago 18+ eligible scopes with report IDs.
- **Reasoning**: checks pass. Judge weak: Metrics match the records (e.g., ad_05 NYC $2.74 and 5%, ad_04 Chicago $3.95 and 5%), but the plan's own rationale says ad_04 is funded in scope_40 with cost-per-request as the sole basis and no test is proposed; the 'pending settles Jan 18' claim is correct but the plan does not evaluate whether a delay before the Jan 20 deadline changes allocation.
- **Decision**: checks pass. Judge weak: The plan correctly excludes ineligible scope_35 and rejection-failing ads and stays within $154 of $171 with per-scope caps of $77, but it leaves $17 unallocated without explaining why, and it funds ad_04 in Chicago scope_40 at $3.95 while the cheaper eligible Chicago option ad_01 (scope_40, $4.77) is excluded only by 'scope full', so the ranking logic is not fully justified.
- Plan: ad_05/scope_54 $77, ad_04/scope_40 $77; unallocated $17.0

### case_03: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, and delivery metrics and cited outcome-report_72 and secondary-report_39/40, but it never called list_ab_tests and cites outcome-report_70 for ad_08 without the matching 'top eligible Chicago volume' basis being shown; evidence_refs were initially rejected and the final refs are thin on the Chicago delivery records behind the 'most eligible fulfilled units' claim.
- **Reasoning**: checks pass. Judge fail: The Chicago top-volume identification is wrong: among scope_76 deliveries ad_08 has 19 units, but the question asks for the creative with most eligible fulfilled units, and the agent's 'max tolerable late at 6% of 23 is 1' is arithmetically inconsistent with its own claim that 1 late of 23 is 4.35%, so the cohort-tolerance answer (floor(0.06*23)=1 late) is correct but the plan never states the largest tolerable count under the limit for the correct creative; also the rationale claims ad_06 is 'funded' without any test isolating it.
- **Decision**: checks pass. Judge fail: The plan allocates $73 to ad_06 on scope_76 yet the question asked to book the slot and account for the Twin Cities balance, and the plan leaves $112 unallocated while Twin Cities scope_115 is $0 cap but scope_115 is marked eligible with max_spend 0, so the Twin Cities balance is correctly zero; however the plan's allocations and decision_metrics omit the required net-unit count deduction and it does not state the largest tolerable late-order number for the top Chicago creative as the question requires.
- Plan: ad_06/scope_76 $73; unallocated $112

### case_04: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and all 24 delivery records for campaign_03, and its evidence_refs cite specific report IDs such as outcome-report_92, secondary-report_51, and outcome-report_94 for the ads it compares.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_16 in scope_69 is $67/17 = $3.94 with 1/30 = 3.33% uninstalls, ad_15 is $76/13 = $5.85 with its uninstall rate pending, and ad_14 has 18.42% uninstalls, which fails the limit. The claim that pending ad_15 would not beat ad_16 on cost per fulfilled order is supported by $5.85 versus $3.94.
- **Decision**: checks pass. Judge pass: The plan allocates $81 to eligible scope_69, which matches its max_spend_usd, leaves $84 unallocated, and excludes ineligible scope_32 and the zero-cap Boston scope_103. It picks ad_16 as the lowest-cost ad that meets the 14% uninstall limit, which answers the question.
- Plan: ad_16/scope_69 $81; unallocated $84.0

### case_05: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the brief, the eligible and ineligible scopes, and the delivery records for all four scopes, and cites the outcome and secondary report IDs (outcome-report_152, secondary-report_84, outcome-report_132, secondary-report_73) for the two selected placements.
- **Reasoning**: checks pass. Judge weak: The confirmed metrics match the records (ad_21/scope_117 is 22 claims on $53, about 41.5 per $100; ad_23/scope_88 is 22 on $77, about 28.6 per $100), but the rationale says the pending rejection reports 'cannot change the ranking', which is false for ad_19/scope_117 (19 claims on $57, about 33.3 per $100, rejection pending in secondary-report_85) because it would outrank ad_23/scope_88 if it passes the 11% limit.
- **Decision**: checks pass. Judge pass: The plan books ad_21 in scope_117 first and ad_23 in scope_88 second, stays within the $87 and $74 eligible caps and the $182 budget, excludes the ineligible cy-GB scopes scope_33 and scope_67, and leaves the $21 remainder unallocated as the request asked.
- Plan: ad_21/scope_117 $87, ad_23/scope_88 $74; unallocated $21.0

### case_06: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes and delivery metrics, but the evidence_refs submitted were a bare string-like object citing only case_06 with no delivery_id or report_id, so the ad_27 US and Canada figures (report IDs outcome-report_172/188, secondary-report_95/104) are not cited.
- **Reasoning**: checks pass. Judge fail: The rationale says combined cost was $105 for 37 confirmed downloads, but ad_27 US (delivery_86: $51, 18 downloads) plus Canada (delivery_94: $54, 19 downloads) is $105 for 37, which is correct, yet the 'two approved deliveries' were actually the same ad_27 across two markets while the rationale claims ad_27 is the only ad meeting 7% in both markets, which ignores that ad_27 US uses 19 denominator and the pending/ineligible checks; it also fails to explain why the $1.30 form-submission figure is comparable, and the plan's $2.83/$2.84 values do not reflect a unique-cohort computation across the combined markets.
- **Decision**: checks pass. Judge fail: The plan allocates $74 to scope_02 and $86 to scope_104, but the question asks to split using each market's own cap, and the Canada cap is $95 so $86 is valid; however the plan omits the requested single combined cost-per-download figure as a decision output and leaves no test proposal, and the US allocation exhausts its $74 cap with ad_27 while ad_27 is not the only qualifying ad in scope_104 with a passing secondary, so the choice is weakly justified.
- Plan: ad_27/scope_02 $74, ad_27/scope_104 $86; unallocated $0

### case_07: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes and delivery metrics, but its submitted evidence_refs were rejected twice for format and the final refs only cite scope limits and case_07 without any delivery or outcome report IDs (e.g., outcome-report_226 or secondary-report_112) supporting the 13+13 household counts or the failure rates.
- **Reasoning**: checks pass. Judge fail: The rationale says combined failure rate is 7.14% (2 of 28 cohorts), but the records for ad_31/scope_92 (delivery_102) show 1 of 14 and ad_28/scope_48 (delivery_110) show 1 of 14, so combined is 2 of 28 only by pooling, which is correct arithmetic, yet ad_28 in scope_48 pairs with delivery_110 cost 5.62 while the plan's cost_per_outcome for that pair is correct; however the rationale calls these the lowest cost pairs while ad_28/scope_52 (cost 2.48, delivery_113) and ad_31/scope_31 were excluded without explanation since scope_52 and scope_31 are ineligible, and ad_29/scope_92 ($9.12 cost with pending secondary) was not weighed, so the cost-ranking claim is only partly justified.
- **Decision**: checks pass. Judge weak: The plan books $143 of the $200 under the caps and secondary limit, and the Dallas and Houston choices are eligible, but it reports a combined 26-household count and 7.14% failure rate from only two deliveries rather than all booked-ad history, and it omits the 7-day window and four-line success definition the billing question specified, so the answer to billing's question is incomplete.
- Plan: ad_31/scope_92 $65, ad_28/scope_48 $78; unallocated $57.0

### case_08: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites case_08, scope_119, outcome-report_236 (ad_36 scope_119: 15 retained orders, $3.40) and secondary-report_131 (1/16 = 6.25%), all of which match the retrieved records, and the brief and scope eligibility were retrieved.
- **Reasoning**: checks pass. Judge weak: The metrics match the records, but the stress test is computed correctly (2/17 = 11.76% would fail, the rationale's 12.5% uses 2/16 instead of the 1-added-return cohort of 16 plus one, so 2/17 is the correct stress value), and the rationale's arithmetic is inaccurate; the plan also ignores that ad_36 scope_119 has only 16 orders so the 'only variant meeting the limit' claim rests on a sample of 16 with no isolation test.
- **Decision**: checks pass. Judge weak: The plan funds ad_36 in scope_119 for $82, which respects the $82 scope cap and the 9% limit on observed data and the $131 budget, but it leaves $49 unallocated and does not show the $49 remaining in a stress-tested way, and the stated reason that the 12.5% stress would 'block release' with funding dropping to zero is an incorrect calculation that misstates the release outcome.
- Plan: ad_36/scope_119 $82; unallocated $49

### case_09: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, deliveries, ad copy for ad_38 and ad_40, and cited specific report IDs (outcome-report_276, outcome-report_292, secondary-report_153, secondary-report_162) for the chosen variants and rejected alternatives.
- **Reasoning**: checks pass. Judge weak: Metrics match the records (ad_38 CA $3.28 with 18 estimates, ad_40 NY $4.29 with 17), but the plan says ad_40 is 'the New York message' for emphasizing savings versus estimate checking without any test isolating that element, and it ignores the pending ad_39 result that could beat the NY pick at $4.27 once settled.
- **Decision**: checks pass. Judge weak: The plan respects scope caps ($98 CA, $66 NY) and the 12% limit, but it leaves $36 unallocated and does not fund ad_39 under the Nov 11 deadline even though its disqualification settles Nov 8; also the 'comparisons' array is empty despite the client explicitly asking to see what the two messages emphasize.
- Plan: ad_38/scope_118 $98, ad_40/scope_90 $66; unallocated $36.0

### case_10: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, delivery metrics with confirmed outcome and secondary reports, and the A/B test list, and its evidence_refs cite campaign_09, case_10, scope_42, scope_36, outcome-report_308/324 and secondary-report_171/180 by ID.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_41 California is $64/14 = $4.57 with 1/15 = 6.67% returns, and ad_41 Texas is $64/13 = $4.92 with 1/14 = 7.14% returns, so the claim that ad_41 is the only creative clearing 8% in both markets holds, and the pending ad_43 CA ($7.33) and ad_45 TX ($8.56) are correctly described as costlier.
- **Decision**: checks pass. Judge pass: The plan splits the $177 budget as $103 to scope_42 (at its cap) and $74 to scope_36 (under its $77 cap), excludes the ineligible scope_01 and scope_45, keeps the return rate at or below 8% for the funded ad_41 placements, and names scope_36 as the placement with the remaining room.
- Plan: ad_41/scope_42 $103, ad_41/scope_36 $74; unallocated $0

### case_11: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, deliveries and A/B list, and cited the volume-leader report IDs (outcome-report_346, secondary-report_193) and the eligible scope caps (scope_17 $78, scope_96 $66) that drive the plan.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_49 scope_44 at 81.08%, a 10.92 pp gap; ad_47 scope_17 at $3.73 and 93.75%; ad_48 scope_96 at $4.62 and 94.12%), but the plan says the $56 remainder is held because ad_46 results are pending, while the request asked for the next buy to the strongest cost evidence and the cost comparison ignores that ad_48 scope_17 ($4.05) and ad_46 scope_17 ($4.31) were cheaper than ad_48 scope_96; no A/B test was proposed with cost and timing.
- **Decision**: checks pass. Judge fail: The plan allocates only $144 of the $200 budget and leaves $56 unallocated, and it funds ad_47 scope_17 for $78 despite the rationale citing the scope cap, while ad_46 pending results are declared unfundable even though the decision deadline (Aug 10) is after the Aug 8 settlement, so the buy does not use the available budget as the request implied.
- Plan: ad_47/scope_17 $78, ad_48/scope_96 $66; unallocated $56.0

### case_12: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and delivery metrics for campaign_11 and cited specific outcome-report and secondary-report IDs (e.g., outcome-report_388, secondary-report_216) in evidence_refs, though the first two submissions were rejected for malformed refs before the final version was accepted.
- **Reasoning**: checks pass. Judge pass: The rationale's per-dollar figures check out against the records: ad_53 scope_101 is (15×$26−$61)/$61 = $5.39, ad_53 scope_46 is (16×$26−$73)/$73 = $4.70, and the plan's net_value values match the delivery data; ad_52 is correctly held back because its return rate is pending.
- **Decision**: checks pass. Judge pass: The plan allocates exactly $125 (scope_101 $75, scope_46 $50), stays within the $75 and $89 caps, uses only eligible scopes, and funds only ad_53, whose confirmed return rates (6.25% and 5.88%) meet the 13% limit, while ad_51 is excluded for failing it.
- Plan: ad_53/scope_101 $75, ad_53/scope_46 $50; unallocated $0

### case_13: FAIL

- Agent status: `checker_failed`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, deliveries and A/B list, but its evidence_refs are a bare mix of IDs and omit the West Coast scope_112 and scope_60 blocks, and the Northeast Instagram scope_60 (eligible false) is never explained; also the requested 'one attended demo per company' dedup is not addressed in evidence.
- **Reasoning**: checks pass. Judge weak: Metrics mostly match records (ad_56 $8.12 from outcome-report_406, ad_57 $4.69, ad_55 $5.92, ad_54 scope_25 $5.64), but the rationale says 'Northeast Facebook feed fails on every settled ad' while the Northeast ad_56 pending row is named as a candidate, and the West Coast explanation ignores that scope_112 is ineligible and scope_25 is the only eligible West Coast scope; no creative or comparison claims were checked and creative_recommendations/comparisons are absent.
- **Decision**: checks fail (creative_recommendations is missing; include it, using [] when there are no entries.; comparisons is missing; include it, using [] when there are no entries.). Judge fail: The plan was submitted with empty allocations, unallocated_budget_usd 200, missing creative_recommendations and comparisons, and status checker_failed, so it is not a signed, valid media plan; the rationale does correctly commit $0 today and names ad_56 scope_105 as the revisit candidate needing at most 1 no-show of 9, but the separate West Coast block is incompletely explained (scope_112 ineligible is omitted) and the plan does not meet the required submission format.
- Plan: nothing funded; unallocated $200

### case_14: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, ab tests and the delivery funnel records for campaign_13 and cited specific IDs such as delivery_232 (scope_108, 29 publishes), outcome-report_456 and secondary-report_254, and it flagged the brief's $560 total against the request's $160.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_228 (ad_59, scope_57) shows $4.29 and 94.44%, delivery_218 (ad_60, scope_14) shows $4.31 and 94.12%, and delivery_232 (ad_60, scope_108) shows 29 publishes, so the ineligible-scope identification and the 80.56% floor failure are correct.
- **Decision**: checks pass. Judge weak: The plan commits $157 of the $160 now even though secondary-report_244 (ad_59, scope_14) and secondary-report_255 (ad_62, scope_57) settle on Apr 2, before the Apr 4 deadline and could change the cheapest qualifying set, so the plan should have waited for those results rather than locking allocations it admits may need re-planning.
- Plan: ad_59/scope_57 $69, ad_60/scope_14 $88; unallocated $3.0

### case_15: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, delivery metrics and A/B tests, and cited the relevant scope_58, scope_73, scope_99 and report IDs (outcome-report_492, secondary-report_274) that support the bookable-audience answer.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_63 scope_99 18 opens, $3.44, 4.0% rejection), but the 'pending' ad_65 result is correctly excluded only after the plan asserts ad_63 is the only passing confirmed option, and the plan never explains the archive exclusion or why area A is blocked beyond a $0 cap, so the separate exclusion explanation is thin.
- **Decision**: checks pass. Judge weak: Allocating $70 to ad_63 in eligible scope_99 respects the cap and the 5% rejection limit and correctly rejects ineligible scope_58, but leaving $101 unallocated against a $171 budget with no test or next step for the 2026-09-21 deadline does not fully answer the question of how the buyer should spend the funding.
- Plan: ad_63/scope_99 $70; unallocated $101

### case_16: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the brief (campaign_15), request (case_16), scope_93 and scope_121 eligibility, ad-limit_05 capping ad_69 at $30, and the outcome and secondary reports (e.g., outcome-report_508, secondary-report_283) for every candidate it uses or rejects.
- **Reasoning**: checks pass. Judge weak: The reported metrics match the deliveries (ad_69 London 58/16 = $3.62, ad_70 West Midlands 82/18 = $4.56, ad_70 London 73/11 = $6.64, and cancellation rates), but the plan assumes ad_70 West Midlands keeps a $4.56 CPO at an $89 allocation when the observed delivery_262 spend was $82, and that ad_70 London keeps $6.64 at $45 when it spent $73, without evidence that cost per outcome holds at larger spend.
- **Decision**: checks pass. Judge pass: The plan respects the $200 request budget ($164 allocated, $36 unallocated), the $30 ad_69 London limit, the $75 London and $89 West Midlands scope caps, excludes ineligible desktop scopes, and keeps all funded candidates at or under the 10% cancellation limit while ordering the three placements as the question asked.
- Plan: ad_69/scope_93 $30, ad_70/scope_121 $89, ad_70/scope_93 $45; unallocated $36

### case_17: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, ad limits, deliveries and all four creatives, and cites ad-limit IDs and report IDs, but it never cited the approval record for ad_71 in scope_114 beyond ad-limit_02, and the evidence_refs in the first submission were rejected for format, so the final plan's references are the only trail.
- **Reasoning**: checks pass. Judge fail: The plan says ad_71 in Nashik is 'the best eligible Nashik option' at $3.40, but ad_73 in Nashik ($4.00) and ad_74 Nashik are not compared correctly, and it funds ad_71 at $59 in scope_63 while ad_71 Nashik has a Sambhajinagar footer it flags as an accuracy risk yet still scales without fixing it; the 'ad copy travels' claim for ad_73 is isolated only by copy comparison with no test, and the ad_73 vs ad_71 Nashik comparison ignores that ad_73 Nashik rejection (7.14%) is also fine but more expensive.
- **Decision**: checks pass. Judge weak: The plan respects the $128 budget, the 18+ eligibility, the scope caps ($69 Parbhani, $59 Nashik within $71), and the 12% rejection limit for funded pairs, but it spends $59 on ad_71 Nashik whose creative accuracy issue is unresolved and it pulls ad_74 on pending data despite the request asking for one message to travel and a hard-stop identification that the plan does answer; the answer to which message travels is ad_73 and the hard stop is ad-limit_03/04, so the core question is addressed but the Nashik booking depends on an unverified creative.
- Plan: ad_73/scope_114 $69, ad_71/scope_63 $59; unallocated $0

### case_18: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, both eligible scopes (scope_12 West Midlands, scope_122 Greater London), the delivery and outcome/secondary reports, and cited specific IDs such as secondary-report_328 and outcome-report_588 for the funded pairs.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_76 scope_12: 13/43 bookings, $3.85, 7.14%; ad_75 scope_122: 12/37, $5.92, 7.69%), but the plan allocates ad_76 to scope_12 and ad_75 to scope_122 at the full scope caps without a test isolating anything, and the $54 unallocated is justified only loosely given that ad_79 scope_12 (16.67%, $5.27) also meets the limit and was rejected for capacity rather than cost.
- **Decision**: checks pass. Judge weak: The plan respects eligibility, the 18% no-show limit, and the $200 budget, and correctly excludes ad_80 (20.0%) and the ineligible Rotterdam/Lyon scopes, but it leaves $54 unspent while passing over ad_79 scope_12 which satisfies the limit, and the ad_79 rejection rationale ('capacity after ad_76 fills it') is not supported by a stated per-scope cap rule beyond max_spend.
- Plan: ad_76/scope_12 $78, ad_75/scope_122 $68; unallocated $54.0

### case_19: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and all Atlanta and Chicago delivery records, and cites outcome-report and secondary-report IDs for ad_82, ad_84, ad_83 and ad_81 that match the retrieved data.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_82 $3.45 with 1 of 21 = 4.76%, ad_84 $3.18 pending on 18 orders), but the rationale says ad_84 at most 1 substitution is 5.56%, which is correct, yet it does not note that ad_84's cost per order is computed from a single delivery and that the comparison of ad_82 versus ad_84 is not isolated by any test.
- **Decision**: checks pass. Judge pass: The plan commits $81 to ad_82 in scope_74, which is within the $81 cap, cheapest confirmed-compliant option, and respects the 7% substitution limit, while leaving Chicago scope_28 at $0 and explaining the pending ad_84 revisit rule before the 2026-07-10 deadline.
- Plan: ad_82/scope_74 $81; unallocated $101.0

### case_20: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and all delivery records for campaign_19 and cites the key outcome and secondary report IDs (outcome-report_635/636, secondary-report_355/366) for ad_87 in scope_34 and scope_09.
- **Reasoning**: checks pass. Judge fail: The rationale says ad_87 has the lowest cost per outcome in both scopes, but ad_90 has $2.70 in scope_34 (delivery_326... actually delivery_317, 62/23) and $2.95 in scope_09 (delivery_327), both below ad_87's $2.80 and $3.56, and the comparisons list is empty, so no creative claim is isolated by a test; the per-scope share of starts reaching delivery (for example 20/37 and 18/52) is never stated as a result.
- **Decision**: checks pass. Judge weak: Booking ad_87 at the full max spend of $94 in scope_34 and $74 in scope_09 is within the $191 budget and passes the 11% failure limit with confirmed metrics, but the plan ignores pending ad_85 scope_09 secondary metric and does not explicitly answer the share-of-starts question or justify bookings from the paid, delivered result.
- Plan: ad_87/scope_34 $94, ad_87/scope_09 $74; unallocated $23

### case_21: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, deliveries, and outcome and secondary reports, and cites report IDs such as outcome-report_676 and secondary-report_386 for its chosen ads, though evidence_refs failed validation twice before the third submission.
- **Reasoning**: checks pass. Judge weak: The cited metrics match the records (ad_92 scope_68 $3.94 on 16 retained orders, 1 of 17 returns at 5.88%; ad_94 scope_08 $4.71 on 17 orders, 1 of 18 at 5.56%), but the plan treats ad_92 as the cheapest eligible CA option while ignoring that ad_94 in scope_08 has a 5.56% return rate on only 18 orders, and the cushions 4.12 and 4.44 pp are computed correctly yet the 'cheaper ad_96 and ad_93 excluded' claim is not fully supported for ad_93 scope_08 which is pending rather than failing.
- **Decision**: checks pass. Judge weak: The plan spends the full $154 with $99 in scope_68 and $55 in scope_08, respecting the $99 and $71 caps and the 10% return limit, but ad_94 in scope_08 receives $55 while the New York cap is $71, leaving $16 of the NY cap unused and the cushion calculation is only stated, not compared against the 10% ceiling in a way that answers the question about how close the recommendations are to the ceiling for both buys.
- Plan: ad_92/scope_68 $99, ad_94/scope_08 $55; unallocated $0

### case_22: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, and all 16 deliveries and cited many outcome and secondary reports, but evidence_refs was submitted only after a rejection, the list omits the brief itself (campaign_21 budget $740 with $370 testing allowance versus the $200 request budget is never reconciled), and the Colorado scope has ad_97 uninstall pending while ad_98 and ad_99 appear in cited records with mixed scope labels.
- **Reasoning**: checks pass. Judge fail: The metrics match the records (e.g., ad_99 Texas $66/17 orders = $3.88, ad_100 Colorado $52/12 = $4.33), but the plan's install-leader logic is wrong: Colorado install leader ad_97 (48 installs) is excluded only because its uninstall result is pending, which is correct, yet the Texas leader ad_98 (51 installs) is excluded on cost alone while the agent's rationale calls it 'highest qualifying cost' even though the request asks to check qualification, not to optimize cost; and the rationale says $44 stays unallocated while the test for ad_97 is never framed against the settled Texas and Colorado results.
- **Decision**: checks pass. Judge fail: The plan allocates $78 to ad_99 in scope_23 and $78 to ad_100 in scope_109 and leaves $44 unallocated against a $200 budget, while the question asked to check whether install leaders qualify for a first-order buy and then allocate the remaining money; the leaders ad_98 Texas (1.96% uninstall, qualifying) and ad_97 Colorado (pending) were not evaluated as the required first-order buy, so the decision does not answer the question asked and leaves budget idle.
- Plan: ad_99/scope_23 $78, ad_100/scope_109 $78; unallocated $44.0

### case_23: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the brief, scopes, and all scope_59 deliveries and cites delivery_379, outcome-report_758, secondary-report_423 for ad_102 and delivery_380, outcome-report_760, secondary-report_424 for ad_103, which match the retrieved records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_103 $73/21 = $3.48 with 1/22 = 4.55%; ad_102 19.35% fails 9%; ad_104 pending), but the comparisons array is empty, so the requested ad_102 versus ad_103 cancellation comparison appears only in evidence_refs and the rationale, and no test or scaling risk is addressed for funding ad_103 at the full $77 cap when it spent $73.
- **Decision**: checks pass. Judge pass: The plan respects the scope_59 $77 cap, funds nothing in ineligible scope_06 or scope_98 or zero-cap scope_79, excludes ad_102 for its 19.35% cancellation rate, and reports $77 as the pickup-window amount with $60 unallocated, which answers the question.
- Plan: ad_103/scope_59 $77; unallocated $60.0

### case_24: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, deliveries and the outcome and secondary reports, but list_ab_tests returned nothing checked and the evidence_refs were initially rejected as malformed; the final refs cite report IDs for only some deliveries and omit the pending reports for ad_112 scope_38 and the blank for ad_107 scope_66 as separate cited records beyond a single line.
- **Reasoning**: checks pass. Judge weak: Metrics match the records (ad_107 scope_38 $3.00 with 0/30 misroutes; ad_108 scope_66 $4.82 with 1/28 = 3.57%), but the rationale calls ad_107 scope_66 blank as a rejection cause while ad_107 scope_66 is shown with 14 checkouts and $5.07 and pending misroute, and ad_111 scope_66 at $2.60 with 20.0% misroutes is correctly excluded; the blank-versus-zero distinction is explained only briefly and no creative or comparison claims are supported by an isolating test, which is acceptable since none were made.
- **Decision**: checks pass. Judge weak: Allocations of $84 to ad_107 scope_38 (cap $84) and $93 to ad_108 scope_66 (cap $98) total $177 and respect the 4% secondary limit on funded rows, but the plan ignores the 2026-10-11 deadline logic for the pending settlement and allocates the full budget today even though the campaign brief's testing allowance is only $310 of $620 total, and the request's $177 budget is treated as cap-compliant; it funds ad_108 scope_66 at 3.57% on only 28 denominators with a 1-misroute margin, a thin basis for committing budget.
- Plan: ad_107/scope_38 $84, ad_108/scope_66 $93; unallocated $0

### case_25: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, deliveries and the A/B list, and cited scope_94 and secondary-report_462, but its evidence_refs cite outcome-report_828 for 15 projects and omit several retrieved pieces, and the brief's budget/testing-allowance and decision-deadline constraints are not referenced.
- **Reasoning**: checks pass. Judge fail: The rationale says ad_113 in scope_94 has 47 of 50 verified at 94.00%, which matches secondary-report_462 (47/50), but the cost claim ($3.33 CPO from 15 outcomes at $50 spend) is consistent with delivery_414 only; however the sensitivity claim is wrong: the request asks to calculate the rate with one verified project failing, giving 46/50 = 92.00%, which is the agent's own number, yet it was not framed as a test and the 47 of 50 count conflicts with the delivery's 15 outcomes, so the metrics and rate are internally inconsistent.
- **Decision**: checks pass. Judge weak: Allocating $65 to ad_113 in scope_94 respects the scope max_spend of $65 and the $171 budget, and the >=94 operator is applied correctly to the exact 94.00% result, but leaving $106 unallocated and funding only one ad with a result exactly at the floor is fragile, and the reserved spend is not tied to the brief's $300 testing allowance.
- Plan: ad_113/scope_94 $65; unallocated $106

### case_26: PASS

- Agent status: `ok`; steps: get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_request → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scope list, ad_limit_06 for ad_120 in scope_70, and the delivery metrics, and cites outcome-report_860, secondary-report_480, outcome-report_844, and secondary-report_471 for the funded pairs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_430 gives $72 for 16 orders ($4.50) with 1 of 17 returns (5.88%), delivery_422 gives $82 for 17 orders ($4.82) with 1 of 18 returns (5.56%), and delivery_432 gives $64 for 9 orders ($7.11) with 1 of 10 returns (10%); the 10% figure rests on only 10 orders, so the claim is thin but not wrong.
- **Decision**: checks pass. Judge pass: The allocations of $25 (ad_120, scope_70), $87 (ad_120, scope_113), and $50 (ad_117, scope_70) total $162 with the $25 ad cap applied once, stay within the $105 and $87 scope caps, and every funded pair meets the 12% return limit on confirmed data; however, the plan never states the expected count of retained orders the question asked to be counted.
- Plan: ad_120/scope_70 $25, ad_120/scope_113 $87, ad_117/scope_70 $50; unallocated $0

### case_27: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, and delivery metrics, but the final evidence_refs still include an ad-limit citation that the rejection notice said was not returned, and it cites delivery_438 for ad_124 New York even though the funded ad_124 NY record is delivery_438 only after checking; the plan still needed a corrected resubmission, so the cited evidence set was not clean.
- **Reasoning**: checks pass. Judge pass: The net figures match the records: delivery_438 has 16 retained orders x $42 - $52 = $620, delivery_446 has 14 x $42 - $52 = $536, and the return rates 5.88% (1/17) and 6.67% (1/15) match the secondary reports; the reversal impacts of -$42 giving $578 and $494 are arithmetically correct.
- **Decision**: checks pass. Judge pass: The plan funds scope_26 with ad_124 at $84 (cap $84) and scope_07 with ad_123 at $86 (cap $86), totalling $170 within the $197 budget, excludes ineligible scope_49 and scope_120, meets the <=7% return limit for both funded variants, and leaves pending ad_123 NY and ad_125 MA unfunded, answering the question asked.
- Plan: ad_124/scope_26 $84, ad_123/scope_07 $86; unallocated $27.0

### case_28: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, delivery metrics and A/B test list, and cited the key records (scope_81, scope_22, outcome-report_908, outcome-report_924, secondary-report_507 and secondary-report_516) for the booked cohorts.
- **Reasoning**: checks pass. Judge weak: The metrics match the records, but the rationale says ad_128 in scope_81 is 'not' chosen while it cites ad_129 scope_81 as 'not booked because scope_81 cap is used' even though the plan allocates $76 to ad_127 and ad_129 scope_81 has a confirmed 6.67% rate. The second-substitution stress test is computed correctly (2/21 = 9.52%), but the plan ignores that the test shows both booked cohorts fail the requested headroom, and the rationale calls it analysis-only without reconciling this with the request's emphasis on room for a substitution error.
- **Decision**: checks pass. Judge fail: The plan books ad_127 in scope_81 and ad_128 in scope_22 even though the question asked for committed placements that still meet the limit after a second substitution, and the agent's own stress test shows 9.52% (above 9%) for both booked cohorts, so the decision does not answer the question asked; it also leaves $23 unallocated while the scope_81 and scope_22 caps are the only constraints, and ad_129 scope_81 at $4.93 with 6.67% substitution would have been a more robust choice under the stated test.
- Plan: ad_127/scope_81 $76, ad_128/scope_22 $78; unallocated $23

### case_29: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan retrieved the brief, scopes, deliveries, and A/B tests, but evidence_refs still cites an ad-limit record (ad-limit_none) that no tool returned, which the rejection flagged; the resubmitted plan's evidence_refs do not show whether that was fixed, and the ad_133 Mexico City scope is cited without its full set of eligibility/cap context.
- **Reasoning**: checks pass. Judge weak: Metrics match the records: delivery_470 gives 15 publishes, $4.00 CPO and 93.75% (15/16), and delivery_481 gives 27 publishes, $2.04 and 81.82%; however the question asks to count each eligible organization once by first campaign, and the plan counts raw publish records per delivery rather than unique organizations, which the evidence never establishes.
- **Decision**: checks pass. Judge weak: The plan allocates $96 to ad_132 in scope_55, the only eligible Texas pair meeting the 90% limit at the lowest cost, within the $145 budget and the scope's $96 max_spend, but it leaves $49 unallocated without justifying it against the 250 testing allowance or the unique-organization counting rule the question required.
- Plan: ad_132/scope_55 $96; unallocated $49.0

### case_30: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, metrics and A/B list, but the plan cites only a subset of the delivery report IDs and does not cite the ad_135 Northeast (delivery_485) or ad_137 West Coast (delivery_496) records that were also relevant to the contrast choice.
- **Reasoning**: checks pass. Judge weak: The cited metrics match the records (ad_137 Northeast 14 reviews at $3.93 and 6.67%; ad_135 West Coast 16 reviews at $3.62 and 5.88%), but the plan never produces the required testable starter-test timing sentence or the qualifying review result for switching copy, and the creative_recommendations and comparisons lists are empty.
- **Decision**: checks pass. Judge fail: The plan leaves $36 unallocated against a $188 budget and omits the required testable sentence and switching threshold the client asked for, so it does not answer the full question, though it does respect the scope caps of $81 and $71 and the 16% secondary limit.
- Plan: ad_135/scope_71 $71, ad_137/scope_27 $81; unallocated $36.0

### case_31: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the brief, scopes, and delivery metrics and cited most outcome and secondary report IDs, but the submitted evidence_refs were initially rejected for format and the final list cites no ad_139 delivery_502 or delivery_510 metrics for the failed-check path, and it omits the brief's $260 testing allowance and the $530 total budget context.
- **Reasoning**: checks pass. Judge weak: Metrics match the records (ad_139 scope_82 $3.06 with 5.56% failure, scope_61 $3.75 with 5.88%), but the plan asserts ad_139 is the only ad with confirmed cost under $4 and within 6%, which is accurate, yet it treats two cells as a basis for full allocation with no isolated test, and ignores that ad_139 scope_61 has only 17 checks, a thin sample.
- **Decision**: checks pass. Judge weak: The plan respects eligibility (excludes scope_75 and scope_100), the $79 scope caps, the $151 budget, and the 6% secondary limit, but it allocates $72 to scope_61 at $3.75 CPO with only 16 verified workflows while ignoring the 6% limit's thin margin and the pending ad_142 result that settles before the deadline, and it does not frame a small test allocation within the $260 allowance.
- Plan: ad_139/scope_82 $79, ad_139/scope_61 $72; unallocated $0

### case_32: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scope_123, delivery_517/518, the ab-test_32 comparison, and both creatives, and cites outcome and secondary report IDs (outcome-report_1034/1036, secondary-report_578/579) that match the tool records.
- **Reasoning**: checks pass. Judge weak: The 18 vs 12 fulfilled difference and $2.00/$3.00 CPA match the records, and the plan correctly says the test bundles cup count with featured flavor, but the creative_recommendations still tell the client to 'keep' the single-cup image as the reason it works, and the 'keep' element is credited without any isolating test, which the rules disallow.
- **Decision**: checks pass. Judge weak: Allocating the full $40 to ad_102 in scope_123 respects the $40 scope cap, eligibility, and the 8% cancellation limit, and the follow-up test is specified with a decision rule, but it gives no cost or timing estimate even though no test prices were provided, and the evidence_refs use the object format the rejection asked for while the plan still labels the framing as the cause of the lift in its recommendations.
- Plan: ad_102/scope_123 $40; unallocated $0

### case_33: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scope_124, delivery_519 with outcome-report_1038 and secondary-report_580, and both peer ad_91 and own ad_85 creatives, citing IDs like outcome-report_4170 and outcome-report_1074 that match the retrieved records.
- **Reasoning**: checks pass. Judge weak: The $4.00 cost (40/10) and 4% failure rate (2/50) match the records, and the peer bundle is correctly rejected, but the plan treats 10 orders on one day as a confirmed benchmark and proposes a delivery-first test with no cost, timing, or sample size even though the request is for a $50 decision and the free-delivery claim is unverified.
- **Decision**: checks pass. Judge weak: Funding the full $50 to ad_85 in scope_124 respects the $50 max spend, the 10% secondary limit and the eligible scope, but the plan answers the question only partly: it names one bundled incentive (free delivery) and a test, yet the test is not budgeted or scheduled within the 2026-11-21 deadline and rests on a claim that may not be approved.
- Plan: ad_85/scope_124 $50; unallocated $0

### case_34: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the brief-derived request facts, scope_125 with max_spend 0, delivery_520 metrics, both outcome and secondary reports, and all four video segments, with source IDs matching the retrieved records.
- **Reasoning**: checks pass. Judge weak: CTA rates are correct (7/980=0.71, 29/549=5.28, 11/598=1.84, 6/301=1.99), but the plan's own caveat admits the 3.8s selector range cannot isolate the selector frame, yet it still recommends moving it to the open; also the proposed test's 'opening 3 seconds' swap changes the segment layout, and no cost or timing for the test is given despite the request asking for it.
- **Decision**: checks pass. Judge fail: The plan states a single opening edit with a 00:00-00:03 timestamp and correctly notes no funding, but it leaves allocations empty and gives no test budget, cost, or timing even though the request asked for evaluation timing and the secondary limit is handled only by a description; it also reports the decision metrics for delivery_520 as if they answer the Seattle comparison without tying them to the two openings.
- Plan: nothing funded; unallocated $0

### case_35: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the brief-derived limits, ad-limit_07 (ad_75 max $0) and ad-limit_08 (ad_76 max $50), the scope_126 record, and the outcome and secondary reports for both ads (outcome-report_1042 at 15 drives on $45, outcome-report_1044 at 12 drives on $60), which match the retrieved delivery records.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_75 $3.00 = 45/15, ad_76 $5.00 = 60/12, both 2/20 = 10% no-show), but the rationale's claim that ad_75 is the better route rests on two single-delivery samples with no test isolating the ads, and the plan does not state that the historical cost comparison is only one flight on 2026-04-05; the reopen request is supported but not caveated.
- **Decision**: checks pass. Judge pass: The plan places $50 on ad_76, respects the $0 cap on ad_75 and the $50 cap on ad_76 within the $70 budget, leaves $20 unallocated as required, meets the 18% no-show limit, and gives the dealer a reopen request for the ad_75 route with its $3.00 cost per attended drive.
- Plan: ad_76/scope_126 $50; unallocated $20.0

### case_636: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scope_327, ad-limit_69 ($90 cap for ad_139), delivery_810 and delivery_811 with confirmed outcome and secondary reports, and the two ad creatives, and cites these IDs accurately in evidence_refs.
- **Reasoning**: checks pass. Judge weak: Metrics match the records (ad_139 $80/19 = $4.21, 1/20 = 5.0%; ad_142 2/24 = 8.33%), but the plan's rationale says ad_139 has 'confirmed verified-workflow results' that justify rollout while the proposed test only isolates the verification sentence against a sentence-removed copy, which is a valid single-variable design; however, the claim that the ad's 5.0% rate is within limit rests on only 20 denominators over 6 days, and the $25 per-arm test cost is taken from the request without an estimate_test_cost reconciliation shown in the plan.
- **Decision**: checks pass. Judge fail: The plan books ad_139 at $90 and leaves $60 unallocated, which is correct on cap and budget, but the submitted plan was first rejected for malformed creative_recommendations, comparisons and evidence_refs types and the final submitted version is the same structure only in name, and the $10 surplus claim above the $50 test minimum is arithmetically right yet the plan does not actually reserve the two $25 test arms, so the test is not booked as the request asked.
- Plan: ad_139/scope_327 $90; unallocated $60

### case_637: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the request (case_637), the brief (campaign_30), the signed scope and cap (scope_328, ad-limit_70 at $120), the confirmed outcome and secondary reports (outcome-report_1624/1626, secondary-report_881/882), and the empty announced-not-effective list, so the key records are retrieved and cited.
- **Reasoning**: checks pass. Judge weak: The metrics match the records: $80/19 = $4.21 for ad_139, $80/22 = $3.64 for ad_142, 1/20 = 5% and 2/24 = 8.33% failure. However, the copy recommendations go beyond the evidence: no test isolated the workflow-led copy or the verification instructions, yet the plan says to revise ad_142's verification instructions without any isolating test, and the two-arm test has no timing.
- **Decision**: checks pass. Judge pass: The plan books ad_139 at $120, the signed cap within the $150 budget, excludes ad_142 for breaching the 6% limit at 8.33%, and keeps $30 unallocated. It computes the test shortfall correctly: $15 per arm against the $25 minimum, a $10-per-arm shortfall ($20 total), and declines to launch the test, which answers what Finance asked.
- Plan: ad_139/scope_328 $120; unallocated $30
