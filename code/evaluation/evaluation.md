# Evaluation

Run: `scored-haiku-v5` (500 requests). Each case is reviewed from evidence retrieval to the recommendation in two layers:

1. **Automated checks** (deterministic, from the trace): *Evidence*: brief, scopes and delivery metrics retrieved, A/B tests looked up when the case has them, a creative inspected when the question is about one, and every cited source actually returned by a tool at the cutoff. *Reasoning*: every metric in `decision_metrics` matches the tool-computed value for that ad and scope (and isn't called confirmed when the record is pending); analyzed comparisons use recorded test and arm IDs; proposed tests state what's held fixed and a decision rule. *Decision*: the plan checker (budget reconciles, eligible scopes and campaign ads only, scope caps and ad limits, secondary limit met for funded pairs, citations visible at `as_of`).
2. **LLM judge** (`claude-haiku-5-5`, effort high): reads the request, retrieved evidence, check notes and plan, and grades the same three areas pass / weak / fail with a reason. The judge was calibrated on the 37 official worked plans first (see `judge_calibration.md`): with this model and rubric it graded 35/37 of them without any fail, so a judge fail is a meaningful signal, while its 'weak' (often about brevity) is shown as advice only.

**Overall verdict**: FAIL if the decision check fails; WEAK if any other automated check fails or the judge grades any area fail; otherwise PASS.

## Summary

- Overall: 478 pass, 22 weak, 0 fail.
- Automated check failures: evidence 9, reasoning 3, decision 0.
- Judge grades: evidence {'pass': 479, 'weak': 21}; reasoning {'pass': 392, 'weak': 99, 'fail': 9}; decision {'pass': 479, 'weak': 18, 'fail': 3}.

## Verdicts by case

### case_36: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for case_36, including delivery_2372 and delivery_2373, the outcome and secondary reports for both ads, and scope_1379 as the only eligible scope with max_spend_usd 125.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 280 × $22 = $6,160 and 224 × $25 = $5,600, net value $4,819.36 and $4,259.36 after $1,340.64 spend, and late-fulfillment 42/1162 = 3.61% and 28/728 = 3.85%, all matching the records.
- **Decision**: checks pass. Judge pass: Leading with ad_09 maximizes signed contribution per dollar ($4.59 vs $4.18), both ads meet the ≤6% late-fulfillment limit, and the full $125 fits within the scope's max_spend_usd with no ad-specific limits in effect.
- Plan: ad_09/scope_1379 $125; unallocated $0

### case_37: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the request, brief, scopes scope_655 and scope_656, ad-limit_131 and ad-limit_132, and the delivery outcome and secondary reports, and its evidence_refs point to those same IDs.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: ad_98 Colorado 1045/154 = $6.79 with 88/1112 = 7.91% uninstalls, ad_97 Colorado 1045/88 = $11.88 with 33/561 = 5.88%, ad_98 Texas 1110.34/55 = $20.19 with 22/352 = 6.25%, and the deck's 154 credited outcomes on delivery_1315 are correctly separated from the 88 fulfilled orders.
- **Decision**: checks pass. Judge weak: The $35 Texas allocation to ad_98 (scope_656) rests only on scope eligibility, since ad_limits contains approvals for scope_655 alone and no placement approval record exists for ad_98 in Texas, so the plan does not verify that the 'approved market' condition in the account note is met.
- Plan: ad_98/scope_655 $65, ad_98/scope_656 $35; unallocated $30

### case_38: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list (scope_329 eligible, scope_330 ineligible), and all three ad_67/ad_68 delivery records, and its citations (outcome-report_1628, secondary-report_883, outcome-report_1630, secondary-report_884, outcome-report_1632) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1007.36/384 = $2.62, 1007.36/304 = $3.31, 1259.2/480 = $2.62, and 82/1025 = 8.0%, 48/800 = 6.0%, 49/700 = 7.0%; the rationale's comparison of ad_67 ($2.62) against ad_68 ($3.31) is supported by these figures.
- **Decision**: checks pass. Judge pass: The plan puts the full $145 on ad_67 in eligible scope_329, the lowest cost per fulfilled featured multipack order, and its 8.0% stock-related cancellation rate meets the <=8% limit, so it answers the question and respects eligibility, budget and the secondary cap.
- Plan: ad_67/scope_329 $145; unallocated $0

### case_41: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Greater London eligible scope (scope_140), the ineligible West Midlands scope (scope_141), the ab-test_41 arms and the matching outcome and secondary reports, and each citation points to the correct record (e.g., outcome-report_1144 for ad_147 at 175 claims).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 665.35/175 = $3.80 and 665.35/77 = $8.64, and secondary rates 49/714 = 6.86% and 56/770 = 7.27% both meet the 8% limit, with the opener credited only for Greater London on one day and a 3-day window, as the test supports.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_147 in eligible scope_140, which has a $135 max spend and the lowest cost per claim among eligible options, while ad_23 in the ineligible West Midlands scope is correctly excluded, so the plan follows the objective and the secondary limit.
- Plan: ad_147/scope_140 $135; unallocated $0

### case_43: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations (outcome-report_1643, secondary-report_889, outcome-report_1641, secondary-report_890, ad-limit_71, scope_333) match the retrieved delivery_820, delivery_821, the scope list and the ad limit, and the ad-limit effective date (2026-03-23) precedes the as_of cutoff.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_41 spend $82.98 over 20 outcomes gives $4.15, ad_42 gives $7.54 over 11, and return rates are 4/56 = 7.14% and 6/81 = 7.41%, both within the 10% limit, so the ranking of ad_41 over ad_42 is supported.
- **Decision**: checks pass. Judge pass: Allocating the full $160 to ad_41 in scope_333 is the lowest cost-per-outcome option, respects the $160 scope max and the ad_42 $80 cap, and ad_41 has 20 confirmed outcomes, so the 9-outcome proof rule is satisfied and no test is needed; the plan answers the 'commit today' question.
- Plan: ad_41/scope_333 $160; unallocated $0

### case_44: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the right case: delivery_2374 (ad_50, 200 retained orders, $775.10 spend) and delivery_2375 (ad_51, 160 retained orders, $775.10 spend) on scope_1380, with matching outcome, secondary, and scope citations.
- **Reasoning**: checks pass. Judge pass: The net values check out: 200x$22-$775.10=$3,624.90 and 160x$25-$775.10=$3,224.90; the late-gift rates check out at 18/420=4.29% and 24/496=4.84%; and the per-order costs ($3.88 vs $4.84) are correct, with only a minor rounding difference in the ad_50 block projection ($583 vs about $585).
- **Decision**: checks pass. Judge pass: Leading with ad_50 at $125 on scope_1380 follows the net_value objective, since it has the higher net value ($3,624.90 vs $3,224.90) and both ads meet the 8% late-gift limit, while the $125 allocation fits the budget and the scope max_spend_usd of 125.
- Plan: ad_50/scope_1380 $125; unallocated $0

### case_46: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scopes, the delivery_1960 to delivery_1963 records, and the matching outcome and secondary reports, and its citations match them (e.g., outcome-report_4120 shows 75 outcomes and secondary-report_2029 shows 25 of 240 at 10.42%).
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: $310.15/75 = $4.14, $310.15/55 = $5.64, $365.25/125 = $2.92, and 25/240 = 10.42%, and delivery_1963 is correctly excluded for having no confirmed outcome. The rationale's reference to a 'Mar 31 window' is loosely worded, but it does not change the conclusion.
- **Decision**: checks pass. Judge pass: The plan funds ad_58 in the eligible scope_1082 with $135, which is the scope max and the full budget, at the lowest eligible cost per outcome ($4.14 versus $5.64 for ad_61), and its 10.42% failure rate meets the <=12% limit. It answers both parts of the question: delivery_1963 is not a usable benchmark, and the spend goes to ad_58 in scope_1082.
- Plan: ad_58/scope_1082 $135; unallocated $0

### case_47: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the request, brief, scopes scope_177 and scope_178, deliveries 599-601, the ab-test_47 comparison, and both creative records for ad_58 and ad_162, and the citations (outcome-report_1254/1256, secondary-report_691/692) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: ad_58 is $453.12/48 = $9.44 and ad_162 is $453.12/104 = $4.36, failure rates are 40/356 = 11.24% and 40/372 = 10.75%, and the ab-test holds spend, scope, date and all other copy fixed, so the added opening line is the isolated change supported by the record.
- **Decision**: checks pass. Judge pass: The plan allocates the full $135 to ad_162 in eligible scope_177 (max_spend $135) at the best eligible cost per outcome ($4.36), leaves the ineligible scope_178 unfunded, keeps the 10.75% failure rate under the 12% limit, and answers both what can be claimed and where the edit can be repeated.
- Plan: ad_162/scope_177 $135; unallocated $0

### case_48: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Northeast scope_173 (eligible, max $130), the ineligible West Coast scope_174, all three deliveries, and the ab-test_48 record, and its evidence_refs point to the matching outcome and secondary report IDs (outcome-report_1242/1244, secondary-report_685/686).
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_160 is 342.36/100 = $3.42 and ad_54 is 342.36/44 = $7.78, no-show rates 24/125 = 19.2% and 33/176 = 18.75% match, and the ab-test holds audience, asset, offer, body copy, CTA and spend fixed while varying only the opening line, so the creative claim follows from the test.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_160 in eligible scope_173 with cost per outcome $3.42 (the best eligible option, since ad_55's $2.42 is in the ineligible scope_174), both no-show rates are within the 20% limit, and the plan limits the claim to a single-day Northeast test rather than a campaign-wide result.
- Plan: ad_160/scope_173 $130; unallocated $0

### case_49: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes scope_666 through scope_669 with eligibility flags, and all four deliveries with their outcome and secondary reports, and the refs cite matching IDs such as outcome-report_2811 and secondary-report_1404.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1335 gives $382.88/64 = $5.98 and 24/316 = 7.59%, and delivery_1337 gives $382.88/44 = $8.70 and 20/296 = 6.76%, and the rationale correctly names placement eligibility (desktop ineligible) as the breakdown that matters.
- **Decision**: checks pass. Judge pass: The plan puts the full $150 on scope_666, the eligible scope with the lowest cost per outcome ($5.98) and a secondary value of 7.59% inside the 10% limit, and it excludes the ineligible desktop scopes, which answers the question as asked.
- Plan: ad_72/scope_666 $150; unallocated $0

### case_50: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records for this case: scope_287 and scope_288 (both eligible), the ad-limit ad-limit_10 with the signed NYC placement terms, and outcome/secondary reports 1499 through 1503 with matching IDs and spend.
- **Reasoning**: checks pass. Judge pass: All metrics match the records: ad_01 scope_287 is $91/21 = $4.33 with 4/48 = 8.33% rejections, ad_05 scope_288 is $6.07 with 8.89%, and ad_05 scope_287 is $3.25 but fails at 14.29%; the $50 test cost is $22+$22+$6, and the Jan 28 start plus 1 delivery day and 2 review days gives Jan 31, which matches the quote.
- **Decision**: checks pass. Judge pass: Allocations of $47 (ad_01 NYC, its ad-specific cap) and $68 (ad_05 Chicago, its scope cap) total $115, leaving $51 that covers the $50 test within the $166 budget; ad_05 NYC is correctly excluded for failing the ≤12% secondary limit, and the Jan 31 readout is correctly flagged as after the Jan 30 deadline.
- Plan: ad_01/scope_287 $47, ad_05/scope_288 $68; unallocated $51

### case_52: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the Nashik eligible scope_191 and ineligible scope_193, the ad-limit_703 and ad-limit_704 storefront clearances, the outcome and secondary reports for deliveries 621 to 624, the ab-test_52 comparison, and both creatives, and the citations point to these records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_71 352.23/48 = $7.34, ad_167 scope_191 211.32/24 = $8.80, scope_193 140.91/57 = $2.47, dashboard arm_02 352.23/81 = $4.35, and the invalid-code rates), but the plan states that repeat shoppers in the supplemental batch are not removed and no cross-list key is signed off, so the requested reconciliation and one-purchase-per-code count are not actually completed.
- **Decision**: checks pass. Judge pass: Funding the full $150 to ad_71 in scope_191 is the cheapest eligible option at $7.34 against $8.80 for ad_167, with both invalid-code rates at or below 10%, and the plan keeps the cleared top-76% crop with the Nashik caption and CTA unchanged while excluding the other-store address, as ad-limit_703 requires.
- Plan: ad_71/scope_191 $150; unallocated $0

### case_54: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used the correct scope_336 California records (ad-limit_713 and ad-limit_715, delivery_825 and delivery_826, and their outcome and secondary reports) and excluded the ineligible Seoul scope_337 delivery_827, with citations matching the retrieved records.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 150/1453.08×108 = 11.15 floors to 11 and 71/1453.08×156 = 7.62 floors to 7, and the return rates 7.63% (90/1180) and 7.41% (72/972) match the secondary reports and meet the ≤10% limit.
- **Decision**: checks pass. Judge pass: Booking the $150 ad_41 block (projected 11 orders vs 7 for ad_42) respects the $160 budget and the one-complete-block rule, since $150+$71 exceeds budget, and it answers the question of which booking supports more retained orders.
- Plan: ad_41/scope_336 $150; unallocated $10

### case_55: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (including ineligible scope_339), the ad_47 cap in ad-limit_72, both delivery records, outcome and secondary reports, and both creatives, and the cited IDs such as outcome-report_1659 and secondary-report_898 match these records.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (ad_47 $316.95/60 = $5.28; 30/565 = 5.31%; 40/725 = 5.52%), but the reason that ad_47's download-focused CTA and sizing copy produced the downloads is not isolated, since ad_47 also uses a different image (ai-factory-roi versus ai-factory-build) and the comparison is only observational.
- **Decision**: checks pass. Judge pass: The plan commits $60 to ad_47 in scope_338, which respects the $60 ad-limit-72 cap, the 8% secondary limit at 5.31%, and the exclusion of ineligible scope_339, and it proposes a follow-up test with a decision rule only because ad_46's settled scope_338 count is zero, which answers the client's question.
- Plan: ad_47/scope_338 $60; unallocated $60

### case_57: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the delivery_1967 extract, the scope list, and the brief, and its citations (outcome-report_4128, secondary-report_2032, outcome-report_4130, secondary-report_2033, outcome-report_4134, scope_1084) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1964 is $428.28/84 = $5.10 and delivery_1965 is $428.28/68 = $6.30, with transfer failures of 12/180 and 16/240 both at 6.67%, and delivery_1967 correctly has no outcome, so the 'not a usable benchmark' conclusion follows. The ad_28 vs ad_29 ranking compares two ads in the same scope and date, so it is reasonably isolated.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_28 in eligible scope_1085, which has the lowest confirmed cost per outcome ($5.10 vs $6.30), meets the <=10% transfer-failure limit, and fits the scope's $145 max spend, with ineligible scopes 1084 and 1086 correctly excluded.
- Plan: ad_28/scope_1085 $145; unallocated $0

### case_58: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the Texas scope_241 deliveries (delivery_697, 698, 699), the New York scope_242 delivery_700, the arm_01/arm_02 readout in ab-test_58, and the brief, and the cited outcome-report and secondary-report IDs map to those records.
- **Reasoning**: checks pass. Judge pass: The figures reconcile: ad_131 is $615.90 / 55 = $11.20 with 28/315 = 8.89% failure, and ad_184 spend is $369.55 + $246.35 = $615.90 with a combined failure rate of 50/570 = 8.77%, and the plan correctly treats ad_184's verified outcome as pending rather than inferring a cost per outcome from dashboard rows.
- **Decision**: checks pass. Judge pass: Funding the full $120 to ad_131 in eligible scope_241 stays within max_spend_usd 120 and the 10% failure limit, and it is the only option with a confirmed cost per verified first publish, while the proposed caption test specifies a decision rule (below $11.20 and at or below 10%) and waits for publisher-check closure and the 2026-09-01 settlement.
- Plan: ad_131/scope_241 $120; unallocated $0

### case_59: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope_340 eligible placement, the signed ad-limit terms for ad_101 (ad-limit_737) and ad_102 (ad-limit_739), and the delivery records for both ads, and its citations point to the matching outcome-report_1666/1668 and secondary-report_900/901 IDs.
- **Reasoning**: checks pass. Judge pass: The projections check out: ad_101 gives floor(135×160/1024.2)=21 orders and 21×(9.20−0.55)−135=46.65, and ad_102 gives 28 orders and 28×(6.30−0.55)−135=26.00; the 6.19% (60/970) and 5.88% (47/799) cancellation rates also match their reports.
- **Decision**: checks pass. Judge pass: Booking ad_101 in scope_340 for the full $135 has the higher positive net value ($46.65 vs $26.00), both options pass the 8% cancellation ceiling on settled data, and the ineligible Ho Chi Minh scope is correctly excluded.
- Plan: ad_101/scope_340 $135; unallocated $0

### case_60: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and delivery records for ad_71 in scope_343 and ad_72 in scope_342, and the cited outcome-report_1675, secondary-report_904, and secondary-report_903 IDs match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 373.48/40 gives 9.34 for ad_71, 373.48/60 gives 6.22 for ad_72, and 32/400 gives 8.0% versus 44/400 giving 11.0%, and the plan's claim that ad_72 breaches the 10% cap is correct.
- **Decision**: checks pass. Judge pass: The plan funds ad_71 in eligible scope_343 with the full $150 under its max_spend_usd of 150, excludes ineligible scope_344 and cap-failing ad_72 in scope_342, and so is the only compliant option for the cost-per-outcome objective with the 10% cap.
- Plan: ad_71/scope_343 $150; unallocated $0

### case_61: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge weak: The delivery and secondary-metric records for ad_63, ad_64 and ad_164 are correct and cited, but only ad_63 and ad_64 were viewed via view_creative, so ad_65, ad_66 and ad_165 were never checked against the football-season explainer requirement despite being in campaign_ads.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile ($635.16/78 = $8.14 for both ad_63 and ad_64; 6/264 = 2.27% and 6/360 = 1.67%), but the creative_recommendations claim that ad_64 is the 'only campaign ad' meeting the placement requirement is unsupported for the four ads whose creatives were never viewed.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_64 in scope_1087, the only eligible scope with max_spend $140, ad_63 is excluded for failing the creative requirement despite the tied $8.14 cost, both candidates meet the <=5% rejection limit, and the plainer-explainer test is framed as unproven with a clear decision rule.
- Plan: ad_64/scope_1087 $140; unallocated $0

### case_62: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records for case_62: delivery_1345 and delivery_1346, the two scope eligibility records, the ad-limit records (ad-limit_138, ad-limit_139, ad-limit_140), and the outcome and secondary reports, and every evidence_refs entry matches a retrieved ID.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: 447.55/80 = $5.59 with 60/580 = 10.34% for ad_136, and 447.55/110 = $4.07 with 70/720 = 9.72% for ad_135, while the ~11 reviews projection (62/5.59) is labelled as a projection.
- **Decision**: checks pass. Judge pass: Allocating $62 to ad_136 in scope_675 respects its effective cap and the scope limit, meets the 12% secondary limit, and correctly excludes ad_135 because its $125 limit only takes effect on 2026-10-11, after the 2026-10-10 deadline, so the plan answers the question of what spend is actually usable.
- Plan: ad_136/scope_675 $62; unallocated $63

### case_63: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the Dallas scope_345 deliveries delivery_837 and delivery_838 with outcome counts 48 and 64 and transfer-failure denominators 468 and 268, all of which match the retrieved records, and it correctly excludes ineligible Monterrey scope_346 (delivery_839).
- **Reasoning**: checks pass. Judge pass: The projections check out: 131/414.16×48 = 15.18 → 15 and 62/414.16×64 = 9.58 → 9, and the secondary rates 36/468 = 7.69% and 20/268 = 7.46% both meet the ≤10% ceiling; the comparison is stated in the rationale even though the comparisons array is empty.
- **Decision**: checks pass. Judge pass: Booking the ad_28 block at its signed $131 amount respects the one-block limit and the $145 budget, the $14 remainder is left unallocated, and the plan answers the question by naming ad_28 (about 15 households) over ad_29 (about 9).
- Plan: ad_28/scope_345 $131; unallocated $14

### case_64: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scopes (scope_1089 eligible, scope_1090 not), all four delivery records, and the creatives for ad_131–134 and ad_184, and its citations (outcome-report_4144, secondary-report_2039, scope_1089) match those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_132 294.12/36 = $8.17 and 16/252 = 6.35%), but the plan never addresses the explicit instruction to count each eligible organization once, even though ad_131 and ad_132 both show 36 outcomes at identical spend, and it calls ad_132's copy 'benefit-led' when its lead line is a views-without-conversions hook.
- **Decision**: checks pass. Judge pass: Funding ad_132 with the full $120 in eligible scope_1089 is the only option that meets the views-without-conversions requirement, stays within the $120 max_spend, and meets the <=10% failure limit, and the plan answers both the keep-visible question and the draft-to-publish ordering question.
- Plan: ad_132/scope_1089 $120; unallocated $0

### case_65: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the eligible scope_347 and ineligible scope_348, and the delivery records for ad_58 and ad_61, and every evidence_ref (outcome-report_1685 through secondary-report_911) maps to a funnel, outcome, or secondary report in the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $300.72/69 = $4.36 for delivery_840, $300.72/51 = $5.90 for delivery_841, $300.72/84 = $3.58 for delivery_842, and failure rates 27/288 = 9.38%, 24/258 = 9.30%, 22/224 = 9.82%. The rationale's explanation that scheduled posts only count once both channels are confirmed follows from the success_event definition, though it does not decompose the 288-to-69 gap.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_58 in scope_347, the cheapest eligible option at $4.36 per confirmed cross-post and within the 12% failure limit at 9.38%, and it respects scope_347's max_spend_usd of 135 while excluding the ineligible Sydney scope_348 despite its lower $3.58 cost.
- Plan: ad_58/scope_347 $135; unallocated $0

### case_67: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The cited records match the retrieved data: outcome-report_1695 (112 retained from 190 placed for ad_124 in scope_349), outcome-report_1696 (80 from 488 for ad_123), and secondary-report_912/913 return rates of 5.74% and 6.32% all check out, and the Osaka scope_350 record is correctly flagged as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 112×$42−$958.08 = $3,745.92 and 80×$42−$958.08 = $2,401.92, and $958.08/112 ≈ $8.55 versus $958.08/80 ≈ $11.98 per retained order; the plan states plainly that no A/B test was run, so it makes no causal creative claim.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_124 in eligible scope_349 (max_spend $155), which has the highest net value and lower cost per retained order under the net_value objective, meets the ≤8% return limit at 6.32%, and the rationale explains why placed orders diverge from retained orders.
- Plan: ad_124/scope_349 $155; unallocated $0

### case_68: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Air Monarch IV request, brief, scopes, delivery metrics, and the New Balance peer ad (ad_95 via delivery_1977), and its citations match those records, e.g. outcome-report_4148 for 195 retained orders on ad_92 and delivery_1977 for 1269 engagement interactions.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 885.82/195 = 4.54 and 885.82/143 ≈ 6.19 cost per outcome, and 26/416 = 6.25%, 60/816 = 7.35% return rates, all matching the delivery records and under the 10% limit. The ad_95 creative idea is framed as structure-only with no claimed lift, and the engagement-target answer correctly rejects the different brand, in-store outcome, and window.
- **Decision**: checks pass. Judge pass: The plan allocates the full 125 USD eligible cap to ad_92 in scope_1092, the lowest cost per retained eligible order (4.54 vs 6.19), and excludes the ineligible scope_1093 New York spend, so it follows the cost_per_outcome objective and the budget and eligibility rules while answering both the target question and the spend question.
- Plan: ad_92/scope_1092 $125; unallocated $0

### case_70: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the only eligible scope (scope_351) and both delivered ads (ad_92 via delivery_846/outcome-report_1703/secondary-report_915, ad_93 via delivery_847/ad-limit_73), and the plan's citations point to those same IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_92 is $79.45/19 = $4.18 per outcome with 3/38 = 7.89% returns, and ad_93 is $79.45/10 ≈ $7.95 with 3/39 = 7.69% returns, so the 8-outcome proof rule and the 10% limit are both correctly applied.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_92 follows the cost_per_outcome objective (lower than ad_93's $7.95), respects the 10% return limit, and correctly excludes ad_93 because its $62 ad limit is already exceeded by $79.45 delivered spend, while directly answering the commit-today question.
- Plan: ad_92/scope_351 $125; unallocated $0

### case_71: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved request, brief, scopes, ad limits, delivery metrics, A/B test record, both ad creatives, and the segment reports cover the question, and the plan's citations (scope_1094, ad-limit_819/820, outcome-report_5234/5235, secondary-report_2044/2045, video-segment_557) point to the matching records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (685.71/51 = $13.45, 685.71/69 = $9.94, 20/300 = 6.67%, 20/315 = 6.35%), but the proposed follow-up adds a close-up at 00:03–00:04 without confirming it keeps the signed forward-facing outdoor running footage the placement requires, and the decision rule gives no sample size or timing for a test that the question asked to be designed.
- **Decision**: checks pass. Judge pass: Allocating the full $150 to ad_200 in eligible scope_1094 respects the $150 max_spend and ad-limit_819, correctly excludes the cheaper ad_201 under ad-limit_820, gives no spend to ineligible scope_1095, and answers the go-live, trial-result, and follow-up questions with cited timestamps and copy.
- Plan: ad_200/scope_1094 $150; unallocated $0

### case_72: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the eligible scope_1097 and ineligible scope_1098 records, the delivery_1981 and delivery_1982 funnels, and the Meesho peer delivery_1984, and its citations match them (for example outcome-report_4163 for 147 outcomes and secondary-report_2047 for 14 of 224).
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1981 gives $768.74/147 = $5.23 and 14/224 = 6.25%, delivery_1982 gives $768.74/119 = $6.46 and 28/406 = 6.9%, and the 1.63% CTR is 2191/134162. The proposed copy test changes only the delivery and payment line, holds the other elements fixed, and states a decision rule over the same window.
- **Decision**: checks pass. Judge pass: The plan spends the full $120 on ad_85 in scope_1097, which is the eligible scope with the $120 cap and the lowest confirmed cost per outcome that meets the 10% delivery-failure limit. It excludes the cheaper scope_1098 result as ineligible and answers the Meesho question by declining to use delivery_1984 as a binding engagement target.
- Plan: ad_85/scope_1097 $120; unallocated $0

### case_73: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, and delivery metrics for all four deliveries, and its citations (outcome-report_4172, secondary-report_2050, outcome-report_4178, scope_1099) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1985 gives 373.04/76 = $4.91 CPO and 16/160 = 10.0% failures, and delivery_1986 gives 373.04/60 = $6.22 and 20/204 = 9.8%, with delivery_1988 correctly treated as having unavailable outcomes.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_135 in eligible scope_1100, which has a max_spend of $125, meets the 12% secondary limit at 10.0%, and correctly excludes ineligible scope_1101 and scope_1099 from funding.
- Plan: ad_135/scope_1100 $125; unallocated $0

### case_74: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the two delivery records for the only eligible scope (delivery_848 for ad_127 and delivery_849 for ad_128) plus the matching outcome and substitution reports, and the cited IDs (outcome-report_1708, secondary-report_917, ad-limit_74) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_127 is $77.56/22 = $3.53 with 4/55 = 7.27% substitution, and ad_128 is $77.56/13 = $5.97 with 6/74 = 8.11% substitution, so the plan's figures match the records.
- **Decision**: checks pass. Judge pass: Allocating the full $160 to ad_127 is permitted because it has 22 confirmed outcomes (above the 11-outcome proof bar), a lower cost per outcome than ad_128, a substitution rate within the 10% limit, and no ad-specific cap (the $80 limit applies only to ad_128), which answers the 'commit today' question.
- Plan: ad_127/scope_352 $160; unallocated $0

### case_75: PASS

- Agent status: `ok`; steps: get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_request → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope_1102 and West Coast scope_1103 records, both placement limits (ad-limit_638 for ad_54 and ad-limit_641 for ad_55), and the delivery and outcome reports for ad_54, ad_55 and ad_161, and its citations match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_54 and ad_55 are each $503.2/40 = $12.58 with no-shows 22/124 = 17.74% and 27/159 = 16.98%, and ad_161 is $543.25/70 = $7.76, so the choice to fund ad_54 over ad_55 rests on the Learn More rule that ad_55 violates ('Request a demo'), not on a cost difference. The plan does not explicitly confirm the one-attended-demo-per-company credit rule, but the confirmed outcome counts are taken as given.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_54 in eligible scope_1102 (max_spend $130), keeps the Learn More CTA, excludes the ineligible scope_1103 unit ad_161, meets the 20% no-show limit at 17.74%, and names the ownership bar-chart visual plus the Learn More button as the cues that must survive the refresh.
- Plan: ad_54/scope_1102 $130; unallocated $0

### case_76: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_353 (eligible, $135 cap), delivery_850/851 for ad_21 and ad_23 in London, and secondary-report_2511/2512 with 90/108 and 97/110 entries, and it correctly excludes delivery_852 in ineligible scope_354. No separate source-audit record was retrieved, but all records used are status confirmed.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1234.08/288 = $4.29 and 1234.08/192 = $6.43, 90/108 = 83.33%, and 97/110 = 88.18%. The plan makes no creative or comparison claims that the evidence fails to support.
- **Decision**: checks pass. Judge pass: ad_21 has the lower cost per claim ($4.29) but fails the 88% poster-share limit at 83.33%, so ad_23 (88.18%, $6.43) is the best eligible option, and the full $135 stays within the scope cap and budget.
- Plan: ad_23/scope_353 $135; unallocated $0

### case_77: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_167 (eligible) and scope_168 (ineligible), the three deliveries (584, 585, 586), and ab-test_77, which covers the question's creative-edit claim and the repeatability question.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 720.12/78 = $9.23 for ad_46, 720.12/162 = $4.45 for ad_158, 612.12/192 = $3.19 for ad_47, and failed-delivery rates of 36/504, 48/672 and 42/594 all match, and the plan correctly says the lift cannot be credited to one edit because the opening line and CTA changed together.
- **Decision**: checks pass. Judge pass: The plan funds ad_158 in eligible scope_167 at exactly $120 (the max_spend), which is the lowest eligible cost per outcome at 7.14% failed delivery, within the 8% limit, and it answers the question by limiting the claim and repeatability to Northeast with a follow-up test to isolate the edit.
- Plan: ad_158/scope_167 $120; unallocated $0

### case_78: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieves the California scope_1104 limits ad-limit_927 and ad-limit_928, the confirmed outcome and secondary reports for delivery_1992 and delivery_1993, and ab-test_78, and cites them correctly.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 518.14/93 = 5.57 and 518.14/69 = 7.51, 28/399 = 7.02% and 23/322 = 7.14%, and the 1.94 USD gap matches; the silver-on-white Swoosh contrast is a minor judgment call but the handoff's white-only presentation supports ad_219.
- **Decision**: checks pass. Judge pass: Allocating the full 125 USD to ad_219 in scope_1104 respects the max spend and selects the lower cost-per-outcome arm that meets the 10% return limit, while ad_218 is correctly excluded for its black still, and the follow-up copy test keeps CTA, offer and destination fixed.
- Plan: ad_219/scope_1104 $125; unallocated $0

### case_80: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes (scope_221 eligible, scope_222 ineligible), the three delivery records for ad_107, ad_178 and ad_108, and the ab-test_80 comparison, and its citations (outcome-report_1388/1390, secondary-report_761/762, delivery_667) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 369.90/84 = $4.40 and 369.90/42 = $8.81 cost per outcome, and 3/315 = 0.95% and 3/303 = 0.99% misrouting; the plan correctly withholds single-edit credit because ab-test_80 changed the opening line and CTA together, and its follow-up test isolates them.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_178 in eligible scope_221, which has the lowest confirmed cost per first completed test checkout among fundable options (the $3.18 ad_108 result sits in ineligible scope_222), the misrouting rate is within the 2% limit, and the plan answers both the 'what can we claim' and 'where can we repeat it' parts of the question.
- Plan: ad_178/scope_221 $140; unallocated $0

### case_81: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites scope_355, ad-limit_75 (ad_124 capped at $77, not binding for ad_123), outcome-report_1720/1718 (21 and 12 retained orders), and secondary-report_922/923 (5.56% and 5.83%), all of which match the retrieved delivery and scope records.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 21 x $42 - $96.14 = $785.86 and 12 x $42 - $96.14 = $407.86, while 4/72 = 5.56% and 6/103 = 5.83%, both under the 8% limit. The claim that ad_123 is about twice ad_124 per dollar holds (about 8.17 vs 4.24 per dollar).
- **Decision**: checks pass. Judge pass: The plan allocates $155 to ad_123 within the scope_355 max_spend of $155, funds no unproven ad_125/ad_126/ad_182 with zero confirmed outcomes, and directly answers the question of committing the last $155 today before the June 20 deadline.
- Plan: ad_123/scope_355 $155; unallocated $0

### case_82: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: the 2026-10-05 shared-cap supersession ($110 over $133), ad-limit_490 ($72) and ad-limit_491 ($53), the announced ad-limit_492 excluded as effective 2026-10-10, and outcome-report_4988/4990 and secondary-report_2387/2388 for the metrics.
- **Reasoning**: checks pass. Judge pass: The metrics match the deliveries: 407.45/80 = $5.09 and 407.45/50 = $8.15, and 60/660 = 9.09% and 36/344 = 10.47%, both under the 12% limit. The proposed comparison changes only the passing-result ordering, so any difference is attributable to it, and it is correctly marked proposed with no readout before the deadline.
- **Decision**: checks pass. Judge pass: The allocation fills ad_135 at $72 (the cheapest eligible option) and ad_136 at $38, totalling $110, which respects the shared cap, the per-ad limits and the $125 budget, and it answers how many dollars can go into next week's budget.
- Plan: ad_135/scope_1381 $72, ad_136/scope_1382 $38; unallocated $15.0

### case_83: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes (scope_356 eligible, scope_357 ineligible), ad_76 ad-limit ceiling of $77 effective 2026-04-21, and the delivery funnels for ad_75 and ad_76, and its citations (outcome-report_1723, secondary-report_925, outcome-report_1724) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_76 $764.64 / 66 outcomes = $11.59 and 72/452 = 15.93%, and ad_75 scope_356 19/122 = 15.57%, with ad_75's attended outcome correctly left as null/pending rather than treated as a zero.
- **Decision**: checks pass. Judge pass: The plan funds ad_76 at $77 in eligible scope_356, which is the only confirmed attended-outcome result and within its effective cap and the 18% no-show limit, and it correctly declines a follow-up ad_75 test because the count is not a settled zero and the outcome settles 2026-04-27, after the 2026-04-26 deadline.
- Plan: ad_76/scope_356 $77; unallocated $78

### case_85: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Colorado scope_213, the Texas scope_214, the three deliveries, and ab-test_85, and the evidence_refs point to matching outcome-report_1364/1366/1368 and secondary-report_748/749/751.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 476.84/84 = $5.68, 476.84/147 = $3.24, 63/665 = 9.47%, and 70/791 = 8.85%, with ad_174's uninstall correctly marked pending until 2026-10-22. The A/B test held audience, placement, date, asset, and spend fixed while changing only the caption opener, so the claimed cost gain is isolated, though the recommendation's 'next Colorado flight' wording and the rationale's 'following flight' wording are slightly inconsistent.
- **Decision**: checks pass. Judge pass: Funding the full $130 to the eligible, confirmed Colorado control ad_97 (9.47% uninstall, meets the <=10% limit) respects the max_spend cap and the secondary limit, because the cheaper ad_174 cannot be verified against the limit before the Oct 21 deadline. The plan answers the question directly: the opener edit cannot be applied on a confirmed basis before the deadline.
- Plan: ad_97/scope_213 $130; unallocated $0

### case_86: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the campaign brief, scope_1106 and ineligible scope_1107, the signed ad-limit_867 and ad-limit_868 reservations, deliveries 1995 and 1996, ab-test_86, both creative records, and video segments 603 to 608, and its citations point to those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($791.44/101 = $7.84 and $791.44/75 = $10.55; 24/368 = 6.52% and 32/432 = 7.41%), but the proposed follow-up bundles two changes, the bar angled toward camera and flavor-name on-screen text, despite the plan calling it 'the one element to test', so the test cannot isolate either element.
- **Decision**: checks pass. Judge pass: The plan funds ad_208 with $160 in scope_1106, the only eligible placement and within the max_spend and budget, cites the 00:00–00:03 rider-holding opening as the rider-holding detail the signed reservation requires, and correctly excludes the pack-shot ad_209 from the reservation.
- Plan: ad_208/scope_1106 $160; unallocated $0

### case_87: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: delivery_862 and delivery_861 for ad_12 and ad_13 in scope_360, the confirmed funnel and secondary reports (outcome-report_1737, 1736, 1735; secondary-report_931, 930), the pending outcome-report_1738, and ad-limit_77 capping ad_12 at $65 effective Jun 1.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $77.87 / 13 confirmed orders = $5.99 per outcome, 8/102 = 7.84% and 9/122 = 7.38% uninstall rates, and ad_13's order outcome is pending with no confirmed count, so calling ad_12 the only option with confirmed orders is supported.
- **Decision**: checks pass. Judge pass: The plan funds only ad_12 at $65, which meets the 11-confirmed-outcome bar (13), the $65 ad-limit ceiling, and the <=10% uninstall limit, while holding unproven ad_13 whose outcome settles Jun 5, after the Jun 4 deadline, and it directly answers whether the full $130 can be committed today.
- Plan: ad_12/scope_360 $65; unallocated $65.0

### case_88: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge weak: The retrieved records cover scopes, ad limits, deliveries, outcome and rejection reports, and the quote, and the citations match them, but no creative or opening-variant record was retrieved for the "model-check opening" arm the question asks about (list_ab_tests returned empty and the automated check flagged this).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_753 gives $4.33 and 8.33%, delivery_754 gives $6.07 and 8.89%, and the excluded ad_05 scope_289 gives $3.25 with 14.29%, which fails the 12% limit; the $50 quote equals 2×$22 plus $6, and the $17 balance leaves it unfunded.
- **Decision**: checks pass. Judge pass: ad_01 at $81 and ad_05 at $68 respect the ad-specific cap, the scope caps, and the secondary limit, the $17 unallocated balance is correctly left unspent, and the answer correctly reports that the Jan 31 readout (ready_in_time true) meets the deadline, so no fallback decision was needed.
- Plan: ad_01/scope_289 $81, ad_05/scope_290 $68; unallocated $17

### case_89: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records: outcome-report_1184 and _1186 (84 and 138 retained eligible orders), secondary-report_654 and _655, scope_154 eligible versus scope_155 ineligible, and the brief's $150 request budget, and it excludes the ineligible Delhi ad_34 from funding.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $686.16/84 = $8.17, $686.16/138 = $4.97, 54/618 = 8.74%, and 66/708 = 9.32%. The opener claim is supported because the A/B test held audience, placement, date, media, offer, CTA and spend fixed, and the 7-day return rate for ad_153 is pending until 2026-05-19.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_33, which is eligible in scope_154, within its $150 max spend, and has a confirmed 8.74% return rate under the 10% limit; ad_153's cheaper $4.97 cannot be funded under the secondary limit until it settles, and the plan answers the question that the edit cannot be applied before the 2026-05-18 deadline on confirmed evidence.
- Plan: ad_33/scope_154 $150; unallocated $0

### case_90: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, all three scopes (only scope_683 eligible with max_spend 125), and the six delivery records for campaign_02, and its citations (outcome-report_2861, outcome-report_2863, secondary-report_1427/1428, scope_684, scope_685) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 has 38 units with 8/244 = 3.28% late fulfillment and ad_11 has 22 units with 8/238 = 3.36%, both within the 6% limit, and the rationale's claim that ad_09 outperforms ad_11 within scope_683 follows from identical $188.62 spend. No creative or comparison claims go beyond the evidence, and the question did not ask for a test.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_09 in the only eligible scope_683, which is the higher-count and lower-cost-per-unit option there, respects the budget and the secondary limit, and answers which breakdown matters (market-by-device-by-scope eligibility) as the question asked.
- Plan: ad_09/scope_683 $125; unallocated $0

### case_91: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_313 and scope_314 caps, ad-limit_49 for ad_58, and delivery_789 through delivery_791 with their outcome and secondary reports, all matching the retrieved data and the as_of cutoff.
- **Reasoning**: checks pass. Judge weak: The metrics check out (109/26=4.19, 109/20=5.45, 109/33=3.30; 5/53=9.43%, 5/50=10%, 9/61=14.75%) and the $83 and $64 allocations leave $27, but the review-date question is only implied: the plan calls the 2026-04-10 deadline 'tight' with a 3-day window and never states plainly that a test starting 2026-04-07 cannot settle in time.
- **Decision**: checks pass. Judge pass: The plan funds ad_58 at its $83 cap in scope_313 and ad_61 at the $64 scope_314 cap, correctly excludes ad_61 in scope_313 for its 14.75% failure rate (above the 12% limit) despite its lower CPO, and correctly concludes that $27 leftover with $18 of US Eastern room cannot fund two $24 arms, while giving a switch rule.
- Plan: ad_58/scope_313 $83, ad_61/scope_314 $64; unallocated $27

### case_93: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The metrics trace to delivery_1998, delivery_1999, outcome-report_5262/5263 and secondary-report_2062/2063, and ad-limit_903/904 support the funding restriction, but the ad_214 hero description (dark titanium iPhone, Apple logo) rests on a file named android-trade-in-1059952120380116.jpg with no visible content record, and the plan no longer cites a retrieved view_creative for ad_214.
- **Reasoning**: checks pass. Judge pass: The plan's figures check out (703.52/74=9.51, 703.52/100=7.04, 24/504=4.76%, 32/536=5.97%), the silver arm is excluded only because ad-limit_904 does not clear it, and the proposed crop test changes one element while holding copy, CTA, audience, placement, offer and destination fixed.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_214 in scope_1108 respects max_spend_usd 155, keeps the 4.76% invalid rate under the 8% limit, excludes ineligible scope_1109, and answers what can go live today with the image file and copy line cited.
- Plan: ad_214/scope_1108 $155; unallocated $0

### case_94: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes, and all four ad_71/ad_72 delivery records for campaign_16, and its evidence_refs (e.g., outcome-report_2891, secondary-report_1442, scope_691) point to the matching records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (delivery_1373: 492.75/70 = $7.04 and 60/765 = 7.84%; delivery_1371: $12.32 and 8.14%), but the rationale says the mobile scopes are excluded 'even though their headline costs look lower', which contradicts delivery_1372 (scope_691) at $8.96, higher than $7.04.
- **Decision**: checks pass. Judge pass: All $150 goes to ad_71 in eligible scope_692 at $7.04 per verified purchase, the lowest-cost eligible pair versus $12.32 for ad_72 in scope_690, with a 7.84% invalid code rate under the 10% limit and the $150 scope cap respected.
- Plan: ad_71/scope_692 $150; unallocated $0

### case_99: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's cited records match delivery_2001 (outcome-report_4204 with 252 orders, secondary-report_2065 with 28 of 630), and scope_1111 is correctly cited as eligible with max spend $145, so the citations point to the right retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1406.72/252 = $5.58 for delivery_2001, 28/630 = 4.44% cancellations, and delivery_2004 is correctly rejected as a benchmark because scope_1110 is ineligible and its outcome is unavailable; the ad_68 scope_1111 alternative (delivery_2002, $7.18) is not cited but the 'best eligible' claim holds.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_67 in eligible scope_1111, which is the cheapest eligible fulfilled-order option at $5.58 and within the 8% cancellation limit, and it answers both the benchmark question and the spend question as asked.
- Plan: ad_67/scope_1111 $145; unallocated $0

### case_100: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct request, brief, scope_1383/scope_1384, ad-limit_494/495/496, and outcome and secondary reports for ad_127, ad_128 and ad_129, all of which were retrieved and match the as_of cutoff.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 661.71/140 = 4.73 for ad_127, 661.71/91 = 7.27 for ad_128, 661.71/196 = 3.38 for ad_129, and substitution 65/815 = 7.98%, 64/840 = 7.62%, 78/507 = 15.38%; the creative claim that ad_128 opens on an isolated Salted Caramel bar with 'Start with Salted Caramel' copy follows from its frames and copy.
- **Decision**: checks pass. Judge pass: The split of $95 to ad_127 (Northeast, cap $95) and $65 to ad_128 (Midwest, cap $90) respects the caps and excludes ad_129 for failing the 10% substitution limit, and the plan correctly ignores the May 10 cap increase and keeps the untested creative comparison from changing today's spend.
- Plan: ad_127/scope_1383 $95, ad_128/scope_1384 $65; unallocated $0

### case_101: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_650 for ad_102 and ad-limit_653 for ad_101, both effective 2026-07-23 and in scope_1113, plus outcome-report_4213/4215 and secondary-report_2068/2069 with matching counts (161 orders, 21/357 and 21/406 cancellations).
- **Reasoning**: checks pass. Judge pass: The metrics check out: 709.17/161 = 4.40 USD per outcome for both ad_101 and ad_102, and 21/357 = 5.88% and 21/406 = 5.17%, all under the 8% limit. The refresh element (single cocoa-topped cup, ingredient inset, no matcha hero) follows directly from the ad-limit_650 sign-off wording.
- **Decision**: checks pass. Judge pass: The full 135 USD goes to ad_102 in eligible scope_1113, within the 135 max_spend, and it is the only eligible pair that clears the placement note. ad_106 is cheaper at 4.15 USD but is in ineligible scope_1114, so excluding it is correct, and the plan answers both the placement-image and refresh-element questions.
- Plan: ad_102/scope_1113 $135; unallocated $0

### case_102: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the only eligible scope (scope_361), both ad deliveries (delivery_863 for ad_13 and delivery_864 for ad_12), the ad-limit record (ad-limit_78), and the brief, and every citation in evidence_refs matches a retrieved report ID.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_13 is $73.99/22 = $3.36 with 9/122 = 7.38% uninstalls, and ad_12 is $73.99/13 = $5.69 with 4/51 = 7.84% uninstalls, and both clear the 11-outcome threshold so neither is unproven.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_13 in scope_361, which has the lowest cost per first fulfilled attributed app order and meets the 10% uninstall limit, and it answers the yes/no commit question directly.
- Plan: ad_13/scope_361 $130; unallocated $0

### case_103: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records (ad-limit_644 and ad-limit_647 on scope_1115, delivery_2008/2009/2010, and the six creatives) and its citations match them; the artwork headlines it quotes come from images whose text is not shown in the transcript, so they cannot be checked directly.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (ad_55: 315.6/24 = $13.15, 18/106 = 16.98%; ad_54: 11/62 = 17.74%), but the question explicitly asked to count attended demos once per qualifying company, and the rationale admits 'I did not re-verify the once-per-company dedupe.'
- **Decision**: checks pass. Judge pass: ad_55 is the only Northeast ad with 'Request a demo' CTA and provider-and-model artwork, so it is correctly funded at its $108 ad-limit cap with $22 unallocated, and ad_54 is correctly excluded despite its tied $13.15 cost per outcome.
- Plan: ad_55/scope_1115 $108; unallocated $22

### case_106: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the correct records: delivery_2011 through delivery_2013 for scope_1118 and scope_1119, the outcome and secondary reports, and the Anker delivery_2014 peer extract (ad_122), and its evidence_refs point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,003.99/195 gives $5.15 for ad_117 and $1,003.99/143 gives $7.02 for ad_118, 29/348 gives 8.33% and 18/252 gives 7.14% returns, and 32/1104 gives the 2.9% Anker benchmark. The proof-line idea is framed as a test against the current ad, not as a proven lift.
- **Decision**: checks pass. Judge pass: The plan funds ad_117 in the eligible scope_1118 with $150, the full scope cap and budget, which has the lowest cost per retained order among eligible options ($5.15 versus $7.02 for ad_118), and both return rates are within the 10% limit. It excludes the ineligible scope_1119 and states that Anker is a benchmark only, which answers the question.
- Plan: ad_117/scope_1118 $150; unallocated $0

### case_107: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved scope_160 (eligible) and scope_161 (ineligible), all four ad_156/ad_41/ad_42 deliveries, ab-test_107, and both creative records, and its evidence_refs point to the matching outcome-report and secondary-report IDs.
- **Reasoning**: checks pass. Judge weak: The pooled figures check out ($582.48/168 = $3.47, 80/936 = 8.55%, $582.48/80 = $7.28, 48/552 = 8.7%), but the rerun gives no cost or timing against the $160 budget and 2026-03-30 deadline (only "run promptly"), and the caption carry-forward rests on a gain that appears in only one of the two ad_156 batches ($8.74 vs $1.82).
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_156 in eligible scope_160, which beats ad_41 at $3.47 vs $7.28 and meets the 10% return limit at 8.55%, and the plan names the caption as the carry-forward element with a conditional rerun and decision rule.
- Plan: ad_156/scope_160 $160; unallocated $0

### case_109: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope_366 records for ad_58 (outcome-report_1762, 0 confirmed outcomes) and ad_61 (outcome-report_1760, 44 outcomes), plus the ad-limit_79 cap and the ineligible scope_367, and each evidence_refs entry matches a retrieved record.
- **Reasoning**: checks pass. Judge weak: The metrics check out (322.44/44 = $7.33; 36/356 = 10.11%; 39/378 = 10.32%; 135.76/8 = $16.97), but the proposed test's timing is never checked against the 2026-04-10 decision deadline, even though a 3-day settlement window starting after the 2026-04-07 cutoff may not finish in time for the decision rule to apply.
- **Decision**: checks pass. Judge pass: The plan commits $67 to ad_61 in eligible scope_366, which is its approved cap and the only measured eligible pair, keeps ad_58 unfunded with its zero-outcome cohort, and proposes the preview-and-checklist test without funding it, which directly answers the commit-now and test questions.
- Plan: ad_61/scope_366 $67; unallocated $68

### case_111: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct eligible scope (scope_370), the ineligible West Coast scope (scope_371), and the matching outcome and secondary reports for ad_139 and ad_140 (outcome-report_1774, outcome-report_1776, secondary-report_946, secondary-report_947), all of which appear in the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_140 is $440.05/80 = $5.50 with 42/420 = 10% failures, and ad_139 is $440.05/105 = $4.19 with 39/300 = 13% failures, so the 12% limit excludes ad_139 as stated.
- **Decision**: checks pass. Judge pass: Under the 12% cap, ad_140 in scope_370 is the only eligible option that qualifies, so funding it with the full $130 (equal to scope_370's max_spend_usd of 130) follows the cost_per_outcome objective and respects eligibility and the secondary limit.
- Plan: ad_140/scope_370 $130; unallocated $0

### case_112: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_204 eligible, scope_205 ineligible), the three deliveries (delivery_640/641/642), and ab-test_112, and its citations (outcome-report_1336/1338/1340, secondary-report_734/735/736) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: 863.12/112 = $7.71, 863.12/224 = $3.85, 733.60/264 = $2.78, and 80/904 = 8.85%, 55/605 = 9.09%, 72/776 = 9.28%; the plan correctly treats the opening-line and CTA change as a bundled edit that cannot be credited to either element, and its follow-up arms isolate the two elements, although calling the single-day gain 'real' slightly overstates a one-day, unreplicated result.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_172 in scope_204, which is the lowest eligible cost per outcome ($3.85) with delivery failure 8.85% within the <=10% limit, excludes the ineligible Pune scope_205 (eligible false, no max spend), and answers both parts of the question by saying what can be claimed and where repetition is and is not supported.
- Plan: ad_172/scope_204 $120; unallocated $0

### case_113: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → estimate_test_cost → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the matching records: outcome-report_1571/1573/1575 and secondary-report_855/856/857 for ad_58 and ad_61 in scope_311 and scope_312, plus ad-limit_46 capping ad_58 at $45 in scope_311, all of which match the retrieved deliveries.
- **Reasoning**: checks pass. Judge weak: The metrics recompute correctly (109/26=4.19, 109/20=5.45, 109/33=3.30; 5/53=9.43%, 9/61=14.75%), but the proposed test puts ad_58 at $28 in scope_311 even though rollout already uses ad_58's full $45 ad-limit cap, and about $28 per arm at roughly $4 per outcome yields only about 7 outcomes per arm, which the decision rule does not acknowledge.
- **Decision**: checks pass. Judge pass: Allocations of $45 to ad_58 in scope_311 and $64 to ad_61 in scope_312 respect the ad limit and scope caps and exclude the failing ad_61 in scope_311 at 14.75% against the 12% limit, and withholding the test is justified because estimate_test_cost shows ready_date 2026-04-12, after the 2026-04-10 deadline.
- Plan: ad_58/scope_311 $45, ad_61/scope_312 $64; unallocated $65

### case_114: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_372 (eligible, max_spend 160), delivery_880 and delivery_881, outcome-report_1783 and outcome-report_1781 (21 and 12 confirmed outcomes), secondary-report_949 and secondary-report_950, and ad-limit_80 applying only to ad_82.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $114.08/21 = $5.43 for ad_81 and $114.08/12 = $9.51 for ad_82, and substitution rates of 6/76 = 7.89% and 7/93 = 7.53% both meet the <=10% limit. Ranking ad_81 first is supported, and the empty comparisons and creative_recommendations do not assert anything unsupported.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_81, the lowest-CPO option with at least 10 confirmed outcomes and a passing secondary metric, and it stays within the scope_372 cap of $160 while ad_82's $80 cap does not bind. The plan answers the 'commit today' question and correctly funds no unproven ad.
- Plan: ad_81/scope_372 $160; unallocated $0

### case_115: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the right case: ad-limit_155 ($125, effective 12-16) and ad-limit_157 ($62, effective 12-16) are usable before the 12-20 deadline, ad-limit_156 (effective 12-21) is correctly excluded, and outcome-report_2930/2932 and secondary-report_1460/1461 are cited accurately.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 801.44/128 is about $6.26 per unit for ad_09, 801.44/80 is about $10.02 for ad_11, 8/408 is 1.96% and 14/553 is 2.53%, all within the 6% limit, and the efficiency comparison favors ad_09.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_09 in scope_704, the most efficient usable option, stays within the $125 budget and the effective limit, respects the late-fulfillment constraint, and answers the question of which spend can be used before the cutoff.
- Plan: ad_09/scope_704 $125; unallocated $0

### case_116: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and delivery_882/883/884 with confirmed outcome and secondary reports, and it correctly excluded the ineligible scope_375 (delivery_884) while keeping scope_373 and scope_374 as eligible options.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 586.98/90 = $6.52 for ad_72 in scope_373, 586.98/60 = $9.78 for ad_71 in scope_374, 60/600 = 10.0% and 48/600 = 8.0% invalid codes, and the excluded 733.68/126 = $5.82 is not used to fund anything.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_72 in scope_373, which is the lowest-cost eligible pair at $6.52 with an invalid-code rate of 10.0% that meets the <=10% limit, and it names ad_71 in scope_374 as the fallback, so the eligibility, cap, and secondary-limit rules are respected.
- Plan: ad_72/scope_373 $150; unallocated $0

### case_117: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the scope list (scope_706 eligible with $135 cap, scope_707 eligible with $0 cap, scope_708 ineligible) and all six deliveries, and evidence_refs cite the matching outcome and secondary report IDs such as outcome-report_2934 and secondary-report_1462.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: delivery_1393 is 627.75/153 = $4.10 and 24/488 = 4.92%, delivery_1396 is 627.75/189 = $3.32, delivery_1398 is 1185.57/261 = $4.54, and the rest reconcile the same way. The rationale correctly states that scope_707 ($3.32) cannot be funded because its max_spend is $0.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_21 in scope_706 at $4.10 per confirmed claim, which is the cheapest fundable eligible option and stays within the scope cap, with a 4.92% rejected-eligible-area rate under the 8% limit. The plan names the eligible scope as the breakdown that matters, which answers the question.
- Plan: ad_21/scope_706 $135; unallocated $0

### case_118: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_376, ad-limit_81 capping ad_38 at $77, and delivery_885/886 with confirmed outcome, invalid-rate and funnel reports, and its citations (e.g., outcome-report_1792 with 10 confirmed, secondary-report_955 at 5 of 91) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_38 is $103.95/10 = $10.39 per outcome with 5/91 = 5.49% invalid, and ad_37 is 6/97 = 6.19% with its outcome pending, so the claim that only ad_38 has proven outcomes is supported and no creative or comparison claims are made that lack evidence.
- **Decision**: checks pass. Judge pass: The plan funds only ad_38 at $77, the binding ad-limit_81 ceiling, respects the 8% invalid-rate limit and the 8-confirmed-outcome gate by not funding ad_37 (0 confirmed, settling Nov 9 after the Nov 8 deadline), and directly answers that the full $155 cannot be committed today.
- Plan: ad_38/scope_376 $77; unallocated $78.0

### case_119: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_1799 (ad_54 scope_377, 0 confirmed attended demos), outcome-report_1797 (ad_55, 30 outcomes), secondary-report_956 and _957, the ad-limit_82 $65 cap, and the scope_378 ineligibility, with no mixing of the ineligible West Coast data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $318.78/30 = $10.63, 39/216 = 18.06%, and 27/153 = 17.65%, all under the 20% limit. The creative recommendation is labeled a hypothesis because ad_54 vs ad_55 differs in both image and CTA, and the test's timing claim is supported by the confirmed-report lag seen in the records.
- **Decision**: checks pass. Judge pass: The plan commits only the $65 ad_55 allocation, which is the only confirmed cost-per-outcome option in the eligible scope and is bounded by ad-limit_82, and it excludes ad_54 (zero outcomes) and scope_378. It answers both parts of the question, committing the funding now and gating the follow-up ad_54 test on a settled zero count and the $10.63 benchmark, with the remaining $65 left unallocated for stated reasons.
- Plan: ad_55/scope_377 $65; unallocated $65

### case_121: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope records (scope_319 max $91, scope_320 max $70), ad-limit_58 capping ad_92 at $52 in scope_319, and the delivery and outcome reports for ad_92 and ad_93, and its citations (outcome-report_1595, secondary-report_867, etc.) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_798 gives $92/26 = $3.54 and 4/53 = 7.55%, delivery_799 gives $4.84 and 8.16%, and delivery_800 gives $2.79 and 13.11%, and the proposed size-cue-first test changes only the opening copy line with a 7-day return window that cannot settle before Sep 26.
- **Decision**: checks pass. Judge pass: The plan funds ad_92 at its $52 ad limit and ad_93 at the $70 New York cap, excludes the 13.11% ad_93 California pair under the 10% limit, and leaves $62 unallocated because California has only $39 of room, so the $54 two-arm media need is not met and the test is correctly not funded, with explicit switching criteria given.
- Plan: ad_92/scope_319 $52, ad_93/scope_320 $70; unallocated $62

### case_122: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for this case: scope_325 and scope_326, the ad-limit record ad-limit_67 capping ad_102 at $68, the three delivery outcome and secondary reports, and an empty A/B test list; evidence_refs cite these IDs correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: outcome-report_1613 gives $106/21 = $5.05 for ad_102 LA, outcome-report_1615 gives $106/15 = $7.07 for ad_101 OC, and secondary-report_878 gives 6/56 = 10.71%, failing the 8% limit, so ad_101 LA is correctly excluded despite its $3.79 cost.
- **Decision**: checks pass. Judge pass: The plan funds ad_102 LA at its $68 ad limit and ad_101 OC at its $71 scope cap, leaving $37 unallocated (176 − 139), and correctly concludes that neither a two-arm test needing $54 nor the $18 LA scope room can fund the $27-per-arm minimum; it also gives the comparison, switch rule, and deadline assessment the question asked for.
- Plan: ad_102/scope_325 $68, ad_101/scope_326 $71; unallocated $37

### case_123: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad_176 (outcome-report_1378, secondary-report_756), the ad_102 control (outcome-report_1376, secondary-report_755), the ineligible scope_218 ad_101 records, and ab-test_123, all of which match the retrieved deliveries and comparison.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 606.06/162 = $3.74 and 606.06/78 = $7.77, and cancellation rates of 36/480 = 7.5% and 28/424 = 6.6% match the records. The plan correctly credits only the bundled opening-line-plus-CTA edit, since arm_02 changed both elements together, and proposes separate single-element arms to isolate them.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_176 in the only eligible scope, scope_217, which has the lowest cost per fulfilled featured tiramisu order among eligible options ($3.74) and meets the 8% cancellation limit (7.5%). The plan answers both halves of the question: what can be claimed (the combined edit only) and where it can be repeated (Los Angeles only, since Orange County is ineligible).
- Plan: ad_176/scope_217 $135; unallocated $0

### case_124: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The final plan cites only records the tools returned at as_of (case_124, scope_381, scope_382, ad-limit_83, outcome-report_1811/1813/1815, secondary-report_962/963/964), and the rejected brief and creative citations were removed.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_114 $454.85/50 = $9.10 and 40/535 = 7.48%; ad_113 scope_381 48/648 = 7.41% with 0 confirmed projects), but calling the copy difference 'the only element that isolates the change' overstates an uncontrolled cross-ad comparison between ad_113 and ad_114.
- **Decision**: checks pass. Judge pass: The plan funds only ad_114 in eligible scope_381 at $72, matching the ad-limit_83 cap, excludes the ineligible scope_382, holds ad_113 at zero settled verified projects, and answers the question by proposing the follow-up copy test (conditional on the zero-count note) without funding it before settlement.
- Plan: ad_114/scope_381 $72; unallocated $73

### case_126: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope, ad-limit, delivery, outcome, A/B, creative, and segment records for ad_198 and ad_199, and its evidence_refs point to the right IDs (ad-limit_807 for ad_199, ad-limit_808 for ad_198, video-segment_546 to 548 for the ad_199 opening).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $801.90/53 = $15.13 and 36/558 = 6.45% for ad_199, $801.90/39 = $20.56 and 45/612 = 7.35% for ad_198, and the $5.43 gap is correct; the retention figures 79.0% and 78.5% and the 66 CTA clicks match video-segment_546 and _547.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_199 in eligible scope_1120 (within max_spend_usd 145), excludes the ineligible West Coast scope_1121, cites the 00:00-00:01 group-chat card copy as the rollout-ready detail, and gives a single follow-up test with a decision rule that answers the question.
- Plan: ad_199/scope_1120 $145; unallocated $0

### case_127: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_1122 and scope_1123 records, ad-limit_795 and ad-limit_796, delivery_2018 and delivery_2019, ab-test_127, and the creative and segment records for ad_196 and ad_197, and its citations (outcome-report_5226/5227, secondary-report_2080/2081, video-segment_531–536) point to those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (599.76/19 = $31.57, 599.76/26 = $23.07, 25/340 = 7.35%, 24/372 = 6.45%), and the claim that the 19-vs-26 gap cannot be credited to the proposition alone is supported by the differing CTA and footage. However, the proposed proposition-first test gives no cost or timing, allocates the full $145 to ad_196 so no test budget remains, and its seven-day settlement cannot finish before the 2026-03-17 deadline, while its decision rule compares against the historical $31.57 rather than a concurrent control.
- **Decision**: checks pass. Judge pass: Only ad_196 in scope_1122 is funded at $145, which equals the scope cap and the request budget, and this is the only bookable option because ad-limit_796 blocks ad_197 on its priced footage at 00:07–00:11, with Houston (scope_1123) excluded as ineligible. The plan cites the 00:03 'Same phones. New plan.' card and the 'Learn More' caption line, and the reported 7.35% transfer failure meets the 10% limit.
- Plan: ad_196/scope_1122 $145; unallocated $0

### case_128: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Twin Cities scope_133 (eligible) and Chicago scope_134 (ineligible), the delivery and outcome records for ad_09, ad_145 and ad_11, and the ab-test_128 comparison, and its citations (outcome-report_1120, secondary-report_621, outcome-report_1122, secondary-report_622) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 is 91 units with 35/637 = 5.49% late-gift, ad_145 is 154 units with a pending secondary, and $814.87/91 ≈ $8.95 and $814.87/154 ≈ $5.29 are correct. The A/B test varied only the caption opening line with other elements held fixed, which supports the creative claim.
- **Decision**: checks pass. Judge pass: All $125 goes to ad_09 in eligible scope_133, the only option with a confirmed late-gift rate at or below 6%, and ad_11 in ineligible Chicago is excluded. The plan answers the question: the edit (ad_145) cannot be applied to the next flight because its secondary settles 2026-12-23, after the 2026-12-22 deadline.
- Plan: ad_09/scope_133 $125; unallocated $0

### case_129: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scope_383, ad-limit_84, delivery_896/897, and outcome/secondary reports cover the ads that matter, and the plan's citations (outcome-report_1819, secondary-report_966, outcome-report_1820, ad-limit_84) point to those records correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_897 gives $108.27/11 = $9.84 CPO and 6/103 = 5.83% failed delivery, and ad_24's 7/120 = 5.83% also matches, while its outcome is pending with a null count, so 'zero confirmed so far' is a slight overstatement but does not change the 9-outcome rule result.
- **Decision**: checks pass. Judge pass: The plan funds only ad_25 at $70, which respects the ad-limit_84 cap effective 2026-02-17, holds ad_24 back under the 9-confirmed-outcome rule (its review settles 2026-02-22, after the 2026-02-21 deadline), and leaves $70 unallocated; the answer to 'commit the last $140?' is implied by the $70 allocation rather than stated outright, but the decision is clear.
- Plan: ad_25/scope_383 $70; unallocated $70.0

### case_131: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the three Apple deliveries (delivery_2021, delivery_2022, delivery_2023), the Best Buy delivery_2024 reference extract, the scope list with eligibility, and the peer ad_10 copy, and the plan's evidence_refs cite matching report IDs such as outcome-report_4246 and outcome-report_4253.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 has 200 net units from 370 ordered with 2.7% (10/370) late fulfillment, ad_11 has 160 from 500 with 4.0% (20/500), ad_09 CTR is 2.95% with 1870 clicks, and $4.08 per unit equals $815.2/200 on reference spend.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_09 in scope_1125, the only eligible scope with max_spend $125, which has the higher net fulfilled count (200 vs 160) at equal $815.2 spend and passes the 6% secondary limit, and the plan explicitly rules out Best Buy as an engagement benchmark, answering the question.
- Plan: ad_09/scope_1125 $125; unallocated $0

### case_132: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope list (scope_1127 eligible, scope_1128 ineligible), delivery metrics for ad_09, ad_11 and ad_145, and all three creatives, and its evidence_refs cite those records correctly.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (170 units and 4.17% for ad_09 at 20/480, 170 for ad_11 at 9/306 = 2.94%, 230 for ad_145 at 27/729 = 3.7%), but the hero-image reference quotes a headline, 'The most accurate heart rate sensing in a wearable.', and a 'red heart-rate screen' that do not appear in any retrieved ad_copy or creative text.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_09 in eligible scope_1127, which ties ad_11 on 170 net units but is the only one of the two whose creative meets the Apple Watch close-up requirement, and it meets the 6% late-fulfillment limit at 4.17%. It excludes ad_145 because its only scope is ineligible, and it answers the pickup-lead question with a clear no.
- Plan: ad_09/scope_1127 $125; unallocated $0

### case_133: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_1129 is marked ineligible, scope_1130 is the only eligible scope, and outcome-report_4261 and outcome-report_4263 match the $4.60 and $5.75 cost-per-outcome figures (276.24/60 and 276.24/48).
- **Reasoning**: checks pass. Judge pass: The metrics match the records (ad_54 18.42% no-show from secondary-report_2089, ad_55 15.69% from secondary-report_2090), and the claim that delivery_2031 is not comparable is supported by its unavailable outcome and no-show fields. The ad_54 versus ad_55 comparison is only a same-scope, same-day pair with no isolating test, but the plan does not overstate it.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_54 in eligible scope_1130, which is within the $130 scope max and budget, and its 18.42% no-show rate meets the 20% limit. It answers both parts of the question: delivery_2031 is rejected as a benchmark, and spend goes to the lowest-cost eligible option.
- Plan: ad_54/scope_1130 $130; unallocated $0

### case_134: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_142 eligible, scope_143 ineligible), delivery metrics for ad_21, ad_148 and ad_23, and the ab-test_134 record, and every evidence_refs entry points to a retrieved record or report ID.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_148 is 506.16/150 = $3.37 with 42/642 = 6.54%, and ad_21 is 506.16/66 = $7.67 with 48/660 = 7.27%, and the plan correctly declines to credit the opening line or CTA individually because both changed together in one market and one day.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_148 on eligible scope_142, which has the lowest cost per confirmed claim among fundable options at 6.54% secondary (within the <=8% limit), and ad_23's cheaper $2.39 is correctly excluded because scope_143 is ineligible.
- Plan: ad_148/scope_142 $135; unallocated $0

### case_135: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The refs cite the correct records: outcome-report_1825 and secondary-report_968 for ad_61 (68 outcomes, 32 of 344 failures), outcome-report_1826 and secondary-report_967 for ad_58, and outcome-report_1828 for the excluded Sydney scope_385 result, which matches the delivery and funnel data.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 388.88/68 = $5.72 and 388.88/52 = $7.48 cost per outcome, and 32/344 = 9.30% and 36/384 = 9.38% failure rates, both under the 12% limit; the rationale correctly explains the scheduled-versus-confirmed gap as scheduled posts not being confirmed on both channels.
- **Decision**: checks pass. Judge pass: All $135 goes to ad_61 in eligible scope_384, which has the lowest cost per confirmed cross-post ($5.72 vs $7.48), meets the failure limit, stays within scope_384's max_spend of $135, and the ineligible Sydney result is correctly excluded.
- Plan: ad_61/scope_384 $135; unallocated $0

### case_138: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The retrieved scopes (scope_295 and scope_296), the ad_21 London cap and signed production note in ad-limit_22, and the three delivery outcome and secondary reports match the plan's citations; the unexamined creative is not something the question explicitly asked to inspect, since it asked for pricing and settlement timing from the production note.
- **Reasoning**: checks pass. Judge pass: The metrics check out against the records: 112/24 = 4.67 (outcome-report_1523), 3/51 = 5.88% (secondary-report_831), 112/18 = 6.22 (outcome-report_1525), 3/48 = 6.25% (secondary-report_832), 112/31 = 3.61 and 6/59 = 10.17% (secondary-report_833), and the 2-day delivery-plus-review schedule from 2026-12-10 gives the 2026-12-13 ready date.
- **Decision**: checks pass. Judge pass: The plan funds ad_21 in scope_295 at its 58 USD cap and ad_23 in scope_296 at its 77 USD cap, excludes the 10.17% ad_23 London variant that breaches the 8% limit, prices the 2 x 23 USD London test at 46 USD so the total of 181 USD fits the budget, and states that the test settles on 2026-12-13, after the 2026-12-11 decision deadline, so it cannot inform this rollout.
- Plan: ad_21/scope_295 $58, ad_23/scope_296 $77; unallocated $46

### case_139: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_386 (the only eligible scope), ad-limit_85 for ad_42, and the confirmed outcome and secondary reports (outcome-report_1831, secondary-report_971, outcome-report_1832, secondary-report_970) that match delivery_901 and delivery_902.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $72.82/11 retained orders is $6.62, 2/27 is 7.41%, and 2/28 is 7.14%, and ad_41's pending primary is correctly left unscored with 0 confirmed outcomes.
- **Decision**: checks pass. Judge weak: The plan books $80 on the assumption that ad-limit_85's $80 ceiling applies only to the new booking, but that ceiling is for the same ad_42 line in scope_386 that already spent $72.82 (delivery_902), so if it is cumulative the $80 allocation breaches the cap; the plan flags this yet still books $80 instead of the roughly $7 that would be safe.
- Plan: ad_42/scope_386 $80; unallocated $80.0

### case_140: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics, and empty A/B and peer-ad lists, and cited delivery_2035 (scope_1132, ineligible, outcome unavailable), outcome-report_4270, and secondary-report_2092 correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 460.86/102 = $4.52 for delivery_2032, 18/246 = 7.32%, 460.86/78 = $5.91 for delivery_2033 with 18/282 = 6.38%, and 542.76/162 = $3.35 with 54/690 = 7.83% for delivery_2034, and the rationale correctly treats delivery_2035 as unusable as a benchmark.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_113 in the only eligible scope with a verified outcome (scope_1133, $4.52 per verified project, 7.32% failure within the 10% limit), which is the lowest eligible cost per outcome and answers both parts of the question.
- Plan: ad_113/scope_1133 $145; unallocated $0

### case_141: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_387 is the only eligible scope (scope_388 has eligible false and null max_spend), and outcome-report_1835/1837 and secondary-report_972/973 match delivery_903 and delivery_904 exactly, with no dedup concern visible in the confirmed reports.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 898.7/210 = $4.28 and 45/500 = 9.0% for ad_102, and 898.7/160 = $5.62 and 45/750 = 6.0% for ad_101, so ad_102 is cheaper but fails the 8% cap while ad_101 passes and is the correct funded creative.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_101 in scope_387, which respects the eligibility, scope cap, and <=8% cancellation limit, and it directly answers which creative earns the next $135.
- Plan: ad_101/scope_387 $135; unallocated $0

### case_142: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, and all four delivery records (delivery_2036 through delivery_2039), and the evidence_refs cite matching IDs such as outcome-report_4279, secondary-report_2095, and scope_1135.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2036 $1563.30/330 = $4.74, delivery_2037 $1563.30/270 = $5.79, delivery_2038 $1841.25/480 = $3.84, and substitution rates 45/555 = 8.11%, 75/960 = 7.81%, and 105/1365 = 7.69% all reproduce, while delivery_2039 correctly has no retained-order outcome.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_127 in scope_1136, the only eligible scope with a confirmed retained-order result, which has the lowest fundable cost per outcome ($4.74) and passes the 10% substitution limit (8.11%), and the plan states clearly that the past reports are not usable benchmarks.
- Plan: ad_127/scope_1136 $160; unallocated $0

### case_143: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct campaign brief, scope_1385 and scope_1386 records, ad-limit_498 and ad-limit_499 (both effective 2026-02-03), and delivery_2381 and delivery_2382, and its citations (outcome-report_4998, secondary-report_2392, outcome-report_5000, secondary-report_2393) match those records; the only soft point is that the delivery records are dated 2025-09-28, which the plan does not flag as old.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_113 is 516.95/85 = $6.08 and ad_114 is 516.95/55 = $9.40, failure rates are 34/442 = 7.69% and 35/470 = 7.45%, and the ad-level caps of $82 and $63 sum to the $145 shared cap, so the creative recommendation to test workflow-check timing is isolated to that single element with fixed audience, placement and spend.
- **Decision**: checks pass. Judge pass: The allocation of $82 to ad_113 and $63 to ad_114 totals $145 with zero unallocated, stays within scope caps of $110 and $90 and the shared cap, uses the 2026-02-03 limits rather than the 2026-02-08 $145 limit that falls after the deadline, and both ads meet the <=10% verification-failure limit; the timing test is proposed with a clear decision rule and awaits approval, as the question asked.
- Plan: ad_113/scope_1385 $82, ad_114/scope_1386 $63; unallocated $0

### case_145: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_749 ($28 contribution) and ad-limit_751 ($18) for scope_389, outcome-report_1844 (221 of $1,480.87) and outcome-report_1843 (289 of $1,480.87), and secondary-report_975 (102/1,428) and secondary-report_976 (119/1,700), with scope_390 correctly marked ineligible.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 221/1480.87×125 = 18.66, rounded to 18 orders; 18×($28−$2)−$125 = $343. For ad_93, 289/1480.87×125 = 24.4, rounded to 24; 24×($18−$2)−$125 = $259. Return rates of 7.14% and 7.0% match 102/1428 and 119/1700, and the rationale makes the comparison explicitly even though the comparisons array is empty.
- **Decision**: checks pass. Judge pass: Both ads pass the ≤10% settled return-rate limit and scope_389 is eligible, so the plan correctly picks ad_92 ($343 vs $259 net value) for the full $125 reservation with zero unallocated, which follows the at-most-one and net-value rules.
- Plan: ad_92/scope_389 $125; unallocated $0

### case_147: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan relies on the correct records: delivery_909 and delivery_910 for scope_391 with their confirmed outcome and secondary reports (outcome-report_1848/1850, secondary-report_978/979), and scope_392 is correctly flagged as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_55 is $307.44/56 = $5.49 with an 18% no-show rate, and ad_54 is $307.44/76 = $4.05 with 21%, which correctly fails the 20% cap.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_55 in eligible scope_391, which is the cheapest attended-demo option that meets the no-show cap and stays within the scope's max_spend of $130, answering the question as asked.
- Plan: ad_55/scope_391 $130; unallocated $0

### case_148: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, both eligible scopes (scope_721 and scope_722), the ad_46 zero cap (ad-limit_181), the ad_47 $60 cap (ad-limit_183), the announced Aug 24 limit (ad-limit_182), and the delivery records for ad_46 (delivery_1412, outcome-report_2973) and ad_47 (delivery_1413, outcome-report_2975) that the plan cites.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1413 is $496.85/60 = $8.28 per download and 22/384 = 5.73% failed delivery, and delivery_1412 is $496.85/90 = $5.52 and 18/324 = 5.56%, all within the 8% limit; the plan correctly treats ad_46's zero cap as blocking it and the Aug 24 limit as unusable before the Aug 23 deadline.
- **Decision**: checks pass. Judge pass: Allocating $60 to ad_47 in scope_722 respects its ad-level cap, the $0 cap on ad_46 rules out the better $5.52 option before the deadline, and the remaining $60 has no qualifying funded ad with confirmed results, so leaving it unallocated is correct and answers the question of which spend is usable.
- Plan: ad_47/scope_722 $60; unallocated $60.0

### case_149: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites scope_393, ad-limit_86, delivery_912/913 and the outcome and secondary reports (outcome-report_1857/1855, secondary-report_981/982), which are the records relevant to the question; the list_ab_tests result was empty and the other campaign ads had no deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 110.51/19 = $5.82 and 110.51/10 = $11.05 per outcome, and 11/151 = 7.28% and 7/86 = 8.14% publish failure, all within the 10% limit.
- **Decision**: checks pass. Judge pass: Funding ad_131 with the full $120 is the best confirmed cost per outcome, it clears the 8-outcome threshold with 19 outcomes, the 10% secondary limit is met, ad_132's $60 cap is respected by allocating it nothing, and the plan answers the commit-today question.
- Plan: ad_131/scope_393 $120; unallocated $0

### case_150: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right scopes (scope_723, scope_724), ad limits ad-limit_184/185, and confirmed outcome and secondary reports (outcome-report_2977/2979/2981, secondary-report_1483/1484/1485) that match the retrieved deliveries; ads ad_52, ad_53 and ad_159 have no eligible scope or delivery records in the evidence, so omitting them is reasonable.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: delivery_1414 gives 184×$26−$589.20=$4,194.80, delivery_1415 gives 136×$26−$589.20=$2,946.80, delivery_1416 gives 112×$26−$626=$2,286, and the late-delivery rates 32/544, 36/660 and 49/903 match; the planning-deck 184 credit for ad_51 (outcome-report_2982) is correctly flagged as unconfirmed.
- **Decision**: checks pass. Judge pass: The plan funds ad_50 in scope_723 at $62 and ad_51 in scope_724 at $35, which is the highest-net-per-dollar option in each eligible scope ($7.12 vs $5.00 in scope_723, and scope_724 has no alternative creative), stays within scope and ad caps and the $125 budget, meets the ≤8% late-delivery limit for both, and leaves $28 unallocated only because caps bind.
- Plan: ad_50/scope_723 $62, ad_51/scope_724 $35; unallocated $28

### case_151: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_394 and ineligible scope_395 plus the three deliveries (delivery_914, delivery_915, delivery_916), and its citations match the report IDs and values in the records, such as secondary-report_984 at 6.0% (18 of 300).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_123 in scope_394 is 36/400 = 9.0% and fails the 8% cap, while ad_124 is 18/300 = 6.0% and passes, with net values of $4,162.76 and $2,692.76 as reported. The plan's inference that scope_395 is ineligible because of its tablet device is consistent with the scope record, which shows eligible:false and max_spend_usd null.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_124 in eligible scope_394 at the scope's $155 cap, and it is the highest-net-value option that satisfies the 8% return limit, so the plan follows the net_value objective and the secondary limit and answers which creative earns the next $155.
- Plan: ad_124/scope_394 $155; unallocated $0

### case_152: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scopes, brief, and delivery metrics, and correctly flags delivery_2043 as unusable because it ran in ineligible scope_1138 with outcome-report and return rate unavailable, which matches the delivery and scope records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_33 328.55/100 = $3.29 and 10/165 = 6.06%; ad_34 328.55/80 = $4.11 and 15/220 = 6.82%), but the proposed ad_33 vs ad_34 comparison allocates zero spend to ad_34, so the test arm cannot produce the confirmed data its decision rule needs, and it gives no cost or timing for the test.
- **Decision**: checks pass. Judge pass: Funding the full $150 to ad_33 in the only eligible scope_1139 respects the $150 max_spend, the 10% return limit, and the cost_per_outcome objective, since ad_33's $3.29 beats ad_34's $4.11, and it directly answers the benchmark and where-to-spend questions.
- Plan: ad_33/scope_1139 $150; unallocated $0

### case_153: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved delivery, scope, ad-limit and report records are cited correctly (e.g., outcome-report_1565 for ad_54 NE at $4.08, secondary-report_854 for ad_55 NE at 23.33%), but the $60 test cost and Jan 20 ready date that drive the no-test decision have no supporting evidence_ref after estimate_test_cost was removed.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $102/25 = $4.08 and 9/52 = 17.31% for ad_54 NE, $102/20 = $5.10 for ad_55 WC, and $102/32 = $3.19 with 23.33% no-show for ad_55 NE, which correctly fails the 20% limit; the $48 media plus $12 setup = $60 test cost exceeds the $43 remainder.
- **Decision**: checks pass. Judge pass: The plan funds ad_54 NE at its $80 ad-limit (under the $98 scope cap) and ad_55 WC at $73, totaling $153 within the $196 budget; it excludes ad_55 NE for breaching the no-show limit, and it answers the test, switching-rule, and budget/deadline questions.
- Plan: ad_54/scope_309 $80, ad_55/scope_310 $73; unallocated $43

### case_155: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_398 eligible, scope_399 ineligible), delivery metrics for ad_123 and ad_124 in both scopes, and both creatives, and its citations (e.g., outcome-report_1872, secondary-report_989) point to those records.
- **Reasoning**: checks pass. Judge fail: The core metrics check out (160×$42−$856.88=$5,863.12; 28/488=5.74%; 112×$42−$856.88=$3,847.12), but the rationale says the highest placed count is ad_123 in Osaka with 384, which contradicts the records: ad_123 in New York placed 488 orders (outcome-report_1871), the highest count.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_123 in eligible scope_398, which is within its max_spend_usd of $155, ranks highest on net_value among eligible options ($5,863.12 vs $3,847.12), and keeps both return rates under the 8% limit, so the decision follows the net_value objective and answers the question.
- Plan: ad_123/scope_398 $155; unallocated $0

### case_156: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list with ad limits, and all three delivery records (delivery_1417 to 1419) with their outcome and secondary reports, and the evidence_refs point to those IDs (e.g., outcome-report_2984, outcome-report_2986, outcome-report_2988, outcome-report_2989).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 187 units on $1,090.65 (about $5.83 per unit) for ad_09 in scope_725, 121 for ad_11 in scope_725, and 88 on $1,158.85 for ad_11 in scope_726, with late fulfillment of 2.41%, 3.7% and 3.45%, all within the 6% limit. The creative recommendation correctly identifies the 187 figure as the planning-deck credit for delivery_1418 rather than a net fulfilled count.
- **Decision**: checks pass. Judge pass: The plan allocates $62 to ad_09 in scope_725 (the scope cap binds) and $35 to ad_11 in scope_726 (its scope cap), totaling $97 with $28 unallocated, which respects the $125 budget and the caps. The ad_09 choice is the best available per-dollar option on the objective, and the plan answers which version, where and how much.
- Plan: ad_09/scope_725 $62, ad_11/scope_726 $35; unallocated $28

### case_157: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the scope list (scope_1141 eligible, scope_1142 ineligible), the delivery metrics for ad_97, ad_98 and ad_99, and the creatives for all three ads, and its citations match the records, e.g. outcome-report_4297 (114 orders, $513.18 spend) and secondary-report_2102 (24 of 342 installs, 7.02%).
- **Reasoning**: checks pass. Judge pass: The metrics check out: $513.18/114 = $4.50 for both ad_97 and ad_98, 24/324 = 7.41% and 24/342 = 7.02%, and the 130-order projection is 130/4.50 ≈ 29. The claim that cue position is unproven holds because the proposed test is the only comparison and no completed test exists in the record.
- **Decision**: checks pass. Judge pass: The plan funds ad_98 in scope_1141 with the full $130, which equals the scope cap, meets the 10% uninstall limit at 7.02%, ties ad_97 on cost, and is the only candidate with browsing wording and a phone visual, so it satisfies the placement rule. It answers both parts of the question by naming what to keep visible and stating that the earlier-cue effect is untested.
- Plan: ad_98/scope_1141 $130; unallocated $0

### case_158: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the only eligible scope (scope_1387) and the confirmed delivery, outcome, and secondary reports for ad_123 (delivery_2383, outcome-report_5002, secondary-report_2394) and ad_124 (delivery_2384, outcome-report_5004, secondary-report_2395), which are the two products the question compares.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 220 × $22 = $4,840 and 176 × $25 = $4,400 with net values of $3,843.07 and $3,403.07 equal to those minus the $996.93 spend, and the return rates 44/858 = 5.13% and 30/720 = 4.17% are correct, so ad_123 leads on the signed-contribution calculation the request specified.
- **Decision**: checks pass. Judge pass: The full $155 allocation to ad_123 respects the scope's max_spend_usd of 155, both ads meet the ≤8% return-rate limit, and the plan directly answers that ad_123 should lead.
- Plan: ad_123/scope_1387 $155; unallocated $0

### case_160: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_2050 for the Lindt reference, ad_21 and ad_23 at scope_1144 with their outcome and secondary reports, and scope_1145 correctly excluded as ineligible, and each citation points to a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1135.40/140 = 8.11 for ad_21 (outcome-report_4301), 1135.40/100 = 11.35 for ad_23, 19/475 = 4.0% and 30/520 = 5.77% for the secondary, and 735.84/72 ≈ 10.22 for Lindt's paid-order outcome, which the plan correctly marks as not comparable to confirmed claims.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_21 at scope_1144, which is eligible with max_spend $135 and has the lower cost per confirmed claim ($8.11 vs $11.35), and both variants meet the <=8% rejected-area limit, so the plan follows the cost_per_outcome objective and answers both the Lindt target question and the spend question.
- Plan: ad_21/scope_1144 $135; unallocated $0

### case_161: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_208 (eligible), scope_209 and scope_210 (ineligible), all four campaign deliveries, ab-test_161 and both ad creatives, and its citations (outcome-report_1350, secondary-report_741, outcome-report_1352, outcome-report_5217, secondary-report_742, secondary-report_2500) match those records.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (arm_02: 113 orders on $638.85 = $5.65, 57/545 = 10.46%; arm_01: $9.83, 50/535 = 9.35%), but the rationale's claim that ad_92 is the only ad-scope pair meeting the 10% limit is contradicted by delivery_650 (ad_93 in scope_209, 9.47%, meets_limit true); the correct basis is that ad_93's scope is ineligible.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_92 in eligible scope_208, which is the only eligible option, keeps the incumbent because the size-check ad_173 fails the 10% return limit, states that the size cue lifts orders but adds returns, and proposes a fit-cue follow-up with an explicit decision rule.
- Plan: ad_92/scope_208 $125; unallocated $0

### case_162: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Greater London scope_1146 (eligible), the ad_75 and ad_76 ad-limit records, the delivery and outcome/secondary reports for ad_75, ad_76 and ad_169, and the creative copy, and its evidence_refs point to these records correctly.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_75 $455.64/72 = $6.33 and 42/300 = 14.0%; ad_76 39/273 = 14.29%; ad_169 $515.28/108 = $4.77), and the caption/Learn More guidance follows from ad-limit_686, but the image_title reference quotes "RENAULT KANGOO VAN" and "KANGOO VAN" on the vehicle, which appears in none of the retrieved creative views (each shows only [image]), so that detail is unsupported.
- **Decision**: checks pass. Judge pass: The plan reserves exactly $155 on ad_75 in the eligible scope_1146, which matches the scope and ad limits, keeps both no-show rates under the 18% limit, and rejects ad_169 because its West Midlands scope_1147 is ineligible, while ad_75 and ad_76 tie on $6.33 per outcome and ad_75 is chosen for its Learn More destination match.
- Plan: ad_75/scope_1146 $155; unallocated $0

### case_164: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_delivery_metrics → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope_400 signed reconciliation for ad_05 (outcome-report_1881, 17 counts, secondary-report_993) and the ad_01 dashboard export (outcome-report_5212, 27 counts), and its evidence_refs cite these correct IDs and values, with the Toronto scope_401 correctly flagged as ineligible.
- **Reasoning**: checks fail (ad_01/scope_400 primary None does not match the records [4.14]). Judge pass: The ad_05 math checks out: $111.83/17 = $6.58 and 10/104 = 9.62%. The claim that ad_01's 27 count is a rolling 14-day dashboard that includes repeated households and pending checks, so it cannot be compared with the signed count, matches the outcome-report_5212 measurement definition, and the null primary for ad_01 is a defensible presentation of that unsigned figure.
- **Decision**: checks pass. Judge pass: Funding ad_05 in eligible scope_400 with the full $120 respects the scope max_spend of $120 and the <=12% rejection limit (9.62%), and it follows the rule that only the latest signed seven-day reconciliation counts, so the funding choice is correct and the question's ask of which creative to fund is answered.
- Plan: ad_05/scope_400 $120; unallocated $0

### case_165: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the campaign_29 brief, scope_1388 and scope_1389, the ad-limit records ad-limit_502 ($72) and ad-limit_503 ($53) effective 2026-10-05, the delivery and outcome reports for ad_135 and ad_136, and both creatives, and its citations point to these records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 438.06/96 = $4.56 and 438.06/60 = $7.30 for cost per outcome, and 46/506 = 9.09% and 27/258 = 10.47% for failure rate; the proposed control-versus-variant test changes only the pre-demo test-result element and holds the audience, CTA, spend and window fixed.
- **Decision**: checks pass. Judge pass: The allocation of $72 to ad_135 and $53 to ad_136 sums to the $125 shared cap, puts the cheaper $4.56 outcome first, excludes the not-yet-effective ad-limit_504 ($125 from 2026-10-10) and the superseded $133 cap, and both ads meet the 12% secondary limit.
- Plan: ad_135/scope_1388 $72, ad_136/scope_1389 $53; unallocated $0

### case_166: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: campaign_24 brief, scope_223 (eligible, max spend 145) and scope_224 (ineligible), delivery_669/670/671, ab-test_166 with both arms, and the ad_113 and ad_179 creatives, with citations pointing to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_179 is 1050.30/225 = $4.67 with 63/738 = 8.54% failure, ad_113 is 1050.30/99 = $10.61 with 99/1125 = 8.8% failure, and the ab-test holds all other elements fixed so the caption opening line is isolated.
- **Decision**: checks pass. Judge pass: The plan allocates the full 145 to ad_179 in the only eligible scope_223, which respects the max spend, keeps both arms within the 10% failure limit, and answers both parts of the question by limiting the claim to one Northeast test and ruling out a West Coast repeat because scope_224 is ineligible.
- Plan: ad_179/scope_223 $145; unallocated $0

### case_168: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_404 and scope_405 eligibility, ad_29's effective $72 ad-limit, and the settled outcome, secondary, and funnel reports for ad_28 and ad_29, and the cited IDs match those records.
- **Reasoning**: checks pass. Judge weak: The primary and secondary figures recompute correctly ($558.95/60 = $9.32 for ad_29; 20/254 = 7.87% and 24/318 = 7.55%), but the proposed revision's headline 'Same phones. New plan.' is attributed to ad_29 even though the retrieved ad_29 record contains only body copy and no headline, and the test bundles headline, CTA and format so no single element is isolated.
- **Decision**: checks pass. Judge pass: The plan funds only ad_29 in the eligible scope_404 at the $72 ceiling, leaves $73 unallocated, excludes the ineligible scope_405, confirms the ad_28 settled zero-outcome condition that permits a follow-up test, and answers both what to commit now and what should happen to the test.
- Plan: ad_29/scope_404 $72; unallocated $73.0

### case_169: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, six scopes, six deliveries and A/B tests, and its cited records match: outcome-report_3013 is ad_47 in scope_733 with 63 downloads and secondary-report_1500 is 27 of 429 (6.29%).
- **Reasoning**: checks pass. Judge pass: All twelve reported metrics recompute from the records: ad_47 in scope_733 is $231.81/63 = $3.68 and ad_46 in scope_734 is $618.21/60 = $10.30, and the failed-delivery rates match numerator/denominator; the rationale correctly names device/placement as the breakdown that matters.
- **Decision**: checks pass. Judge pass: The plan allocates $120 to ad_47 in scope_733, the only eligible scope with room, at the $120 max_spend cap, and it correctly excludes scope_734 (ineligible Android) and scope_732 ($0 cap) while meeting the 8% secondary limit.
- Plan: ad_47/scope_733 $120; unallocated $0

### case_170: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope_1149/1150 records, delivery_2054, delivery_2055, delivery_2056 and the Square peer delivery_2057 (ad_110), and its citations (outcome-report_4316, secondary-report_2110, outcome-report_4323) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 427.85/90 = $4.75 for ad_107, 427.85/70 = $6.11 for ad_108, 0/175 and 0/230 misrouting, and the Square peer is correctly treated as a different brand and outcome, so no engagement target is derived from it; the ad_110 copy idea is labelled as untested and cites its source.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_107 in eligible scope_1149 (max_spend_usd $140), which has the lowest confirmed cost per outcome ($4.75) among eligible options, meets the <=2% misrouting limit, and ad_108 in ineligible scope_1150 ($3.60) is correctly excluded, answering both the target and spend questions.
- Plan: ad_107/scope_1149 $140; unallocated $0

### case_171: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad_68 in scope_1151 (outcome-report_4327, secondary-report_2114), ad_67 (outcome-report_4325, secondary-report_2113), and the eligible scope_1151 with max_spend 145, and it correctly excludes ad_70 because scope_1152 is ineligible.
- **Reasoning**: checks pass. Judge weak: The metrics check out (546.98/119 ≈ $4.60 and 21/350 = 6.0% for ad_68), but the proposed availability-first test has no cost, no budget from the $360 testing allowance (the full $145 goes to ad_68 with 0 unallocated), and no timing against the 2026-12-21 deadline, and the claim that ad_68's frames 'open on the festive montage' is not supported by any retrieved segment data (get_video_segments returned empty).
- **Decision**: checks pass. Judge pass: Funding ad_68 with the full $145 in scope_1151 is correct: it is the only ad whose copy (ad_68 'Picking up drinks for the weekend? Check whether...available from your retailer') meets the weekend-plus-availability placement requirement, ties ad_67 at $4.60 on cost, and stays under the 8% cancellation limit at 6.0%.
- Plan: ad_68/scope_1151 $145; unallocated $0

### case_172: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right campaign, brief, scope, delivery, and outcome records, and its citations match them, including delivery_932 showing ad_75 scope_406 with a settled count of 0 and outcome-report_1901 showing ad_76 with 44 outcomes.
- **Reasoning**: checks pass. Judge weak: The numbers check out (533.04/44 = $12.11, 72/452 = 15.93%, 38/244 = 15.57%), but the plan credits ad_76's copy and CTA for the outcome gap even though ad_75 and ad_76 differ in image, copy, and CTA together, so no element is isolated by a test.
- **Decision**: checks pass. Judge pass: The plan commits $77 to ad_76 in eligible scope_406, which respects the effective $77 ad-limit and the 18% no-show limit, excludes ineligible scope_407, and answers the question by stopping ad_75 and proposing a test with a clear switch rule.
- Plan: ad_76/scope_406 $77; unallocated $78

### case_173: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_736 is the only eligible scope in list_scopes, and outcome-report_3025, secondary-report_1506, outcome-report_3023 and secondary-report_1505 match delivery_1437 and delivery_1436 exactly, with the ineligible-scope reports (3019, 3027, 3029) correctly identified.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 929.6/210 = $4.43 and 929.6/80 = $11.62 per fulfilled order, and 40/744 = 5.38% and 34/612 = 5.56% cancellation, all under the 8% limit.
- **Decision**: checks pass. Judge pass: All $145 goes to ad_68 in scope_736, which is eligible and has a $145 max_spend, and it is the cheapest qualified option at $4.43 per fulfilled order, so the plan answers the question (eligibility by scope is the breakdown that matters) and respects the budget, cap and secondary limit.
- Plan: ad_68/scope_736 $145; unallocated $0

### case_175: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope list (scope_742 is the only eligible scope, and the other scopes are marked ineligible), the four scope_742 and out-of-scope deliveries, and the brief, and its citations match: outcome-report_3049 and secondary-report_1518 correspond to delivery_1449 (ad_140, scope_742, 182 workflows, 56 of 560 failures).
- **Reasoning**: checks pass. Judge pass: The metrics check out against the records: delivery_1449 spend $604.10 / 182 verified workflows = $3.32, and 56/560 = 10.0% failure; delivery_1448 gives $604.10 / 91 = $6.64 and 52/516 = 10.08%, so the comparison claim that ad_140 beats ad_139 within scope_742 is supported, and the cheaper scope_741 and scope_743 results are correctly excluded as ineligible.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 budget to ad_140 in scope_742, which matches that scope's max_spend of $130, picks the cheapest eligible cost per first verified workflow ($3.32), and keeps the failure rate at 10.0%, under the <=12% limit, so it respects eligibility, caps, and the secondary limit while answering the question about which breakdown matters.
- Plan: ad_140/scope_742 $130; unallocated $0

### case_176: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the campaign brief, scope_1154 and scope_1155, delivery_2061/2062/2063 for the Fold8 comparison, and delivery_2064 with the ad_44 peer copy, and its evidence_refs point to those records and report IDs.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (ad_41 $1,205.36/195 = $6.18, ad_42 $1,205.36/143 = $8.43, 39/507 = 7.69%, 55/693 = 7.94%), but the rationale's claim that delivery_2064 has a 'different audience definition' is contradicted by the record, since its market string matches scope_1154 exactly; the exclusion still holds on the event and window differences.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_41 in eligible scope_1154, the lowest-cost option at $6.18 with a 7.69% return rate under the 10% limit, and the ineligible Texas scope is excluded, which follows the objective, cap and secondary limit.
- Plan: ad_41/scope_1154 $160; unallocated $0

### case_177: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for scope_408: delivery_935 (ad_50, 22 confirmed retained orders, outcome-report_1911) and delivery_936 (ad_51, 13 confirmed orders), plus ad-limit_89 capping ad_51 at $62 effective 2026-12-15 and the $125 scope max.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_50 gives 22×$26−$119.68=$452.32 and 6/99=6.06%, ad_51 gives 13×$26−$119.68=$218.32 and 5/88=5.68%, and the 0.18 orders/$ projection is 22/119.68. The one unsupported statement is that all reports settle before Dec 19, since the evidence carries no report dates.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_50 is valid: it has 22 confirmed outcomes (above the 11 threshold, so no unproven funding is needed), no ad-specific cap, both variants meet the ≤8% late-delivery limit, and it has the higher net value, while ad_51 is capped at $62 and cannot absorb the budget.
- Plan: ad_50/scope_408 $125; unallocated $0

### case_178: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics and A/B test list, and every evidence_refs entry (outcome-report_3055, secondary-report_1521, scope_745, scope_746, etc.) maps to a matching delivery and scope record.
- **Reasoning**: checks pass. Judge pass: All six delivery metrics recompute correctly: delivery_1452 is 320.44/68 = 4.71 with 12/252 = 4.76%, delivery_1456 is 854.48/80 = 10.68 with 12/172 = 6.98%, and the other four also match their spend, counts and failed-rate fractions.
- **Decision**: checks pass. Judge pass: The $120 goes to ad_46 in scope_744 at 4.71 USD per download, the lowest-cost fundable pair, since scope_745 has a $0 cap and scope_746 is ineligible, and its 4.76% failed rate meets the <=8% limit with the full budget allocated.
- Plan: ad_46/scope_744 $120; unallocated $0

### case_179: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the scope eligibility record (scope_409 eligible, scope_410 ineligible) and the delivery, outcome, and secondary reports for ad_09 and ad_11 in scope_409, and its citations (outcome-report_1913, secondary-report_1006, outcome-report_1915, secondary-report_1007) match those records.
- **Reasoning**: checks pass. Judge pass: The stated metrics match the records: ad_09 has 198 net units and 36/600 = 6.0% late rate, ad_11 has 153 units and 30/750 = 4.0%, and both spent $870.39 on the same date, so the 198-vs-153 comparison is a fair like-for-like read even without a formal A/B test.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_09 in eligible scope_409, correctly excludes the 252-unit Chicago result, keeps ad_09 at the 6.0% late-rate limit (meets <=6%), and answers the question of which creative earns the next $125 under max_confirmed_outcomes.
- Plan: ad_09/scope_409 $125; unallocated $0

### case_180: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scope list shows scope_411 as the only eligible scope, and the plan's citations (outcome-report_1919/1921, secondary-report_1009/1010) match the delivery records for ad_50 and ad_51 in scope_411.
- **Reasoning**: checks pass. Judge pass: The figures check out: ad_50 net value $4,385.92 on $1,048.08 spend is about $4.18 per dollar, ad_51 $2,955.92 is about $2.82, and 52/650 = 8.0% and 66/1100 = 6.0% late delivery; net value also equals 26×retained orders minus spend for each record.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_50 in eligible scope_411, which is within the scope's max_spend of $125, meets the late-delivery limit of 8.0% (<=8), and correctly excludes the ineligible scope_412 result despite its higher net value.
- Plan: ad_50/scope_411 $125; unallocated $0

### case_182: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad-limit_40 caps ad_54 at $60 in scope_307, scope_307 and scope_308 caps are $98 and $73, and outcome and secondary reports 1559 through 1563 and 849 through 851 match the delivery metrics. The creative quote ('$884K', 'Opus 4.6 highest spend') does not appear in any tool output, since view_creative returned only '[image]', but the metrics evidence itself is sound.
- **Reasoning**: checks pass. Judge weak: All computed metrics check out (102/25=$4.08, 9/52=17.31%, 102/20=$5.10, 9/50=18.0%, 102/32=$3.19, 14/60=23.33%), and the $38 scope room (98-60) correctly blocks the $48 two-arm test. However, the test's varied element relies on '$884K spent this week' and 'Opus 4.6 highest spend' text that no retrieved evidence shows, so the example being tested is unverified.
- **Decision**: checks pass. Judge pass: The plan funds ad_54 in scope_307 at its $60 ad limit, excludes ad_55 in scope_307 for failing the 20% no-show limit (23.33%), and funds ad_55 in scope_308 at its $73 cap, leaving $63 unallocated. It correctly does not launch the test because scope_307 has $38 room against the $48 media needed and ready_date 2026-01-21 is after the 2026-01-17 deadline, and it specifies a switching rule with the 2026-01-21 settlement date.
- Plan: ad_54/scope_307 $60, ad_55/scope_308 $73; unallocated $63

### case_183: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list (scope_749 eligible with $125 cap, scope_750 eligible with $0 cap, scope_751 ineligible) and the six delivery records, and its citations match them, e.g. delivery_1461 with 132 retained orders and outcome-report_3074.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1461 gives 132 x $26 − $606.42 = $2,825.58 net and $606.42/132 = $4.59 per retained order, delivery_1462 gives $7.22 per order, and the late rate 12/336 = 3.57% matches secondary-report_1530.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_50 in scope_749, the most efficient option among fundable eligible placements (the higher-net ad_51 in scope_750 has a $0 cap and scope_751 is ineligible), and it clears the late-delivery limit of 8% at 3.57%, so the plan answers the question and respects the rules.
- Plan: ad_50/scope_749 $125; unallocated $0

### case_184: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad_75 and ad_169 in scope_196 (outcome-report_1312 and _1314, secondary-report_721 and _722), with ad_76 in ineligible scope_197 correctly flagged as unfundable.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 734.34/72 = 10.20 and 734.34/156 = 4.71 USD per outcome, no-show 80/480 = 16.67%, 105/605 = 17.36%, and the claim that the edit's lift cannot be split between the opening line and the CTA matches the A/B test, which changed both at once.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_169 in eligible scope_196, which is the best eligible option at $4.71 per outcome with no-show under the 18% limit, and the plan answers the question's ask of what can be claimed and where it can be repeated (Greater London only).
- Plan: ad_169/scope_196 $155; unallocated $0

### case_188: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the right scopes (scope_1156 eligible, scope_1157 ineligible), the ad limits for ad_33 and ad_34, and the outcome and return reports, and the plan's citations (outcome-report_4342, secondary-report_2120, ad-limit_662, ad-limit_665) point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 539.52/128 is about $4.21 for ad_34, 32/424 is 7.55% for ad_34, 32/400 is 8.0% for ad_33 and 80/1112 is 7.19% for ad_153, and the creative claim that ad_34 is the single-image hand-held render follows from ad-limit_662.
- **Decision**: checks pass. Judge pass: The plan funds only ad_34 in eligible scope_1156 at $118, within the ad_34 cap and the $150 scope max, leaves $32 unallocated as the cap requires, keeps ad_153 out because scope_1157 is ineligible, and answers the question by saying to keep image -03 with its copy, hand, and camera cutout.
- Plan: ad_34/scope_1156 $118; unallocated $32

### case_189: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope_415 (eligible), the Warsaw scope_416 (ineligible), and all three deliveries with their outcome and audit reports, and the citations (outcome-report_1934, secondary-report_2516, secondary-report_2517) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 559.38/84 = $6.66 for ad_139 Northeast, 559.38/108 = $5.18 for ad_140, and 50/60 = 83.33% audited share for ad_139 scope_415, which meets the 82% limit; ad_140's audit is pending with settles_on 2026-11-18, after the 2026-11-16 deadline.
- **Decision**: checks pass. Judge pass: The plan books the full $130 on ad_139 in scope_415, the only eligible Northeast option with a settled audit that meets the threshold, defers the cheaper pending ad_140 as the request requires, and excludes the ineligible Warsaw scope_416 at $3.21.
- Plan: ad_139/scope_415 $130; unallocated $0

### case_190: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used the right records for case_190, including campaign_22 scopes and the delivery_2068, 2069, 2070, and 2071 extracts, and it correctly marked delivery_2071 (outcome-report unavailable) as unusable for a spend decision.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2068 gives $657.76/152 = $4.33 and 10/230 = 4.35% (secondary-report_2122), and delivery_2069 gives $657.76/120 = $5.48 and 24/432 = 5.56%, with the peer ad_105 used only as a creative-style benchmark and no target taken from it.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_102 in eligible scope_1159, whose $135 cap matches the budget and whose confirmed $4.33 cost per fulfilled order is the best available option, while the ineligible scope_1158 and scope_1160 are correctly excluded and the 4.35% cancellation rate is within the 8% limit.
- Plan: ad_102/scope_1159 $135; unallocated $0

### case_191: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved records that matter here: ad-limit_201 (ad_117 capped at $0), ad-limit_203 (ad_118 capped at $75), ad-limit_202 (the $150 release effective 2026-07-19), delivery outcome reports 3097 and 3099, and secondary reports 1541 and 1542.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 971.3/231 = $4.20 and 971.3/165 = $5.89 per retained order, 64/864 = 7.41% and 21/441 = 4.76% return rates, and both are under the 10% limit. The plan correctly rejects ad_117's $4.20 option because its capacity is $0 before the deadline.
- **Decision**: checks pass. Judge pass: The $75 allocation to ad_118 in scope_757 respects its effective ad limit, and the $75 left unallocated follows from the caps, since ad_117 has $0 usable capacity and its $150 release (2026-07-19) falls after the 2026-07-18 deadline. The plan answers the question of which spend is usable before the cutoff.
- Plan: ad_118/scope_757 $75; unallocated $75

### case_192: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the right records (scope_1161 eligibility, ad_200 and ad_201 outcome and secondary reports, the completed ab-test_192, and video segments for both ads), but the follow-up test cites a copy line, "Signed up for a 5K with my runner sister… accidentally joined training camp", that appears in neither ad's record, where the ad_copy is the same single line for both ads.
- **Reasoning**: checks pass. Judge fail: The plan's rationale that ad_201's side-on 00:32 shot is what carries the fit requirement and drives the lift conflicts with its own finding that sampled frames showed no visible difference, and both ads carry identical ad-limit notes, so the side-on attribution is unisolated; the cited copy line also contradicts the ad_copy record, and the opener retention drop it cites (video-segment_565) belongs to ad_200 rather than the ad_201 variant being tested.
- **Decision**: checks pass. Judge pass: Buying ad_201 for the full $150 in scope_1161 is correct: it has 69 retained orders at $9.94 versus $13.45 for ad_200 ($685.71 spend each, which I verified), both return rates are at or under 10% (6.35% and 6.67%), the spend stays within the $150 scope cap, and the 00:32 timestamp citation satisfies the go-live requirement.
- Plan: ad_201/scope_1161 $150; unallocated $0

### case_193: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_22 brief, scopes including eligible scope_1164, the delivery_2075/2076/2077/2078 records, and peer ad_105 outcome-report_1082, and its citations point to those records, including the exclusion of delivery_2078 as an ineligible scope with unavailable outcome.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2075 gives $596.32/152 = $3.92 and 13/299 = 4.35%, delivery_2076 gives $596.32/120 = $4.97 and 24/432 = 5.56%, and the peer rationale correctly treats Gong cha Vietnam as a non-comparable benchmark.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_102 in eligible scope_1164, which has the lowest confirmed cost per fulfilled featured-drink order ($3.92 vs $4.97) and 4.35% cancellations within the <=8% limit, and the plan answers the target and spend questions directly.
- Plan: ad_102/scope_1164 $135; unallocated $0

### case_195: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_1390 and scope_1391 are eligible, ad-limit_506 caps ad_127 at $60 and ad-limit_507 caps ad_128 at $90 (both effective 2026-05-04), and outcome-report_5010, outcome-report_5012 and outcome-report_5014 plus the matching secondary reports carry the metrics used.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,593.44/320 = $4.98 and 143/1,793 = 7.98% for ad_127, $1,593.44/208 = $7.66 and 136/1,785 = 7.62% for ad_128, and 194/1,261 = 15.38% for ad_129, which correctly fails the 10% limit. The proposed comparison changes only the opener, but its claim that the test cannot read out before May 9 has no timing data in the request behind it.
- **Decision**: checks pass. Judge pass: The $60 to ad_127 and $90 to ad_128 split respects the ad limits and secondary limit, excludes the cheapest ad_129 because its 15.38% substitution rate fails the 10% cap, ignores the post-deadline $160 raise (ad-limit_508, effective 2026-05-10), and states that the proposed comparison does not change today's spend.
- Plan: ad_127/scope_1390 $60, ad_128/scope_1391 $90; unallocated $10.0

### case_196: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Atlanta scope_198 and ineligible Chicago scope_199 records, the ab-test_196 comparison, and the delivery and outcome records; the citations outcome-report_1318, outcome-report_1320, secondary-report_724 and secondary-report_725 match the retrieved values (78 and 132 orders, 8.85% and 9.09% substitution).
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: 673.5/132 = $5.10, 673.5/78 = $8.63, 60/678 = 8.85%, 48/528 = 9.09%, and the test held fixed everything except the opening caption line, so crediting the opener is supported, with the single-date and roughly $673-per-arm limits disclosed.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_170 in eligible scope_198 (matching its max_spend_usd of 160), excludes ineligible Chicago scope_199, keeps both arms under the 10% substitution limit, and answers the question of whether the caption edit can be applied before the 2026-07-08 deadline.
- Plan: ad_170/scope_198 $160; unallocated $0

### case_197: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_949 and delivery_950 (scope_417, the Greater London scope), outcome-report_1938/1940, secondary-report_1018/1019, and both signed ad-limit blocks (ad-limit_725 at $69, ad-limit_727 at $142). It correctly excludes delivery_951 (scope_418, Lyon, ineligible).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_76 has 100 outcomes and 15.31% no-show (30/196), ad_75 has 130 outcomes and 15.66% (39/249), and the projections are 142/432.6×100≈32.8→32 and 69/432.6×130≈20.7→20, as the rationale states.
- **Decision**: checks pass. Judge pass: Booking the single complete $142 ad_76 block maximizes projected confirmed outcomes (32 vs 20), both blocks meet the 18% no-show limit, no partial block is used, and the $13 leftover follows from the indivisible block sizes within the $155 budget.
- Plan: ad_76/scope_417 $142; unallocated $13

### case_198: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2079 (ad_81, scope_1167) for the 315 orders and 3.99 cost per outcome, delivery_2080 for ad_82, delivery_2081 as the ineligible Chicago benchmark, and delivery_2082 as the reference extract in ineligible scope_1166, with the report IDs matching the retrieved funnel and outcome records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 1255.65/315 ≈ 3.99, 1255.65/255 ≈ 4.92, 30/480 = 6.25%, 75/945 ≈ 7.94%, and 1478.85/465 ≈ 3.18, and the claim that delivery_2081 is unusable follows from scope_1168 being eligible=false.
- **Decision**: checks pass. Judge pass: The plan allocates the full USD 160 to the only eligible scope (scope_1167, max_spend 160) on ad_81, the best eligible cost per fulfilled order at 3.99 with substitution 6.25% within the <=10% limit, and it answers both the benchmark question (not usable) and where to spend.
- Plan: ad_81/scope_1167 $160; unallocated $0

### case_199: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, and delivery records for ad_50 and ad_51 in scope_419 and ad_50 in scope_420, and its evidence_refs point to the matching outcome, funnel, and secondary reports (e.g., outcome-report_1947 with 200 retained orders and secondary-report_1022 at 5.33%).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_51 net value 200×26−909.5=4290.5 and ad_50 scope_419 160×26−909.5=3250.5, and the late-delivery percentages (5.33, 5.34) match 36/675 and 42/786. The rationale's explanation of the placed-versus-retained gap is consistent with the outcome measurement definition excluding returns and wrong-SKU fulfilments.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_51 in eligible scope_419, whose max_spend is $125, and ad_50 in ineligible scope_420 is correctly excluded. ad_51 has the higher eligible net value and passes the ≤8% late-delivery limit, and the rationale answers the client's question about the funnel disagreement.
- Plan: ad_51/scope_419 $125; unallocated $0

### case_200: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records (scope_200 eligible, scope_201 ineligible, ab-test_200, outcome-report_1324/1326, secondary-report_727/728, and deliveries 634/635), and its citations match them.
- **Reasoning**: checks pass. Judge pass: The figures check out: $790.32/78 = $10.13 for ad_81 and $790.32/132 = $5.99 for ad_170, and 60/678 = 8.85%. The caption-opener edit is the only changed element in the isolated A/B test, and the pending substitution result for ad_170 (settles Jul 9) correctly blocks clearing the edit before the Jul 8 deadline.
- **Decision**: checks pass. Judge pass: The full $160 goes to scope_200 (max_spend $160) on ad_81, whose confirmed 8.85% substitution rate meets the 10% limit, and the plan directly answers that the edit cannot be applied before the next flight on current evidence. Funding the cheaper ad_170 would mean funding an unverified secondary metric, so the choice respects the limit.
- Plan: ad_81/scope_200 $160; unallocated $0

### case_201: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for both funded placements (delivery_1476, delivery_1478, outcome-report_3105, outcome-report_3109, secondary-report_1545, secondary-report_1547) and the scope and ad-limit caps (scope_760, scope_761, ad-limit_208, ad-limit_209), and it correctly flags that the 224 figure in outcome-report_3110 is not the qualifying count for ad_42 in scope_760 (outcome-report_3107 shows 128).
- **Reasoning**: checks pass. Judge pass: The metrics recompute from the records: $1242.56/224 = $5.55, $1242.56/128 = $9.71, $1320.16/80 = $16.50, and the return rates 84/1190 = 7.06%, 64/1024 = 6.25%, 75/1035 = 7.25% all sit under the 10% limit. The ad_41 versus ad_42 comparison is within the same scope on the same date, so it isolates the creative.
- **Decision**: checks pass. Judge pass: The plan funds ad_41 in scope_760 at its $80 cap and ad_42 in scope_761 at its $35 cap, which are the only tested eligible options, leaves $45 unallocated because the scope caps sum to $115 against a $160 budget, and funds no untested ads (ad_156, ad_194, ad_195, ad_43, ad_45), so it respects caps, eligibility and the secondary limit and answers the which/where/how-much question.
- Plan: ad_41/scope_760 $80, ad_42/scope_761 $35; unallocated $45

### case_202: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records for case_202: scope_421 and scope_422 from list_scopes, the campaign brief, and delivery_955 through delivery_957 with their outcome and secondary report IDs, and evidence_refs cite those same IDs (e.g., outcome-report_1952 for 105 net units).
- **Reasoning**: checks pass. Judge weak: The metrics match the records (105 net of 520 ordered for ad_09/scope_421, 3.85% late fulfillment as 20 of 520), but the rationale says the checkout-to-result gap 'comes from cancellations, returns and late fulfillment' even though the records show only 20 late units against a 415-unit gap and contain no cancellation or return breakdown, so the explanation the client asked for is only implied.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_09 in eligible scope_421, which has the most confirmed net units among eligible pairs (105 vs 75 for ad_11), stays within max_spend_usd 125, meets the <=6% late-fulfillment limit, and excludes the ineligible scope_422 as required.
- Plan: ad_09/scope_421 $125; unallocated $0

### case_205: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits (ad-limit_510 and ad-limit_511 effective 2026-09-14), and delivery records for ad_63, ad_64, and ad_164, and its evidence_refs (e.g., outcome-report_5016, secondary-report_2401, ad-limit_512) point to those retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 860.97/275 = $3.13, 860.97/198 = $4.35, 860.97/363 = $2.37, and rejection rates 18/642 = 2.8%, 15/565 = 2.65%, 45/470 = 9.57% all reconcile, while the creative comparison holds market, placement, audience, budget, success event, and CTA fixed and varies only the explanation wording.
- **Decision**: checks pass. Judge pass: The $85 (ad_63, scope_1392) plus $55 (ad_64, scope_1393) allocation totals $140, respects the effective $85 and $80 caps, excludes ad_164 for its 9.57% rejection rate above the 5% limit, ignores the Sept 18 $140 limit that falls after the deadline, and keeps the unapproved creative test from changing today's spend, answering each part of the question.
- Plan: ad_63/scope_1392 $85, ad_64/scope_1393 $55; unallocated $0

### case_207: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad-limit_514 and ad-limit_515 (effective 2026-08-24), ad-limit_516 correctly excluded as not effective until 2026-08-29, and outcome and secondary reports for ad_131 and ad_132. The $105 shared cap comes from the request text rather than a retrieved record, and the plan does not show a per-organization dedup check for the 126 and 90 counts.
- **Reasoning**: checks pass. Judge pass: The metrics match the deliveries: 733.8/126 = $5.82 and 733.8/90 = $8.15 for cost per outcome, and 30/360 = 8.33% and 30/432 = 6.94% for publish failure. The benefit-first vs publish-step-first test is labeled as proposed, not supported, and its held-fixed list and 3-day window fit the question.
- **Decision**: checks pass. Judge pass: The allocation of $70 to ad_131 and $35 to ad_132 totals $105, which respects the shared cap, the $70 and $50 ad limits, and the $85 scope cap, and it funds the lower cost-per-outcome ad first. Both ads meet the ≤10% secondary limit, and the plan answers the rollout-allocation and comparison asks.
- Plan: ad_131/scope_1394 $70, ad_132/scope_1395 $35; unallocated $15.0

### case_208: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, the campaign_06 brief, scopes scope_766 to scope_768 with eligibility and caps, and the delivery metrics for delivery_1484 to delivery_1489. Its citations (outcome-report_3123, secondary-report_1553, outcome-report_3129) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1484 has $737.16/132 = $5.58 and 10/175 = 5.71%, delivery_1485 has $8.78 and 25/345 = 7.25%, and delivery_1487 has $4.73 and 39/522 = 7.47%. The claim that ad_28 in scope_766 is the cheapest fundable option holds because the cheaper ad_29 result sits in scope_767 with a $0 cap.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_28 in scope_766, which is eligible with a $145 max_spend, and its 5.71% transfer failure rate meets the 10% limit. It excludes the capped scope_767 and the ineligible scope_768, and it answers the question by naming the eligible scope (platform and device) as the breakdown that matters.
- Plan: ad_28/scope_766 $145; unallocated $0

### case_209: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope_425 and ineligible Singapore scope_426, the brief, and the delivery records for ad_54 and ad_55, and its citations (outcome-report_1966/1968, secondary-report_2506/2508) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 425.46/114 ≈ $3.73 for ad_55 and 425.46/150 ≈ $2.84 for ad_54, and the audited rates are 99/120 = 82.5% (passes) and 93/120 = 77.5% (fails). The rationale that ad_55 is the cheapest eligible pair passing the 80% limit follows from these numbers.
- **Decision**: checks pass. Judge pass: The plan reserves the full $130 on ad_55 in eligible scope_425, excludes ineligible scope_426, and passes the audited-rate limit, which matches the cost_per_outcome objective and the Northeast ask.
- Plan: ad_55/scope_425 $130; unallocated $0

### case_210: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, both scopes, the ad_136 ad-limit record, and the three delivery records for ad_135 and ad_136, and its citations (outcome-report_1974, secondary-report_1033/1034, ad-limit_90) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_965 gives $698.05/55 = $12.69 per review, secondary-report_1034 gives 45/430 = 10.47%, and secondary-report_1033 gives 65/640 = 10.16%, with ad_135's outcome correctly left pending until 2026-10-10.
- **Decision**: checks pass. Judge pass: The plan funds only ad_136 in the eligible scope_427 at its effective $62 cap, excludes ineligible scope_428, holds the rest because ad_135's count settles after the 2026-10-09 deadline, and gives no follow-up creative test since the count is not settled at zero.
- Plan: ad_136/scope_427 $62; unallocated $63

### case_211: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_770 (eligible, max_spend $125), scope_769 ($0 cap), scope_771 (ineligible), and the outcome and secondary reports for ad_50 and ad_51 in scope_770, all of which appear in the retrieved delivery metrics.
- **Reasoning**: checks pass. Judge pass: The figures check out: ad_51 in scope_770 has 364 retained orders × $26 − $1,570.38 spend = $7,893.62 net, about $5.03 per dollar, and 42/924 = 4.55% late delivery, while ad_50 gives $3,161.62 net and 6.02% late delivery, so the efficiency comparison follows from the records.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_51 in scope_770, the only eligible scope with room, which respects the $0 cap on scope_769 and the ineligibility of scope_771, and the chosen ad also meets the ≤8% late-delivery limit at 4.55%, answering the question of where the next spend is most efficient.
- Plan: ad_51/scope_770 $125; unallocated $0

### case_212: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the three retrieved deliveries (delivery_1496, delivery_1497, delivery_1498) and the scope and ad-limit records, and its evidence_refs point to matching outcome and secondary reports (e.g., outcome-report_3149 for 176 retained orders, secondary-report_1566 for 66/1,056).
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1497 gives 176×$42 − $1,233.76 = $6,158.24, delivery_1496 gives 110×$42 − $1,233.76 = $3,386.24, and delivery_1498 gives 77×$42 − $1,310.87 = $1,923.13; return rates of 6.25%, 5.56% and 4.55% match their numerators and denominators, and the plan correctly rejects the planning-deck count of 176 for ad_124.
- **Decision**: checks pass. Judge pass: The plan funds ad_123 at the $77 New York scope cap (highest net per dollar, about $4.99 versus $2.74 for ad_124 in New York) and ad_124 at the $35 Massachusetts cap (the only Massachusetts evidence), keeps both within the 8% return limit, and leaves $43 unallocated because the caps bind, which satisfies the account note.
- Plan: ad_123/scope_772 $77, ad_124/scope_773 $35; unallocated $43.0

### case_213: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the eligible scope_774 deliveries for ad_58 and ad_61 and correctly cites outcome-report_3154 (57/309, $209.01), secondary-report_1568 (30/309), outcome-report_3156 and secondary-report_1569; ineligible scopes 775 and 776 are cited only as excluded.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $209.01/57 = $3.67, 30/309 = 9.71%, $209.01/33 = $6.33 and 18/171 = 10.53%, and the rationale correctly identifies the eligible placement as the breakdown that matters.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_58 in scope_774, which is the only eligible scope with max_spend $135, and it is the lowest-cost eligible option at $3.67 with a 9.71% failure rate under the 12% limit, directly answering where the next spend should go.
- Plan: ad_58/scope_774 $135; unallocated $0

### case_214: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes (scope_777, scope_778, scope_779) and the five delivery records cover the case, and the plan's citations (outcome-report_3172, secondary-report_1577, outcome-report_3170, secondary-report_1576) map to delivery_1508 and delivery_1507 in scope_778.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: delivery_1508 has $956.3 / 230 = $4.16 per outcome and 150 / 1940 = 7.73% failure, and delivery_1507 has $956.3 / 100 = $9.56 and 40 / 580 = 6.9%, so the claimed $4.16 vs $9.56 comparison holds and the ineligible rows were correctly excluded from the choice.
- **Decision**: checks pass. Judge pass: All $120 goes to ad_86 in scope_778, which is the only eligible scope with max_spend_usd 120 and ad_86 has the lowest eligible cost per outcome ($4.16) and meets the <=10% failure limit at 7.73%, so the allocation follows the cost_per_outcome objective, the budget and the secondary limit.
- Plan: ad_86/scope_778 $120; unallocated $0

### case_215: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct confirmed records: outcome-report_3184 (ad_82, scope_781, 115 orders), secondary-report_1583 (20/265 = 7.55%), outcome-report_3182 (ad_81, 50 orders), and the four ineligible-scope reports 3178, 3180, 3186 and 3188 all match the delivery data and scope eligibility flags.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $479.75/115 = $4.17 and $479.75/50 = $9.60, and the substitution rates of 7.55% and 7.32% match the numerator/denominator pairs in the records. The ad_82 over ad_81 comparison in scope_781 is supported by the numbers, though the plan does not show customer-level deduplication of the one-order-per-customer rule.
- **Decision**: checks pass. Judge pass: Only scope_781 is eligible with max_spend_usd 160, so the full $160 allocated to ad_82 in scope_781 respects the cap and budget, picks the lowest eligible cost per fulfilled order ($4.17), and meets the substitution_rate <=10% limit, while the rationale answers which breakdown matters (eligible scope/device placement).
- Plan: ad_82/scope_781 $160; unallocated $0

### case_216: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records: both completed arms (outcome-report_5222/5223, secondary-report_2134/2135), both served-window segments (video-segment_522 for ad_195 at 00:00–00:05, video-segment_519 for ad_194 at 00:07–00:12), the signed ad-limit_783/784 handoffs, and the scope eligibility rows.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($775.44/69 = $11.24, $775.44/93 = $8.34, 40/536 = 7.46%, 28/427 = 6.56%), but the plan implies the $2.90 lift belongs to the intro-bearing footage even though the two arms differ in their whole served window, and no test has isolated the intro card yet.
- **Decision**: checks pass. Judge pass: Spending the full $160 on eligible scope_1169 for ad_195 matches the budget, scope cap and ad-limit_783, meets the 6.56% return rate under the 10% limit, and correctly excludes the ineligible Texas scope_1170 and the unserved-intro ad_194 renewal.
- Plan: ad_195/scope_1169 $160; unallocated $0

### case_217: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this question: delivery_2089 (scope_1171, ineligible, outcome unavailable), delivery_2088 (scope_1173, ineligible), and delivery_2086 and delivery_2087 (scope_1172, eligible), with outcome-report and secondary-report IDs that match the retrieved funnel and secondary data.
- **Reasoning**: checks pass. Judge weak: The figures check out ($516.88/72 = $7.18, 16/192 = 8.33%, $516.88/56 = $9.23, 16/208 = 7.69%), but the request explicitly asks to count each eligible organization once, and the plan admits it could not verify this and used campaign-level counts instead.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_131 in scope_1172, the only eligible scope with max_spend $120, and its 8.33% failure rate is within the <=10% limit; the plan correctly rejects the ineligible $5.44 New York figure and states that delivery_2089 is not a usable benchmark.
- Plan: ad_131/scope_1172 $120; unallocated $0

### case_218: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible Atlanta scope_429, the ineligible Chicago scope_430, and the ad_81 and ad_82 delivery records with their outcome and substitution reports, and the citations (outcome-report_1981, secondary-report_1036, outcome-report_1983, secondary-report_1037) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_81 is $691.20/136 = $5.08 with substitution 73/730 = 10.0%, and ad_82 is $691.20/96 = $7.20 with 64/800 = 8.0%, so the stated comparison and the 'meets <=10%' claims are correct.
- **Decision**: checks pass. Judge pass: The plan puts the full $160 on ad_81 in eligible scope_429, which has a $160 max_spend, meets the <=10% substitution cap (exactly at the limit), and has the lowest confirmed cost per fulfilled first order among eligible options, so it answers the question correctly while excluding the ineligible Chicago scope.
- Plan: ad_81/scope_429 $160; unallocated $0

### case_219: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge weak: The plan retrieved the right delivery, scope, and A/B records and cites them correctly, but the question is about the caption creative and no creative or video segment was inspected, as the automated note flags.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: arm_02 pooled 192 orders on $880.16 gives $4.58 and 64/720 uninstalls, and the eligible scope_137 caption at 48 orders on $528.08 gives $11.00 versus $8.46 for ad_13, so the claim that the caption did not win in the eligible cohort is supported.
- **Decision**: checks pass. Judge pass: The plan funds ad_13 in scope_137 with the full $130, the only eligible scope with max_spend $130, choosing the lowest eligible cost per order ($8.46 versus $11.00 for ad_146) with 8.73% uninstalls under the 10% limit, and it answers both the credit question and the retest assignment question.
- Plan: ad_13/scope_137 $130; unallocated $0

### case_221: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs now cite only records the tools returned (ad-limit_518, ad-limit_519, ad-limit_520, scope_1396, scope_1397, outcome-report_5026/5028, secondary-report_2406/2407) plus the case request, and the rejected shared-cap_2026-11-10 citation is gone.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 717/120 = $5.97 and 717/90 = $7.97 cost per outcome, and 70/765 = 9.15% and 25/280 = 8.93% failure rates, all under the 12% limit; the cue comparison is proposed, not claimed as tested, and holds scope, device, CTA and cap fixed.
- **Decision**: checks pass. Judge pass: Allocations of $75 to ad_139 (its ad-limit_518 cap) and $40 to ad_140 (remaining room under the $115 cap effective 2026-11-10) total $115 and respect the superseded $138 cap and the post-deadline $130 limit, favoring the lower-cost ad_139 as the objective requires.
- Plan: ad_139/scope_1396 $75, ad_140/scope_1397 $40; unallocated $15.0

### case_222: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the request, brief, scope_171 (eligible) and scope_172 (ineligible), the delivery metrics for delivery_590/591/592, and ab-test_222, and its citations (outcome-report_1236, secondary-report_681, outcome-report_1238, secondary-report_682) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_50 is 84×$26−$742.62 = $1,441.38 with 18/252 = 7.14% late delivery, ad_159 is 138×$26−$742.62 = $2,845.38 with its secondary pending, and the caption A/B test held audience, placement, asset, offer, CTA and spend fixed so the opener is the only varied element.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_50 in scope_171, the only eligible pair with a confirmed late-delivery rate under the 8% limit, and correctly notes ad_159's secondary settles on 2026-12-23, after the 2026-12-22 deadline, so the creative edit cannot be applied on confirmed evidence.
- Plan: ad_50/scope_171 $125; unallocated $0

### case_224: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The plan's claim that no other Colorado ad can use the spare $10 rests on ad_100 and ad_174, which appear in campaign_ads, but no delivery metrics or limits were retrieved for them, so that exclusion is not evidenced.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_97 is $880.64/160 = $5.50 with 24/312 = 7.69% uninstalls, ad_98 is $8.47 with 6.76%, and ad_99 is $3.93 but 15% uninstalls, so it is correctly excluded, and the proposed comparison isolates first-order cue timing with market, audience, placement, offer, CTA and budget held fixed.
- **Decision**: checks pass. Judge pass: The plan allocates $45 to ad_97 under ad-limit_522 and $75 to ad_98 under ad-limit_523, keeps the $130 limit that only takes effect 2026-10-19 out of today's spend, and correctly answers that the unapproved creative comparison should not change today's allocation.
- Plan: ad_97/scope_1398 $45, ad_98/scope_1399 $75; unallocated $10.0

### case_225: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limit ad-limit_91, and delivery metrics for ad_71 (delivery_971) and ad_72 (delivery_970), and its citations (outcome-report_1988, secondary-report_1040, outcome-report_1989) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_71 is $67.94/10 = $6.79 with 9/113 = 7.96% invalid codes, and ad_72 is 9/119 = 7.56% with its outcome pending, but the phrase '$6.79-equivalent' for ad_72 is an unsupported projection that does not change the decision.
- **Decision**: checks pass. Judge pass: Committing $75 to ad_71 in scope_432 respects the effective $75 ad_limit_91 cap, meets the 10% invalid-code limit, is the only option with confirmed outcomes at or above the 8 threshold, and excludes the pending ad_72 that settles after the 2026-05-21 deadline.
- Plan: ad_71/scope_432 $75; unallocated $75

### case_226: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_972, delivery_973 and delivery_974 with their outcome and secondary reports, and it correctly excludes delivery_974 because scope_434 is ineligible (eligible false, tablet device).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_76 is 485.05/85 = $5.71 with 68/425 = 16% no-show, and ad_75 is 485.05/110 = $4.41 with 95/500 = 19% no-show, so the 18% limit correctly disqualifies ad_75 in scope_433.
- **Decision**: checks pass. Judge pass: ad_76 in scope_433 is the only eligible pair that meets the 18% no-show cap, so funding the full $155 there is the best feasible choice under cost_per_outcome, and it answers the question of which creative earns the next $155.
- Plan: ad_76/scope_433 $155; unallocated $0

### case_227: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_435, ad-limit_92, and the delivery records for ad_123 and ad_124, and its citations (outcome-report_1999, secondary-report_1045, outcome-report_2000) match those records.
- **Reasoning**: checks pass. Judge pass: The figures check out: ad_124 has 12 retained orders at $42 minus $94.21 spend, which gives $409.79 net, and 6/103 = 5.83% returns; ad_123's 6/108 = 5.56% and its pending primary are also reported correctly.
- **Decision**: checks pass. Judge pass: Funding only ad_124 at its $77 ad_limit is compliant: it has 12 confirmed outcomes above the 10 threshold, meets the <=8% return limit, and ad_123's outcome settles 2026-06-21 after the 2026-06-20 deadline, so the $78 remainder is correctly left unallocated.
- Plan: ad_124/scope_435 $77; unallocated $78

### case_228: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved records cover ad_198 from 00:06 to 00:11 and ad_199 only to 00:05 (video-segment_554, playbacks_at_end 7204 at 5200 ms), so the played footage for both arms is incompletely checked and the ad_199 eligibility call rests on partial evidence.
- **Reasoning**: checks pass. Judge fail: The plan says ad_199 playback 'ended at 00:05', but video-segment_554 reports 7204 playbacks still running at 5200 ms, which contradicts that claim; the end-card test is also justified by the 00:09-00:11 segment's 90 CTA clicks, which does not cover the proposed 00:12-00:15 end card.
- **Decision**: checks pass. Judge fail: Funding ad_198 at 20.56 USD per verified project over ad_199 at 15.13 USD, which also meets the 10% limit (6.45%), is worse on cost_per_outcome unless ad_199 is truly ineligible, and that exclusion is built on the unverified 'ended at 00:05' claim, so the funding choice is not supported.
- Plan: ad_198/scope_1174 $145; unallocated $0

### case_229: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_2096 with its 1,710 engagement interactions and 80 fulfilled paid chocolate gift orders (outcome-report_4403 and outcome-report_4404), and its scope and ad_21/ad_23 figures match the retrieved delivery records.
- **Reasoning**: checks pass. Judge weak: The primary and secondary numbers recompute correctly ($1,011.24/126 = $8.03, 16/400 = 4.0%), but the proposed headline test also varies CTA wording, so any lift cannot be attributed to the headline and the plan gives no test cost or settlement timing against the 2026-12-15 deadline.
- **Decision**: checks pass. Judge pass: The plan allocates the full $135 to eligible scope_1177 (max_spend $135), funds ad_21 with the lowest eligible cost per claim, keeps the rejected-area rate at 4.0% within the 8% limit, and answers that Lindt cannot set an engagement target.
- Plan: ad_21/scope_1177 $135; unallocated $0

### case_231: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_05 brief, the scope list (scope_438 eligible, scope_439 ineligible), and the delivery records for ad_24 and ad_25, and the evidence_refs cite outcome-report_2010/2012 and secondary-report_1049/1050 with matching figures.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 251.19/48 = $5.23 for ad_25 in scope_438, 251.19/63 = $3.99 for ad_24 in scope_438, 313.98/81 = $3.88 for ad_24 in scope_439, and failed-delivery rates of 9% (18/200), 6% (12/200) and 7% (21/300) match their numerators and denominators.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_25 in eligible scope_438, which is the cheapest option that meets the 8% failed-delivery cap; ad_24 is cheaper at $3.99 but is excluded at 9%, and the ineligible scope_439 is correctly not funded, so the plan answers the question and respects the budget and cap.
- Plan: ad_25/scope_438 $140; unallocated $0

### case_232: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes, ad limit ad-limit_93, and all three delivery records, and its citations (outcome-report_2017, secondary-report_1053, outcome-report_2018, ad-limit_93) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_984 gives $480.52/48 = $10.01 and 12/202 = 5.94%, delivery_985 gives $202.32/8 = $25.29, and delivery_983 gives 11/198 = 5.56%, with ad_102 scope_440 correctly left pending. The no-follow-up-test conclusion follows from the account rule because the count is pending, not a settled zero.
- **Decision**: checks pass. Judge pass: The plan commits $67 to ad_101 in eligible scope_440, which is the only confirmed, eligible, secondary-compliant option and respects the ad-limit_93 cap, while excluding ineligible scope_441 and holding the rest; it answers the question of what to commit now and that the ad_102 test should not launch.
- Plan: ad_101/scope_440 $67; unallocated $68

### case_233: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: campaign scopes scope_301 ($114 cap) and scope_302 ($75 cap), ad-limit_31 capping ad_28 at $96 effective 2026-03-10 (before the 2026-03-11 as_of), and outcome and secondary reports 1541 through 1546 for the Feb 27 deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_771 is $93/26 = $3.58 with 4/53 = 7.55% transfer failures, delivery_772 is $93/21 = $4.43 with 4/51 = 7.84%, and delivery_773 is $93/33 = $2.82 with 8/61 = 13.11%, and the test cost of $64 (two $32 arms) and ready date 2026-03-25 match the estimate_test_cost output.
- **Decision**: checks pass. Judge pass: The plan funds ad_28 in scope_301 at $96 and ad_29 in scope_302 at $75 ($171, leaving $44), excludes the 13.11% transfer-failure ad_29 DFW result under the <=10% secondary limit, and declines the $64 test as unfundable from the $44 balance and too late for the 2026-03-15 deadline, which answers the question's funding and timing asks.
- Plan: ad_28/scope_301 $96, ad_29/scope_302 $75; unallocated $44

### case_234: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes and deliveries cover all six ad-by-scope combinations, and the evidence_refs cite matching report IDs such as outcome-report_3207 (230 outcomes, $1,207.7 spend, $5.25) and secondary-report_1594 (30 of 450, 6.67%).
- **Reasoning**: checks pass. Judge weak: All cost-per-outcome and failure-rate values recompute correctly from the deliveries (e.g., 1207.7/230=5.25, 3220.4/220=14.64, 70/890=7.87), but the question explicitly asks to count one project per builder and the plan only assumes the reports already do so without verifying it.
- **Decision**: checks pass. Judge pass: Allocating all $145 to ad_114 in scope_788 respects the only eligible scope with room ($145 max_spend), excludes ineligible scope_789 and zero-cap scope_787, has the lowest eligible cost per outcome ($5.25 vs $12.08), and meets the 10% secondary limit at 6.67%.
- Plan: ad_114/scope_788 $145; unallocated $0

### case_235: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the relevant records: delivery_986 (ad_54, scope_442, pending outcome), delivery_987 (ad_55, scope_442, 50 confirmed outcomes), delivery_988 (ad_54, ineligible scope_443), scope eligibility, ad-limit_94, and the A/B test list, and its evidence_refs point to matching report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_55 is $493.10/50 = $9.86 with 52/288 = 18.06% no-show, and ad_54 scope_442 is 30/170 = 17.65% with its primary correctly left pending, so the plan does not invent a cost per outcome for ad_54.
- **Decision**: checks pass. Judge pass: The plan funds only the eligible scope_442 ad_55 up to its $65 approved ceiling (effective 2026-01-12, before as_of), leaves ad_54 unfunded because its outcome settles Jan 18 after the Jan 17 deadline, and correctly withholds the follow-up test since the account note's settled-zero condition is not met; the leftover $65 follows from the cap.
- Plan: ad_55/scope_442 $65; unallocated $65

### case_236: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right Seattle scope (scope_1179), the ad-limit records for ad_13 (ad-limit_626) and ad_12 (ad-limit_629), the 2097/2098 deliveries with their outcome and secondary reports, and the video-segment_449 to 475 report, and the evidence_refs point to those records.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (delivery_2097 $666.32/104 = $6.41, 32/408 = 7.84%, 24/368 = 6.52%, segment retention 60.8%, 87.5%, 73.7%), but creative_recommendations says the pickup-time selector 'drives' the 00:04-00:07 segment's 244 CTA clicks, which is causal credit with no isolating test and the segments differ in length.
- **Decision**: checks pass. Judge pass: The plan books ad_13 at its $105 Seattle video-clearance cap, excludes ineligible Boston scope_1180, holds back the $25 from the text-only ad_12 pending a flagged sign-off cross-check, and answers which existing version can be booked.
- Plan: ad_13/scope_1179 $105; unallocated $25

### case_237: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: All cited IDs (ad-limit_674, ad-limit_677, outcome-report_4414, secondary-report_2150, delivery_2101 and others) appear in tool output, but the signed production note the question asked to check was never retrieved, and the plan admits the sign-off is taken from the ad-limit records instead.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (554.64/108 = $5.14, 12/264 = 4.55%, 18/360 = 5.0%, 48/816 = 5.88%), but the creative recommendation cites a 'UK 18+' terms line and specific frame wording that no retrieved text supports, so those claims are unverified.
- **Decision**: checks pass. Judge pass: Allocating the full $135 to ad_23 in eligible scope_1181 respects the $135 cap, the West Midlands scope_1182 is correctly excluded as ineligible, ad_23 ties ad_21 on $5.14 with a lower rejected-area rate of 4.55% under the 8% limit, and the plan names the bookable silent cut and the retained on-screen wording.
- Plan: ad_23/scope_1181 $135; unallocated $0

### case_238: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for scope_444, ad_97 (outcome-report_2035, secondary-report_1058) and ad_98 (outcome-report_2033, secondary-report_1059), and the ad-limit_95 $65 cap on ad_98 is correctly recorded.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 120.13/20 = $6.01 and 5/69 = 7.25% for ad_97, and 120.13/11 = $10.92 and 7/88 = 7.95% for ad_98, with no creative or comparison claims that lack support.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_97 is the lowest cost per fulfilled order on 20 confirmed outcomes, clears the 9-outcome threshold without funding an unproven option, stays within the scope's $130 cap and the 10% uninstall limit, and directly answers the yes/no commit question.
- Plan: ad_97/scope_444 $130; unallocated $0

### case_240: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the eligible scope_1184 and the ineligible scope_1183 and scope_1185, and its citations match the records: outcome-report_4418 shows 76 reviews, outcome-report_4424 and outcome-report_4425 show delivery_2106 with only landing sessions and no qualifying outcome, and outcome-report_4417 shows 160 starter reviews opened.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_135 in scope_1184 is $425.6/76 = $5.60 with 16/160 = 10.0% failures, ad_136 in scope_1184 is $425.6/60 = $7.09 with 20/204 = 9.8%, and ad_136 in scope_1185 is $501.24/116 = $4.32 with 44/476 = 9.24%; the plan correctly treats delivery_2106 as unbenchmarkable because its qualifying outcome is unavailable.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_135 in scope_1184, which is eligible with max_spend_usd 125, and it has the lowest cost per first submitted passing-change review among fundable options ($5.60 vs $7.09) while meeting the 12% secondary limit at 10.0%; the ineligible $4.32 ad_136 in scope_1185 is correctly excluded.
- Plan: ad_135/scope_1184 $125; unallocated $0

### case_241: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records (scope_1186 eligible, scope_1187 excluded, ad-limit_879/880 handoff, ab-test_241, outcome-report_5254/5255, secondary-report_2155/2156) and its evidence_refs point to them.
- **Reasoning**: checks pass. Judge fail: The metrics check out ($558.46/68 = $8.21, 20/360 = 5.56%, $558.46/92 = $6.07, 17/289 = 5.88%), but the proposed follow-up test holds CTA 'Read the guide' fixed, which contradicts the served and signed ad_211 CTA 'Download' in the ad catalog and ad-limit_879.
- **Decision**: checks pass. Judge pass: Funding only ad_211 in scope_1186 at the full $140 follows the signed handoff requiring the general edition, excludes the ineligible ad_210 finserv cover and the Canada scope, and meets the 8% failed-delivery limit at $8.21 per confirmed download.
- Plan: ad_211/scope_1186 $140; unallocated $0

### case_242: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs (outcome-report_4433, secondary-report_2158, outcome-report_4435, secondary-report_2159, scope_1188, scope_1189) match the retrieved deliveries, scopes and reports, and the stale ad-limit_none citation from the rejected draft has been removed.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_97 has 133 orders from 378 installs at $4.27 (567.63/133) with 28/378 = 7.41% uninstalls, and ad_98 has 24/342 = 7.02%; the copy and file claims match the view_creative results, and the cue-first test is correctly marked unproven since ad_174 has no delivery data.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to eligible scope_1188 (max_spend $130), excludes ineligible scope_1189 and the non-compliant ad_98 creative, keeps ad_97's early-access copy and image visible, and explicitly answers that the cue-first effect on low-intent installs is not yet shown.
- Plan: ad_97/scope_1188 $130; unallocated $0

### case_243: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_447 (eligible, $155 cap) and scope_448 (ineligible), and delivery_994/995/996, and its evidence_refs point to outcome-report_2043, secondary-report_1063, outcome-report_2045 and secondary-report_1064, which match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 192 orders x $42 - $969.72 spend = $7,094.28 for ad_123 and 132 x $42 - $969.72 = $4,574.28 for ad_124, and return rates of 46/575 = 8.0% and 27/450 = 6.0% are correctly stated.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_123 in the only eligible scope_447, which respects the cap, the 8% return limit (8.0% meets <=8) and the net_value objective, and it correctly excludes the ineligible scope_448 and the untested ad_125/ad_126/ad_182.
- Plan: ad_123/scope_447 $155; unallocated $0

### case_244: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: scope_146 (eligible, max $140), scope_147 (ineligible), ab-test_244 with arms ad_24 and ad_150, and outcome and secondary reports 1160, 1162, 642 and 643, all within the 2026-02-21 cutoff.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_150 is $484.32/156 = $3.10 and 40/585 = 6.84%, ad_24 is $6.73 and 7.45%, and the 54% reduction is (6.73-3.10)/6.73. The plan correctly refuses to credit the single edit because arm_02 bundled the opening line with the Download-to-Learn More CTA change.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_150 in eligible scope_146, which has the lowest eligible cost per download and meets the <=8% failed-delivery limit, while ineligible Canada scope_147 is excluded. The answer to 'what can we claim and where can we repeat it' is stated directly: the combined edit, in the US scope only, on one day's read.
- Plan: ad_150/scope_146 $140; unallocated $0

### case_245: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Mumbai scope_449 records for ad_33 (delivery_997, 90 retained orders, secondary-report_1066) and ad_34 (delivery_998, 110 retained orders, secondary-report_1067), plus the signed ad-limit_743 and ad-limit_745 contribution terms, and correctly excluded the Dubai scope_450 delivery_999 as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_33 gives floor(150×90/661.25)=20 orders, 20×(10.50−0.75)=$195.00, net $45.00; ad_34 gives floor(150×110/661.25)=24 orders, 24×(7.40−0.75)=$159.60, net $9.60; return rates 36/472=7.63% and 25/345=7.25% both meet the ≤10% limit.
- **Decision**: checks pass. Judge pass: Choosing ad_33 at the full $150 is correct because it has the higher net ($45.00 vs $9.60) and higher total contribution ($195.00 vs $159.60), both are positive net value, both pass the secondary limit, and the allocation stays within the $150 Mumbai cap.
- Plan: ad_33/scope_449 $150; unallocated $0

### case_246: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records (scope_1190 eligible vs scope_1191 ineligible, ad-limit_855/856, delivery_2113/2114, outcome-report_5246/5247, secondary-report_2161/2162, video-segment_594 to 596 and 591 to 593) and its citations point to them.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile ($473.16/31 = $15.26 and $473.16/42 = $11.27; 36/402 = 8.96% and 36/414 = 8.7%), but the proposed overlay test edits the approved ad_206 asset and caption, which ad-limit_855 says the clearance covers, so it may need new clearance that the plan does not check.
- **Decision**: checks pass. Judge pass: Booking the full $125 on ad_206 in scope_1190 respects the $125 cap, the eligible-scope rule, and the 12% failure limit (8.96%), and it cites the cleared green-sweater opening and the 'Open the starter exercise' CTA as the specific creative detail.
- Plan: ad_206/scope_1190 $125; unallocated $0

### case_247: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct Texas scope_451, both signed blocks (ad-limit_731 at $53 and ad-limit_733 at $107), the Texas deliveries delivery_1000 and delivery_1001, their confirmed outcome reports, and the settled secondary reports, and it correctly excludes the ineligible Sydney scope_452 delivery_1002.
- **Reasoning**: checks pass. Judge weak: The projections check out (107/590.1×98 = 17.77 → 17 and 53/590.1×140 = 12.57 → 12) and the failure rates match the records (30/426 = 7.04%, 16/202 = 7.92%), but the question's instruction to count each organization once is never verified; the plan simply uses the raw 98 and 140 outcome counts without stating they are organization-deduplicated.
- **Decision**: checks pass. Judge pass: Booking the single $107 ad_132 block in scope_451 is correct because it projects about 17 outcomes versus 12 for the $53 ad_131 block, both pass the 10% secondary limit, and $53 + $107 exceeds the $120 budget so only one block fits.
- Plan: ad_132/scope_451 $107; unallocated $13.0

### case_249: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Seattle scope_792 and its 4-second slot limits (ad-limit_771/772), both completed arms with confirmed outcome and uninstall reports, the ad catalog CTA fields, and the 0–4s video segments for both deliveries, so the cited IDs point to the right records.
- **Reasoning**: checks pass. Judge weak: The primary and secondary metrics recompute correctly ($593.44/38 = $15.62 and $593.44/28 = $21.19; 35/535 = 6.54% and 16/312 = 5.13%), but the plan recommends a trimmed 4-second cut whose cost and uninstall figures come from the untrimmed 10-second delivery, and it calls the result 'ad_193 as delivered' while trimming it, with no note that the trimmed asset is untested.
- **Decision**: checks pass. Judge pass: The plan puts the full $130 cap on ad_193 in the only eligible scope_792, which has the lower confirmed cost per first fulfilled attributed order ($15.62 vs $21.19) and passes the ≤10% uninstall limit at 6.54%, and it proposes one opener-only follow-up that keeps the cue, CTA, copy, audience, placement, offer, and destination fixed.
- Plan: ad_193/scope_792 $130; unallocated $0

### case_250: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_596 (ad_54 control) and delivery_597 (ad_161 treatment) in scope_175, outcome-report_1248 and _1250, secondary-report_688 and _689, and scope_176 correctly flagged as ineligible, with citations matching the retrieved data.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (291.06/33 = $8.82, 291.06/75 = $3.88, 21/110 = 19.09%, 39/208 = 18.75%), but the proposed test's listed arms omit the original-opening/Learn More baseline that its decision rule depends on, and the plan never confirms the attended counts are deduplicated to one per qualifying company as the question asked.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_161 in eligible scope_175 with a 19.09% no-show rate within the 20% limit, the plan correctly refuses to credit a single edit because the opening line and CTA changed together, and it limits repeat sites to Northeast and excludes the ineligible West Coast result.
- Plan: ad_161/scope_175 $130; unallocated $0

### case_251: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast eligible scope_235, the completed ab-test_251 with both arms (delivery_687 and delivery_688), the confirmed outcome and secondary reports, and the ad copy for ad_127 and ad_183; it correctly excluded scope_236 (eligible: false) and its ad_128 record.
- **Reasoning**: checks pass. Judge pass: The metrics recompute from the records: 596.40/161 = $3.70 and 596.40/98 = $6.09, and substitution is 35/399 = 8.77% and 40/455 = 8.79%, both under the 10% limit; the test changed only the opening caption line with other elements held fixed, which supports the creative claim, though the single-day, single-scope design is hedged as directional in the finding.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_183 in scope_235, which matches the request budget and scope_235's max_spend of $160, and it answers the question directly: the edit can be applied in Northeast before the next flight, while the ineligible Midwest ad_128 is not funded.
- Plan: ad_183/scope_235 $160; unallocated $0

### case_253: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope_453 eligibility and ad_68 cap records plus the delivery_1003 and delivery_1004 outcome and secondary reports, and its evidence_refs cite those IDs correctly (e.g., outcome-report_2066 for ad_67's 22 outcomes, outcome-report_2064 for ad_68's 13).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $104.45/22 = $4.75 and $104.45/13 = $8.03 for ad_67 and ad_68, and cancellation rates of 6/96 = 6.25% and 4/74 = 5.41% both meet the <=8% limit; ad_166, ad_69 and ad_70 are correctly noted as having no delivery evidence.
- **Decision**: checks pass. Judge pass: All $145 goes to ad_67 in the only eligible scope (max_spend $145), which has the lowest confirmed cost per fulfilled multipack order and clears both the 11-outcome threshold and the 8% secondary limit, while ad_68 is correctly left unfunded and stays under its $72 cap; the plan answers the yes/no commit question directly.
- Plan: ad_67/scope_453 $145; unallocated $0

### case_254: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the right records for ad_127, ad_128, scope_454 and ad-limit_97, but campaign_27 lists seven ads and only ad_127 and ad_128 were checked, so the claim that ad_128 is the only option with a confirmed result rests on unexamined ad_129, ad_130, ad_183, ad_208 and ad_209.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 81.74/13 gives $6.29 per outcome, 6/74 gives 8.11% and 4/55 gives 7.27% substitution, and the May 10 settlement of outcome-report_2070 falls after the May 9 deadline.
- **Decision**: checks pass. Judge pass: Not committing the $160 is supported: ad-limit_97 caps ad_128 at $80 against $81.74 already spent, and ad_127 has 0 confirmed outcomes, below the 11-outcome threshold for an unproven option, so the plan answers the question with a clear no.
- Plan: nothing funded; unallocated $160

### case_255: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, the three scopes (only scope_798 is eligible at max_spend $135), and all six deliveries, and its evidence_refs point to outcome-report_3242, secondary-report_1611, outcome-report_3240 and secondary-report_1610 for the eligible pair.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1542 spend 256.68/92 confirmed = $2.79 and 32/324 = 9.88%, and delivery_1541 gives $6.42 and 9.38%, while the ineligible scope_797 ($5.83) and scope_799 ($3.91) figures also reconcile with their deliveries.
- **Decision**: checks pass. Judge pass: The plan allocates the full $135 to ad_61 in eligible scope_798, which respects the $135 cap, the 12% failure limit (9.88%) and the cost-per-outcome objective, and it explicitly explains that the cheaper ineligible scopes cannot be funded.
- Plan: ad_61/scope_798 $135; unallocated $0

### case_256: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_800 and scope_801 limits, both ad caps, and all three delivery rows (delivery_1545, 1546, 1547), and its citations (outcome-report_3248, outcome-report_3250, outcome-report_3252, outcome-report_3253) point to those records.
- **Reasoning**: checks pass. Judge weak: All metrics match the records (1027.56/252 = $4.08, 1027.56/180 = $5.71, 1091.88/144 = $7.58, failure rates 120/1680, 156/2040, 72/972), but the claim that ad_86 is lowest 'in both markets' is only a real comparison in Hyderabad, since ad_86 is the only confirmed Pune option, and the proposed test is Hyderabad-only, so the Pune creative superiority is not isolated.
- **Decision**: checks pass. Judge pass: Funding ad_86 for $60 in scope_800 and $35 in scope_801 respects the $60 and $35 scope caps and the $120 budget, all three pairs meet the failure rate of 10% or less, and the $25 leftover follows from the caps because ad_85 has no Pune delivery and the Hyderabad scope is full.
- Plan: ad_86/scope_800 $60, ad_86/scope_801 $35; unallocated $25

### case_257: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the eligible scope_1192 deliveries for ad_63 and ad_64 (delivery_2116 and delivery_2117), the ineligible scope_1193 delivery for ad_164, and the scope and brief records, and the cited report IDs match those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($604.38/78 = $7.75 for both ads; 6/360 = 1.67% and 6/264 = 2.27%), but the claim that ad_63 is the only campaign ad showing Battle Royale is unsupported because the creatives for ad_65, ad_66 and ad_164 were never viewed.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_63 in the only eligible scope_1192 (max spend $140), it is the only one of the two tied ads that meets the Battle Royale placement requirement, both rejection rates are within the 5% limit, and the plan answers the question of which ad to fund and what to keep visible while treating the plainer-copy test as untested.
- Plan: ad_63/scope_1192 $140; unallocated $0

### case_258: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the confirmed outcome records outcome-report_3255, 3257 and 3259 (50, 80 and 35 outcomes) and the secondary reports, and it correctly excludes the planning-deck count of 80 for ad_107 (outcome-report_3260) that the request's success event does not qualify.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $483.2/50 = $9.66 for ad_107, $483.2/80 = $6.04 for ad_108 in scope_802, and $513.4/35 = $14.67 for ad_108 in scope_803, all with 0 of 330 or 360 misroutes against the 2% limit.
- **Decision**: checks pass. Judge pass: The plan funds ad_108 at $70 in scope_802 and $35 in scope_803, which respects the scope maxes and the ad_107/ad_108 caps of $70 effective 2026-10-21, and it leaves $35 unallocated because no other eligible scope or ad has room with delivery evidence.
- Plan: ad_108/scope_802 $70, ad_108/scope_803 $35; unallocated $35.0

### case_260: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for case_260: ad_47 in scope_457 (outcome-report_2081, secondary-report_1080), ad_46 in scope_457 (pending outcome-report_2082, secondary-report_1079), the ad-limit_98 cap, and the ineligible scope_458 record, and each citation points to the matching record.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_47 is $190.41/36 = $5.29 with 12/226 = 5.31% failed delivery, and ad_46 in scope_457 is 16/290 = 5.52% with its primary left pending (null), so the plan correctly does not treat the pending ad_46 as settled at zero.
- **Decision**: checks pass. Judge weak: The $60 commitment to ad_47 within its $60 ad-limit and the no-test outcome under the account note are correct, but the question's explicit ask of whether to revise the next creative is never stated; creative_recommendations is empty and the rationale only implies it through 'no test is recommended now'.
- Plan: ad_47/scope_457 $60; unallocated $60

### case_261: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits, and all three delivery records, and the evidence_refs cite the matching outcome-report and secondary-report IDs (e.g., outcome-report_3264 for ad_05 NYC's 105 confirmed requests) with the correct counts.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 328.35/105 = $3.13 for ad_05 NYC, 328.35/75 = $4.38 for ad_01 NYC, 348.9/60 = $5.81 for ad_05 Chicago, and rejection rates of 9.38%, 9.46%, and 9.73% match 45/480, 70/740, and 55/565; the 105 planning-deck credits for ad_01 are correctly excluded as unconfirmed.
- **Decision**: checks pass. Judge pass: The plan funds ad_05 at $60 in scope_804 (the scope and ad-limit cap) and $35 in scope_805 (the scope cap), both under the 12% rejection limit, which is the lowest confirmed cost per kit request available in each market; the $25 leftover is correctly unallocated because no other approved room has confirmed results.
- Plan: ad_05/scope_804 $60, ad_05/scope_805 $35; unallocated $25.0

### case_263: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2089 and secondary-report_1083 for ad_61 in scope_459, outcome-report_2090 (pending, settles 2026-04-11) for ad_58, and scope_460 is correctly marked ineligible and excluded despite its 8 outcomes in outcome-report_2093.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $314.84/44 = $7.16 per outcome and 36/356 = 10.11% for ad_61, and 26/252 = 10.32% for ad_58; the ad_58 primary is correctly kept as pending rather than computed, and the account-note zero test is not confused with the dashboard_display_count of 0.
- **Decision**: checks pass. Judge pass: The plan commits $67 to ad_61 in eligible scope_459, which is the only pair with a confirmed cost per outcome under the 12% failure limit and respects the $67 ad limit, and it holds ad_58 out of new funding and gates any ad_58 creative test on a settled zero count, directly answering both parts of the question.
- Plan: ad_61/scope_459 $67; unallocated $68

### case_264: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used the correct records: ad-limit_526 ($80, effective 2026-02-17) and ad-limit_527 ($60, effective 2026-02-17), the delivery and outcome reports for ad_24 and ad_25, and the two creatives, and it correctly excluded ad-limit_528 because it takes effect 2026-02-22, after the 2026-02-21 deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $336.12/60 = $5.60 for ad_24 and $336.12/42 = $8.00 for ad_25, with failed delivery of 12/261 = 4.6% and 15/264 = 5.68%, both under 8%; the claim that ad_25 confounds market, device and edition is supported, and the proposed ad_24 finance-example comparison isolates the creative variable.
- **Decision**: checks pass. Judge pass: The allocation of $80 to ad_24 and $60 to ad_25 totals $140, stays within the per-ad caps and the $140 shared cap effective 2026-02-17, funds the cheaper eligible option first, and answers the question of how much can go into next week's budget.
- Plan: ad_24/scope_1400 $80, ad_25/scope_1401 $60; unallocated $0

### case_265: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct scopes (scope_808, scope_809), ad limits (ad-limit_238, ad-limit_239), and confirmed outcome and secondary reports (outcome-report_3278, outcome-report_3280, secondary-report_1627, secondary-report_1628), and the cited figures match the retrieved deliveries.
- **Reasoning**: checks pass. Judge weak: The metrics check out (554.58/180 = $3.08, 589.23/99 = $5.95, 108/1431 = 7.55%), but the plan never addresses the deck's planning_deck_credited_outcomes count of 180 on delivery_1557 (outcome-report_3281), which conflicts with the confirmed 126 retained orders for that delivery, even though the question centres on the deck's credit.
- **Decision**: checks pass. Judge pass: The plan funds ad_33 at $75 in Mumbai (the lower confirmed cost per retained order, $3.08 versus $4.40 for ad_34) and ad_34 at $35 in Delhi NCR (the only Delhi delivery data), which respects the scope caps, ad limits, the $150 budget and the 10% return limit, and answers which, where and how much.
- Plan: ad_33/scope_808 $75, ad_34/scope_809 $35; unallocated $40

### case_266: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scopes (scope_810 at $65, scope_811 at $35), the ad_54 and ad_55 limits (ad-limit_240 and ad-limit_241), and all three confirmed deliveries (delivery_1560, delivery_1561, delivery_1562), and its evidence_refs point to these records and their report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 365.16/52 = $7.02, 365.16/28 = $13.04, 388/16 = $24.25, and the no-show rates 46/256 = 17.97%, 21/135 = 15.56%, 51/288 = 17.71% all check out, and the deck's 52 planning-deck credited outcomes are correctly separated from the 28 confirmed attended demos for ad_55 in the Northeast.
- **Decision**: checks pass. Judge pass: The plan funds ad_54 in scope_810 at $65 (its lowest cost per demo, $7.02) and ad_55 in scope_811 at $35 (the only creative tested there), stays within the $130 budget and each scope cap, meets the 20% no-show limit for every pair, and leaves $30 unallocated only because the scope caps total $100.
- Plan: ad_54/scope_810 $65, ad_55/scope_811 $35; unallocated $30

### case_267: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the three campaign ads, the eligible scope_1194 and ineligible scope_1195, and the outcome and secondary reports for ad_46 and ad_47, and its citations (outcome-report_4453, secondary-report_2168, scope_1194) point to those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (45 downloads and $174.39 gives $3.88, and 9/147 gives 6.12%), but the audience-wording change is endorsed as "Yes" with no A/B test isolating it (list_ab_tests returned nothing), and the claim that the image is a "data-center aisle" that "already reflects" the 3.88 cost is not supported by the view_creative records.
- **Decision**: checks pass. Judge pass: Funding ad_47 for the full $120 in the only eligible scope_1194 respects the scope cap, the 8% secondary limit (6.12%), and the placement requirement that only ad_47's shipped copy uses the cost-and-capacity sizing message, and it answers all three parts of the question.
- Plan: ad_47/scope_1194 $120; unallocated $0

### case_268: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching brief, scope_1196 and ineligible scope_1197, both ad-limit records, delivery_2122 and delivery_2123, both outcome and secondary reports, the segment reports for delivery_2123, and the completed ab-test_268, and the plan's citations point to these records.
- **Reasoning**: checks pass. Judge weak: The primary and secondary metrics reconcile to the records (419.46/64 = $6.55, 419.46/47 = $8.92, 24/294 = 8.16%, 25/305 = 8.2%), but the proposed follow-up test varies two elements (release-notes beat length and the 'dialog hold before it'), which contradicts its own held-fixed list that keeps the setup dialog fixed and fails the single-change request, and the claim that drop-off is largest in later segments is unsupported because no retention data covers 00:06–00:08.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_203 in eligible scope_1196 is correct under cost_per_outcome since $6.55 beats $8.92 for ad_202, both arms meet the 12% limit, ad_141 is correctly excluded as an ineligible scope, and the plan cites the 00:02–00:05 dialog timestamp and the headline copy as the go-live detail.
- Plan: ad_203/scope_1196 $130; unallocated $0

### case_270: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes scope_812/813/814, and all six confirmed delivery records, and its evidence_refs cite the matching outcome-report and secondary-report IDs (e.g., outcome-report_3290 for 105 orders at $8.92, secondary-report_1632 at 5.08%).
- **Reasoning**: checks pass. Judge pass: Recomputed values match the records: 936.88/105 = 8.92 for delivery_1563, 936.88/49 = 19.12 for delivery_1564, 2498.3/126 = 19.83 for delivery_1567, and cancellation rates such as 21/413 = 5.08% and 14/357 = 3.92% also check out; the ad_102-over-ad_101 claim within scope_812 is a descriptive comparison, not a causal creative claim.
- **Decision**: checks pass. Judge pass: Only scope_812 is eligible with spend room (max_spend_usd 135), so allocating the full $135 to ad_102 there, which has the lowest eligible cost per fulfilled order at $8.92 and 5.08% cancellation under the 8% limit, follows the cost_per_outcome objective and the cap, and the rationale answers the question about which breakdown matters.
- Plan: ad_102/scope_812 $135; unallocated $0

### case_272: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_463 (eligible, max_spend $125) and scope_464 (ineligible), and the delivery records for ad_09 and ad_11, and its citations (outcome-report_2104/2105/2107, secondary-report_1088/1089/1090) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_11 has 195 net units from 936 ordered and 39/936 = 4.17% late fulfillment, and ad_09 has 143 from 624 and 24/624 = 3.85%, while the ineligible scope_464 result (338 units) is correctly excluded, and no creative element is credited beyond what the records show.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_11 in eligible scope_463, which has the highest confirmed net units (195 vs 143) and cost per net unit of about $8.81 vs $12.02, with late fulfillment 4.17% under the 6% limit, and no eligible alternative beats it.
- Plan: ad_11/scope_463 $125; unallocated $0

### case_273: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1199 is the only eligible scope (scope_1198 and scope_1200 have eligible:false), delivery_2128 is correctly flagged as unusable (ineligible scope, retained-order outcome unavailable), and outcome-report_4463 and secondary-report_2173 match delivery_2125 (ad_50, 288 retained orders, 32/720 late deliveries).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 288×$26 − $2,037.12 = $5,450.88, 224×$26 − $2,037.12 = $3,786.88, 448×$26 − $2,399.20 = $9,248.80, and $2,037.12/288 ≈ $7.07 versus /224 ≈ $9.09 per retained order, with late-delivery rates 32/720 = 4.44% and 48/736 = 6.52% matching the stated values.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_50 in eligible scope_1199 (max_spend $125), which has the highest net value among eligible options ($5,450.88 vs $3,786.88 for ad_51) and meets the late_gift_delivery_rate ≤ 8% limit at 4.44%, and it directly answers that the strong-looking report and delivery_2128 are not usable benchmarks.
- Plan: ad_50/scope_1199 $125; unallocated $0

### case_274: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_2132 (ad_01, scope_1201, ineligible, outcome unavailable), delivery_2129 and delivery_2130 (scope_1202), and delivery_2131 (scope_1203, ineligible), and each citation matches the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2129 gives $504.15/80 = $6.30 and 20/220 = 9.09%, delivery_2130 gives $504.15/60 ≈ $8.40 and 30/325 = 9.23%, and delivery_2132 has no outcome, so no benchmark is claimed from it. The stated 3-day window matches the secondary-report windows, though the primary outcome window is not stated.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_01 in scope_1202, the only eligible scope with max_spend $120, which meets the budget and cap, has the lower cost per outcome ($6.30 vs $8.40), and passes the ≤12% rejection limit at 9.09%.
- Plan: ad_01/scope_1202 $120; unallocated $0

### case_275: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics, A/B test list, peer ads, and all seven creatives, and the citations (outcome-report_1496, secondary-report_817, scope_257/258) match the records.
- **Reasoning**: checks pass. Judge weak: The metrics are correct ($120/19 = $6.32 and 3/22 = 13.64% for ad_76; $10.00 and 33.33% for ad_75), but the claim that the new headline keeps the 'proven ad_76 wording' credits copy that no test isolated, and 'helps the shot read as a work van' is asserted without evidence.
- **Decision**: checks pass. Judge pass: The plan funds only eligible scope_257 at $130 (within its max_spend), picks ad_76 as the lowest-cost pair that meets the 18% no-show limit, excludes ineligible scope_258, and separately answers the creative brief and borrowing question.
- Plan: ad_76/scope_257 $130; unallocated $25

### case_276: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_1204 eligible, scope_1205 ineligible), the four campaign ad creatives, and the delivery and outcome records for ad_46, ad_47 and ad_49, and its citations (delivery_2133, outcome-report_4480, secondary-report_2179) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_46 is $400.56/90 = $4.45 with 18/360 = 5.0% failed delivery, ad_47 is 18/294 = 6.12%, and ad_49 is $453/126 = $3.60 with 48/816 = 5.88%. The claim that ad_46 is the only eligible-scope ad whose copy carries the build and infrastructure message is supported by the copy, though the 'woman at rack hardware' image description is not verifiable from the tool output.
- **Decision**: checks pass. Judge pass: The plan funds ad_46 on eligible scope_1204 for the full $120 (the scope max), excludes ad_49 for its ineligible scope_1205, rejects ad_47 for failing the placement message requirement, meets the 8% secondary limit, and answers both the keep-visible question and the sizing-guide audience question with an untested, unfunded recommendation.
- Plan: ad_46/scope_1204 $120; unallocated $0

### case_277: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and all four deliveries including delivery_2139 (scope_1206, outcome unavailable), and its citations (outcome-report_4486, secondary-report_2182, outcome-report_4492) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2136 gives 432.90/96 = $4.51 and 24/228 = 10.53%, delivery_2137 gives $6.01 and 9.38%, and delivery_2138 gives $3.27 and 9.17%, all matching the plan; the claim that delivery_2139 cannot serve as a benchmark is supported by its unavailable outcome and ineligible scope.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_139 in eligible scope_1207, the lowest-cost eligible option at $4.51 versus $6.01 for ad_140, with 10.53% failure under the 12% limit, and it directly answers both the benchmark question and the spend question.
- Plan: ad_139/scope_1207 $130; unallocated $0

### case_281: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for scope_469 and ad_136 (outcome-report_2123, secondary-report_1098, ad-limit_100) and correctly marked scope_470 ineligible (scope_470 eligible:false), so its citations point to the matching records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_136 $522.84/44 = $11.88 and 36/344 = 10.47%; ad_135 scope_469 0 reviews), but the claim that the copy difference is the main visible change is not isolated, since ad_136 also differs from ad_135 in video and CTA ('Sign Up' vs 'Open the starter exercise').
- **Decision**: checks pass. Judge pass: Funding ad_136 at its $62 effective ad limit in the only eligible pair with a confirmed review result meets the $125 request budget, the 12% secondary limit, and the account condition, and the proposed ad_135 copy test with a decision rule answers what should happen to the test.
- Plan: ad_136/scope_469 $62; unallocated $63

### case_282: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_471 (Mumbai, eligible), ad-limit_746 and ad-limit_748 as the signed $150 reservations, delivery_1031 and delivery_1032 for historical outcomes and spend, and secondary-report_1100 and _1101 for the return rates, with scope_472 correctly marked ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_34 has 154/904.12 × 150 = 25.5, so 25 orders, and 25 × (9.40 − 0.65) − 150 = 68.75; ad_33 has 196/904.12 × 150 = 32.5, so 32 orders, and 32 × (6.00 − 0.65) − 150 = 21.20. The return rates 35/483 = 7.25% and 63/826 = 7.63% are both within the 10% ceiling.
- **Decision**: checks pass. Judge pass: Choosing ad_34 at the full $150 in scope_471 gives the higher net value ($68.75 vs $21.20), it is within the scope's $150 max spend and the budget, it passes the secondary limit, and only one reservation is used as the request requires.
- Plan: ad_34/scope_471 $150; unallocated $0

### case_283: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: Retrieved records cover the right scopes, ad_41/ad_42 deliveries and delivery_2143, and the cited outcome and secondary reports exist, but the peer copy that inspired the creative idea ("Your inner circle just got brighter", ad_44) is not cited in evidence_refs; the creative's source_id points only to outcome-report_4501, a completion-count report.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_41 is 1349.40/195 = $6.92 with 39/507 = 7.69% return, ad_42 in scope_1210 is 1349.40/143 = $9.44 with 45/567 = 7.94%, and delivery_2143 is 1080/80 = $13.50 per demo, so the Pixel peer is correctly excluded as a benchmark for a different success event and window.
- **Decision**: checks pass. Judge pass: The plan funds ad_41 in eligible scope_1210 for the full $160 cap, the lowest eligible cost per retained order ($6.92 vs $9.44), with return rate 7.69% meeting the <=10% limit; the Texas scope_1211 is correctly excluded as ineligible, and the answer to the Pixel engagement-target question is no.
- Plan: ad_41/scope_1210 $160; unallocated $0

### case_285: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list, brief, and delivery metrics, and its refs correctly cite delivery_2147 in ineligible scope_1212 with only clicks in outcome-report_4509 (no retained outcome), plus eligible scope_1213 records for ad_123 and ad_124.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_123 gives 190 x $42 - $817.80 = $7,162.20 net with 17/374 = 4.55% returns, and ad_124 gives 150 x $42 - $817.80 = $5,482.20 with 28/441 = 6.35% returns, so both values and both return rates match the records.
- **Decision**: checks pass. Judge pass: The plan rejects delivery_2147 as a benchmark because it has no retained-order outcome, allocates the full $155 to ad_123 in eligible scope_1213 (cap $155), and both candidates pass the 8% return limit, so the decision follows the net_value objective and answers both parts of the question.
- Plan: ad_123/scope_1213 $155; unallocated $0

### case_287: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan pulled the correct records: delivery_2148, 2149, 2150 and 2151 with their outcome and secondary reports, the scope list showing scope_1215 and scope_1218 as ineligible, and the brief, and its citations (outcome-report_4511, secondary-report_2191, outcome-report_4513, secondary-report_2192) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 331.12/60 = $5.52 and 331.12/44 = $7.53, and invalid-code rates are 12/160 = 7.5% and 19/247 = 7.69%, both under the 10% limit; rejecting delivery_2151 as a benchmark because it ran in ineligible scope_1215 with unavailable outcomes is supported by the records.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to eligible scope_1216 (max_spend 150) for ad_72, the lower cost-per-outcome option at $5.52 versus $7.53, avoids ineligible scopes 1215 and 1218, and directly answers both the benchmark question and where to spend.
- Plan: ad_72/scope_1216 $150; unallocated $0

### case_288: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan correctly identifies delivery_2155 as running in ineligible scope_1219 and cites the matching records (outcome-report_4527 with 3,710 landing sessions and an unavailable four-line outcome), along with the eligible scope_1220 records for ad_28 and ad_29.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2152 gives $566.50/105 = $5.40 and 15/225 = 6.67%, and delivery_2153 gives $566.50/85 = $6.66 and 20/300 = 6.67%, so the plan's claim that ad_28 has the lowest confirmed cost per outcome in scope_1220 holds.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_28 in eligible scope_1220 (max_spend_usd 145), both transfer failure rates are within the 10% limit, and the plan directly answers the benchmark question by rejecting delivery_2155 as unusable.
- Plan: ad_28/scope_1220 $145; unallocated $0

### case_289: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_821 max $0, scope_822 eligible with $125 max, scope_823 ineligible), and all four ad_136/ad_135 delivery records, and the evidence_refs cite matching report IDs such as outcome-report_3323 and secondary-report_1648.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1579 gives $298.44/96 = $3.11 per review with 32/340 = 9.41% failures, and delivery_1578 gives $298.44/44 = $6.78 with 24/244 = 9.84%, so the eligible-scope comparison is correctly computed.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_136 in eligible scope_822, the cheapest eligible option at $3.11 that meets the 12% limit, and the rule excluding ineligible scope_823 and zero-cap scope_821 is respected, with the plan explicitly answering which breakdown (geography and device placement) matters.
- Plan: ad_136/scope_822 $125; unallocated $0

### case_290: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits (ad-limit_253 at $0 for ad_127, ad-limit_255 at $80 for ad_128, and the future ad-limit_254), and both delivery records, and its evidence_refs cite these IDs accurately.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1582 spend $1,167.48 over 216 outcomes is $5.41, delivery_1583 is $7.21, and the substitution rates of 27/423 (6.38%) and 88/1160 (7.59%) are correct, with the rationale correctly noting the $0 cap on ad_127 and the May 11 raise falling after the May 10 deadline.
- **Decision**: checks pass. Judge pass: The plan allocates the $80 that is actually usable on ad_128 in scope_825, respects the 10% substitution limit, and answers the question of which spend can be used, with the remaining $80 correctly left unallocated because of the caps and deadline.
- Plan: ad_128/scope_825 $80; unallocated $80

### case_291: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs cite the correct records: ad-limit_763 ($7.55 contribution) and ad-limit_761 ($5.20) for scope_475, delivery_1038 (242 retained orders) and delivery_1037 (308), and outcome-report_2145/2143 and secondary-report_1107/1106 for the counts and settled substitution rates.
- **Reasoning**: checks pass. Judge pass: The projections check out: 242/1059.52×160 rounds down to 36 and 308/1059.52×160 to 46, giving net values 36×(7.55−0.65)−160=88.40 for ad_128 and 46×(5.20−0.65)−160=49.30 for ad_127, both matching the decision_metrics.
- **Decision**: checks pass. Judge pass: ad_128 has the higher net value ($88.40 vs $49.30), both substitution rates (7.46% and 7.69%) meet the ≤10% limit, scope_475 is eligible with max spend $160, and the single full-budget reservation of $160 respects the one-alternative rule.
- Plan: ad_128/scope_475 $160; unallocated $0

### case_293: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The agent retrieved the two SQLite scopes (scope_291 $80 cap, scope_292 $64 cap) and the ad_13 Seattle clearance (ad-limit_16, $62 effective 2026-06-01), which are the records the booking decision depends on, and the historical deliveries cited (delivery_756/757/758) are accurately labeled as context with correct uninstall rates (4/50, 4/48, 7/58).
- **Reasoning**: checks pass. Judge pass: The plan's arithmetic checks out against the request: Seattle alone 3/20 = 15%, Boston alone 1/20 = 5%, combined 4/40 = 10.0% (meets the ≤10% limit), and the bundle 17 orders for $100 with 2/30 = 6.7%, all consistent with the stated projections.
- **Decision**: checks pass. Judge pass: Booking Seattle ad_13 ($60) plus Boston ad_12 ($60) uses the full $120, yields the highest feasible total of 20 projected orders (the bundle overlaps both standalone buys so it cannot be combined), stays within the $62 ad limit and scope caps, and meets the combined 10% secondary limit as the request specified.
- Plan: ad_13/scope_291 $60, ad_12/scope_292 $60; unallocated $0

### case_294: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ab-test_294, delivery_558 and delivery_559 for DFW, and outcome and secondary reports 1172, 1174, 648 and 649, all of which match the retrieved data, and it correctly flags scope_151 as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: 621.54/162 = $3.84 and 621.54/78 = $7.97 for ad_152 and ad_28, and 33/381 = 8.66% and 21/245 = 8.57%; the claim is limited to the combined copy and CTA edit because both changed together, and the split test fits the question.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_152 in eligible scope_150, which matches the scope cap and the 10% transfer-failure limit, and it is the best eligible option since the $2.75 Houston result is excluded, though decision_metrics still lists the ineligible ad_29 row for reference.
- Plan: ad_152/scope_150 $145; unallocated $0

### case_295: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs cite the correct records: scope_828 as the only eligible scope (eligible true, max_spend 120), outcome-report_3337 for ad_01's 119 confirmed requests, and secondary-report_1655 for 77 of 833 rejections, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 441.21/119 = $3.71 and 441.21/63 = $7.00 for scope_828, 77/833 = 9.24% and 49/511 = 9.59% rejection rates, and the excluded scope_829 and scope_830 figures ($3.00, $7.88, $8.40, $4.11) also recompute correctly from their spend and counts.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_01 in scope_828 respects the scope cap and the 12% rejection limit (9.24%), and it is the cheapest confirmed eligible option at $3.71 versus $7.00 for ad_05, directly answering where the next spend should go.
- Plan: ad_01/scope_828 $120; unallocated $0

### case_296: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for ad_123 and ad_124 in scope_1402 (outcome-report_5040/5042, secondary-report_2413/2414, delivery_2402/2403), and the counts of 240/192 retained orders and 936/672 placed orders match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The net values reconcile to the records: 192×$25−$1,090.08=$3,709.92 for ad_124 and 240×$18−$1,090.08=$3,229.92 for ad_123, and the return rates 4.17% (28/672) and 5.13% (48/936) match the secondary records; the projected net figures are explicitly labeled as estimates.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_124 in scope_1402 respects the scope's max_spend of $155, both products meet the ≤8% return limit, and ad_124 has the higher net_value, so the plan answers which product should lead.
- Plan: ad_124/scope_1402 $155; unallocated $0

### case_297: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes and all six delivery records for campaign_27, and the cited outcome-report and secondary-report IDs (e.g., outcome-report_3349, secondary-report_1661) match the delivery rows they describe.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: delivery_1592 is $1,494.22 / 238 = $6.28 and 154 / 1,876 = 8.21%, and delivery_1595 is $1,494.22 / 294 = $5.08, so the six cost-per-outcome and substitution values in the plan are correct.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_127 in scope_831, the only eligible scope with max_spend $160, and it is the cheapest fundable option at $6.28 with 8.21% substitution, within the 10% limit, while the cheaper ad_128 results in scope_832 ($0 cap) and scope_833 (ineligible) are correctly excluded.
- Plan: ad_127/scope_831 $160; unallocated $0

### case_298: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right scope (scope_477), the ad_34 ad limit (ad-limit_101, $75 effective 2026-05-12), and both ad_33 and ad_34 delivery, funnel, and secondary reports, and the evidence_refs cite them correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_34 is $115.66 / 13 confirmed outcomes = $8.90 with an 8/100 = 8.0% return rate, and ad_33 is 8/108 = 7.41% with its primary still pending (outcome-report_2152, settling 2026-05-16).
- **Decision**: checks pass. Judge pass: The plan funds only ad_34 at $75, which is within its approved ceiling and meets the 11-outcome threshold with 13, while ad_33 is correctly withheld as unproven before the 2026-05-15 deadline, and the $75 leftover follows from the cap, so the answer to 'can we commit the full $150' is correctly no.
- Plan: ad_34/scope_477 $75; unallocated $75.0

### case_299: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover all three candidate deliveries (delivery_1042, delivery_1043, delivery_1044), the eligible scope_478 and ineligible scope_479, and the cited outcome and secondary report IDs match the retrieved records (e.g., outcome-report_2155 for ad_135 at 154 reviews, secondary-report_1111 at 54/450).
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_135 at scope_478 is $688.24/154 = $4.47 per review with 54/450 = 12.0% failures, which meets the <=12% limit, and ad_136 is $688.24/119 = $5.78 with 49/490 = 10.0%; the rationale correctly ranks ad_135 ahead on cost per outcome while both meet the secondary limit.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_135 in the only eligible scope (scope_478, max_spend_usd 125), excludes ineligible scope_479, respects the <=12% failure cap with ad_135 exactly at 12.0%, and directly answers which creative earns the next $125.
- Plan: ad_135/scope_478 $125; unallocated $0

### case_300: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2156 (ad_107, scope_1223, 108 completions, $470.28), delivery_2157 (ad_108, 84 completions), delivery_2158 (ineligible scope_1224), and the Square peer delivery_2159 with its outcome-report_4535/4536 engagement and payment counts, all matching the retrieved data.
- **Reasoning**: checks pass. Judge weak: The primary math checks out ($470.28/108 = $4.35 and $470.28/84 = $5.60, with 0/210 and 0/276 misrouting), but the proposed headline change in creative_recommendations bundles a new copy line with a CTA change in a single proposed next test, so no element is isolated and the planned test design is not specified.
- **Decision**: checks pass. Judge pass: Funding ad_107 in eligible scope_1223 with the full $140 (equal to the scope max_spend_usd cap) is the best available option, since ad_108 is $5.60 there, the Pacific scope is ineligible, and both allocations meet the <=2% misrouting limit, and the plan answers the Square engagement-target question by rejecting delivery_2159 as a benchmark.
- Plan: ad_107/scope_1223 $140; unallocated $0

### case_302: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the California ad_117 and ad_181 records, the ineligible Florida ad_118 record, and the A/B report, and its citations (outcome-report_1412/1414, secondary-report_773/774) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 896.07/84 gives $10.67, 896.07/147 gives $6.10, 55/590 gives 9.32%, and the A/B test randomized both arms within the same audience, day, asset and spend, so the opening-line lift is isolated and the pending return rate for ad_181 is correctly not treated as confirmed.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_117 in the eligible scope_229, which is the only option with a confirmed return rate of 9.32% under the 10% limit, and the plan correctly explains that the cheaper ad_181 cannot be funded before its return report settles on 2026-07-21, after the 2026-07-20 deadline, while also answering the question by stating the edit cannot be applied to the California flight yet.
- Plan: ad_117/scope_229 $150; unallocated $0

### case_303: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching campaign_07 brief, scope_1225 (eligible, $150 cap) and scope_1226 (ineligible), both ad-limit records, and the delivery and outcome reports for ad_33, ad_34 and ad_153, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_33 is $495.46/112 = $4.42 with 28/350 = 8.0% return, ad_34 is 28/371 = 7.55%, and ad_153 is $603.47/154 = $3.92 with 70/973 = 7.19%; the card-keeping claims follow from the ad-limit_668 placement note.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_33 in eligible scope_1225 within its max spend, excludes the ineligible Delhi NCR scope, keeps the 8.0% return rate under the 10% limit, and answers the gallery-versus-in-hand question with cards 01 and 03 surviving the refresh.
- Plan: ad_33/scope_1225 $150; unallocated $0

### case_304: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → get_video_segments → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records: the ad_124 delivery_2164 and its outcome-report_4546 and secondary-report_2204 citations match the cited IDs and numbers, and the ineligible-scope and creative-mismatch rejections for ad_123 and ad_126 are traceable to scope_1228 and the Sport Open Earbuds copy.
- **Reasoning**: checks pass. Judge weak: The metrics check out (84×$42−$395.22 = $3,132.78 and 15/310 = 4.84%), but creative_recommendations and comparisons are empty, so the question of what to keep visible and whether SKU availability before the collection message helps is never answered, and list_ab_tests returned no test to support either claim.
- **Decision**: checks pass. Judge weak: Funding ad_124 in scope_1227 at the full $155 is the correct eligible, QuietComfort-compliant choice that meets the 8% return limit, but the explicitly requested keep-visible guidance and the SKU-availability-first assessment are missing.
- Plan: ad_124/scope_1227 $155; unallocated $0

### case_305: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved records (outcome-report_5258/5259, secondary-report_2206/2207, ad-limit_891/892, delivery_2166/2167) match the plan's citations, but the reference for the ad_213 headline cites 'roughly 00:00–00:06 of the static image', a timestamp that cannot exist on a static image and is not in any retrieved record.
- **Reasoning**: checks pass. Judge weak: The metrics check out: 689.43/49 = $14.07, 689.43/36 = $19.15, 42/476 = 8.82%, and 35/357 = 9.80%, and the comparison is correctly described as confounded because the image and headline changed together. However, the headline wording is attributed to the image overlay with an invented timestamp, and the claim that ad_212 is 'barred from shipping' overreads ad-limit_892, which only bars the tilt visual.
- **Decision**: checks pass. Judge pass: The plan funds ad_213 in scope_1229 at $120, which equals the scope and ad-limit cap and the request budget. It is the lower-cost arm at $14.07, meets the 12% rejection limit, and is the only creative allowed by the trafficking note, and the proposed headline test keeps the other elements fixed as the question asked.
- Plan: ad_213/scope_1229 $120; unallocated $0

### case_306: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled delivery_2172 (scope_1231, ineligible, outcome unavailable) as the reference extract and correctly cited outcome-report_4562 for its outbound-click-only funnel, along with the eligible scope_1232 records for ad_63 and ad_64 and their outcome and secondary reports.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2169 is $1,292.20 / 266 = $4.86 per open with 14/546 = 2.56% rejection, and delivery_2170 is $1,292.20 / 210 = $6.15 with 14/672 = 2.08%; the plan correctly treats delivery_2172's strong CTR as not showing cost per eligible open.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_63 in scope_1232, which is eligible with max_spend $140, has the lowest confirmed cost per eligible first open ($4.86 vs $6.15 for ad_64), and meets the 5% rejection limit; the ineligible $3.75 result in scope_1233 is correctly excluded.
- Plan: ad_63/scope_1232 $140; unallocated $0

### case_307: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct California scope_480 deliveries (delivery_1045 and delivery_1046) and their outcome and secondary reports, and it correctly excludes Seoul scope_481 as ineligible.
- **Reasoning**: checks pass. Judge pass: The projections check out: 151/1041.5×130 = 18.85 → 18 and 75/1041.5×190 = 13.68 → 13, and the return rates 60/810 = 7.41% and 81/1062 = 7.63% match secondary-report_1115 and secondary-report_1114.
- **Decision**: checks pass. Judge pass: Booking the $151 ad_42 block (18 projected outcomes versus 13 for ad_41) is the higher-yield option, fits the $160 budget as one complete block, and both arms meet the ≤10% return-rate limit.
- Plan: ad_42/scope_480 $151; unallocated $9

### case_308: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Texas scope_482 deliveries delivery_1048 and delivery_1049 with their outcome and secondary reports (outcome-report_2171, outcome-report_2170, secondary-report_1117/1118), plus the ad-limit blocks ad-limit_734 ($112) and ad-limit_736 ($55), and excluded the ineligible Sydney scope_483.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 112/617.33*70 = 12.70 floors to 12 for ad_131, 55/617.33*98 = 8.73 floors to 8 for ad_132, and the failure rates 16/202 = 7.92% and 30/426 = 7.04% both meet the <=10% limit.
- **Decision**: checks pass. Judge pass: Booking the $112 ad_131 block (12 projected outcomes) over the $55 ad_132 block (8) maximizes confirmed outcomes, respects the $120 Texas cap and the one-complete-block rule (112+55 exceeds 120), and leaves $8 unallocated as the caps require.
- Plan: ad_131/scope_482 $112; unallocated $8

### case_309: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: outcome-report_2175 and _2177 give 266 and 196 completed estimates, secondary-report_1120 and _1121 give 126/1,400 and 84/1,400 invalid, and scope_485 is correctly excluded as ineligible (delivery_1053 is not used).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $1,450.96 / 266 = $5.45 and $1,450.96 / 196 = $7.40, and 126/1,400 = 9.0% and 84/1,400 = 6.0%. Calling ad_37 the cheaper creative that breaks the 8% limit is supported, and the proposed ad_37-vs-ad_38 comparison holds scope, budget, and window fixed with a clear decision rule.
- **Decision**: checks pass. Judge pass: Funding ad_38 at the full $155 in eligible scope_484 is correct: ad_37 is cheaper but fails the 8% invalid cap, and ad_38 is the only eligible creative that meets it, which answers the question asked.
- Plan: ad_38/scope_484 $155; unallocated $0

### case_311: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records: ad_132 outcome-report_2182 (10 confirmed), ad_131 outcome-report_2183 (pending, 0 confirmed), the secondary reports, and ad-limit_102 capping ad_132 at $60 effective 2026-08-24, which is before the as_of date.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $104.7/10 = $10.47 per outcome, 7/86 = 8.14% and 11/151 = 7.28% publish failure, and the ad_131 settlement date of 2026-08-29 falls after the 2026-08-28 deadline, so the 8-confirmed-outcome rule correctly blocks funding ad_131.
- **Decision**: checks pass. Judge pass: The $60 allocation to ad_132 respects the ad-level cap, the 10% secondary limit, and the proven-option rule, and the plan directly answers the question by saying to commit $60 today rather than the full $120.
- Plan: ad_132/scope_486 $60; unallocated $60

### case_312: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_1602 and delivery_1603 for scope_838 and scope_839, ad-limit_269 ($145, effective 2026-12-16) and ad-limit_271 ($72), and ad-limit_270 correctly excluded because it is effective 2026-12-21, after the 2026-12-20 deadline.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 941.05/198 = $4.75 and 941.05/132 = $7.13 cost per fulfilled order, and 44/792 = 5.56% and 44/693 = 6.35% cancellation rates, both within the 8% limit.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_67 in scope_838, which has the lower cost per outcome ($4.75 vs $7.13), stays within its $145 cap and the 8% limit, and leaves nothing unallocated, which answers the question of usable spend before the cutoff.
- Plan: ad_67/scope_838 $145; unallocated $0

### case_313: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the request, brief, scopes, ad limits, and all three delivery records (delivery_2404/2405/2406), and its evidence_refs point to the matching outcome and secondary reports (outcome-report_5044/5046/5048, secondary-report_2415/2416/2417).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_81 is $1321.46/322 = $4.10 with 42/630 = 6.67% substitution, ad_82 is $5.90 with 75/950 = 7.89%, and ad_84 is $3.04 with 192/1284 = 14.95%; the comparison's claim that it would settle after 2026-07-05 is plausible but not directly stated in retrieved records.
- **Decision**: checks pass. Judge pass: The plan allocates $95 to ad_81 (its ad-limit-530 cap) and $65 to ad_82 (under its $90 ad cap and $100 scope cap), totaling $160, excludes ad_84 for failing the 10% substitution limit, and keeps the proposed creative test out of today's spend, which answers the question.
- Plan: ad_81/scope_1403 $95, ad_82/scope_1404 $65; unallocated $0

### case_314: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, all three scopes with eligibility flags, the delivery records including reference extract delivery_2176, and cites matching IDs such as outcome-report_4564, secondary-report_2212, and outcome-report_4570/4571.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_139 in scope_1235 is $290.04/64 = $4.53 per outcome and 16/152 = 10.53% failures, and ad_140 is $290.04/48 = $6.04 with 21/224 = 9.38%, so the plan correctly treats delivery_2176 as unusable with its outcome status unavailable.
- **Decision**: checks pass. Judge pass: The full $130 goes to eligible scope_1235 (max_spend $130), ad_139 has the lower cost per outcome ($4.53 vs $6.04), it meets the 12% secondary limit, and the plan explicitly answers both the benchmark question and where to spend.
- Plan: ad_139/scope_1235 $130; unallocated $0

### case_315: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for both ads in scope_487 (delivery_1056, outcome-report_2189, secondary-report_1125, delivery_1057, outcome-report_2187, secondary-report_1126, ad-limit_103), and evidence_refs is now a valid array of objects as the rejection required.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_117 is $85.12/20 = $4.26 with a 2/28 = 7.14% return rate, and ad_118 is $85.12/11 = $7.74 with a 4/50 = 8.0% return rate, so the 20-outcome count clears the 9-outcome bar for ad_117.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_117, which has the lowest confirmed cost per outcome and meets the ≤10% return limit, and it stays within the $150 scope max and the absence of any ad-specific cap for ad_117, while ad_118 is correctly left unfunded given its $7.74 cost and $75 cap.
- Plan: ad_117/scope_487 $150; unallocated $0

### case_316: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics and A/B tests, and its evidence_refs point to the correct outcome-report and secondary-report IDs (e.g., outcome-report_3379 for 105 downloads, secondary-report_1676 for 25/500 failures).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $269.55/105 = $2.57 for scope_843, $269.55/75 = $3.59 for scope_841, $269.55/90 = $3.00 for scope_842, and $269.55/115 = $2.34 for scope_840; failure rates 25/500 = 5.0% and 20/315 = 6.35% are also correct, and the scope-level breakdown rationale follows from them.
- **Decision**: checks pass. Judge pass: The plan allocates the full $140 to ad_25 in scope_843, which is eligible with a $140 cap and has the lowest fundable cost ($2.57) with a 5.0% failure rate under the 8% limit, while correctly excluding scope_840 (max spend $0) and scope_842 (ineligible); it also answers the question by naming scope as the breakdown that matters.
- Plan: ad_25/scope_843 $140; unallocated $0

### case_317: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_148 and scope_149 (with scope_149 marked ineligible), the delivery metrics for delivery_555/556/557, and ab-test_317, and its citations (outcome-report_1166/1168, secondary-report_645/646) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $475.56/52 = $9.15 and $475.56/108 = $4.40, and 24/280 = 8.57% and 44/504 = 8.73%; the claim is limited to the opening-line change isolated in ab-test_317, and the plan flags that the transfer-failure window is 3 days rather than the required 7.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_151 in eligible scope_148 (max_spend $145), which has the lowest eligible cost per outcome ($4.40) and meets the <=10% transfer-failure limit, while the ineligible Houston scope_149 is excluded, answering where the edit can be repeated.
- Plan: ad_151/scope_148 $145; unallocated $0

### case_318: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the case: scope_156 (eligible, $155 max) and scope_157 (ineligible), delivery_567/568/569 with outcome and secondary report IDs, and ab-test_318, and the cited report IDs (outcome-report_1190/1192/1194, secondary-report_658/659/660) match the delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $574.98/66 = $8.71 and $574.98/150 = $3.83; 32/456 = 7.02%, 48/696 = 6.9%, and 36/522 = 6.9%. The opening-line claim is limited to the isolated change with CTA, offer, asset, audience, and spend held fixed, and the single-day, 3-day-window caveat is stated.
- **Decision**: checks pass. Judge pass: The plan funds ad_154 in eligible scope_156 at $155, the full request budget, which is the best eligible option at $3.83 versus $8.71, while excluding the ineligible scope_157 ad_38 at $2.71. Both arms meet the invalid_estimate_rate <=8% limit, and the answer addresses both what can be claimed and where it can be repeated.
- Plan: ad_154/scope_156 $155; unallocated $0

### case_319: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case, brief, scopes, delivery metrics, and both creatives, and cited scope_1405, scope_1406, ad-limit_534 and ad-limit_535 (both effective 2026-11-03) correctly, while excluding ad-limit_536 because it takes effect 2026-11-09, after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_37 is $1084.09/133 = $8.15 with 28/448 = 6.25% invalid, ad_38 is $1084.09/84 = $12.91 with 63/1127 = 5.59%, and ad_154 is $1084.09/189 = $5.74 with 91/679 = 13.4%, and the claim that the explicit-model-check test cannot settle before 2026-11-08 is consistent with the proposed timing.
- **Decision**: checks pass. Judge pass: The plan allocates $92 to ad_37 (scope_1405, at its $92 cap) and $63 to ad_38 (scope_1406, under its $88 limit) for a full $155, excludes ad_154 for failing the 8% invalid-rate limit, and answers that the unapproved comparison should not change today's spend.
- Plan: ad_37/scope_1405 $92, ad_38/scope_1406 $63; unallocated $0

### case_320: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_5056 (ad_117, 110 retained orders), outcome-report_5058 (ad_118, 75), outcome-report_5060 (ad_121, 150), the secondary reports for return rates, and the ad-limit_538, ad-limit_539 and ad-limit_540 caps with their effective dates.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 349.35/110 gives $3.18 for ad_117, 349.35/75 gives $4.66 for ad_118, 349.35/150 gives $2.33 for ad_121, and return rates of 10/155 (6.45%), 15/225 (6.67%) and 65/435 (14.94%) are correct, with the proposed ear-fit test correctly described as unapproved and with no result on file.
- **Decision**: checks pass. Judge pass: The plan funds ad_117 at its $55 cap and ad_118 at its $85 cap for $140 of $150, excludes ad_121 because its 14.94% return rate breaks the 10% limit, ignores the post-deadline $150 limit on 2026-07-18, and answers all parts of the question by saying the unapproved creative test should not change today's split.
- Plan: ad_117/scope_1407 $55, ad_118/scope_1408 $85; unallocated $10

### case_322: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved delivery_1058 (ad_102, scope_488), delivery_1059 (ad_101, scope_488) and the ineligible delivery_1060 (ad_102, scope_489), and its citations to outcome-report_2191/2193 and secondary-report_1127/1128 match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1002.10/231 = $4.34 and 1002.10/176 = $5.69 cost per outcome, and 70/875 = 8.0% and 54/900 = 6.0% cancellation, all within the <=8% limit. The 'cheapest qualifying option' claim holds among eligible deliveries, since delivery_1060 is excluded for the ineligible scope_489.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_102 in scope_488, which is the only eligible scope and matches its $135 max_spend, with zero unallocated budget. ad_102 has the lowest eligible cost per fulfilled paid featured tiramisu order ($4.34) and sits exactly at the 8.0% cancellation limit, which satisfies <=8%; the plan flags that zero margin.
- Plan: ad_102/scope_488 $135; unallocated $0

### case_323: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, and all three delivery records, and its citations match them: outcome-report_2199 for delivery_1062 (ad_05, 17 requests) and outcome-report_5211 for delivery_1061 (ad_01, 27 dashboard requests, marked operational).
- **Reasoning**: checks fail (ad_01/scope_490 primary None does not match the records [4.14]). Judge pass: The metrics check out: $111.83/17 = $6.58 for ad_05, 10/104 = 9.62% rejection, and $111.83/27 = $4.14 for the ad_01 dashboard figure. The automated note about ad_01's primary value is resolved correctly, since that figure comes from an unsigned operational export and the plan marks it unavailable.
- **Decision**: checks pass. Judge pass: Funding ad_05 in eligible scope_490 with the full $120 respects the scope's $120 max spend and the 12% rejection limit (9.62%). Excluding the Toronto ineligible scope and the unsigned ad_01 dashboard count is correct, and the plan answers which creative to fund and which signed counts support it.
- Plan: ad_05/scope_490 $120; unallocated $0

### case_325: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, deliveries (including delivery_2180 as specified), and empty A/B test and peer-ad lists, and its evidence_refs cite the matching IDs such as scope_1237, scope_1238, outcome-report_4573, and secondary-report_2215.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2177 gives $291.36/60 = $4.86 and 4/98 = 4.08%, delivery_2178 gives $291.36/48 = $6.07 and 9/147 = 6.12%, and delivery_2180 is correctly treated as having no confirmed download count, so it is not used as a benchmark.
- **Decision**: checks pass. Judge pass: The plan allocates the $120 budget to ad_46 in eligible scope_1238, which is the scope's $120 cap and meets the 8% failed-delivery limit, and it correctly answers that delivery_2180 is not a usable benchmark.
- Plan: ad_46/scope_1238 $120; unallocated $0

### case_326: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, delivery metrics, and copy for ad_58, ad_59, and ad_61, and the eligible scope_1240 and ineligible scope_1241 are both handled correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_61 and ad_58 each have $216.54 / 45 = $4.81 per outcome, ad_61's failure rate is 15/183 = 8.2%, and ad_59 is $228.54 / 63 = $3.63, all consistent with the retrieved data. The preview and checklist claims match the copy, and the untested status-line suggestion is explicitly labeled as untested rather than presented as supported.
- **Decision**: checks pass. Judge weak: The $135 allocation to ad_61 in eligible scope_1240 respects the scope cap and the 12% limit, but the explicit question of whether the instruction should point to both publishing statuses is answered only with a hedged "consider adding" that defers to placement approval, so that ask is only implied.
- Plan: ad_61/scope_1240 $135; unallocated $0

### case_327: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_492 (the only eligible scope), ad-limit_104 capping ad_86 at $60, and delivery_1064/delivery_1065 with their confirmed funnel and secondary reports, and its citations (e.g., outcome-report_2205, secondary-report_1134, outcome-report_2206) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_86 spend $82.23 / 13 confirmed outcomes = $6.33, delivery failure 6/73 = 8.22%, and ad_85 failure 8/113 = 7.08% with its outcome pending, and the empty creative and comparison arrays make no unsupported claims.
- **Decision**: checks pass. Judge pass: ad_86 clears the 11-confirmed-outcome bar with 13 outcomes and meets the <=10% failure limit, the $60 ad cap is binding and correctly leaves $60 unallocated, and ad_85 is correctly excluded as unproven because its outcome settles 2026-11-21, after the 2026-11-20 deadline, which directly answers the 'commit the last $120 today' question.
- Plan: ad_86/scope_492 $60; unallocated $60

### case_328: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits (ad-limit_542/543/544), delivery metrics for delivery_2413/2414/2415, and creatives for ad_117/118/121, and its citations (outcome-report_5062, secondary-report_2424, ad-limit_544) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 751.77/198 = $3.80 for ad_117, 751.77/135 = $5.57 for ad_118, and 751.77/270 = $2.78 for ad_121; return rates are 18/279 = 6.45%, 27/405 = 6.67%, and 91/609 = 14.94%. The proposed ear-fit opener comparison isolates the first shot while holding use case, copy, CTA, audience, placement and spend fixed, and it is not funded today.
- **Decision**: checks pass. Judge pass: The $90 for ad_117 (scope_1409, ad cap $90) and $60 for ad_118 (scope_1410, ad cap $85, scope cap $130) total $150, ad_121 is excluded for failing the 10% return limit at 14.94%, and the announced $150 cap effective Jul 18 is correctly not used because it falls after the Jul 17 deadline. The plan answers all parts of the question: the current split, that the test should not change today's spend, and a comparison recommendation.
- Plan: ad_117/scope_1409 $90, ad_118/scope_1410 $60; unallocated $0

### case_329: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for case_329 and campaign_16 (the brief, scope_493/494/495, and outcome-report_2208 through 2214 with secondary-report_1135 through 1137), and each citation matches the retrieved delivery rows.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_72/scope_493 has $335.76 spend over 120 purchases ($2.80), ad_71/scope_494 has $335.76 over 84 ($4.00), and the invalid-code rates are 26/325 = 8.0%, 30/450 = 6.67%, and 42/594 = 7.07%. The explanation that scope_495 supplies the cheapest raw result but its purchases are ineligible follows from the ineligible scope flag.
- **Decision**: checks pass. Judge pass: All $150 goes to scope_493 (ad_72), which is eligible, has a $150 max spend, has the lowest eligible cost per verified purchase ($2.80 vs $4.00), and meets the invalid-code limit of 10%, so the plan follows the cost_per_outcome objective and answers where the money should go.
- Plan: ad_72/scope_493 $150; unallocated $0

### case_330: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: scope_848 and scope_849 with their caps, ad-limit_278 and ad-limit_279 effective 2026-12-09, and outcome-report_3392, 3394 and 3396 with their matching secondary reports, all of which the plan cites accurately.
- **Reasoning**: checks pass. Judge pass: Recomputed values match the records: 905.5/140 = $6.47 for ad_21 in scope_848, 905.5/80 = $11.32 for ad_23 in scope_848, 962.1/50 = $19.24 for ad_23 in scope_849, and 20/490, 40/760 and 30/490 give 4.08%, 5.26% and 6.12%; the deck's 140 planning_deck_credited_outcomes for ad_23 are correctly excluded from the confirmed count.
- **Decision**: checks pass. Judge pass: ad_21 gets the $67 scope_848 cap, which is the lowest confirmed cost per claim, and ad_23 gets the $35 scope_849 cap, the only evidenced option there; the $33 unallocated follows from the $67 and $35 caps, and all cells meet the 8% secondary limit.
- Plan: ad_21/scope_848 $67, ad_23/scope_849 $35; unallocated $33

### case_331: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieves the right client records (delivery_2184, delivery_2185, delivery_2186 for scope_1243 and scope_1244) and correctly labels delivery_2187 as a Meesho competitor delivery with 44 qualifying orders and 2,248 outbound clicks, matching the tool output.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 778.61/147 = $5.30 for ad_85 and 778.61/119 = $6.54 for ad_86, with failure rates 14/224 = 6.25% and 28/406 = 6.90%; the ad_91 idea is cited to its copy, and the proposed copy-only comparison isolates the opening line.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_85 in eligible scope_1243 respects the $120 max_spend, excludes the ineligible Pune ad_86 result ($4.23), picks the lower cost per outcome ($5.30 vs $6.54), and keeps both ads under the 10% failure limit, while answering that Meesho cannot set the client's engagement target.
- Plan: ad_85/scope_1243 $120; unallocated $0

### case_332: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the scope and ad-limit records (ad-limit_546 at $70, ad-limit_547 at $50, both effective 2026-08-18), the outcome and secondary reports (5068, 5070, 2427, 2428), and it correctly excludes the announced ad-limit_548 ($120, effective 2026-08-23); the $105 shared cap comes from the request text rather than a retrieved record, but the question states it explicitly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 464.12/96 = $4.83 and 464.12/72 = $6.45 cost per download, and 4/132 = 3.03% and 20/380 = 5.26% failed delivery, both under the 8% limit; the proposed audience-explicit copy comparison holds placement, creative, CTA, landing page, window and spend fixed and gives a clear decision rule.
- **Decision**: checks pass. Judge pass: The plan funds ad_46 at $70 (lower cost per download and within its $70 limit) and ad_47 at $35, totaling the $105 shared cap effective 2026-08-18 with $15 unallocated, which respects the per-ad caps, scope maximums and the secondary limit, and it answers both the rollout allocation and the test-recommendation parts of the question.
- Plan: ad_46/scope_1411 $70, ad_47/scope_1412 $35; unallocated $15

### case_333: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for the case (ad-limit_550 at $85 and ad-limit_551 at $65, both effective 2026-05-18; ad-limit_552 correctly excluded as announced for 2026-05-22; outcome and secondary reports for ad_72 and ad_71), and the rejected list_ab_tests citation was removed.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (677.65/130 = $5.21, 677.65/100 = $6.78, 30/375 = 8.0%, 15/165 = 9.09%), but the comparison is described as isolating the opening line when its varied list also changes the image address, and its decision metric (cost per outcome and invalid-code rate) does not directly measure location errors.
- **Decision**: checks pass. Judge pass: The allocation of $85 to ad_72 and $50 to ad_71 totals $135, which respects the effective $135 shared cap, the $85 ad_72 cap, and the $65 ad_71 cap, leaves $15 unallocated as the cap requires, prioritises the lower-cost ad_72, meets the 10% secondary limit, and answers the question of how many dollars can go into the rollout.
- Plan: ad_72/scope_1413 $85, ad_71/scope_1414 $50; unallocated $15.0

### case_334: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations (delivery_1616–1618, outcome-report_3399/3401/3403/3404, secondary-report_1685–1687, scope_850/851, ad-limit_280/281) match the retrieved records, and the ad_21 planning-deck count of 182 is correctly identified as non-confirmed against the confirmed 104.
- **Reasoning**: checks pass. Judge pass: All metrics recompute correctly from the records: ad_23 London 1119.43/182=$6.15 and 52/988=5.26%, ad_21 London 1119.43/104=$10.76, ad_23 West Midlands 1189.50/65=$18.30 and 39/637=6.12%; the ad_23 London ranking over ad_21 is supported and no creative or comparison claim goes beyond the data.
- **Decision**: checks pass. Judge pass: Allocations of $67 (ad_23, scope_850) and $35 (ad_23, scope_851) respect the scope caps and the ad-limit, the $33 leftover follows from the $102 total eligible room under the $135 budget, all allocated pairs pass the 8% secondary limit, and the plan answers which version, where, and how much.
- Plan: ad_23/scope_850 $67, ad_23/scope_851 $35; unallocated $33

### case_335: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad_limits, and delivery metrics for campaign_07, and the citations (outcome-report_3408, secondary-report_1689, ad-limit_285, ad-limit_283, ad-limit_284) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_34 has 77 outcomes on $530.74 spend (6.89) and 35/490 = 7.14% return, and ad_33 has 119 outcomes (4.46) and 14/245 = 5.71%, with no unsupported creative or comparison claims.
- **Decision**: checks pass. Judge pass: The plan allocates only the $75 that ad-limit_285 makes usable for ad_34 and correctly excludes ad_33 ($0 capacity effective 2026-05-13) and the May 17 increase that lands after the May 16 deadline, so it answers the question and respects caps and the return-rate limit.
- Plan: ad_34/scope_853 $75; unallocated $75

### case_336: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the brief, scopes, deliveries, and empty A/B test list, and its citations match the records: outcome-report_4597 shows 171 opens at $741.6 spend, and delivery_2191 is cited as ineligible scope_1245 with null outcome and secondary results.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 741.6/171 = $4.34, 741.6/135 = $5.49, 700.38 on delivery_2191 in scope_1245, and 9/351 = 2.56% and 9/432 = 2.08%, all consistent with the records, and the conclusion that delivery_2191 is not a usable benchmark follows from its unavailable outcome and ineligible scope.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_63 in eligible scope_1246, whose max_spend is exactly $140, which beats ad_64 at $5.49 on cost per eligible first app open, and both candidates meet the 5% rejection limit (2.56% and 2.08%), so the plan respects eligibility, budget, and the secondary limit while answering the benchmark question.
- Plan: ad_63/scope_1246 $140; unallocated $0

### case_337: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: delivery_549 and delivery_550 for scope_144 with outcome-report_1154 and _1156, secondary-report_639 and _640, and the ab-test_337 arms, and it correctly excludes scope_145 as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $525.42/156 = $3.37, $525.42/72 = $7.30, 45/620 = 7.26%, and 35/470 = 7.45%, with the about-54% reduction also correct; the test isolates the caption opener, and the plan limits the claim to scope_144 on 2026-01-12 and requires a new test before repeating elsewhere.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_149 in eligible scope_144 at its $140 max_spend, the choice is the best eligible cost per download ($3.37 vs $7.30), both arms meet the failed-delivery limit of 8%, and the plan answers both what can be claimed and where it can be repeated.
- Plan: ad_149/scope_144 $140; unallocated $0

### case_339: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: the scope_498 and scope_499 scope records, the delivery_1072 through delivery_1074 metrics, and the outcome-report_2222/2223 and secondary-report_1141 funnel and late-delivery reports, all of which match the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 390 retained orders x $26 - $1,368.15 = $8,771.85 for ad_50 in scope_498, ad_51's $6,431.85 and ad_50's scope_499 $10,721.85 also reconcile, 91/1703 = 5.34%, 60/1125 = 5.33%, and the $6.41 vs $4.70 net-per-dollar comparison is correct.
- **Decision**: checks pass. Judge pass: Funding the full $125 to ad_50 in eligible scope_498 is the best available eligible option on net_value, stays within the scope's $125 max_spend, meets the <=8% late-delivery limit, and excludes the ineligible Toronto scope_499, while the rationale explains the cart/placed vs retained gap (1,703 vs 390).
- Plan: ad_50/scope_498 $125; unallocated $0

### case_340: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_340: scope_854 (eligible, $145 cap), scope_855 ($0 cap), scope_856 (ineligible), and the outcome and secondary report IDs for all six delivery rows, which match the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1621 is $902.96/152 = $5.94 with 32/496 = 6.45% failures, and delivery_1622 is $902.96/88 = $10.26; the rationale correctly says the $4.91 scope_855 and $6.88 scope_856 results cannot be funded and that no A/B test was run (list_ab_tests returned []). The per-builder dedup is taken from the confirmed outcome counts, which is a reasonable reading of the verified-outcome records.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_113 in scope_854, the lowest-cost fundable pair at $5.94 with a 6.45% failure rate under the 10% limit, and it respects the scope_855 $0 cap and scope_856 ineligibility. The rationale directly answers which breakdown matters (placement).
- Plan: ad_113/scope_854 $145; unallocated $0

### case_342: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the campaign brief, the scope list with eligibility and caps, and the delivery metrics, and cites outcome-report_3435 and secondary-report_1702 for ad_101 in scope_860, which match delivery_1633.
- **Reasoning**: checks pass. Judge fail: The rationale says 'The lower-cost Orange County Android result is ineligible,' but ad_101 in scope_861 has cost_per_outcome $8.80 (delivery_1635), which is higher than the $6.62 for ad_101 in scope_860 that the plan funds, so this comparison claim is contradicted by the records even though the funding choice is unaffected.
- **Decision**: checks pass. Judge pass: The plan allocates the full $135 to ad_101 in eligible scope_860, the lowest fundable cost per fulfilled featured tiramisu order at $6.62 (152 orders), with cancellations of 5.58% within the 8% limit, and it correctly excludes scope_859 (max_spend $0) and ineligible scope_861.
- Plan: ad_101/scope_860 $135; unallocated $0

### case_343: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent used the Atlanta scope_500 deliveries delivery_1075 (ad_81, 176 orders) and delivery_1076 (ad_82, 128 orders), excluded the ineligible Monterrey scope_501 record delivery_1077, and its citations to outcome-report_2230, outcome-report_2232, and secondary-report_1144/1145 match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: floor(160×128/683.04)=29 and 29×(9.40−0.80)−160=$89.40 for ad_82, and floor(160×176/683.04)=41 and 41×(6.10−0.80)−160=$57.30 for ad_81. The substitution rates 48/664=7.23% and 52/650=8.0% match the records.
- **Decision**: checks pass. Judge pass: Choosing ad_82 at the full $160 with $0 unallocated is correct because it has the higher positive net value ($89.40 vs $57.30) and both substitution rates are within the ≤10% limit, so the plan follows the net_value objective and the single-reservation rule.
- Plan: ad_82/scope_500 $160; unallocated $0

### case_346: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope_504 deliveries delivery_1081 and delivery_1082, their outcome and secondary reports, and both ad-limit reservations (ad-limit_752 at $17.80 and ad-limit_754 at $27.85), and excluded ineligible scope_505, matching the request's California scope.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 153/899.19×125 gives 21 for ad_93 and 207/899.19×125 gives 28 for ad_92; ad_93 yields 21×(27.85−3)−125=396.85 and ad_92 yields 28×(17.80−3)−125=289.40, and the 7.0% and 7.14% return rates match 14/200 and 26/364.
- **Decision**: checks pass. Judge pass: Both reservations are under the 10% secondary ceiling, ad_93 has the higher positive net value (396.85 vs 289.40), and the plan uses at most one full $125 alternative with nothing unallocated, which answers the question's main ask.
- Plan: ad_93/scope_504 $125; unallocated $0

### case_347: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case (outcome-report_1196 and _1198 for ad_37 and ad_155 in scope_158, scope_159 as ineligible, ab-test_347), and all of these were retrieved and match the delivery and A/B data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 475.92/150 = 3.17 and 475.92/66 = 7.21 USD, and 28/399 = 7.02%, 35/515 = 6.8%, both within the 8% limit. The plan also correctly states that the opening line and CTA changed together, so the gain cannot be credited to the copy line alone, and it proposes a split test to isolate the driver.
- **Decision**: checks pass. Judge pass: All 155 USD goes to ad_155 in the only eligible scope (scope_158, max_spend 155), which has the lowest eligible cost per outcome (3.17 vs 7.21), and the plan explicitly says the result does not transfer to ineligible New York, answering the repeat question.
- Plan: ad_155/scope_158 $155; unallocated $0

### case_348: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_506, delivery_1084 and delivery_1085, outcome-report_2254 and outcome-report_2252, secondary-report_1153 and secondary-report_1154, and ad-limit_105, all of which appear in the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 135.61/22 = $6.16 for ad_33 and 135.61/13 = $10.43 for ad_34, and return rates of 8/108 = 7.41% and 8/100 = 8.0% are both under the 10% limit.
- **Decision**: checks pass. Judge pass: Ad_33 has the lowest confirmed cost per retained eligible order ($6.16 vs $10.43), meets the return-rate limit, and has no cap, so committing the full $150 to it follows the cost_per_outcome objective and the budget, and it answers the commit question.
- Plan: ad_33/scope_506 $150; unallocated $0

### case_349: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: outcome-report_2258 (ad_25, 90 downloads), secondary-report_2502 (104/130 = 80.0%), outcome-report_2256 and secondary-report_2501 (ad_24, 93/120 = 77.5%), and the scope_507/scope_508 eligibility, with no ad limits or pending changes in the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $631.08/90 = $7.01 for ad_25 and $631.08/126 = $5.01 for ad_24, and 104/130 = 80.0% meets the >=80% limit while 93/120 = 77.5% fails it. The creative recommendation only proposes a targeting change for ad_24 and does not claim an untested element won.
- **Decision**: checks pass. Judge pass: Only ad_25 in eligible scope_507 passes the audit, so funding it with the full $140 (the scope's max_spend_usd) is the correct cost-per-outcome choice under the constraints, and the plan answers the question of which ad to fund and at what cost.
- Plan: ad_25/scope_507 $140; unallocated $0

### case_350: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope list, all four delivery records including delivery_2195, and the outcome and secondary reports, and its citations match them (e.g., outcome-report_4606 for delivery_2192 at 273 orders and $960.57, outcome-report_4612 for delivery_2195 with unavailable outcome).
- **Reasoning**: checks pass. Judge pass: The metrics check out: $960.57/273 = $3.52 and 26/416 = 6.25% for ad_81, and $960.57/221 = $4.35 and 65/819 = 7.94% for ad_82; the plan correctly treats delivery_2195 as unusable because scope_1248 is ineligible and its outcome is unavailable, and it correctly ranks ad_81 ahead of ad_82.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_81 in eligible scope_1249 (max_spend $160), picks the lowest cost per fulfilled eligible first order among eligible options, keeps substitution at 6.25% under the 10% limit, and directly answers that the past report is not a usable benchmark.
- Plan: ad_81/scope_1249 $160; unallocated $0

### case_351: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, and delivery metrics, and its citations (scope_865, outcome-report_3452/3454, secondary-report_1710/1711) point to the correct eligible-scope records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (delivery_1642: 743.3/190 = $3.91 and 28/462 = 6.06%; delivery_1641: 743.3/60 = $12.39 and 49/924 = 5.3%), but the question explicitly asks which breakdown matters, and the rationale only implies it through scope eligibility without stating it.
- **Decision**: checks pass. Judge pass: The full $155 goes to scope_865, the only eligible scope with max_spend 155, and ad_38 has the lowest eligible cost per outcome ($3.91 vs $12.39) while meeting the invalid-rate limit of 8%.
- Plan: ad_38/scope_865 $155; unallocated $0

### case_352: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_299 and scope_300 caps, ad-limit_28 effective 2026-03-10, outcome-report_1535/1537/1539 and secondary-report_837/838/839, all tied to the February 27 deliveries that had closed their seven-day windows by as_of.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 93/26 = $3.58, 93/21 = $4.43, 93/33 = $2.82, and transfer failures of 4/53 = 7.55%, 4/51 = 7.84%, 8/61 = 13.11%, with ad_29 in DFW correctly excluded for failing the 10% limit. The '$25 mo per line' creative reference cannot be confirmed from the retrieved ad copy, but it is not contradicted and does not drive any funding decision.
- **Decision**: checks pass. Judge pass: Allocations of $69 to ad_28 in scope_299 (under the ad limit and the $114 scope cap) and $75 to ad_29 in scope_300 (at its cap) are within budget, and the plan correctly declines to fund the test because the $45 DFW balance is below the $64 needed for two $32 arms and the estimated 2026-03-21 readiness misses the 2026-03-15 deadline.
- Plan: ad_28/scope_299 $69, ad_29/scope_300 $75; unallocated $71

### case_353: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records (outcome-report_3460/3462/3464, secondary-report_1714/1715/1716, ad-limit_290/291, scope_867/868) and the 48 figure is correctly tied to the planning-deck credit in delivery_1646 rather than a confirmed outcome.
- **Reasoning**: checks pass. Judge pass: Metrics reconcile with the deliveries: 305.07/48 = $6.36 for ad_107 in scope_867, 305.07/30 = $10.17 for ad_108 in scope_867, and 324.12/21 = $15.43 for ad_108 in scope_868, with 0/216, 0/198, 0/198 misrouting; the proposed creative test has a clear decision rule.
- **Decision**: checks pass. Judge pass: The plan allocates $70 to ad_107 in scope_867 (the lowest confirmed cost per outcome, at the scope cap and ad limit) and $35 to ad_108 in scope_868 (the scope cap, the only evidenced placement for ad_108), leaving $35 unallocated because of caps, and respects the misrouting limit of at most 2%.
- Plan: ad_107/scope_867 $70, ad_108/scope_868 $35; unallocated $35

### case_354: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the eligibility-relevant records it needs (scope_1251, scope_1252, scope_1253, outcome-report_4620 for delivery_2199, and the ad_54/ad_55 outcome and secondary reports), and the rejected ad-limit_none citation was removed from the final refs.
- **Reasoning**: checks pass. Judge pass: All figures match the records: ad_54 in scope_1252 is $394.40/80 = $4.93 with 28/152 = 18.42% no-show, ad_55 in scope_1252 is $394.40/64 = $6.16 with 32/204 = 15.69%, and ad_55 in scope_1253 is $464.52/120 = $3.87 with 17.89%, correctly excluded as ineligible.
- **Decision**: checks pass. Judge pass: Only scope_1252 is eligible (scope_1251 and scope_1253 are false), the full $130 cap goes to ad_54, the lowest confirmed cost per attended demo ($4.93) that meets the <=20% no-show limit, and the rationale directly answers that delivery_2199 is not a usable benchmark.
- Plan: ad_54/scope_1252 $130; unallocated $0

### case_355: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The retrieved records cover the case: ab-test_355 with both arms, deliveries 707-709, the matching outcome and secondary reports, and scope_248 versus the ineligible scope_249, and the citations point to them. The automated note that no creative segment was inspected is a gap, but the question is about the experiment design and its outcomes, which the A/B record answers.
- **Reasoning**: checks pass. Judge weak: The metrics reproduce from the records ($425.85/65 = $6.55, $425.85/120 = $3.55, 55/525 = 10.48%, 120/525 = 22.9% vs 65/317 = 20.5%, z about 0.8), but creative_recommendations tells the client to keep the verify-first caption as the first sentence, and the test does not isolate the line because arm_02 ran as two batches with different install volume, so the line's effect is not credited even though the reason text hedges it.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_187 in the eligible scope_248 (max $130), which has the lower cost per verified outcome ($3.55 vs $6.55) and meets the 12% failure limit at 10.48%, and the plan states that the completion lift is not statistically conclusive and gives a same-day, same-delivery redesign with completions per install as co-primary metric, which answers the question's ask.
- Plan: ad_187/scope_248 $130; unallocated $0

### case_358: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope_509 and Warsaw scope_510 records, the brief, and the delivery metrics for ad_139 and ad_140, and its citations (outcome-report_2265, secondary-report_2521, outcome-report_2263, secondary-report_2520) match those records.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (496/90 = 5.51; 76/90 = 84.44%; 496/120 = 4.13; 68/87 = 78.16%), but the plan calls ad_140 the 'only creative that passes' when only two of the seven campaign ads have delivery records, and it does not note that the audited denominator for ad_140 (90) equals its verified count despite the request saying the audit includes starts that never verify.
- **Decision**: checks pass. Judge pass: Among the eligible scope_509 options, ad_139 fails the 82% floor at 78.16%, so funding ad_140 with the full 130 USD (its scope_509 max spend) is the only floor-compliant choice, and scope_510 is correctly excluded as ineligible.
- Plan: ad_140/scope_509 $130; unallocated $0

### case_359: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2200, 2201 and 2202 for scope_1255 and scope_1256, delivery_2203 as the requested reference extract, and the peer ad_122 copy, each with matching report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 779.13/165 = $4.72 and 33/396 = 8.33% for ad_117, 779.13/121 = $6.44 and 30/420 = 7.14% for ad_118 in scope_1255, and 893.09/88 = $10.15 for the peer delivery_2203, so the claims that follow from them are supported.
- **Decision**: checks pass. Judge weak: The allocation of $150 to ad_117 in eligible scope_1255 is the best eligible option at $4.72 and stays within the request budget and the scope's max spend, but the question's explicit ask for a count of retained orders is only implied by per-delivery figures (165, 121, 275 excluded) and no total eligible retained count is stated.
- Plan: ad_117/scope_1255 $150; unallocated $0

### case_360: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan relies on the right records (delivery_1092, delivery_1093, delivery_1094, scope_511 and scope_512 eligibility, and the outcome and secondary reports), all dated before the 2026-12-20 cutoff, and its evidence_refs point to them correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1093 is $786.76 / 247 = $3.19 with 39/650 = 6% cancellations, and delivery_1092 is $2.52 with 72/800 = 9%, which fails the <=8% cap.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_68 in the eligible scope_511, the only option that meets the 8% stock-cancellation cap there, and the ineligible scope_512 is correctly excluded, so the plan answers the question within the rules.
- Plan: ad_68/scope_511 $145; unallocated $0

### case_361: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites outcome-report_2276 (187 orders, $3.79), secondary-report_1164 (87/870 = 10.0%), outcome-report_2278 (132 orders, $5.37) and secondary-report_1165 (88/1,100 = 8.0%), all of which match the retrieved delivery records, and it correctly excludes scope_514 as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $708.62/187 = $3.79 for ad_85 and $708.62/132 = $5.37 for ad_86, and the 10.0% and 8.0% failure rates match the numerators and denominators. The creative claim that ad_85 is cheapest among eligible pairs at exactly the 10% limit is supported, and the proposed ad_85 vs ad_86 test isolates creative with scope, placement, spend, event and window held fixed.
- **Decision**: checks pass. Judge pass: The $120 goes to ad_85 in eligible scope_513, whose max_spend_usd is $120, so the allocation is within budget with nothing unallocated; ad_85 has the lowest cost per outcome ($3.79 vs $5.37) and meets the <=10% failure limit, directly answering which creative earns the next $120.
- Plan: ad_85/scope_513 $120; unallocated $0

### case_362: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records include scope_874 (eligible, max_spend 155) and the ineligible scope_875 and scope_876, and the plan's citations (outcome-report_3483, secondary-report_1725, delivery_1656) point to the matching ad_37 scope_874 rows.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_37 in scope_874 has $684.08 / 120 = $5.70 per outcome and 40/705 = 5.67% invalid, and ad_38 has $684.08 / 56 = $12.22 and 28/546 = 5.13%. The plan makes no creative or comparison claims that the evidence would need to support.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_37 in eligible scope_874, which is within the scope cap, has the lowest eligible cost per outcome, and meets the invalid_estimate_rate <= 8% limit, while excluding the ineligible cheaper rows in scope_875 and scope_876.
- Plan: ad_37/scope_874 $155; unallocated $0

### case_364: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scopes and delivery metrics for delivery_2204 through delivery_2207, and its evidence_refs (outcome-report_4631, secondary-report_2236, outcome-report_4633, scope_1257, scope_1259) point to the matching records with the correct IDs and figures.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_123 scope_1258 gives $10,023.72 / $1,148.28 ≈ 8.73 and 25/550 = 4.55%, and ad_124 scope_1258 gives $7,671.72 / $1,148.28 ≈ 6.68 with 40/630 = 6.35%, so the comparison of the two ads in the same eligible scope and spend is supported.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_123 in eligible scope_1258, which has max_spend_usd 155, meets the 8% return limit at 4.55%, and has the best eligible net value, and the plan correctly rejects the ineligible delivery_2207 and delivery_2206 benchmarks as the question asked.
- Plan: ad_123/scope_1258 $155; unallocated $0

### case_365: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, both eligible scopes (scope_877, scope_878), the ad limits (ad-limit_297, ad-limit_299, and the not-yet-effective ad-limit_298), and both delivery records with their outcome and secondary reports, and every evidence_refs source_id matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1662 gives $1,609.58/336 = $4.79 and 42/658 = 6.38%, delivery_1663 gives $1,609.58/252 = $6.39 and 110/1,450 = 7.59%, and both substitution rates are under the 10% limit, so the ranking by cost per outcome is supported without any causal claim about creative.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_127 in scope_877, which is within both the scope max and the effective $160 ad limit from 2026-05-05, has the lowest confirmed cost per retained featured-bar order, and passes the substitution limit; the May 11 limit is correctly excluded as after the May 10 deadline.
- Plan: ad_127/scope_877 $160; unallocated $0

### case_366: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved records that matter here: delivery_1102 (ad_29, scope_517, 60 confirmed outcomes), delivery_1101 (ad_28, scope_517, outcome pending via outcome-report_2291), delivery_1103 (Houston ad_28, ineligible), ad-limit_106 ($72 cap effective 2026-03-10), and the scope eligibility flags.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: 615.8/60 = $10.26, 40/530 = 7.55%, 50/635 = 7.87%, and 259.3/10 = $25.93. The plan makes no creative or comparison claims beyond these, and its refusal to recommend a follow-up test follows the account note because outcome-report_2291 is pending and settles 2026-03-16, after the 2026-03-15 deadline.
- **Decision**: checks pass. Judge pass: The plan commits $72 to the eligible scope_517 ad_29 line, which is the only confirmed qualifying option and respects the $72 ceiling, keeps the Houston scope out, leaves $73 unallocated (72 + 73 = 145), and states the test is deferred until the ad_28 cohort settles, which answers the question's main ask.
- Plan: ad_29/scope_517 $72; unallocated $73

### case_367: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits (ad-limit_301, ad-limit_302, ad-limit_303), and both deliveries (delivery_1664 for ad_13 and delivery_1665 for ad_12), and its evidence_refs point to the correct report IDs (outcome-report_3499/3501, secondary-report_1733/1734).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_12 is 742.91/91 = $8.16 with 14/217 = 6.45% uninstalls, and ad_13 is 742.91/133 = $5.59 with 42/567 = 7.41% uninstalls, so the plan's comparison of the two ads is supported.
- **Decision**: checks pass. Judge pass: The plan allocates $65 to ad_12 in scope_880, which respects the ad-limit_303 cap, passes the <=10% uninstall limit, and is the only ad with usable capacity before the 2026-06-05 deadline, since ad_13 is at $0 under ad-limit_301 and ad-limit_302 takes effect 2026-06-06. It directly answers how much of the spend is usable before the cutoff.
- Plan: ad_12/scope_880 $65; unallocated $65

### case_370: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, both campaign_09 scopes, the ad limits (ad-limit_309, 310, 311), and delivery_1668 and delivery_1669 with their outcome and secondary reports, and the evidence_refs point to these records (e.g., outcome-report_3507 for 168 orders, ad-limit_309 for zero capacity).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 679.84/120 = $5.67 and 679.84/168 = $4.05 cost per outcome, 16/328 = 4.88% and 25/315 = 7.94% return rates, and the plan correctly treats ad-limit_310 (effective 2026-03-29) as unusable before the 2026-03-28 deadline.
- **Decision**: checks pass. Judge pass: The plan allocates the $80 that ad-limit_311 makes usable for ad_42 in scope_884 (4.88% return rate, within the 10% limit), leaves ad_41 in scope_883 at zero per ad-limit_309, and reports the remaining $80 as unallocated, which answers the question of what spend can actually be used before the cutoff.
- Plan: ad_42/scope_884 $80; unallocated $80

### case_371: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_2211 (outcome-report_4647: 270 clicks, 8 enquiries on $85), scope_1261 with max_spend $155, and the delivery_2208/2209 reports, and the peer ad_77 copy it uses appears in the retrieved get_peer_ads output.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_75 $600.88/120 = $5.01 and 25/175 = 14.29%; ad_76 $6.83 and 14.06%), but the one-attended-test-drive-per-eligible-business counting rule the request explicitly asked for is never confirmed; the plan just uses the raw outcome counts.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_75 in eligible scope_1261, which is within max_spend_usd, excludes ineligible scope_1262 (delivery_2210), meets the dealer_no_show_rate <=18% limit at 14.29%, and answers both the Ford Pro engagement-target question (not like-for-like) and the spend question.
- Plan: ad_75/scope_1261 $155; unallocated $0

### case_372: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the only eligible scope (scope_886, California desktop web, cap $150) and cites the correct outcome and secondary reports for ad_118 (outcome-report_3517, secondary-report_1742) and ad_117 (outcome-report_3515, secondary-report_1741), with the ineligible scopes 885 and 887 correctly identified as excluded.
- **Reasoning**: checks pass. Judge pass: The figures match the records: delivery_1673 has $979.77 spend over 209 retained orders for $4.69, and 33/550 gives the 6.0% return rate; delivery_1672 gives 33/407 = 8.11% and about $14.84 per outcome, with the $14.845 rounding within tolerance.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_118 in scope_886, which is within the eligible scope cap and the request budget, has the lowest eligible cost per retained order ($4.69 vs $14.84), passes the 10% return limit at 6.0%, and explicitly answers which breakdown matters (the eligible desktop scope).
- Plan: ad_118/scope_886 $150; unallocated $0

### case_374: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_305 and scope_306 eligibility, the ad-limit_37 $88 cap on ad_33, delivery_777 to 779 with their outcome and secondary reports, and the ad_33 copy used for the compatibility-first arm.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $100/20 = $5.00 (ad_33 Mumbai), $100/14 = $7.14 (ad_34 Delhi), $100/27 = $3.70 (ad_34 Mumbai), and return rates of 3/47 = 6.38%, 3/44 = 6.82%, and 7/55 = 12.73%, and the 12.73% correctly fails the 10% limit. The test cost of $56 ($20+$20+$16) against the $37 balance is correct, so the test is shown to be unfundable rather than assumed.
- **Decision**: checks pass. Judge pass: Allocations of $88 (ad_33 Mumbai, at its ad limit) and $82 (ad_34 Delhi, at its scope cap) respect the caps and the <=10% return limit, and the plan excludes the cheaper ad_34 Mumbai pair that breaks the limit. It answers the budget and review-date questions: the $37 balance cannot fund the $56 test, and a 7-day read cannot settle by 2026-05-15, while the $460 versus $207 budget conflict is flagged.
- Plan: ad_33/scope_305 $88, ad_34/scope_306 $82; unallocated $37

### case_375: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_24 brief, scope_1415 and scope_1416, ad-limit_554 and ad-limit_555, the announced ad-limit_556 (correctly excluded as not yet effective), and the outcome and secondary reports for ad_113 and ad_114, and the plan's citations match these records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: delivery_2420 gives $664.20/102 = $6.51 and 42/546 = 7.69%, delivery_2421 gives $664.20/66 = $10.06 and 42/564 = 7.45%, and the timing comparison isolates the workflow-check placement the draft question asks about.
- **Decision**: checks pass. Judge weak: The $82 for ad_113 and $48 for ad_114 respect the $130 shared cap, the $63 and $90 limits, and the 10% secondary limit, but under cost_per_outcome the plan funds ad_114 at $10.06 versus ad_113 at $6.51 without weighing whether leaving the $48 unspent would be better for the objective.
- Plan: ad_113/scope_1415 $82, ad_114/scope_1416 $48; unallocated $15

### case_376: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the request, brief, eligible scope_1263 versus ineligible scope_1264, both ad-limit clearances (ad-limit_843/844), deliveries 2212/2213, the outcome and secondary reports, the A/B record, creatives and segment reports, and the citations in evidence_refs match them (e.g., outcome-report_5242 for ad_205's 46 completions).
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($362.20/46 = $7.87 and $362.20/34 = $10.65, 0/220 and 0/275 misrouting), but the creative_recommendations entry credits the 00:24–00:25 footage's 88.7% retention and the arm's $7.87 result to the explainer frame, which the plan's own comparison says cannot be isolated because CTA and presentation both differ; its reference also reads '00:23–00:25' while the cited source video-segment_584 covers 00:24–00:25.
- **Decision**: checks pass. Judge pass: The plan funds only eligible scope_1263 at $140 (the max_spend and clearance cap for ad_205, with 0% misrouting against the 2% limit), correctly excludes the ineligible scope_1264 ad_178 despite its lower $4.66, chooses the lower cost_per_outcome arm ad_205 ($7.87 vs $10.65), and proposes a single-element caption test with a decision rule while stating it is unfunded and cannot settle by 2026-10-26.
- Plan: ad_205/scope_1263 $140; unallocated $0

### case_377: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Starbucks campaign brief, the eligible Seattle scope_1266 and ineligible Boston scope_1267, the ad_12 and ad_13 deliveries, and the Dunkin' peer ad_17 with delivery_2218, which is the reference extract the request named.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2215 gives $1414.72/320 = $4.42, delivery_2216 gives $5.53, delivery_2217 gives $3.47, 39/598 = 6.52% uninstall, and delivery_2218 gives 1296/37016 ≈ 3.5% engagement and $555.20/80 ≈ $6.94; the rationale's caveat that the peer outcome definition lacks explicit paid and once-per-customer wording is accurate.
- **Decision**: checks pass. Judge pass: The plan funds ad_13 at $130 in the only eligible scope, which is the lowest eligible cost per first fulfilled order ($4.42) with uninstall 6.52% at or below 10%, stays within the $130 cap, and uses the Dunkin' benchmark only as a non-gating engagement reference, answering both the engagement-target and spend questions.
- Plan: ad_13/scope_1266 $130; unallocated $0

### case_378: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct LA records (delivery_657/658, outcome-report_1370/1372, secondary-report_752/753) and the ab-test_378 comparison, and flags ineligible scope_216 without funding it.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 637.14/78 = $8.17, 637.14/162 = $3.93, 35/530 = 6.6% and 40/540 = 7.41%; the A/B test held audience, date, asset, offer, and spend fixed, so crediting the opening-line edit is supported for LA only, with the single-day limit stated.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_175 in eligible scope_215 (the cap), which has the lowest eligible cost per fulfilled order at $3.93 and meets the 8% cancellation limit at 7.41%, and the plan answers where the edit can be repeated (not in Orange County without a new eligible scope and test).
- Plan: ad_175/scope_215 $135; unallocated $0

### case_379: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope_1268 deliveries (delivery_2219, delivery_2220), outcome and secondary reports, both ad-limit clearances (ad-limit_861, ad-limit_862), the completed ab-test_379, and the segment reports for both ads, so the records it cites match the case.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($473.16/42 = $11.27, $473.16/31 = $15.26, 36/414 = 8.7%, and the $3.99 gap), and the CTA confound is correctly flagged; however, the proposed follow-up test benchmarks its decision rule against the historical $11.27 from a different run instead of a concurrent control, and its held_fixed list omits delivery dates and randomized assignment, with no sample size or timing tied to the 2026-10-11 deadline.
- **Decision**: checks pass. Judge pass: All $125 goes to ad_207 in scope_1268, which is eligible, capped at $125, and cleared for its delivered 00:00–00:03 laptop opener (ad-limit_862); it has the lower cost per review ($11.27 vs $15.26) and its 8.7% failure rate meets the 12% limit, while ad_206's discussion-only opener is outside clearance and the West Coast scope is ineligible.
- Plan: ad_207/scope_1268 $125; unallocated $0

### case_380: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the London scope_521 (eligible) and Dublin scope_522 (ineligible), plus the delivery metrics for ad_21 and ad_23, and cites outcome-report_2306, outcome-report_2305, secondary-report_2513 and secondary-report_2514, which match the delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $538.79/56 = $9.62 for ad_21 and $538.79/84 = $6.41 for ad_23, while 106/120 = 88.33% and 98/120 = 81.67% match the audited secondary values, so ad_23 correctly fails the 85% floor.
- **Decision**: checks pass. Judge pass: Allocating the full $135 to ad_21 in scope_521 is the lowest-cost eligible cut that clears 85% (88.33%), respects the $135 scope max, and correctly excludes the ineligible Dublin scope_522 and the cheaper ad_23 that fails the audit threshold.
- Plan: ad_21/scope_521 $135; unallocated $0

### case_382: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: outcome-report_2320 and secondary-report_2522 for ad_107 in eligible scope_525, the 0.0% live-mode misrouting on delivery_1113, and the ineligible scope_526 (max_spend null) correctly excluded.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 632.03/91 = $6.95 for ad_107/scope_525, 632.03/119 = $5.31 for ad_108, 632.03/196 = $3.22 for scope_526, and 95/100 = 95% first-attempt share for ad_107 meets the >=95% floor, while ad_108's 91% correctly fails.
- **Decision**: checks pass. Judge pass: Only ad_107 in eligible scope_525 clears the 95% first-attempt floor with zero live-mode misroutes, so the $140 allocation is within the scope's max_spend_usd of $140 and answers the question of which single booking to fund.
- Plan: ad_107/scope_525 $140; unallocated $0

### case_383: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1417 and scope_1418, ad-limit_558 ($70) and ad-limit_559 ($50) effective 2026-11-16, ad-limit_560 ($120) effective 2026-11-21 and excluded, and outcome-report_5080/5082 with secondary-report_2433/2434.
- **Reasoning**: checks pass. Judge weak: The CPO and failure-rate figures check out (456.88/216 = $2.12, 456.88/168 = $2.72, 80/1004 = 7.97%, 48/616 = 7.79%), but the creative reason says the test isolates whether PIN-code wording reduces mismatched clicks, while the decision rule measures only cost per outcome and delivery failure, so mismatched clicks are never measured.
- **Decision**: checks pass. Judge pass: The $70 plus $50 split totals $120, matches the effective shared cap from 2026-11-16, respects both ad caps and scope eligibility, keeps both ads under the 10% secondary limit, and correctly leaves the test unfunded pending approval.
- Plan: ad_85/scope_1417 $70, ad_86/scope_1418 $50; unallocated $0

### case_384: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_20 scope and delivery records (delivery_2222, delivery_2223, delivery_2224), plus the New Balance delivery_2225 peer record, and its evidence_refs point to the matching outcome and secondary report IDs such as outcome-report_4670 and secondary-report_2251.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1061.70/225 = $4.72 and 30/480 = 6.25% for ad_92, and 1061.70/165 = $6.43 and 55/748 = 7.35% for ad_93, while the peer-copy idea is correctly labeled as creative-only because delivery_2225 measures outbound clicks and in-store sales over a different window.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_92 in the only eligible scope_1271 (max_spend $125), which has the lowest eligible cost per retained order ($4.72 vs $6.43) and meets the 10% return limit, and the plan directly answers that New Balance cannot set the engagement target.
- Plan: ad_92/scope_1271 $125; unallocated $0

### case_385: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad-limit records (ad-limit_315, ad-limit_316, ad-limit_317), and delivery reports for ad_97 and ad_98, and its evidence_refs cite these IDs accurately.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1435.56/252 ≈ $5.70 and 1435.56/180 ≈ $7.98 for cost per outcome, 36/588 = 6.12% and 48/744 = 6.45% for uninstall rate, and ad-limit_316 takes effect 2026-10-20, after the 2026-10-19 deadline.
- **Decision**: checks pass. Judge pass: The plan allocates $65 to ad_98 in scope_891, which respects the ad-limit_317 cap and the 10% uninstall limit (6.45%), excludes ad_97 because ad-limit_315 is $0 until the cutoff, and explains the $65 unallocated remainder.
- Plan: ad_98/scope_891 $65; unallocated $65.0

### case_386: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's cited records (ad-limit_562 at $80 and ad-limit_563 at $60, both effective 2026-10-20, plus outcome-report_5084/5086 and secondary-report_2435/2436) all appear in the tool results, and the excluded ad-limit_564 ($140, effective 2026-10-25) was correctly identified as not yet effective at as_of 2026-10-21.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $434.05/125 = $3.47 for ad_107 and $434.05/95 = $4.57 for ad_108, with 0/655 and 0/545 misrouting, and the proposed control vs. test-mode-before-payment comparison with a misrouting-gated decision rule directly addresses the draft creative question.
- **Decision**: checks pass. Judge pass: The $80 and $60 allocations sum to the $140 shared cap effective 2026-10-20 and respect each ad's effective limit, both scopes are eligible, and the cheaper ad_107 is funded at its full limit, so the plan answers how many dollars can be allocated and keeps misrouting within the 2% limit.
- Plan: ad_107/scope_1419 $80, ad_108/scope_1420 $60; unallocated $0

### case_387: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: scope_892 is the only eligible scope in list_scopes, and outcome-report_3534/3536 and secondary-report_1750/1751 are the matching ad_81 and ad_82 records in that scope, all cited accurately.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the deliveries: $694.16/152 = $4.57 and $694.16/88 = $7.89 for ad_81 and ad_82 in scope_892, and 48/660 = 7.27% and 60/756 = 7.94% for substitution, with the ineligible scope_893 and scope_894 rows correctly excluded.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_81 in scope_892, the only eligible scope with max_spend $160 and the lowest eligible cost per outcome, with substitution under the 10% limit, so it follows the cost_per_outcome objective and answers the question of where the next spend should go.
- Plan: ad_81/scope_892 $160; unallocated $0

### case_388: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_1273 with its $120 cap, both delivery records (delivery_2226 and delivery_2227), both outcome and secondary reports, the ab-test_388 comparison, and the served copy for ad_216 and ad_217, and it correctly excluded the ineligible Pune scope_1274 and delivery_2228.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 509.04/93 = $5.47 and 509.04/69 = $7.38, failure rates are 35/469 = 7.46% and 35/448 = 7.81%, and the $1.91 gap is correct; the English-versus-Telugu finding is isolated by ab-test_388, which holds image, CTA, offer, destination and placement fixed.
- **Decision**: checks pass. Judge fail: The plan releases the full $120 to ad_216 today while its own creative_recommendations say the served image shows a Nike swoosh and must be confirmed "before the rollout", even though the request required checking the delivered media before releasing budget and ad-limit_915 says to check the media as served. The budget release therefore skips a check the plan itself says is unresolved.
- Plan: ad_216/scope_1273 $120; unallocated $0

### case_389: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_527 (eligible Northeast) and scope_528 (ineligible Singapore), outcome-report_2327 for ad_54 (45 attended, delivery_1116), outcome-report_2326 for ad_55 (57 attended), and secondary-report_2509/2510 for the 75% and 72% audited shares, all of which match the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 187.77/45 = $4.17 for ad_54 in scope_527, 187.77/57 = $3.29 for ad_55, 60/80 = 75.0% for ad_54 and 72/100 = 72% for ad_55, and the plan correctly rejects ad_55's cheaper cost because its audited share fails the >=75% floor.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_54 in scope_527, the eligible scope with max_spend_usd 130, which meets the 75% floor at exactly 75.0% and is the cheapest option that passes the audit, so it follows the cost_per_outcome objective and answers the question.
- Plan: ad_54/scope_527 $130; unallocated $0

### case_390: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: outcome-report_2332 shows 11 confirmed retained orders for ad_118, secondary-report_1189 shows 4 of 50 (8.0%), secondary-report_1188 shows 3 of 42 (7.14%) for ad_117, and ad-limit_107 caps ad_118 at $75.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $82.11 / 11 = $7.46 per outcome, 4/50 = 8.0% and 3/42 = 7.14% are within the 10% limit, and ad_117 correctly has 0 confirmed outcomes with its primary metric still pending until 2026-07-18.
- **Decision**: checks pass. Judge pass: The plan funds only ad_118 at its $75 effective cap, leaves ad_117 unfunded because it has 0 of the required 9 confirmed outcomes and settles after the 07-17 deadline, and the leftover $75 follows from the cap rather than being an unexplained choice. It answers the "commit the last $150 today" question implicitly, by declining to fund the unproven option, rather than stating a direct yes or no.
- Plan: ad_118/scope_529 $75; unallocated $75.0

### case_391: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records, including scope_1275, ad-limit_939 and ad-limit_940, outcome-report_5274 and _5275, secondary-report_2257 and _2258, and video-segment_615 through _620, and it correctly excludes the ineligible Chicago scope_1276 and its ad_83 delivery_2231.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($664.08/82 = $8.10, $664.08/110 = $6.04, 24/376 = 6.38%, 32/432 = 7.41%), but the proposed follow-up test on ad_221 gives no cost, spend split, sample size or timing even though the request supplies a $160 budget and a 2026-07-07 deadline, and the full $160 is already allocated to live rollout.
- **Decision**: checks pass. Judge pass: The plan funds ad_221 in eligible scope_1275 at $160, which is the only arm whose served segments 00:04–00:10 show the shared meal table per ad-limit_939, while ad_220 (ad-limit_940, no table) and the ineligible Chicago scope are excluded, and both arms meet the 10% substitution limit.
- Plan: ad_221/scope_1275 $160; unallocated $0

### case_392: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the scope and ad-limit records (scope_1421 and scope_1422, ad-limit_566 at $80 and ad-limit_567 at $60, both effective 2026-02-17), the outcome and secondary reports (outcome-report_5088 and 5090, secondary-report_2437 and 2438), and the $125 shared cap from the request, and it correctly excludes ad-limit_568 because it is not effective until 2026-02-22.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 797.30/140 = $5.69 and 797.30/98 = $8.14 cost per download, and 16/348 = 4.6% and 30/528 = 5.68% failed delivery, all within the 8% limit. The proposed comparison isolates copy by holding placement, audience, landing page, CTA and the shared cap fixed, and its decision rule uses cost and the secondary limit.
- **Decision**: checks pass. Judge pass: The allocation of ad_24 $80 plus ad_25 $45 totals the $125 effective shared cap, respects the $115 and $140 scope caps and the $80 and $60 ad limits, funds the lower-cost ad_24 first, and leaves $15 unallocated, which answers how much can go into next week's budget.
- Plan: ad_24/scope_1421 $80, ad_25/scope_1422 $45; unallocated $15.0

### case_393: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the retrieved records: scope_129 is eligible with max_spend 120, scope_130 is ineligible, and outcome-report_1108/1110/1112 and secondary-report_615/616/617 match the delivery and A/B records.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (464.45/130 = $3.57, 464.45/60 = $7.74, 394.8/155 = $2.55, 55/505 = 10.89%), and the plan correctly withholds single-element credit, but the proposed isolation test in scope_129 has no room under that scope's $120 max_spend because the plan allocates all $120 to ad_144, and it gives no timing against the 2026-02-02 deadline.
- **Decision**: checks pass. Judge pass: Funding ad_144 in scope_129 with the full $120 is the best eligible option on cost_per_outcome ($3.57 vs $7.74 for ad_01), keeps rejection at 10.89% under the 12% limit, and the plan answers both what can be claimed (the bundled copy package, not one edit) and where to repeat it (NYC dresser scope_129 only).
- Plan: ad_144/scope_129 $120; unallocated $0

### case_394: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan retrieved the right records (scope_896, ad-limit_777/778, delivery_1689/1690, outcome-report_5220/5221, video-segment_513-518), but the copy and image details it cites (e.g., 'Order ahead in the app' at 00:03, 'Download the app and join' at 00:09) are not in any retrieved text, which only shows [image] placeholders, and the closing-line copy is cited to video-segment_515, a metrics row with no copy.
- **Reasoning**: checks pass. Judge weak: The primary and secondary metrics match the records (38 orders on $593.44 = $15.62, 28 on $593.44 = $21.19, 35/535 = 6.54%, 16/312 = 5.13%), and the plan correctly calls the CTA and footage confound unresolved, but the follow-up test rationale that 'the closing segment is where the ask is made' is weakly supported because video-segment_514 (00:03-00:07) has more CTA clicks (78) than video-segment_515 (62).
- **Decision**: checks pass. Judge pass: The plan allocates exactly the $130 budget to ad_193 in the only eligible scope (scope_896, max $130), respects the ad-limit requirement for the full-length cut with the pickup selector, excludes the truncated ad_192 cut, and answers the question's ask on which cut to run and what the comparison established.
- Plan: ad_193/scope_896 $130; unallocated $0

### case_395: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_395: delivery_1121 and delivery_1122 for scope_530, delivery_1123 for the ineligible scope_531, and the matching outcome and secondary reports, with figures that match them (ad_86 $826.54/156 = $5.30, 104/1300 = 8%; ad_85 143/1300 = 11%).
- **Reasoning**: checks pass. Judge weak: The arithmetic and metric values match the records, but the ad_85 scope_530 failure rate uses a 1300 denominator while its first_app_order_started funnel count is 1599, and the plan never acknowledges this, even though its exclusion of ad_85 depends on that 11% figure.
- **Decision**: checks pass. Judge pass: The plan puts the full $120 on ad_86 in eligible scope_530, the only ad+scope pair that meets the <=10% failure cap (8%), and correctly excludes ineligible scope_531, so it answers which creative earns the next $120 within the constraints.
- Plan: ad_86/scope_530 $120; unallocated $0

### case_396: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the right records: deliveries 1693, 1694 and 1695 for ad_46 and ad_47 across scope_898 and scope_899, the scope caps, ad-limit_318 and ad-limit_319, and the outcome and secondary reports, all of which match the retrieved data.
- **Reasoning**: checks pass. Judge pass: Metrics check out: 478.38/133 = $3.60, 478.38/91 = $5.26, 508.27/70 = $7.26, and failed rates 28/462 = 6.06%, 48/822 = 5.84%, 21/434 = 4.84%. The deck's 133 is correctly traced to ad_46's confirmed count rather than ad_47's 91.
- **Decision**: checks pass. Judge pass: The plan allocates $60 to ad_46 in scope_898 (its best qualifying pair at $3.60 and the scope cap) and $35 to ad_47 in scope_899 (the cap, with a $7.26 cost and 4.84% failed rate under the 8% limit), with $25 unallocated because no other ad has scope room or delivery evidence (ad_46 in scope_899 has none). This answers which version, where and how much within budget and caps.
- Plan: ad_46/scope_898 $60, ad_47/scope_899 $35; unallocated $25

### case_397: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_1277 and scope_1278 (correctly marked ineligible), ad-limit_873 and ad-limit_874, outcome and secondary reports for delivery_2232 and delivery_2233, and video-segment_609 through 614, and its citations point to those records.
- **Reasoning**: checks pass. Judge weak: The metrics match the records ($791.44/101 = $7.84 and $791.44/75 = $10.55; substitution 24/368 = 6.52% and 32/432 = 7.41%), but the proposed follow-up test (extended wrapper hold, 00:02 versus 00:01) gives no cost and no timing against the $160 budget and the 2026-05-11 deadline, and the plan leaves $0 unallocated, so the test is unfunded.
- **Decision**: checks pass. Judge pass: ad_208 is correctly excluded under ad-limit_873 for lacking a legible Salted Caramel Creme wrapper in the opening second, so ad_209 at the full $160 on scope_1277 (7.41% substitution, under 10%) is the only fundable option and answers the go-live question with the 00:00–00:01 wrapper citation.
- Plan: ad_209/scope_1277 $160; unallocated $0

### case_398: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved both delivery records (delivery_1696 for ad_135/scope_900 and delivery_1697 for ad_136/scope_901), the scope eligibility records, and the ad limits, and cites them correctly, including ad-limit_322 as excluded because it takes effect 2026-10-11, after the 2026-10-10 deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 446.95/110 = $4.06 and 446.95/80 = $5.59 per outcome, and 49/504 = 9.72% and 39/377 = 10.34% test failures, both within the 12% limit.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_135 in scope_900 follows the cost_per_outcome objective since it has the lower cost ($4.06 vs $5.59), stays within its effective $125 cap, and meets the secondary limit, while leaving ad_136's $62 backup cap unused as the budget is exhausted.
- Plan: ad_135/scope_900 $125; unallocated $0

### case_399: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, A/B test ab-test_399 and delivery metrics, and the evidence_refs cite the right IDs (scope_233, scope_234, outcome-report_1424, secondary-report_780, secondary-report_781) for the New York pair and the excluded Massachusetts ad_124.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_123 net $2,356.60 and return rate 16/242 = 6.61%, and ad_182 net $4,246.60 with the return rate pending, settling 2026-06-24. The caption-opener claim holds because the A/B test held audience, asset, offer, CTA and spend fixed, and the $1,890 gap is correct.
- **Decision**: checks pass. Judge pass: The plan allocates $155, the eligible scope_233 cap, to ad_123, the only pair with a confirmed return rate within 8%, and excludes ad_124 because scope_234 is ineligible. It answers the question directly: the creative edit cannot be applied before the 2026-06-23 deadline on confirmed evidence.
- Plan: ad_123/scope_233 $155; unallocated $0

### case_400: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for case_400: ad-limit_325 (ad_46, scope_902, $120, effective 2026-08-19) and ad-limit_327 (ad_47, scope_903, $60), delivery_1698 and delivery_1699, and outcome-report_3569/3571, and it correctly excluded ad-limit_326 because it takes effect 2026-08-24, after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $631.86/108 = $5.85 for ad_46 and $631.86/72 = $8.78 for ad_47, and secondary 24/432 = 5.56% and 33/576 = 5.73% both meet the <=8% limit, with the comparison claim that ad_46 has the lower cost per download following directly from these figures.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_46 in scope_902, which is within its active $120 cap, has the lowest confirmed cost per download ($5.85 vs $8.78), and meets the failed-delivery limit, so it is the best usable option before the Aug 23 deadline and directly answers the question.
- Plan: ad_46/scope_902 $120; unallocated $0

### case_401: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, both scopes, the ad-limit records (ad-limit_570 at $70, ad-limit_571 at $50, both effective 2026-08-18), the not-yet-effective ad-limit_572, both delivery and outcome/secondary reports, and both ad creatives, and cited them correctly.
- **Reasoning**: checks pass. Judge fail: The metrics are correct ($434.04/96 = $4.52 and $434.04/72 = $6.03; 4/132 = 3.03% and 20/380 = 5.26%), but the creative_recommendations rationale says ad_47 'already has the lowest-volume-cost-safe failed-delivery rate', which the records contradict because ad_46 has the lower failed-delivery rate (3.03% vs 5.26%).
- **Decision**: checks pass. Judge pass: The plan allocates $70 to ad_46 (scope_1423, cap $70) and $50 to ad_47 (scope_1424, cap $50), totaling the $120 shared cap effective 2026-08-18; it correctly ignores the superseded $128 cap and the not-yet-effective $120 cap from 2026-08-23, picks the lower cost per download (ad_46), keeps both failed-delivery rates under 8%, and holds the audience-copy test pending approval with no spend moved.
- Plan: ad_46/scope_1423 $70, ad_47/scope_1424 $50; unallocated $0

### case_402: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records: scope_1425 and scope_1426 with ad-limit_574 ($52) and ad-limit_575 ($83) effective 2026-12-15, the 2026-12-20 $145 limit correctly excluded as after the deadline, and outcome and secondary reports for ad_67, ad_68 and ad_70; citations point to these records.
- **Reasoning**: checks pass. Judge pass: The metrics recompute from the records: ad_67 is $1,622.61/231 = $7.02 with 44/825 = 5.33% cancellations, ad_68 is $1,622.61/154 = $10.54 with 44/902 = 4.88%, and ad_70 is $5.09 with 165/1265 = 13.04%, which fails the 8% limit; the proposed comparison isolates only the creative order and correctly states that no completed test supports moving spend today.
- **Decision**: checks pass. Judge pass: The allocation of $52 to ad_67 and $83 to ad_68 stays within the caps, totals $135 of $145 with $10 unallocated because no other eligible pair has capacity, excludes ad_70 for failing the secondary limit, and answers the question that the creative comparison should not change today's spend.
- Plan: ad_67/scope_1425 $52, ad_68/scope_1426 $83; unallocated $10.0

### case_404: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved deliveries delivery_2433, delivery_2434 and delivery_2435, their outcome and secondary reports, the scopes scope_1427 and scope_1428, and the ad limits ad-limit_578, ad-limit_579 and ad-limit_580 are all relevant, and the plan's evidence_refs cite them accurately.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,137.92/168 = $6.77, /112 = $10.16, /232 = $4.90; cancellations 32/600 = 5.33%, 32/656 = 4.88%, 120/920 = 13.04%. The proposed availability-first comparison isolates only the message order and holds the other factors fixed, and the plan's claim that the 3-day window would not settle before 2026-12-19 is reasonable though not directly evidenced.
- **Decision**: checks pass. Judge pass: The plan excludes ad_70 for failing the 8% cancellation limit at 13.04%, allocates $87 to ad_67 (its current cap, effective 2026-12-15), and $58 to ad_68 (within its $83 cap), totaling $145. It correctly ignores the 2026-12-20 cap increase and answers the question by keeping today's spend unchanged while proposing the comparison.
- Plan: ad_67/scope_1427 $87, ad_68/scope_1428 $58; unallocated $0

### case_406: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_534 eligible, scope_535 ineligible), the ad_114 ad limit effective 2026-02-03, and the delivery and outcome/secondary reports for ad_113 and ad_114, and its citations (e.g., outcome-report_2349, secondary-report_1196) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_114 is 50 verified outcomes at $418.50 for $8.37 per outcome, 24/321 = 7.48% failure, and ad_113 is 34/459 = 7.41% with its outcome count pending until 2026-02-08, so no settled zero supports the account-note test condition.
- **Decision**: checks pass. Judge pass: The plan commits $72 to ad_114 in eligible scope_534, which equals its approved ceiling, holds the remaining $73 because ad_113's outcome is unsettled, and correctly recommends no follow-up ad_113 creative test before the cohort settles, which answers both the commit and test questions.
- Plan: ad_114/scope_534 $72; unallocated $73

### case_407: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2236/ad_51 in eligible scope_1279 with 77 retained orders and 21 of 427 late deliveries, plus the ineligible scope_1280 and the ad_159 callout copy, and the source IDs match the retrieved data.
- **Reasoning**: checks pass. Judge weak: The metrics check out (77×$26−$686.49=$1,315.51; 21/427=4.92%; 21/364=5.77%), but the proposed callout test gives no cost estimate or timing against the 2026-12-21 decision deadline even though the request supplies both, so it is only partly grounded.
- **Decision**: checks pass. Judge pass: Funding ad_51 at $125 in eligible scope_1279 respects the max_spend cap, meets the Country Home creative requirement that excludes ad_50 and ad_53, stays under the 8% late-delivery limit, and answers the keep-visible and delivery-callout questions.
- Plan: ad_51/scope_1279 $125; unallocated $0

### case_408: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_408: scope_536 and scope_537 eligibility, and outcome and secondary reports for delivery_1130, delivery_1131 and delivery_1132, with report IDs matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_114 is $518.40/84 = $6.17 with 40/500 = 8% failures, ad_113 in scope_536 is $518.40/114 = $4.55 with 66/600 = 11% failures, and ad_113 in scope_537 is $648/150 = $4.32 with 54/600 = 9%, so the stated numbers match the records.
- **Decision**: checks pass. Judge pass: Only ad_114 in scope_536 is both eligible and under the 10% cap, so allocating all $145 to it (allocation_usd 145, unallocated 0) follows the cost_per_outcome objective, and ineligible scope_537 is correctly excluded.
- Plan: ad_114/scope_536 $145; unallocated $0

### case_409: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records for case_409: ad-limit_897 and ad-limit_898 for the trafficking note, deliveries 2238 and 2239 with report IDs 5260/5261 and 2266/2267, ab-test_409, and creatives ad_212 and ad_213, and its citations point to them.
- **Reasoning**: checks pass. Judge fail: The plan says the overlay line 'Anchoring furniture keeps homes safer' 'is the safety message that gave the cheaper ad_213 its lower cost per outcome', but ab-test_409 varied the whole image (drill, child, closed dresser, and headline together), so no test isolated the headline and the credit to that element is unsupported.
- **Decision**: checks pass. Judge pass: Funding ad_212 at $120 in scope_1281 respects the $120 scope and ad caps, excludes ineligible Chicago scope_1282, meets the 12% limit at 9.8% (35/357), counts 36 confirmed requests once, and names the clearance-eligible tilted-dresser image with its copy and CTA as the answer to what goes live.
- Plan: ad_212/scope_1281 $120; unallocated $0

### case_411: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved request, brief, scopes, delivery metrics and ab-test records match case_411, and the plan's evidence_refs (outcome-report_1332, outcome-report_1330, secondary-report_731/732/733, scope_202/203, ab-test_411) point to the correct records.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: delivery_638 gives 640.80/168 = $3.81, delivery_637 gives 640.80/84 = $7.63, delivery_639 gives 544.62/198 = $2.75, and failure rates of 66/726, 60/660 and 54/582 match 9.09%, 9.09% and 9.28%. The opening-line claim is isolated in ab-test_411, which holds Shop Now, the media asset, the body copy and spend fixed, and the plan correctly limits repeatability to Hyderabad on one day.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_171 in scope_202, which is eligible with max_spend $120 and has the lowest eligible cost per outcome at $3.81 under the 10% delivery-failure limit. It excludes scope_203 (eligible=false), which correctly rules out ad_86's $2.75 result, and it answers both parts of the question: what can be claimed and where it can be repeated.
- Plan: ad_171/scope_202 $120; unallocated $0

### case_412: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_delivery_metrics → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites only records the tools returned for case_412 at as_of, including scope_135 eligibility, outcome-report_1126/1128/1130, secondary-report_625/626/627, and ab-test_412, and the rejected video-segment_02 citation was removed.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (880.16/104 = 8.46, 880.16/192 = 4.58, 528.08/48 = 11.00, 352.08/144 = 2.44, 144/592 = 24%), but the ad_13 recommendation says its cost is "not driven by one delivery block" when ad_13 rests entirely on delivery_535, a misstatement that does not change the decision.
- **Decision**: checks pass. Judge pass: The plan allocates the full 130 USD to eligible scope_135 (max 130), excludes Boston scope_136, keeps ad_13 at 8.73% seven-day uninstall (within the 10% limit), and answers that the caption lift cannot be credited and the next test needs a single-block randomized split with one roster.
- Plan: ad_13/scope_135 $130; unallocated $0

### case_413: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved records accurately (delivery_2241, delivery_2242, delivery_2244, outcome-report_4709/4711/4713, secondary-report_2269/2270) and correctly rejects delivery_2244 because scope_1283 is ineligible and its retained-order outcome is unavailable.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 923.49/198 = $4.66 and 923.49/162 = $5.70, and 27/333 = 8.11% and 35/448 = 7.81%. The Midwest scope_1285 result ($3.78) is correctly excluded as ineligible rather than used as a benchmark.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_127 in eligible scope_1284, which has max_spend $160, and ad_127 has the lowest confirmed cost per retained featured-bar order among eligible options ($4.66) with substitution 8.11% within the <=10% limit, directly answering both parts of the question.
- Plan: ad_127/scope_1284 $160; unallocated $0

### case_414: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites case_414, scope_321 and scope_322 caps, ad-limit_61, and outcome-report_1601/1603/1605 and secondary-report_870/871/872, all of which match the retrieved records, and the estimate_test_cost reference that caused the rejection has been removed.
- **Reasoning**: checks pass. Judge pass: The metrics match the records (ad_92 CA $3.54 and 7.55%, ad_93 NY $4.84 and 8.16%, ad_93 CA $2.79 and 13.11%), the creative claims are framed as hypotheses to test rather than results, and the comparison holds fixed the image, audience, placement, offer and 7-day window while stating a decision rule that uses both cost and the 10% return limit.
- **Decision**: checks pass. Judge pass: Allocations of $73 to ad_92 in scope_321 (ad-limit_61) and $70 to ad_93 in scope_322 (scope cap) respect the caps and the 10% secondary limit, excluding ad_93 CA at 13.11%, and the $41 balance is correctly shown to be below the $60 test cost with an Oct 8 ready date after the Sep 26 deadline, so the plan correctly answers that the test cannot be funded now.
- Plan: ad_92/scope_321 $73, ad_93/scope_322 $70; unallocated $41

### case_415: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records match the case: delivery_611 and delivery_612 (ad_67 and ad_166, scope_185, Greater London) plus the ab-test_415 arms, with outcome and secondary report IDs cited correctly, and scope_186 correctly flagged as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 584.94/138 = $4.24 and 584.94/84 = $6.96, and cancellation rates of 42/636 = 6.6% and 42/576 = 7.29% are both under the 8% limit. The opening-line claim is isolated, since CTA, spend, audience and dates were held fixed, so the 'lowers cost per order' conclusion follows.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_166 in eligible scope_185 (scope max_spend $145), which is the best eligible option, and answers the question directly: yes, the edit can be applied in Greater London before the next flight, while the ineligible West Midlands ad_68 is correctly excluded.
- Plan: ad_166/scope_185 $145; unallocated $0

### case_416: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved per-ad limits ad-limit_582 ($80, ad_107) and ad-limit_583 ($60, ad_108), the funnel and outcome reports (outcome-report_5107 to 5110), the misrouting reports (secondary-report_2447 and 2448), and the not-yet-effective ad-limit_584, all of which appear in the retrieved records; the $125 shared cap comes from the request text rather than a retrieved record, but the request states it explicitly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $361.72/100 = $3.62 for ad_107 and $361.72/76 = $4.76 for ad_108, with 0/497 and 0/416 misrouting, and the ranking and the $80 + $45 = $125 split follow from them; the creative 'hold current creative' recommendation makes no superiority claim, and the proposed pre-payment notice test isolates a single variable with a clear decision rule.
- **Decision**: checks pass. Judge pass: The plan applies the effective 2026-10-20 $125 shared cap rather than the superseded $148, stays within the $140 budget and the $80/$60 per-ad limits, funds the cheaper ad_107 first, leaves $15 unallocated because of the caps, keeps misrouting at 0% against the <=2% limit, answers the question with $125 of rollout spend, and treats the 10/25 $140 cap as not yet effective.
- Plan: ad_107/scope_1429 $80, ad_108/scope_1430 $45; unallocated $15.0

### case_417: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records: deliveries 1136 and 1137 in eligible scope_540 and delivery 1138 in ineligible scope_541, plus the campaign brief and scope list, and its citations (outcome-report_2368, secondary-report_1205, outcome-report_2370, secondary-report_1206) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_24 in scope_540 is $335.84/84 = $4.00 per download with 20/250 = 8.0% failed delivery, and ad_25 is $335.84/64 = $5.25 with 9/150 = 6.0%, so the lower-cost ad_24 choice follows from the evidence.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_24 in the eligible US scope, which has the lowest eligible cost per unique confirmed download, meets the <=8% failed-delivery cap at exactly 8.0%, and correctly excludes the ineligible Canada scope_541 result, so the plan answers which creative earns the next $140.
- Plan: ad_24/scope_540 $140; unallocated $0

### case_418: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_1139 (ad_72, scope_542) and delivery_1140 (ad_71, scope_543) with their outcome, secondary and funnel report IDs, and these match the retrieved records, including the ad-limit_109 $75 cap on ad_71 in scope_543.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($71.84/19 = $3.78, $71.84/10 = $7.18, 9/119 = 7.56%, 9/113 = 7.96%), but the rationale says ad_167, ad_188, ad_73 and ad_74 have no confirmed outcomes when get_delivery_metrics returned records only for ad_72 and ad_71, so the absence of data is presented as a zero-outcome finding.
- **Decision**: checks pass. Judge pass: Committing the $150 to ad_72 in scope_542 is the lowest cost per verified outcome ($3.78 from 19 confirmed outcomes), its 7.56% invalid code rate meets the <=10% limit, the scope cap is $150, and the 8-outcome rule is respected because the funded option is proven.
- Plan: ad_72/scope_542 $150; unallocated $0

### case_419: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, both eligible scopes (scope_906 and scope_907), the ad_01 and ad_05 scope_906 limits, all three deliveries (delivery_1702 to 1704), and the confirmed outcome and secondary reports, and cites them correctly, including noting that outcome-report_3582 is an uncredited planning-deck count.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 224.19/63 = $3.56 for ad_01 in scope_906, 224.19/45 = $4.98 for ad_05 in scope_906, 238.20/36 = $6.62 for ad_05 in scope_907, and rejection rates of 35/370 = 9.46%, 21/224 = 9.38%, and 22/226 = 9.73%, all under the 12% limit; the creative claim that the 63 deck credits are unconfirmed is backed by the planning_deck_credited_outcomes funnel entry.
- **Decision**: checks pass. Judge pass: Funding ad_01 at $60 in scope_906 is the lowest confirmed cost per outcome ($3.56), ad_05 at $35 is the only evidenced option for scope_907 and fits its $35 cap, the $120 total is not exceeded, and the $25 left unallocated is explained by both approved scopes being at cap with no other delivery evidence.
- Plan: ad_01/scope_906 $60, ad_05/scope_907 $35; unallocated $25

### case_421: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2388 (20 confirmed downloads for ad_24), outcome-report_2386 (11 for ad_25), secondary-report_1213 and _1214, and ad-limit_110, which is effective 2026-02-17 and so applies as of 2026-02-18.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 107.67/20 = $5.38 and 107.67/11 = $9.79 cost per outcome, and 7/120 = 5.83% and 6/103 = 5.83% failed delivery, all within the 8% limit and the 9-outcome threshold, with creative and comparison fields correctly left empty.
- **Decision**: checks pass. Judge pass: Allocating all $140 to ad_24 (ranked first at $5.38, no ad-specific cap, scope max $140) follows the cost_per_outcome objective, respects the ad_25 $70 cap by not needing it, and directly answers the question of whether to commit the last $140 today.
- Plan: ad_24/scope_546 $140; unallocated $0

### case_422: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_547, ad_limit_111 (ad_05 capped at $60, effective 2026-01-26), and delivery_1146/1147 with confirmed outcome and secondary reports, and the evidence_refs cite these IDs accurately.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: delivery_1146 gives $83.53/20 = $4.18 and 10/105 = 9.52%, and delivery_1147 gives $83.53/11 = $7.59 and 8/81 = 9.88%, with both rejection rates under the 12% limit and both proven above the 9-outcome threshold.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_01 (lowest cost per outcome at $4.18 versus $7.59, no ad-specific cap, no scope cap) follows the cost_per_outcome objective, respects the ad_05 $60 cap by giving it nothing, and directly answers the commit-today question.
- Plan: ad_01/scope_547 $120; unallocated $0

### case_423: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad-limit_335 (ad_63 at $0, effective 2026-09-15), ad-limit_336 (raise to $140 only from 2026-09-19), ad-limit_337 (ad_64 capped at $70), and deliveries delivery_1705 and delivery_1706 with their outcome and secondary reports.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_64 is $486/90 = $5.40 per open with 12/624 = 1.92% rejection, and ad_63 is $486/126 = $3.86 with 18/708 = 2.54% rejection, both under the 5% limit.
- **Decision**: checks pass. Judge pass: Only $70 is usable before the 2026-09-18 deadline because ad_63's $140 limit only takes effect on 2026-09-19, so the plan funds ad_64 at $70 and leaves $70 unallocated, which correctly answers the question.
- Plan: ad_64/scope_909 $70; unallocated $70.0

### case_424: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope list, all three deliveries (delivery_581, delivery_582, delivery_583), and the ab-test_424 record, and evidence_refs cite matching IDs such as outcome-report_1218/1220 and secondary-report_672/673.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 544.24/52 = $10.47, 544.24/108 = $5.04, 28/396 = 7.07% and 24/336 = 7.14%, and the claim is limited to the Northeast single-day flight, consistent with the isolated opening-line test in ab-test_424.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_157 in the only eligible scope (scope_165), which has the lowest eligible cost per outcome ($5.04 versus $10.47 for ad_46, and ad_47 is in ineligible scope_166), and both options meet the 8% failed-delivery limit.
- Plan: ad_157/scope_165 $120; unallocated $0

### case_425: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan correctly identifies delivery_2248 as scope_1286, which the scopes list marks eligible:false, and its only outcome-related records are landing sessions (outcome-report_4724/4725) with an unavailable fulfilled-order result, so it is not a usable benchmark. The citations (outcome-report_4718/4720, secondary-report_2272/2273) match the delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_97 in scope_1287 is $951.36/168 = $5.66 per outcome and 48/564 = 8.51% uninstalls, and ad_98 is $951.36/120 = $7.93 and 48/612 = 7.84%, both under the 10% limit. The ad_97 over ad_98 ranking rests on the cost-per-outcome figures in the same scope and date, and the plan makes no unsupported creative claim.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_97 in eligible scope_1287, which matches the scope max_spend of $130, excludes the ineligible scopes scope_1286 and scope_1288 (where the $3.89 figure came from), and passes the secondary uninstall limit, so it answers both the benchmark question and the spend question.
- Plan: ad_97/scope_1287 $130; unallocated $0

### case_426: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's cited records (outcome-report_1529/1531/1533, secondary-report_834/835/836, ad-limit_25, scope_297/298) all match the retrieved deliveries and limits, and the removed estimate_test_cost citation is gone from evidence_refs.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 112/24 = $4.67, 112/18 = $6.22, 112/31 = $3.61, and 3/51 = 5.88%, 3/48 = 6.25%, 6/59 = 10.17%; the ready date of 2026-12-14 follows from the 2026-12-11 start plus one delivery day and two review days, matching the estimate tool's ready_in_time false.
- **Decision**: checks pass. Judge pass: The plan funds ad_21 in scope_297 at $58 (its ad-limit cap) and ad_23 in scope_298 at $77 (its scope cap), excludes the ad_23 scope_297 option that fails the 8% secondary limit at 10.17%, stays within the $181 budget, and correctly answers that the booth-cut test cannot report by the 13 Dec review.
- Plan: ad_21/scope_297 $58, ad_23/scope_298 $77; unallocated $46

### case_427: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_29 brief, both scopes (scope_244 eligible, scope_245 ineligible), the Northeast deliveries delivery_701 and delivery_702, and the ab-test_427 comparison, and the cited report IDs (outcome-report_1458/1460, secondary-report_799/800) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: 212.49/36 = $5.90, 212.49/78 = $2.72, 30/276 = 10.87%, and 33/309 = 10.68%, and the ab-test holds audience, placement, dates, asset, offer, body copy, CTA and spend fixed while varying only the opening line, which supports the claim, though the plan's phrasing that the edit 'credibly explains' the gain rests on one day and 36 versus 78 outcomes with no significance check.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_185 in scope_244, the only eligible scope, picks the lowest eligible cost per outcome ($2.72) under cost_per_outcome, keeps both arms within the first_exercise_test_failure_rate limit of 12%, and answers both halves of the question by claiming only the Northeast result and declining to repeat it in the ineligible West Coast scope.
- Plan: ad_185/scope_244 $125; unallocated $0

### case_429: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_548 (US Eastern, eligible, $140 max), the ad_107 and ad_108 deliveries (delivery_1148 and delivery_1149), outcome-report_2395 and _2397, and secondary-report_2524 and _2525, which match the retrieved metrics, and it correctly marks scope_549 as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $479.85 / 115 = $4.17 for ad_107 and $479.85 / 85 = $5.65 for ad_108, and the first-attempt shares of 93/100 and 92/100 are both below the 94% floor, so the plan's claim that neither ad clears the floor is supported.
- **Decision**: checks pass. Judge pass: Because neither ad_107 (93%) nor ad_108 (92%) meets the 94% first-attempt floor, the safety gate fails and the plan correctly allocates nothing and leaves the full $140 unallocated, which directly answers the question and respects the rule that the floor and zero-misroute checks apply separately.
- Plan: nothing funded; unallocated $140

### case_430: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan relies on delivery_1713, delivery_1714, and delivery_1715 with their outcome and secondary reports, the scope_913 and scope_914 limits, and the ad-limit_338 and ad-limit_339 records, and each citation matches the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 1076.18/224 = $4.80, 1076.18/140 = $7.69, 1143.38/98 = $11.67, and the cancellation rates 28/602 = 4.65%, 30/550 = 5.45%, 39/663 = 5.88% all match, and the 224 figure for ad_68 is correctly flagged as a planning-deck-credited count (delivery_1714, outcome-report_3605) rather than fulfilled orders.
- **Decision**: checks pass. Judge pass: The plan funds ad_67 at $72 in scope_913 (the best evidenced cost at $4.80), funds ad_68 at $35 in scope_914 (the only remaining evidenced placement, with the 8% cancellation limit met), and leaves $38 unallocated because no other evidenced pair has room, which respects the scope caps and the budget of $145.
- Plan: ad_67/scope_913 $72, ad_68/scope_914 $35; unallocated $38

### case_431: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The agent pulled the right scope and ad records (scope_550, scope_551, ad_24, ad_25, outcome-report_2405, secondary-report_2503), but it never retrieved the signed US audience audit the question is about, and it says so in its own rationale.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($518.95/55 = $9.44, 108/126 = 85.71%, 96/122 = 78.69%), but the 84% floor is tested on the 7-day secondary report rather than the audit, so the audit's role-verification and failed-delivery exclusions are never confirmed.
- **Decision**: checks pass. Judge weak: Reserving $140 on ad_24/scope_550 is the only floor-passing option and fits the $140 scope cap, but the question asked for a reservation against the signed audit, and the plan substitutes an unverified proxy and flags a recheck before the deadline.
- Plan: ad_24/scope_550 $140; unallocated $0

### case_432: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case, brief, scopes, ad limits, and delivery metrics for campaign_04, and its citations (outcome-report_2410, secondary-report_1224, outcome-report_2411, secondary-report_1223, outcome-report_2414, secondary-report_1225, ad-limit_112) point to the matching delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_23 scope_552 is 406.6/50 = $8.13 with 30/495 = 6.06% rejected, ad_21 scope_552 is 40/670 = 5.97%, and ad_21 scope_553 is 171.2/10 = $17.12 with 15/305 = 4.92%, and the plan correctly treats ad_21 scope_552 (outcome-report_2411, settles 2026-12-12) as unsettled rather than zero, so no follow-up test is justified.
- **Decision**: checks pass. Judge pass: The plan allocates $67 to ad_23 in scope_552, which matches the ad-limit_112 cap and is the only confirmed eligible pair with a cost-per-outcome value, leaving $68 unallocated from the $135 budget; it excludes ineligible scope_553 and answers both what to commit now and what happens to the test.
- Plan: ad_23/scope_552 $67; unallocated $68

### case_433: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan's cited records match the retrieved scopes, ad-limit ad-limit_698 and outcome reports, but no first-line ad variants were retrieved: ad_149, ad_150, ad_210, ad_211 and ad_26 were never examined, so the requested first-line A/B design has no supporting records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records (outcome-report_1486: 17/18 downloads, $90/17 = $5.29; secondary-report_813: 1/18 = 5.56%), and the Feb 25 vs Feb 26 settlement dates and the $22 vs $28 costs check out against the ad-limit arithmetic.
- **Decision**: checks pass. Judge weak: The plan funds ad_24 in scope_253, the only eligible scope, and picks the Accelerated slot that settles Feb 25, which fits the request; however, the comparison's varied element is only the generic 'assigned first-line variant' with no named variants, and the full $110 allocation ignores the $90 already delivered on Feb 16 in the same scope without confirming whether the cap is lifetime or new spend.
- Plan: ad_24/scope_253 $110; unallocated $30

### case_434: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes showing scope_916 and scope_918 as the only eligible placements, and all four delivery records, and its citations (e.g., outcome-report_3613, secondary-report_1788, outcome-report_3609) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,107.47/195 = $5.68 for delivery_1719 and $1,107.47/117 = $9.47 for delivery_1717, with rejection rates 13/494 = 2.63% and 13/546 = 2.38%, and the rationale correctly treats scope as the breakdown that matters.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_64 in eligible scope_918 at $5.68 per eligible first app open, which is the cheapest qualifying pair, within its $140 max spend and under the 5% rejection limit, and it directly answers where the next spend should go.
- Plan: ad_64/scope_918 $140; unallocated $0

### case_435: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieves the right records: scope_1289 (eligible Atlanta, $160 cap), both ad-limit handoffs (ad-limit_946 and ad-limit_945), outcome and secondary reports for delivery_2249 and delivery_2250, and video segments 621-626 for both ads, with citations that match those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (664.08/110 = $6.04, 664.08/82 = $8.10, 32/432 = 7.41%, 24/376 = 6.38%), but the proposed follow-up A/B test gives no cost or timing allocation even though the request sets a $160 budget and a decision deadline, and it only says 'next flight'.
- **Decision**: checks pass. Judge pass: Funding ad_220 at the full $160 scope cap follows the signed pantry-restock handoff, which excludes the family-table ad_221, and the Chicago scope_1290 is correctly excluded as ineligible. The plan answers the go-live question with a copy citation and a frame citation and reports both arms.
- Plan: ad_220/scope_1289 $160; unallocated $0

### case_436: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope and ad-limit records, and both delivery reports for ad_67 and ad_68, and its citations (ad-limit_341, ad-limit_342, ad-limit_343, outcome-report_3615/3617, secondary-report_1789/1790) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1721 gives $1,344.72/156 = $8.62 per fulfilled order and 52/819 = 6.35% cancellations, and delivery_1720 gives $1,344.72/234 = $5.75 and 41/738 = 5.56%, so both meet the <=8% limit.
- **Decision**: checks pass. Judge pass: The plan allocates $72, the only usable capacity under ad-limit_343 effective 2026-12-16, excludes ad_67 (remaining capacity 0, not transferable) and ad-limit_342 (effective 2026-12-21, after the 2026-12-20 deadline), and leaves $73 unallocated, which follows from the caps.
- Plan: ad_68/scope_920 $72; unallocated $73

### case_437: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records for this case: delivery_690 and delivery_691 (ad_127 and ad_183, Northeast scope_237), the ab-test_437 comparison, and the outcome and secondary reports, with scope_238 correctly flagged as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 652.88/112 = $5.83 and 652.88/184 = $3.55, and 64/728 = 8.79% and 64/680 = 9.41%. The creative claim is supported because ab-test_437 holds spend, audience, and copy fixed and varies only the caption opening line, and the pending ad_183 substitution rate is correctly treated as unconfirmed.
- **Decision**: checks pass. Judge pass: The plan answers the question directly, saying the edit cannot roll out to Northeast before the next flight because secondary-report_788 settles on 2026-05-13, after the 2026-05-12 deadline. It funds only ad_127 at $160, within the $160 budget and the Northeast max_spend, and keeps ad_128 out because scope_238 is ineligible.
- Plan: ad_127/scope_237 $160; unallocated $0

### case_438: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_179 (eligible, max_spend $135), scope_180 (ineligible), delivery_602/603/604 with outcome-report_1260/1262/1264 and secondary-report_694/695/696, and ab-test_438, all of which were retrieved and match the plan's references.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 597.9/72 = $8.30 and 597.9/156 = $3.83, 60/534 = 11.24%, 72/666 = 10.81%, and 508.2/186 = $2.73. The plan correctly says ab-test_438 changed the opening line and CTA together, so single-edit credit is unsupported, and its proposed isolating test has a clear decision rule.
- **Decision**: checks pass. Judge pass: The plan funds ad_163 in scope_179 with the full $135, which is within the scope's max_spend and the budget. It picks the lowest eligible cost per outcome ($3.83, both ad_163 and ad_58 meet the 12% limit) and correctly excludes the ineligible scope_180 result, answering both the claim and repeat-location parts of the question.
- Plan: ad_163/scope_179 $135; unallocated $0

### case_440: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_712 ($138 ad_29 block) and ad-limit_710 ($65 ad_28 block) in scope_556, delivery_1160 and delivery_1161 with $447.08 spend each, outcome-report_2424/2426 (88 and 64 households), and secondary-report_1229/1230 (36/468 and 20/268), with scope_557 correctly excluded as ineligible.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 138/447.08×64 = 19.75 floors to 19 and 65/447.08×88 = 12.79 floors to 12; the failure rates 20/268 = 7.46% and 36/468 = 7.69% match the secondary reports and meet the ≤10% limit.
- **Decision**: checks pass. Judge pass: Booking the ad_29 block at $138 is the higher-projected option (19 vs 12) and fits the $145 budget, while the $65 block cannot be combined with it ($203 > $145), so the single complete-block choice follows the objective, the no-partial-block rule, and the secondary limit.
- Plan: ad_29/scope_556 $138; unallocated $7

### case_441: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: delivery_1722, delivery_1723 and delivery_1724 with their outcome and secondary reports, scope_921 and scope_922 caps, and ad-limit_344 and ad-limit_345, all of which match the retrieved evidence.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (206.07/57 = $3.62, 218.94/30 = $7.30, 8/137 = 5.84%, 6/124 = 4.84%), but the creative recommendation to keep ad_47 and drop ad_46 rests on an uncontrolled cross-delivery cost comparison, and the only creative test (comparison_id null, status proposed) has not run, so creative superiority is not isolated.
- **Decision**: checks pass. Judge pass: The plan funds ad_47 for $60 in scope_921 and $35 in scope_922, which exhausts both approved scope caps and the ad_47 $60 limit, keeps the $25 leftover because no other eligible room exists, and meets the failed_guide_delivery_rate limit of 8% in both scopes with the lowest confirmed cost per download available.
- Plan: ad_47/scope_921 $60, ad_47/scope_922 $35; unallocated $25.0

### case_442: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The agent retrieved the case request, the campaign_03 brief, scopes scope_293 and scope_294 (both eligible, max_spend $80 and $64), and ad-limit_19 capping ad_13 at $62 effective 2026-06-01, all of which the plan cites correctly; the flagged creative gap does not apply because the question asks about booking options, not creative.
- **Reasoning**: checks pass. Judge pass: The plan's projected counts match the request: bundle is 10 + 7 = 17 orders, 2 uninstalls from 30 installs (6.67%), Seattle 1/12 = 8.33% and Boston 1/18 = 5.56%, and Seattle video alone gives 3/20 = 15%, so the 12% market-cap failure is correctly identified. No creative or comparison claims are made beyond these option comparisons.
- **Decision**: checks pass. Judge pass: Booking the two-market bundle ($100, 17 orders) respects the $120 budget, the $62 and $64 scope caps, the 12% per-market uninstall cap and the 10% combined limit, and it beats the only other compliant option, Boston text alone (8 orders, $60), so it answers which option to book and gives the planned counts.
- Plan: ad_13/scope_293 $42, ad_12/scope_294 $58; unallocated $20

### case_443: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved brief, scopes, ad limits (ad-limit_347 effective 2026-09-15, ad-limit_348 effective 2026-09-19), and deliveries delivery_1725/1726 are the records this case needs, and the cited IDs match them.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 986.15/231 = $4.27 and 986.15/165 = $5.98 for cost per outcome, and 18/708 = 2.54% and 18/936 = 1.92% for rejection rate, all matching the outcome and secondary reports. The plan makes no creative or comparison claims beyond the cost-per-outcome ranking, which the records support.
- **Decision**: checks pass. Judge pass: The plan allocates the full $140 to ad_63 in scope_923, which has the lowest confirmed cost per outcome ($4.27 vs $5.98), meets the 5% rejection limit, and is within the effective $140 ad limit. It correctly excludes the post-deadline ad-limit_348 and answers how much spend can be used before the 2026-09-18 deadline.
- Plan: ad_63/scope_923 $140; unallocated $0

### case_444: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct scopes (scope_925 at $60, scope_926 at $35), ad limits ad-limit_350/351, and the qualifying outcome and delivery-failure reports for ad_85 and ad_86 (outcome-report_3630/3632/3634, secondary-report_1796/1797/1798), matching the retrieved records.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: delivery_1728 $562.73/147 = $3.83, delivery_1727 $562.73/105 = $5.36, delivery_1729 $597.94/84 = $7.12, and failure rates 91/1190 = 7.65%, 54/756 = 7.14%, 42/567 = 7.41%; the 147 planning-deck credit is correctly rejected as not the qualifying count.
- **Decision**: checks pass. Judge pass: Allocations of $60 to ad_85 in scope_925 and $35 to ad_86 in scope_926 respect the scope caps, the $25 leftover is correctly unallocated because both scopes are at cap with no other eligible room, and every funded option meets the 10% failure limit and the cost_per_outcome objective.
- Plan: ad_85/scope_925 $60, ad_86/scope_926 $35; unallocated $25

### case_446: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The evidence_refs cite the retrieved case, scope_323/scope_324 eligibility caps, ad-limit_64 ($51, effective 2026-07-21), and outcome and secondary reports 1607 through 1611 and 873 through 875, and no longer cite the estimate_test_cost output that caused the rejection.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_804 is $106/21 = $5.05 with 2/48 = 4.17% cancellations, delivery_805 is $106/15 = $7.07 with 3/45 = 6.67%, and delivery_806 is $106/28 = $3.79 with 6/56 = 10.71%, so excluding ad_101 in scope_323 for breaching the 8% limit is correct; the test's $54 requirement against $35 of LA room is also consistent with the records.
- **Decision**: checks pass. Judge pass: The allocations of $51 to ad_102 in scope_323 (the ad limit) and $71 to ad_101 in scope_324 (the scope cap) respect eligibility and caps, leave $54 unallocated because the LA room of $35 cannot fund two $27 arms, and the plan specifies the comparison, the switch rule (below $5.05 and at most 8% cancellations), and the timing against the 2026-07-24 deadline.
- Plan: ad_102/scope_323 $51, ad_101/scope_324 $71; unallocated $54

### case_447: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and delivery metrics for campaign_01, and its citations (scope_930, outcome-report_3650, secondary-report_1805, outcome-report_3648, secondary-report_1804) match the delivery records.
- **Reasoning**: checks pass. Judge pass: The plan's figures check out: delivery_1736 spend $259.88 / 84 confirmed requests = $3.09, and 27 / 258 = 10.47%, while delivery_1735 has no ad_05 match, and ad_01 in scope_930 gives $259.88 / 32 = $8.12 and 51 / 516 = 9.88%.
- **Decision**: checks pass. Judge pass: Only scope_930 is eligible (scope_929 and scope_931 are false), the $120 allocation to ad_05 in scope_930 stays within its max_spend of 120, the 10.47% rejection rate is under the 12% limit, and the $3.09 cost per request is the lowest among eligible rows.
- Plan: ad_05/scope_930 $120; unallocated $0

### case_448: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the request, brief, scopes, and delivery records, and its evidence_refs point to the right items: delivery_2255 in ineligible scope_1291 with an unavailable outcome (outcome-report_4739), and the eligible scope_1292 results (outcome-report_4733, secondary-report_2278, outcome-report_4735, secondary-report_2279).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 822.9/140 = $5.88 and 40/470 = 8.51% for delivery_2252, and 822.9/100 = $8.23 and 28/357 = 7.84% for delivery_2253; the delivery_2255 benchmark is correctly rejected because its scope is ineligible and it has no confirmed order count. The proposed ad_97 vs ad_98 comparison holds scope, placement, and budget fixed, although its ad_98 arm receives no allocation.
- **Decision**: checks pass. Judge pass: The plan puts the full $130 into ad_97 in eligible scope_1292, which is the only eligible scope and matches its $130 max spend. It has the lower cost per fulfilled first order ($5.88 vs $8.23), stays within the 10% seven-day uninstall limit at 8.51%, and directly answers both parts of the question.
- Plan: ad_97/scope_1292 $130; unallocated $0

### case_449: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ab-test_449, outcome-report_1342 and 1344/1346, and secondary-report_737 through 739, all of which match the retrieved deliveries for scope_206 (ad_92 and ad_173) and exclude the ineligible scope_207.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($638.85/65 = $9.83, $638.85/120 = $5.32, 50/545 = 9.17%), but the proposed fit cue example 'Runs in standard US sizes' is a product sizing claim with no support in the retrieved records, and the comparison's 'gap is small' wording is ambiguous next to the roughly 46% cost-per-order difference.
- **Decision**: checks pass. Judge pass: ad_173 on eligible scope_206 receives the full $125, within scope max_spend_usd of 125 and the testing allowance, with no ad limits in effect; it beats ad_92 on cost per retained order ($5.32 vs $9.83) and both arms meet the 10% return limit, and the plan answers what goes live and what the test supports.
- Plan: ad_173/scope_206 $125; unallocated $0

### case_450: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_450: delivery_1742 (ad_128, scope_933, 105 retained orders, outcome-report_3662), delivery_1741, delivery_1740 and delivery_1744, plus scope_932, scope_933 and scope_934 from the scopes list, with matching report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1742 gives $523.8/105 = $4.99 per outcome and 35/420 = 8.33% substitution, delivery_1741 gives $523.8/40 = $13.09, and delivery_1744 gives $989.4/145 = $6.82 (excluded as ineligible), so the numbers match the retrieved records.
- **Decision**: checks pass. Judge pass: All $160 goes to ad_128 in eligible scope_933, the cheapest funded qualified delivery at $4.99 with 8.33% substitution (within the <=10% limit), while scope_934 is excluded as ineligible and scope_932 is excluded by its $0 cap, so the plan follows the cost_per_outcome objective, budget and eligibility rules and names scope eligibility as the breakdown that matters.
- Plan: ad_128/scope_933 $160; unallocated $0

### case_451: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scope_1294 and scope_1295 eligibility, all five campaign ads, the three delivery records and their outcome and secondary reports, and an empty A/B test list, and its evidence_refs point to those records (e.g., outcome-report_4741 for ad_50's 88 retained orders).
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_50 and ad_51 each have 88×$26−$719.12 = $1,568.88, ad_53 has 136×$26−$794.32 = $2,741.68, and late-delivery rates are 24/416 = 5.77%, 24/488 = 4.92% and 49/805 = 6.09%; the callout is correctly held as untested because ad_159 has no results.
- **Decision**: checks pass. Judge pass: Funding ad_50 in eligible scope_1294 with the full $125 respects the max_spend cap, meets the ≤8% late-delivery limit, and breaks the net-value tie with ad_51 on placement review (Cozy Cottage plus gift copy), while ad_53 is correctly excluded for its ineligible Midwest Android scope.
- Plan: ad_50/scope_1294 $125; unallocated $0

### case_452: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs now cite only campaign_16, case_452, scope_1296/1297/1298, the outcome and secondary reports for ad_71/72/73, and the ad_71/ad_72 creatives; the list_ab_tests citation the rejection flagged is gone, and list_ab_tests returned [] so 'no completed test exists' is supported.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_72 is 488.52/96 = $5.09 with 24/300 = 8.0% invalid codes, ad_71 is $5.09 with 24/312 = 7.69%, and ad_73 is 565.98/132 = $4.29 with 54/756 = 7.14%; the name-first headline test is clearly labelled as untested and isolates only the headline, so no creative effect is claimed.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_72 in eligible scope_1297 with max_spend $150, ad_73 in ineligible scope_1298 is excluded, ad_71 is excluded for failing the Parbhani wording and storefront requirement, and the plan answers both the funding question and the name-first question (untested, proposed as a test).
- Plan: ad_72/scope_1297 $150; unallocated $0

### case_453: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the scope_558 delivery records for ad_97 (delivery_1163, 168 outcomes, 66/600 uninstalls) and ad_98 (delivery_1164, 128 outcomes, 46/575 uninstalls), and correctly flags scope_559 as ineligible rather than using delivery_1165.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 652.8/168 = $3.89 and 652.8/128 = $5.10, 66/600 = 11% and 46/575 = 8%, so ad_97 fails the 10% cap while ad_98 passes it, and the cost-per-outcome comparison is within the same eligible scope.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_98 in scope_558, the only eligible option that meets the uninstall cap, with 0 unallocated and the cheaper ad_97 rejected on its 11% uninstall rate, which answers the question as asked.
- Plan: ad_98/scope_558 $130; unallocated $0

### case_454: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_1299 and its ad limits ad-limit_909 and ad-limit_910, both delivery metrics, the ab-test_454 comparison, and both creative views, and it cites these IDs in evidence_refs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2263 gives $703.52/100 = $7.04 and 32/536 = 5.97%, delivery_2262 gives $703.52/74 = $9.51 and 24/504 = 4.76%, and the proposed preview-master versus served test isolates only the render file while holding finish, copy, CTA and audience fixed.
- **Decision**: checks pass. Judge pass: The plan funds ad_215 with the full $155 in scope_1299, which is within max_spend_usd 155 and the cleared light silver hero under ad-limit_910, leaves scope_1300 unfunded because it is ineligible, and reports both completed arms as the request asked.
- Plan: ad_215/scope_1299 $155; unallocated $0

### case_455: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case request, brief, scope_1301 and scope_1302 eligibility, both ad_216 and ad_217 ad limits, delivery and outcome reports for delivery_2265 and delivery_2266, the ab-test_455 record, and both served creatives, and its citations (ad-limit_921, ad-limit_922, outcome-report_5268/5269, secondary-report_2290/2291) point to those records.
- **Reasoning**: checks pass. Judge weak: The reported metrics check out ($509.04/93 = $5.47, $509.04/69 = $7.38, 35/469 = 7.46%, 35/448 = 7.81%), and the language-only comparison and Telugu-compliance claim are supported, but the proposed delivery-first sentence-order test gives no cost, no start or end date, and no test budget from the $330 testing allowance, and the $120 scope_1301 cap is already fully allocated to ad_217 with no remaining capacity noted.
- **Decision**: checks pass. Judge pass: Funding ad_217 for the full $120 in scope_1301 is the only compliant choice, since ad_216's served English body copy violates the signed Telugu requirement in ad-limit_921, ad_217 meets the 10% limit at 7.81%, and Pune scope_1302 is correctly excluded as ineligible, so the plan follows the objective, eligibility, cap and secondary limit.
- Plan: ad_217/scope_1301 $120; unallocated $0

### case_456: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the right records (ad-limit_789 and ad-limit_790, delivery_2268 and delivery_2269, ab-test_456, and video-segment_525 through _530), and the cited IDs match them, including the played windows 00:07-00:12 for ad_194 and 00:00-00:05 for ad_195.
- **Reasoning**: checks pass. Judge weak: The metrics check out (775.44/69 = $11.24, 775.44/93 = $8.34, 40/536 = 7.46%, 28/427 = 6.56%), but the plan never proposes the required single follow-up A/B test on the rollout creative or says what it should isolate, even though the request explicitly asked for it.
- **Decision**: checks pass. Judge pass: Only ad_194 is funded at $160 in scope_1303, which matches the scope cap and ad-limit_790, the Quick Share requirement excludes ad_195 under ad-limit_789, both arms meet the 10% return limit, and the cited Quick Share and CTA copy keep the approved elements fixed.
- Plan: ad_194/scope_1303 $160; unallocated $0

### case_457: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: case_457, scope_189 (eligible, $150 cap), ad-limit_705 and ad-limit_706, ab-test_457, outcome-report_1290/1292/1294 and secondary-report_710/711/712, and it correctly excludes ineligible scope_190.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (352.23/48=7.34, 352.23/81=4.35, 27/321=8.41%), but the plan never states what must be displayed for the incumbent ad_71 caption even though the question asks for either caption and ad-limit_705 applies the same cropped-render rule, and it does not explicitly reconcile rejected codes against the 81 paid receipts. The proposed cropped-versus-cropped test is also unfunded because the full $150 goes to ad_167, so the 'switch to ad_71' fallback has no budget behind it.
- **Decision**: checks pass. Judge pass: Funding ad_167 in scope_189 with the full $150 follows cost_per_outcome (4.35 vs 7.34 USD), both arms meet the invalid_campaign_code_rate limit of 10%, and the plan stays within the $150 scope cap and the cleared top-76% artwork rule from ad-limit_706.
- Plan: ad_167/scope_189 $150; unallocated $0

### case_458: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Northeast scope_169 and ineligible Midwest scope_170, both A/B arm deliveries (delivery_587 and delivery_588), the ab-test_458 report, and the outcome and secondary reports it cites (outcome-report_1230 and _1232, secondary-report_678 and _679), so its citations point to the right records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 161×$26−$728.28 = $3,457.72 and 98×$26−$728.28 = $1,819.72, and 48/678 = 7.08% and 43/602 = 7.14% both meet the ≤8% limit. The caption-only edit is the single changed element in a randomized A/B test, so the claim that it lifted retained orders is supported.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_159 in scope_169, which is eligible and has max_spend $125, while the ineligible Midwest ad_51 is excluded, so the choice is the best eligible option on net_value. The plan answers the question (the edit can be applied in Northeast before the 2026-12-22 deadline) and explicitly explains why the $125 request budget was used over the brief's $440 total.
- Plan: ad_159/scope_169 $125; unallocated $0

### case_459: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → estimate_test_cost → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records: scope_1306 as the only eligible US scope, ad-limit_701 for both slots, outcome-report_4771 and 4773, and secondary-report_2296 and 2297, and it excluded the ineligible scope_1305 and scope_1307 deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics check out (74.04/14 = $5.29, 2/43 = 4.65%, 74.04/10 = $7.40, 3/47 = 6.38%), and the slot timing is right (Standard ready Feb 26, Accelerated ready Feb 25 but 13 users vs 16 minimum), though the phrase 'the $30 left over is not enough' loosely implies cost when the real blocker is timing and sample size.
- **Decision**: checks pass. Judge pass: The plan funds ad_24 in scope_1306 at its $110 cap, which has the lower cost per download ($5.29 vs $7.40) and a failed-delivery rate of 4.65% within the 8% limit, and it correctly answers that no valid opening-copy test can read out by Feb 25.
- Plan: ad_24/scope_1306 $110; unallocated $30

### case_460: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes and delivery metrics for campaign_26, and its evidence_refs match the records: outcome-report_3668 (286 orders, $10,758.02), secondary-report_1814 (63/1,092 = 5.77%), and scope_937 marked ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics match the delivery records, and ad_123 in scope_935 has the highest net value per dollar among eligible, funded pairs ($10,758.02 on $1,253.98, about 8.6x), ahead of ad_124 in scope_935 (about 5.1x) and ad_123 in scope_936 (about 4.7x).
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to scope_935, which is eligible with max_spend $155, leaves nothing unallocated, keeps ad_123's 5.77% return rate within the 8% limit, and excludes the $0-cap scope_936 and the ineligible scope_937 as the rules require.
- Plan: ad_123/scope_935 $155; unallocated $0

### case_461: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_560 is eligible and scope_561 is ineligible per list_scopes, and outcome-report_2437/2439 and secondary-report_1235/1236 match the ad_97 and ad_98 deliveries in scope_560.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 775.4/210 = $3.69 and 775.4/160 = $4.85 cost per outcome, and 67/670 = 10.0% and 40/500 = 8.0% uninstall rates, so ad_97 is the lowest-cost eligible option and its 10.0% meets the <=10 limit.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_97 in scope_560, which is the lowest-cost eligible creative that meets the uninstall cap, and it answers the question of which creative earns the next $130.
- Plan: ad_97/scope_560 $130; unallocated $0

### case_462: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_02 brief, both eligible scopes (scope_938, scope_939), the ad limits (ad-limit_355, ad-limit_356, ad-limit_357), and the delivery outcomes for ad_09 and ad_11, and each citation points to a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 110 outcomes and 18/711 = 2.53% for ad_11 (delivery_1752), and 176 outcomes and 11/561 = 1.96% for ad_09 (delivery_1751), with the announced $125 ad-limit_356 correctly excluded because it takes effect 2026-12-21, after the 2026-12-20 deadline.
- **Decision**: checks pass. Judge weak: The $62 allocation to ad_11 in scope_939 respects the cap, the secondary limit, and the deadline, but the rationale never resolves the $10 max_spend_usd on eligible scope_938, so the question of whether that spend is usable is only implied rather than answered.
- Plan: ad_11/scope_939 $62; unallocated $63

### case_463: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_3684 (ad_92 CA, 200 retained), outcome-report_3686 (ad_93 CA, 140 retained), outcome-report_3688 (ad_93 NY, 110 retained), the secondary reports, scope_940/scope_941 caps, and ad-limit_358/359, and it correctly excludes the 200 planning-deck credited outcomes in outcome-report_3689.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 662.3/200 = $3.31, 662.3/140 = $4.73, 703.7/110 = $6.40, and return rates 16/240 = 6.67%, 33/440 = 7.5%, 9/189 = 4.76%, all within the 10% limit; the creative recommendation that the deck's 200 is not the retained event is directly supported by the outcome counts.
- **Decision**: checks pass. Judge pass: The plan funds ad_92 in scope_940 at its $62 cap, the lowest cost per retained order ($3.31), and ad_93 in scope_941 at its $35 cap, the only NY option with delivery data; the $28 remainder follows from caps since scope_940 is full and there is no ad_92 NY delivery data, and the total of $97 is within the $125 budget.
- Plan: ad_92/scope_940 $62, ad_93/scope_941 $35; unallocated $28

### case_464: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_943 is the only eligible scope (scope_942 and scope_944 are ineligible), and outcome-report_3697 and secondary-report_1828 match delivery_1759 for ad_11 in scope_943.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_11 has 92 units on $388.40 (about $4.22 each) and 12/360 = 3.33% late fulfillment, while ad_09 has 40 units on $388.40 (about $9.71) and 15/432 = 3.47%, so both pass the 6% limit. The phrase 'higher raw counts' is loose but broadly true, since delivery_1760 (124 units) and delivery_1756 (76 units) exceed the in-scope counts.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_11 in scope_943, which respects the scope's $125 max spend, has the lowest cost per net fulfilled unit among eligible deliveries, and passes the secondary limit, answering the question of where the next spend is most efficient.
- Plan: ad_11/scope_943 $125; unallocated $0

### case_465: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the campaign brief, both eligible scopes (scope_1431, scope_1432), the effective ad limits (ad-limit_586 at $57 and ad-limit_587 at $88), and the three delivery records, and correctly excluded the future $155 limit (ad-limit_588, effective 2026-11-09) that falls after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_37 is $1,336.80/190 = $7.04 with 40/640 = 6.25% invalid, ad_38 is $1,336.80/120 = $11.14 with 72/1288 = 5.59%, and ad_154 is $4.95 with 13.4% invalid, so excluding ad_154 under the 8% limit is correct, though its funnel shows 938 starts against the 873 denominator used in the secondary report.
- **Decision**: checks pass. Judge pass: The $57 to ad_37 and $88 to ad_38 allocations respect the effective ad caps and the $155 budget, the $10 leftover is explained by the lack of another qualifying pair with room, and the plan keeps today's spend unchanged while recommending a comparison that isolates the explicit model check and states a decision rule.
- Plan: ad_37/scope_1431 $57, ad_38/scope_1432 $88; unallocated $10.0

### case_466: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, both eligible and ineligible scopes (scope_562 and scope_563), the ad_09 and ad_11 deliveries and their outcome and secondary reports, and cites them correctly, including the 6% cap sources secondary-report_1238 and secondary-report_1239.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 in delivery_1169 is 198 net units with 49/700 = 7.0% late fulfillment, and ad_11 in delivery_1170 is 153 units with 30/750 = 4.0%, so the claim that only ad_11 passes the cap in the eligible scope holds.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_11 in eligible scope_562, which is the only option that meets the <=6% late-fulfillment cap, while ad_09 (198 units) is correctly excluded for failing at 7% and the ineligible scope_563 is excluded, so the plan answers the question within budget.
- Plan: ad_11/scope_562 $125; unallocated $0

### case_467: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits, delivery metrics for ad_13 (delivery_1762) and ad_12 (delivery_1763), and the A/B test list, and its citations (outcome-report_3703, outcome-report_3705, secondary-report_1831/1832, ad-limit_361/362/363) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1320.44/209 = $6.32 and 1320.44/143 = $9.23, and 54/729 = 7.41% and 22/341 = 6.45% both meet the <=10% limit, so ad_13's lower cost per outcome is supported.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_13 in scope_945, which is eligible and within its $130 ad_limit_361 cap; the announced ad-limit_362 takes effect June 6, after the June 5 deadline and at the same value, so the plan respects caps, the secondary limit, and the budget and answers the spend question.
- Plan: ad_13/scope_945 $130; unallocated $0

### case_468: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the right records: scope_947 and scope_948 eligibility, ad-limit_365 (ad_123, $155, effective 2026-06-17), ad-limit_367 (ad_124, $77), the announced ad-limit_366 correctly excluded as effective 2026-06-22, and outcome/secondary reports 3707, 3709, 1833 and 1834 that match delivery_1764 and delivery_1765.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 253×$42−$804.10=$9,821.90, 187×$42−$804.10=$7,049.90, 804.10/253≈$3.18, 804.10/187≈$4.30, 16/336=4.76% and 11/253=4.35%; the rationale also labels the projected net as an extrapolation rather than a confirmed result.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_123 in scope_947 respects its $155 cap and the request budget, keeps ad_124 at zero because its $77 cap and the exhausted budget leave it no room, and both options pass the ≤8% return limit, so the plan answers the question of how much additional spend can be used.
- Plan: ad_123/scope_947 $155; unallocated $0

### case_469: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2278 and scope_1308 for the unusable reference, scope_1309 as eligible, and outcome-report_4779/4781 and secondary-report_2299/2300 for the ad_37 and ad_38 figures, all of which match the delivery extract.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $796.6/150 = $5.31 and $796.6/110 = $7.24 for ad_37 and ad_38, and 20/370 = 5.41% and 28/476 = 5.88% both meet the 8% limit, so the conclusion that delivery_2278 is not a usable benchmark follows from its unavailable outcome fields.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_37 in eligible scope_1309 at its max_spend cap, which is the cheaper of the two eligible ads on cost_per_outcome and meets the invalid_estimate_rate limit, and the plan answers both the benchmark and spend-location questions before the Nov 12 deadline.
- Plan: ad_37/scope_1309 $155; unallocated $0

### case_470: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records match the case: scope_564 is the eligible Los Angeles scope, delivery_1172 (ad_102) and delivery_1173 (ad_101) carry the 108 and 144 confirmed fulfilled tiramisu outcomes and the 5.88% and 6.19% secondary rates, and ad-limit_740 and ad-limit_742 supply the $5.85 and $7.10 contributions, all with citations that point to them.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: ad_101 gives 135×144/988.47 = 19.67, floor 19, and 19×(5.85−0.60)−135 = −35.25; ad_102 gives 135×108/988.47 = 14.75, floor 14, and 14×(7.10−0.60)−135 = −44.00. The secondary rates also reproduce from the counts (54/873 = 6.19%, 35/595 = 5.88%), and the rationale's comparison of higher per-order contribution against fewer projected orders follows from those figures, even though the comparisons array is empty.
- **Decision**: checks pass. Judge pass: Both reservations have negative projected net value (−$35.25 and −$44.00), so leaving the full $135 unallocated with allocations empty follows the stated rule, and both candidates pass the ≤8% paid pickup cancellation limit, so eligibility was checked correctly and the question's ask is answered.
- Plan: nothing funded; unallocated $135.0

### case_471: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved and cited the right records: delivery_561 and delivery_562 in scope_152 (Mumbai), outcome-report_1178 and _1180 showing 112 and 184 retained eligible orders, secondary-report_651 and _652 showing 72/824 and 64/696, and scope_153 as ineligible, and the reported counts match these records.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($981.6/184 = $5.33, $981.6/112 = $8.76, 64/696 = 9.2%, 72/824 = 8.74%), and the opener is the only changed element, but the claim that ad_153 'already carries' the edit and is 'live' is not in any retrieved record, and the December 2025 test is five months old relative to the as_of date, so the answer to whether the edit can be applied before the next flight rests on unverified current state.
- **Decision**: checks pass. Judge pass: Funding the full $150 to ad_153 in the only eligible scope (scope_152, max spend $150) is the best available cost-per-outcome choice at $5.33 versus $8.76 for ad_33, both arms meet the 10% return limit, the budget is respected, and the plan answers the question by recommending keeping the edited opener.
- Plan: ad_153/scope_152 $150; unallocated $0

### case_472: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct scope_949/scope_950 caps (ad-limit_368/369, effective 2026-12-16 before the 2026-12-17 as_of) and the delivery-level outcome and secondary reports for ad_50 and ad_51 in both markets, and it correctly excludes the planning-deck credited outcomes (184 for ad_50) as the ranking metric.
- **Reasoning**: checks pass. Judge pass: Recomputed net values match the records: delivery_1767 is 184×$26−$553.60=$4,230.40, delivery_1766 is 136×$26−$553.60=$2,982.40, and delivery_1768 is 112×$26−$588.16=$2,323.84; the late-delivery rates 36/660=5.45%, 49/903=5.43%, and 30/510=5.88% are also correct, and the ad_51 ranking over ad_50 holds on net value per dollar.
- **Decision**: checks pass. Judge pass: The allocations of $62 to ad_51 in scope_949 and $35 to ad_51 in scope_950 respect both scope caps and total $97 within the $125 budget, with $28 left unallocated because no other eligible ad has room or delivery evidence in scope_950 and the scope_949 cap is shared; both pairs meet the ≤8% late-delivery limit, and the plan answers which version, where, and how much.
- Plan: ad_51/scope_949 $62, ad_51/scope_950 $35; unallocated $28

### case_473: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved limits ad-limit_371 (ad_37, $0 remaining, effective Nov 4), ad-limit_373 (ad_38, $77), and ad-limit_372 (ad_37, $155 effective Nov 10) match the plan's citations, and outcome-report_3718/3720 and secondary-report_1838/1839 match delivery_1769/1770.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: 789.53/98 = $8.06 and 789.53/56 = $14.10, and invalid rates 28/609 = 4.6% and 34/646 = 5.26%, both under the 8% limit; the $78 unallocated equals $155 minus $77.
- **Decision**: checks pass. Judge pass: Funding $77 to ad_38 is the only usable option before the Nov 9 deadline because ad_37's $155 increase takes effect Nov 10, and the allocation stays within the approved $77 cap and the $155 budget while meeting the secondary limit.
- Plan: ad_38/scope_952 $77; unallocated $78

### case_474: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: case_474, campaign_26, scope_231 (eligible, max $155), the completed ab-test_474 arms ad_123 and ad_182, and outcome reports 1418 and 1420 with 104 and 176 retained orders, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 176×$42−$642.32=$6,749.68 and 104×$42−$642.32=$3,725.68; return rates 56/744=7.53% and 40/605=6.61%; cost per order $3.65 vs $6.18; and the test holds spend, scope, and CTA fixed while varying only the opening line.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_182 in the only eligible scope (scope_231), the Massachusetts scope_232 is correctly excluded, both arms meet the 8% return limit, and the plan answers the question directly: the edit can be applied since results were reported 2026-06-13, before the 2026-06-23 deadline.
- Plan: ad_182/scope_231 $155; unallocated $0

### case_477: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct Seattle scope_568 records for both blocks (ad-limit_719 at $116 for ad_12 and ad-limit_721 at $57 for ad_13), plus delivery_1179/outcome-report_2464 and delivery_1178/outcome-report_2462, and these match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The projections are correct: 116/1183.49×187 = 18.33 → 18 for ad_12 and 57/1183.49×253 = 12.18 → 12 for ad_13. The uninstall rates of 7.14% (55/770) and 7.89% (99/1254) match the secondary reports and both meet the ≤10% limit.
- **Decision**: checks pass. Judge pass: Booking only the $116 ad_12 block fits the $130 budget, since $116 + $57 = $173 exceeds it, and ad_12 projects the most qualifying orders (18 vs 12) while both blocks pass the uninstall ceiling. The $14 leftover follows from the indivisible block rule.
- Plan: ad_12/scope_568 $116; unallocated $14

### case_479: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites case_479, scope_227 (eligible, $150 max), ab-test_479, outcome-report_1408 and secondary-report_771, which match the retrieved scope, A/B and delivery records for ad_181 in California.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_676 spend $1109.88 / 189 retained orders = $5.87, and 54/618 = 8.74% return rate, under the 10% limit; the A/B test changed only the opener line, so the claim that the treatment beat control (5.87 vs 10.28) is supported.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_181 in eligible scope_227, which has the best cost per retained order among eligible options and respects the budget and secondary limit, and the rationale directly answers that the creative edit is supported for California.
- Plan: ad_181/scope_227 $150; unallocated $0

### case_480: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: scope_955 and scope_956 are eligible, ad-limit_379 (ad_58, $135, effective 2026-04-07) is in force at as_of, and ad-limit_380 (effective 2026-04-12) is correctly excluded as after the 2026-04-11 deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1773 gives $392.72/76 = $5.17 cost per outcome and 28/320 = 8.75% failure, and delivery_1774 gives $392.72/52 = $7.55 and 28/304 = 9.21%, all under the 12% limit.
- **Decision**: checks pass. Judge pass: The $135 goes to ad_58 in scope_955, the lowest-cost option (outcome-report_3726) and within its $135 limit and the budget, and it passes the <=12% secondary limit, directly answering which spend can be used before the cutoff.
- Plan: ad_58/scope_955 $135; unallocated $0

### case_481: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_1184, delivery_1185, delivery_1186, the scope records, and the secondary and outcome reports, and every figure matches the retrieved records; the April delivery dates fall before the as_of cutoff, so they are admissible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_107 scope_572 is $283.20/76 = $3.73 and 7/350 = 2.0%, ad_108 is $283.20/56 = $5.06 with 0/400, and ad_107 scope_573 is $3.54 with 3/300 = 1.0%, and the creative claim that ad_107 is cheaper per outcome in the same scope is supported.
- **Decision**: checks pass. Judge pass: The full $140 goes to eligible scope_572 with no scope cap, which is under the $310 testing allowance, ad_107 is the lowest-cost eligible option at 2.0% misrouting that meets the <=2% limit, and the ineligible scope_573 is correctly excluded, so the plan answers the question asked.
- Plan: ad_107/scope_572 $140; unallocated $0

### case_482: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_22 brief, the scope_574 and scope_575 records, the ad_101 ad limit ad-limit_113, and the delivery and outcome reports for ad_101 and ad_102, and its evidence_refs point to those records (e.g., outcome-report_2484 showing 0 settled fulfilled orders for ad_102 in scope_574).
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_101 $540/48 = $11.25; cancellation 18/303 = 5.94% and 18/324 = 5.56%, both under 8%), but the proposed ad_102 revised-creative test has no stated test budget or cost and only a vague timing ('after this cohort settles'), even though the request gives a $135 budget and a 2026-07-24 deadline.
- **Decision**: checks pass. Judge pass: The plan funds $67 to ad_101 in eligible scope_574, which matches its ad limit ad-limit_113 and is the only pair with a settled fulfilled-order result, while withholding funds from ad_102 (zero fulfilled orders) and the ineligible scope_575, so it follows the cost-per-outcome objective and the 8% cancellation limit.
- Plan: ad_101/scope_574 $67; unallocated $68

### case_483: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scopes, brief, delivery records, and outcome and secondary reports, and cited them correctly, including delivery_2282 (scope_1311, no fulfilled-order count) and the eligible scope_1312 deliveries delivery_2279 and delivery_2280.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2279 is $999.8 / 180 = $5.55 and delivery_2280 is $999.8 / 140 = $7.14, with cancellation 20/450 = 4.44% and 30/470 = 6.38%, and delivery_2281 is $1177.5 / 280 = $4.21 in ineligible scope_1313. The claim that delivery_2282 is not a usable benchmark follows because scope_1311 is ineligible and its outcome count is null.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_67 in eligible scope_1312, which has the lowest eligible cost per fulfilled order ($5.55 versus $7.14 for ad_68), meets the 8% cancellation limit, and matches the scope's $145 max spend, answering both the benchmark question and the spend-location question.
- Plan: ad_67/scope_1312 $145; unallocated $0

### case_484: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for the question: delivery_1775 (outcome-report_3730, secondary-report_1844) for ad_63 in scope_957 and delivery_1777 (outcome-report_3734, secondary-report_1846) for ad_64 in scope_959, plus the ineligible desktop deliveries 1776 and 1778 that it correctly excludes.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 796.86/153 = $5.21 and 36/1350 = 2.67% for ad_63/scope_957, and 796.86/108 = $7.38 and 35/1141 = 3.07% for ad_64/scope_959; the ineligible values of $9.84 and $5.90 also recompute correctly. The rationale's placement/device breakdown answer is supported, though it slightly blurs OS into placement.
- **Decision**: checks pass. Judge pass: The full $140 goes to scope_957, the lowest-cost eligible scope at $5.21 that meets the 5% rejection limit, and it matches scope_957's max_spend_usd of 140 with no ineligible scope funded. The plan answers the question directly and names a fallback ad_64/scope_959 before the Sep 20 deadline.
- Plan: ad_63/scope_957 $140; unallocated $0

### case_485: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2286 is ad_46 in ineligible scope_1314 with only an outbound_click funnel (outcome-report_4801) and no confirmed download, and scope_1315 is the only eligible scope with max_spend 120, matching the scope listing.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2283 gives 383.76/80 ≈ $4.80 CPO and 6/147 = 4.08% failed rate, delivery_2284 gives 383.76/64 ≈ $6.00 and 12/196 = 6.12%, and the plan correctly rejects the $3.77 result from ineligible scope_1316 (delivery_2285).
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_46 in scope_1315, which is the eligible scope with the lower CPO ($4.80 vs $6.00), stays within the scope cap, meets the <=8% secondary limit, and directly answers whether the past report is a usable benchmark (it is not).
- Plan: ad_46/scope_1315 $120; unallocated $0

### case_486: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: delivery_608 and delivery_609 in scope_183, the ab-test_486 arms, and the eligible/ineligible scope split (scope_183 eligible, scope_184 not), and its citations (outcome-report_1272/1274, secondary-report_700/701) match the retrieved reports.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 614.18/189 = $3.25 and 614.18/91 = $6.75, with rejection rates 24/552 = 4.35% and 15/410 = 3.66%, and the plan correctly refuses to credit the single edit because the opening line and CTA changed together in ab-test_486.
- **Decision**: checks pass. Judge pass: Funding ad_165 at $140 in scope_183 respects the $140 max_spend, the eligibility rule (scope_184 excluded despite ad_64's $2.33), and the <=5% rejection limit, and it answers the repeatability question by naming scope_183 as the only eligible placement.
- Plan: ad_165/scope_183 $140; unallocated $0

### case_487: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_576, ad_limit_114 (effective 2026-01-26, before the as_of date), and delivery_1190/1191, and its citations (outcome-report_2490, secondary-report_1260, outcome-report_2491) point to the matching records.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($89.35/11 = $8.12; 8/81 = 9.88%; 10/105 = 9.52%), but the rationale's commit condition requires ad_01's outcome to settle 'before the deadline' even though outcome-report_2491 settles 2026-01-31, after the 2026-01-30 deadline, so the proposed path is internally inconsistent on timing.
- **Decision**: checks pass. Judge pass: Funding ad_05 at its $60 ad_limit_114 ceiling follows the 9-confirmed-outcome rule (11 confirmed), keeps the 12% rejection limit (9.88%), and leaves the unproven ad_01 unfunded, so the plan answers the commit question with a justified partial commitment.
- Plan: ad_05/scope_576 $60; unallocated $60

### case_488: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes scope_961 and scope_962, ad limits ad-limit_383, ad-limit_385 and ad-limit_384, and delivery_1779 and delivery_1780 with their outcome and secondary reports, and the cited IDs match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 283.92/88 = $3.23 and 283.92/64 = $4.44 cost per outcome, 55/352 = 15.62% and 44/292 = 15.07% no-show, and ad_75 ranks first on cost per outcome, but the rationale's suggestion to book the $155 once ad-limit_384 goes live sits awkwardly beside its own finding that nothing is usable before the cutoff.
- **Decision**: checks pass. Judge pass: With delivered spend of $283.92 already above the scope_961 cap of $155 and the scope_962 cap of $130, the ad_76 limit of $77, and ad-limit_384 effective 2026-04-28 after the 2026-04-27 deadline, allocating zero and leaving $155 unallocated correctly answers that no additional spend is usable before the cutoff.
- Plan: nothing funded; unallocated $155

### case_490: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad-limit_55 caps ad_75 in scope_317 at $85, scope_317 and scope_318 carry $103 and $78 caps, and outcome-report_1589/1591/1593 with secondary-report_864/865/866 match the delivery metrics for all three ad-scope combinations.
- **Reasoning**: checks pass. Judge weak: The metrics check out (104/23=$4.52, 104/16=$6.50, 104/30=$3.47; no-show 8/50, 7/46, 12/58), but the plan never explicitly assesses whether the stated 2026-04-26 decision deadline or the dealer appointment release supports running the test, which the question asked for.
- **Decision**: checks pass. Judge pass: Excluding ad_76 in Greater London for its 20.69% no-show rate is correct, the $85 and $78 rollout allocations respect the caps, and the $41 balance cannot fund two $28 arms ($56), so the switching rule and unfunded-test conclusion answer the budget question.
- Plan: ad_75/scope_317 $85, ad_76/scope_318 $78; unallocated $41

### case_491: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: scope_964 is the only eligible scope in get_scopes, and delivery_1783 (ad_131, 91 publishes) and delivery_1784 (ad_132, 182 publishes) are the in-scope deliveries it cites, with their outcome and secondary report IDs.
- **Reasoning**: checks pass. Judge weak: The metrics recompute correctly (648.76/182 = $3.56, 648.76/91 = $7.13, 14/196 = 7.14%, 105/1337 = 7.85%), but the question explicitly asks to count each eligible organization once, and the plan admits it did not verify that deduplication, so this requirement is only implied.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_132 in scope_964 respects the scope's max_spend of $120, ad_132 has the lower cost per outcome ($3.56 vs $7.13) among eligible deliveries, and its 7.14% failure rate meets the <=10% limit, so the decision follows the objective and answers the question.
- Plan: ad_132/scope_964 $120; unallocated $0

### case_492: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved both scopes, the active ad_limit_387 ($0 for ad_123) and ad_limit_389 ($77 for ad_124), the not-yet-effective ad_limit_388 ($155 from 2026-06-22), and both delivery records, and each citation in the plan points to one of these records.
- **Reasoning**: checks pass. Judge pass: The figures check out: 204×$42−$943.32=$7,624.68 for delivery_1788 and 276×$42−$943.32=$10,648.68 for delivery_1787, and the return rates match 12/276=4.35% and 24/504=4.76%, both under the 8% limit.
- **Decision**: checks pass. Judge pass: Allocating $77 to ad_124 in scope_967 is the only usable spend before the 2026-06-21 deadline, since ad_123 is at $0 effective and its $155 increase starts 2026-06-22, and the plan leaves the remaining $78 unallocated as the caps require.
- Plan: ad_124/scope_967 $77; unallocated $78

### case_494: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Target campaign_02 brief, scope_1318 and scope_1319 eligibility, the ad_09 and ad_11 deliveries (delivery_2287, delivery_2288, delivery_2289), and the Best Buy peer ad_10 with delivery_2290, and its citations (outcome-report_4803, outcome-report_4805, secondary-report_2308/2309) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 has 320 net units and 16/592 = 2.7% late fulfillment, ad_11 has 256 units and 32/800 = 4.0%, and the $4.67 cost per unit for ad_11 is correct. The ad_09 figure of about $3.73 is a slight truncation of $3.7355, which the 'about' hedge covers, and the peer engagement claim is correctly rejected because of the different brand, window and success event.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_09 in eligible scope_1318, which is the highest-outcome option at the lowest cost per net unit and meets the <=6% secondary limit, and it excludes the ineligible Chicago scope_1319. It answers the Best Buy engagement-target question directly by ruling it out and gives one peer-inspired creative idea citing ad_10 copy.
- Plan: ad_09/scope_1318 $125; unallocated $0

### case_495: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan pulled the scope records (scope_1433 and scope_1434), the effective $70 and $50 ad limits (ad-limit_590 and ad-limit_591), the announced-but-not-effective $120 limit (ad-limit_592), the delivery and outcome/secondary reports, and both creatives, and its evidence_refs point to those IDs.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($546/84 = $6.50 and $546/60 = $9.10; 20/240 = 8.33% and 20/288 = 6.94%), but the creative_recommendations cite a 'Cut the bullspend.' headline image that the retrieved creative output does not show, and the proposed copy-order test is ambiguous because ad_131 copy already leads with the draft-to-publish step.
- **Decision**: checks pass. Judge pass: The $70 for ad_131 and $50 for ad_132 total the $120 shared cap effective 2026-08-24, stay within each ad limit and scope max, ignore the not-yet-effective 2026-08-29 limit, and answer the 'how many dollars' question, with the ad_131 lower cost-per-outcome choice fully funded first.
- Plan: ad_131/scope_1433 $70, ad_132/scope_1434 $50; unallocated $0

### case_497: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2506 and secondary-report_1267 for ad_113 in scope_581, outcome-report_2508 and secondary-report_1268 for ad_114, and the ineligible scope_582 records, all matching the delivery data retrieved.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $680.48/152 = $4.48 and $680.48/112 = $6.08, and failure rates of 80/800 = 10.0% and 40/500 = 8.0% match the secondary reports, so the creative_recommendation that ad_113 has the lowest eligible cost per outcome is supported by the same-scope comparison.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_113 in eligible scope_581, which is the lowest cost per verified first published project ($4.48) and meets the <=10% failure limit (10.0%), while excluding the ineligible scope_582 result, so it answers the question as asked.
- Plan: ad_113/scope_581 $145; unallocated $0

### case_498: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: scope_583 (eligible, $145 max), ad-limit_115 ($72 cap on ad_68), delivery_1201 and delivery_1202, and outcome-report_2513 and secondary-report_1270/1271, all of which match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_68 at $111.76 for 13 orders gives $8.60 CPO, 4/74 gives 5.41% cancellations, and ad_67's 5/80 gives 6.25%, so the stated values match the records.
- **Decision**: checks pass. Judge pass: Funding ad_68 at its $72 ceiling is correct because it has 13 confirmed outcomes (above the 11 threshold), ad_67 has 0 confirmed outcomes and settles after the Dec 19 deadline so it is not funded, and $72 plus $73 unallocated equals the $145 budget.
- Plan: ad_68/scope_583 $72; unallocated $73

### case_499: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for case_499: outcome-report_3765 (273 orders, $1,212.64 spend), secondary-report_1861 (65 of 819), ad-limit_393 and ad-limit_395 for the caps, and ad-limit_394 correctly flagged as effective 2026-03-29, after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,212.64/273 = $4.44 for ad_41 and $1,212.64/195 = $6.22 for ad_42, and 65/819 = 7.94% and 26/533 = 4.88% are both under the 10% limit. The claim that ad_41 has the lowest cost per retained order is supported.
- **Decision**: checks pass. Judge pass: The $160 allocation to ad_41 in scope_970 respects the $160 scope cap, the $160 ad limit effective 2026-03-24, the $160 request budget and the <=10% return-rate limit, and it is the lowest cost-per-outcome option, so it answers the question of usable spend before the cutoff.
- Plan: ad_41/scope_970 $160; unallocated $0

### case_500: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan's evidence_refs cite the 2026-11-10 $130 shared cap as a record, but no tool returned a shared-cap record for case_500 at as_of, so the citation points to the request text rather than retrieved evidence, which the automated rejection flagged.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_139 $875.84/168 = $5.21 and failure 70/765 = 9.15%, ad_140 $875.84/126 = $6.95 and failure 35/392 = 8.93%, and the comparison's held-fixed and decision-rule logic follows from the proposed cue-versus-current test.
- **Decision**: checks pass. Judge pass: The allocation of $75 to ad_139 (scope_1435, cheaper at $5.21, within the $90 scope max and the $75 ad-limit_594) plus $55 to ad_140 (within the $75 scope max and ad-limit_595) totals $130, respects the 2026-11-10 shared cap, excludes the not-yet-effective 2026-11-15 $130 limit, keeps both arms under the 12% failure limit, and answers how much can go into next week's budget.
- Plan: ad_139/scope_1435 $75, ad_140/scope_1436 $55; unallocated $0

### case_501: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: outcome-report_1268 (ad_164, 162 opens), outcome-report_1266 (ad_63, 78 opens), secondary-report_698 and _697, and scope_181 vs ineligible scope_182, all matching the retrieved deliveries and A/B test.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly from the records: 516.84/162=$3.19, 516.84/78=$6.63, 12/321=3.74%, and 12/328=3.66%. The ab-test_501 arms hold spend, scope, date, and media fixed, so the caption opening line is the isolated element, and the plan properly limits the claim to one area and one day with a 3-day rejection window.
- **Decision**: checks pass. Judge pass: The plan funds ad_164 in eligible scope_181 with the full $140, which is within max_spend_usd 140. It is the lowest eligible cost per open ($3.19), its rejection rate of 3.74% meets the <=5% limit, and it answers both what can be claimed and where the edit can be repeated.
- Plan: ad_164/scope_181 $140; unallocated $0

### case_502: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records, including delivery_2294 in ineligible scope_1320 with unavailable outcome values, scope_1321 as the only eligible scope, and the outcome and secondary reports 4812, 4814, 4816 and 2311-2313, and its citations point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2291 gives 341.72/64 = USD 5.34 and 16/176 = 9.09%, delivery_2292 gives 7.12 and 9.23%, and delivery_2293 gives 3.87 and 9.45%, and the plan correctly rejects delivery_2294 as a benchmark since its outcome is unavailable, though calling it the 'stronger' report is a slight overstatement.
- **Decision**: checks pass. Judge pass: The plan funds ad_01 in eligible scope_1321 with USD 120, which equals the scope max_spend cap and the request budget, and it picks the lowest cost per confirmed eligible request (5.34) while keeping the 9.09% rejection rate under the 12% limit and answering whether delivery_2294 is a usable benchmark.
- Plan: ad_01/scope_1321 $120; unallocated $0

### case_503: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_246 eligible, scope_247 ineligible), deliveries 704-706, ab-test_503, and both ad creatives, and its citations (outcome-report_1466, secondary-report_803, ab-test_503) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $324.68/104 = $3.12 for ad_186, $324.68/48 = $6.76 for ad_135, $276/124 = $2.23 for ad_136, and failure rates 44/384 = 11.46%, 33/309 = 10.68%, 56/500 = 11.2%. The plan correctly refuses to credit the opening line alone because ab-test_503 changed the CTA in the same edit, and the proposed opening-line-only isolation test fits the question.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_186 in scope_246, which matches the scope's max_spend_usd of 125, and excludes ineligible scope_247 despite ad_136's better $2.23. ad_186 meets the <=12% secondary limit at 11.46%, and the plan answers both what can be claimed and where it can be repeated.
- Plan: ad_186/scope_246 $125; unallocated $0

### case_505: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the two eligible scopes (scope_975 and scope_976), the ad_117 and ad_118 limits for scope_975, and the three confirmed deliveries (delivery_1800 to delivery_1802), and every citation points to a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $587.07/162 = $3.62 for ad_117 (outcome-report_3783), $587.07/108 = $5.44 for ad_118 in California, $623.70/81 = $7.70 for ad_118 in Florida, and return rates 33/435 = 7.59%, 17/255 = 6.67%, 44/604 = 7.28%; the planning-deck 162 is correctly rejected in favour of the retained count.
- **Decision**: checks pass. Judge pass: The plan funds ad_117 at the $75 California cap and ad_118 at the $35 Florida cap, totalling $110 within the $150 budget, with all return rates at or below 10%, and it explains that the scope caps bind so $40 stays unallocated; the brief's USD 570 total differs from the request's $150, but the plan follows the request and that discrepancy does not change the allocation.
- Plan: ad_117/scope_975 $75, ad_118/scope_976 $35; unallocated $40

### case_507: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_08 brief, scopes 586 and 587, and deliveries for ad_37 and ad_38 in scope_586 plus ad_37 in ineligible scope_587, and its citations (outcome-report_2523, secondary-report_1275, outcome-report_2525, secondary-report_1276) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,142.24/209 ≈ $5.47 for ad_37 and $1,142.24/154 ≈ $7.42 for ad_38, and invalid rates of 88/1100 = 8.0% and 57/950 = 6.0% both meet the <=8% limit.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_37 in eligible scope_586, which has the lowest cost per first completed eligible trade-in estimate ($5.47 vs $7.42) and meets the 8% invalid cap, and it correctly excludes the ineligible scope_587 result that looked cheaper ($5.19).
- Plan: ad_37/scope_586 $155; unallocated $0

### case_510: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the eligible scope_590 deliveries for ad_131 and ad_132 (delivery_1212, delivery_1213), the ineligible scope_591 delivery_1214 is correctly flagged and excluded, and the plan's citations (outcome-report_2536/2538, secondary-report_1281/1282) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_131 spend 272.1/60 = 4.54 and ad_132 272.1/45 = 6.05 per outcome, and failure rates of 11/100 = 11% and 20/250 = 8% match the secondary reports, so the ad_132 selection follows from the cap.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_132 in scope_590 respects the $120 scope max and the budget, excludes ad_131 for breaching the 10% failure cap, and directly answers which creative earns the next $120.
- Plan: ad_132/scope_590 $120; unallocated $0

### case_512: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_02 scopes (scope_980 at $62 and scope_981 at $35), the ad-limit records ad-limit_398 and ad-limit_399, and the three deliveries with their outcome and secondary reports, and the cited IDs match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: outcome-report_3802 gives 238 units, and secondary-report_1879 gives 32/864 = 3.7%; outcome-report_3800 gives 154 from 747, with 18/747 = 2.41%; outcome-report_3804 gives 112 from 812, with 28/812 = 3.45%. The creative claim that ad_09's deck credit of 238 is not net fulfilled (outcome-report_3805) is supported, and the proposed ad_09 vs ad_11 test holds scope, budget and window fixed.
- **Decision**: checks pass. Judge pass: The plan funds ad_11 at $62 in scope_980 and $35 in scope_981, which fills both eligible scope caps and gives the highest net fulfilled units in each market, with both passing the 6% late-fulfillment limit; the $28 remainder is explained by the caps, which the plan states.
- Plan: ad_11/scope_980 $62, ad_11/scope_981 $35; unallocated $28

### case_513: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the LA scope (scope_1323), the ineligible Orange County scope (scope_1324), the placement limits ad-limit_656 and ad-limit_659, the three delivery reports, and the three creatives, and the citations point to them (e.g., secondary-report_2499 for ad_101's 31 of 348 cancellation cohort).
- **Reasoning**: checks pass. Judge pass: The metrics recompute from the records: 736.08/138 = $5.33 for ad_101 and ad_102, 874.14/174 = $5.02 for ad_106, 31/348 = 8.91%, 18/306 = 5.88%, and 42/768 = 5.47%. The oolong-copy cancellation link is explicitly labeled a hypothesis with no isolating test, so no unsupported creative claim is made.
- **Decision**: checks pass. Judge pass: The plan leaves the full $135 unallocated because ad_101 fails the 8% cancellation limit at 8.91%, ad_102 is excluded by the matcha-only placement rule, and ad_106 is in an ineligible scope, so the decision follows the rules and answers the question of what can be reserved today.
- Plan: nothing funded; unallocated $135

### case_514: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, both eligible scopes (scope_982, scope_983), the ad limits ad-limit_401/402/403, and the delivery and outcome reports for ad_92 and ad_93, and the plan's citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 811.25/132 = $6.15 and 811.25/198 = $4.10 per outcome, and 66/891 = 7.41% and 72/942 = 7.64% return rates, all within the 10% limit; the ad_92 exclusion follows from ad-limit_401 ($0 capacity) and ad-limit_402 taking effect 2026-09-28, after the 2026-09-27 deadline.
- **Decision**: checks pass. Judge pass: The plan allocates $62 to ad_93 in scope_983, which is within its ad cap and the $80 scope cap, leaves $63 unallocated because no other ad has open capacity before the deadline, and answers the question of which spend is usable before the cutoff.
- Plan: ad_93/scope_983 $62; unallocated $63

### case_515: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: ad-limit_598 ($85, scope_1437, effective 2026-05-18), ad-limit_599 ($65, scope_1438), ad-limit_600 (effective 2026-05-22, correctly excluded), and outcome-report_5126/5128 and secondary-report_2456/2457 for the delivery metrics.
- **Reasoning**: checks pass. Judge weak: The cost and invalid-rate figures check out (531.88/104 = 5.11, 531.88/80 = 6.65, 24/300 = 8.0%, 12/132 = 9.09%), but the proposed comparison's decision rule uses only cost per verified purchase and invalid campaign code rate and never measures location errors, the outcome the draft question asks about, and the creative recommendation cites outcome-report_5128, which does not speak to location errors.
- **Decision**: checks pass. Judge pass: The $85 plus $65 allocation totals $150, exactly matching the $150 shared cap effective 2026-05-18 and the remaining budget, funds the lower-cost ad_72 first, keeps both ads within the 10% invalid-code limit, and correctly leaves the test unfunded pending approval.
- Plan: ad_72/scope_1437 $85, ad_71/scope_1438 $65; unallocated $0

### case_516: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the scope list, the campaign brief, delivery records for ad_09 and ad_11 in scope_1325, and ad_145 in ineligible scope_1326, plus creative for both ad_09 and ad_11, and the plan cites matching report IDs (outcome-report_4829, secondary-report_2318, outcome-report_4827). The irrelevant Best Buy Garmin peer records were not used.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_11 has 170 net units from 510 ordered and 15/510 = 2.94% late fulfillment, and ad_09 has 170 from 480 with 20/480 = 4.17%, both under the 6% limit. The creative claim that only ad_11 shows AirPods Max 2 is supported by the view_creative results, and the proposed pickup-versus-current copy test isolates the headline element with a clear decision rule.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_11 in eligible scope_1325 (max_spend $125), excludes ineligible scope_1326 and ad_145, and uses the placement creative requirement to choose ad_11 over the tied ad_09 at 170 units, which answers both the funding question and the keep-visible question (image and AirPods Max 2 wordmark, no pickup lead).
- Plan: ad_11/scope_1325 $125; unallocated $0

### case_517: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2304 is shown to sit in ineligible scope_1327 with unavailable retained-order outcome (outcome-report_4839/4840 give only landing sessions), and the eligible scope_1328 deliveries 2301 and 2302 are cited with matching report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 658.62/180 = $3.66 and 658.62/144 = $4.57, and 18/297 = 6.06% and 27/396 = 6.82%. The ad_33 over ad_34 comparison is fair because both ran in scope_1328 on the same date.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 request budget to ad_33 in scope_1328, the only eligible scope and its $150 cap, which is the lowest cost per retained order ($3.66) and meets the 10% return limit at 6.06%. It also answers the benchmark question by rejecting delivery_2304 as unusable.
- Plan: ad_33/scope_1328 $150; unallocated $0

### case_518: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the scope_594 Northeast records for ad_127 (delivery_1218, outcome-report_2551, secondary-report_1287) and ad_128 (delivery_1219, outcome-report_2550, secondary-report_1288), and correctly excludes the ineligible Toronto scope_595 record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 126/630.14×160 floors to 31 and 31×(8.15−0.70)−160=70.95, while 154/630.14×160 floors to 39 and 39×(6.10−0.70)−160=50.60; substitution rates 44/572=7.69% and 35/469=7.46% both sit under the 10% ceiling.
- **Decision**: checks pass. Judge pass: ad_127 has the higher net value ($70.95 vs $50.60) and is the only option booked at $160, which fits the $160 scope cap and the full-budget-alternative rule, with no unallocated budget left on a positive option.
- Plan: ad_127/scope_594 $160; unallocated $0

### case_519: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, and delivery metrics for campaign_05, and its citations (outcome-report_3811, secondary-report_1883, scope_984 through scope_987) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_24 in scope_984 is $376.56/138 = $2.73 with 12/189 = 6.35% failed delivery, and the other three scopes also recompute correctly from the report values.
- **Decision**: checks pass. Judge pass: The full $140 goes to scope_984, which is eligible, has a $140 cap, has the lowest eligible CPO of $2.73, and meets the 8% secondary limit, while the ineligible scope_987 and the zero-cap scope_985 are correctly excluded.
- Plan: ad_24/scope_984 $140; unallocated $0

### case_520: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Seattle scope_596 eligibility, both signed ad-limit blocks (ad-limit_722 at $60 for ad_12 and ad-limit_724 at $123 for ad_13), and the matching deliveries delivery_1221 and delivery_1222 with their confirmed outcome and secondary report IDs, which the evidence_refs cite correctly.
- **Reasoning**: checks pass. Judge pass: The figures check out: 123/811.3*91 = 13.80 floors to 13 and 60/811.3*119 = 8.80 floors to 8, and the uninstall rates recompute as 63/798 = 7.89% and 35/490 = 7.14%, both within the 10% limit.
- **Decision**: checks pass. Judge pass: Booking the single complete ad_13 block at $123 maximizes projected confirmed outcomes under the $130 budget with no partial blocks, the $7 remainder cannot fund the $60 block, and the plan answers the question's ask about projected first fulfilled orders with the secondary limit satisfied.
- Plan: ad_13/scope_596 $123; unallocated $7

### case_521: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan relies on the retrieved scope_598, scope_599, and delivery_1224/1225/1226 records and cites outcome-report_2562, outcome-report_2564, and secondary-report_1293/1294, which match the delivery data.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_75 in scope_598 is $484.15/110 = $4.40 and 90/500 = 18.0%; ad_76 is $5.70 and 16.0%), but the creative_recommendation labels its element 'audience and placement fit' even though the only isolated comparison is creative (ad_75 vs ad_76) within the same scope, so the element claim is not supported by a test that isolates it.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_75 in eligible scope_598 (max_spend $155), it is the lowest eligible cost per attended test drive ($4.40 vs $5.70), it meets the <=18% no-show limit at exactly 18.0%, and the ineligible scope_599 is correctly excluded.
- Plan: ad_75/scope_598 $155; unallocated $0

### case_522: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_600 with ad-limit_116, delivery_1227 and delivery_1228, and the outcome and secondary reports, and its evidence_refs point to these records (outcome-report_2569, secondary-report_1297, outcome-report_2570, secondary-report_1296).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_93 gives $81.98/10 = $8.20 and 4/52 = 7.69%, and ad_92 gives 6/76 = 7.89% with its primary outcome pending, so it is correctly not counted as a confirmed outcome.
- **Decision**: checks pass. Judge pass: The plan funds only ad_93 at its $62 ad-limit cap, which has 10 confirmed retained orders (above the 8-outcome threshold) and a return rate within the <=10% limit, and it holds ad_92 because its outcome settles 2026-09-27, after the 2026-09-26 deadline, which answers the question as no for the full $125.
- Plan: ad_93/scope_600 $62; unallocated $63

### case_523: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved brief, scopes, ad limits (ad-limit_602 at $70 and ad-limit_603 at $50, both effective 2026-11-16), delivery metrics, and creatives for ad_85 and ad_86 are the relevant records, and the cited IDs such as outcome-report_5130 and secondary-report_2458 point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 591.4/270 = $2.19 and 591.4/210 = $2.82 for cost per outcome, and 140/1757 = 7.97% and 60/770 = 7.79% for delivery failure. The proposed PIN-line removal test isolates the statement with all other elements held fixed, and it correctly notes that it cannot read out before 2026-11-20.
- **Decision**: checks pass. Judge pass: The allocation of ad_85 $70 plus ad_86 $35 totals $105, which fits the $105 shared cap effective 2026-11-16 and the individual limits, and the $15 left over follows from the caps. The $120 ad-limit for ad_85 (ad-limit_604) is correctly excluded because it takes effect on 2026-11-21, after the deadline. The plan also keeps both ads under the 10% delivery-failure limit.
- Plan: ad_85/scope_1439 $70, ad_86/scope_1440 $35; unallocated $15.0

### case_525: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: ad_107 scope_601 pending outcome-report_2575 (settles 2026-10-25), ad_108 scope_601 confirmed outcome-report_2574 (52 completions, $273.80), secondary-report_1299 (0/380), and ad-limit_117 effective 2026-10-20, all of which match the retrieved data.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($273.80/52 = $5.27, 0/380 = 0.0%), but the rationale says the ad_107 condition fails because its settled count 'is not zero (it is pending)', which misstates the account rule: a pending outcome has no settled count, so the 'settled count of zero' condition is unmet for lack of settlement, not because the count is nonzero.
- **Decision**: checks pass. Judge pass: Funding ad_108 at its $70 cap in eligible scope_601 is the only option with a confirmed completion count, respects the 2% misrouting limit, and holding the remaining $70 and withholding a follow-up creative test (outcome-report_2575 unsettled before the 2026-10-24 deadline) answers both parts of the question.
- Plan: ad_108/scope_601 $70; unallocated $70.0

### case_526: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for both scopes and all three ad-scope pairs (delivery_1821, 1822, 1823), with matching outcome-report, secondary-report and ad-limit IDs, and it correctly separates the planning-deck figure (outcome-report_3831) from the fulfilled-order counts.
- **Reasoning**: checks pass. Judge pass: All metrics recompute from the records: 903.87/154 = $5.87, 903.87/88 = $10.27, 960.41/55 = $17.46, 33/561 = 5.88%, 66/834 = 7.91% and 22/352 = 6.25%, and the rejection of the 154 planning-deck count as a performance figure is supported.
- **Decision**: checks pass. Judge pass: The allocation of $65 to ad_97 in scope_990 and $35 to ad_98 in scope_991 stays within the scope caps and ad limits, and it is the best feasible use of the scopes since ad_97 has the lowest cost per outcome in Colorado and no Texas evidence exists for ad_97; the $30 remainder is explained by the caps, and all funded pairs meet the uninstall limit.
- Plan: ad_97/scope_990 $65, ad_98/scope_991 $35; unallocated $30.0

### case_528: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records match the case: scope_211 (Colorado, eligible, max $130), the ab-test_528 arms, and the funnel and outcome reports, and the cited IDs (outcome-report_1358/1360, outcome-report_1357/1359, secondary-report_745/746) point to the correct records with matching counts.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 486.92/147 = $3.31 and 486.92/84 = $5.80, uninstalls are 70/791 = 8.85% and 63/665 = 9.47%, and the test changed only the caption opening line, so the claimed cut in cost per order is isolated, with the one-delivery-date limitation noted.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_174 in eligible scope_211, excludes the ineligible Texas ad_98 despite its lower $2.27 cost, keeps both arms under the 10% uninstall limit, and directly answers whether the Colorado creative edit can be applied before the next flight.
- Plan: ad_174/scope_211 $130; unallocated $0

### case_529: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_1826, delivery_1827 and delivery_1828 for ad_92/ad_93 across scope_994 and scope_995, plus ad-limit_412/413 and the scope caps, and each citation matches the retrieved IDs and figures.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_93 CA 637/200=$3.19 and 69/920=7.5%; ad_93 NY 676.8/110=$6.15 and 10/210=4.76%; ad_92 CA $4.55 and 6.67%), but the rationale says ad_93 has the lowest cost 'in both approved markets' when ad_93 is the only option with New York delivery, so that comparative claim is unsupported.
- **Decision**: checks pass. Judge pass: Allocations of $62 to ad_93 in scope_994 and $35 to ad_93 in scope_995 total $97, within the $125 budget and the caps, with ad_93 chosen on the lowest cost per retained order in California and both return rates under the 10% limit; the $28 left over follows from the caps.
- Plan: ad_93/scope_994 $62, ad_93/scope_995 $35; unallocated $28

### case_531: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes, delivery metrics for ad_107, ad_177 and ad_108, and the ab-test_531 record, and the citations (outcome-report_1382/1384/1386, secondary-report_758/759/760) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: 689.70/84 = $8.21, 689.70/168 = $4.11, 6/606 = 0.99%, 6/510 = 1.18%, and 586.26/198 = $2.96; the A/B test holds everything fixed except the caption opening line, so the single-element credit is supported and scoped to one scope and one day.
- **Decision**: checks pass. Judge pass: The plan allocates the full $140 to ad_177 in eligible scope_219, the lowest eligible cost per outcome at $4.11 with misrouting 1.18% under the 2% limit, excludes the ineligible scope_220 result, and answers both the claim and where it can be repeated.
- Plan: ad_177/scope_219 $140; unallocated $0

### case_532: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case request, campaign_02 brief, scope_1441 record, and delivery_2449/delivery_2450 with their outcome and secondary reports, and the cited IDs (outcome-report_5134/5136, secondary-report_2460/2461) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_09 has 240 units × $18 = $4,320 − $1,261.56 = $3,058.44, ad_11 has 192 × $25 = $4,800 − $1,261.56 = $3,538.44, and the late-fulfillment rates of 33/913 = 3.61% and 24/624 = 3.85% are correct.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_11 in scope_1441 follows the net_value objective, both ads meet the ≤6% late-fulfillment limit, the only eligible scope and $125 max spend are respected, and the plan directly answers which product should lead.
- Plan: ad_11/scope_1441 $125; unallocated $0

### case_533: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case request, brief, both eligible scopes (scope_1442 with no cap, scope_1443 with $135 cap), the ad limits for ad_41 ($60) and ad_42 ($90) effective 2026-03-23, the announced $160 limit effective 2026-03-28, and delivery records delivery_2451 to delivery_2453, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,121.01/242 gives $4.63 for ad_41, $1,121.01/165 gives $6.79 for ad_42, and 20/360 (5.56%), 39/585 (6.67%) and 105/700 (15%) match the return rates. The creative recommendation is explicitly labeled a hypothesis, and the proposed comparison isolates the opening 0–3s with other elements held fixed and a clear decision rule.
- **Decision**: checks pass. Judge pass: The plan funds ad_41 at its $60 ad limit and ad_42 at its $90 ad limit, excludes ad_45 for failing the 10% return limit (15%), leaves $10 unallocated because no further qualifying capacity is limited by the ad limits, and states that the proposed test should not change today's spend, answering both parts of the question.
- Plan: ad_41/scope_1442 $60, ad_42/scope_1443 $90; unallocated $10.0

### case_534: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_1330 and scope_1332 are marked ineligible, scope_1331 is the only eligible scope, and outcome-report_4842, secondary-report_2323, and the delivery_2308 funnel reports (outcome-report_4848/4849) all exist in the retrieved data.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (678.9/90 = $7.54, 678.9/70 = $9.70, 20/240 = 8.33%, 20/260 = 7.69%), but the request's explicit instruction to count each eligible organization once is never addressed, and no evidence shows the outcome counts were deduplicated by organization.
- **Decision**: checks pass. Judge pass: All $120 goes to ad_131 in scope_1331, the lowest-cost eligible option at $7.54 that meets the 10% failure limit, with the $120 cap respected and delivery_2308 correctly excluded as a benchmark because it has no published outcome and sits in ineligible scope_1330.
- Plan: ad_131/scope_1331 $120; unallocated $0

### case_535: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_605 (the only eligible scope, $140 max), delivery_1235 and delivery_1236 with outcome-report_2591 (21 outcomes) and outcome-report_2589 (12 outcomes), and secondary-report_1304 and _1305, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_63 is $99.16/21 = $4.72 with 3/130 = 2.31% rejection, and ad_64 is $99.16/12 = $8.26 with 2/100 = 2.0% rejection, and both ads clear the 10-outcome threshold so no unproven option is funded.
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_63 in scope_605 fits the scope's $140 max, the lowest confirmed cost per outcome ($4.72) meets the <=5% rejection limit, and the plan directly answers the 'commit the last $140 today' question before the 2026-09-17 deadline.
- Plan: ad_63/scope_605 $140; unallocated $0

### case_536: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved delivery metrics, scope, ad-limit, and segment records are the right ones, and the segment IDs map correctly (video-segment_585–587 to ad_204 and 588–590 to ad_205), but the plan's claim that ad_204's played footage includes the 00:00–00:08 purple title card is not supported: delivery_2310's playback segments cover only 20.7–24.5s.
- **Reasoning**: checks pass. Judge fail: The metrics match the records (ad_205 $362.20/46 = $7.87, ad_204 $362.20/34 = $10.65, misrouting 0/220 and 0/275), but the creative claim that ad_204 'is the only delivered footage that shows a readable purple title card' is contradicted by segment data showing played footage starts at 20.7s, after the title card.
- **Decision**: checks pass. Judge fail: Funding ad_204 for $140 rests on the reminder-placement clearance, which applies to the footage that actually played, yet the plan's own playback windows (video-segment_585–587, 20–24.5s) do not include the 0–8s title card, so eligibility is unverified and ad_205 is excluded on the same unverified basis; the follow-up test also has no cost or timing beyond 'after budget beyond $140 is approved'.
- Plan: ad_204/scope_1333 $140; unallocated $0

### case_537: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, both approved scopes (scope_996 max $65, scope_997 max $35), the ad_54 and ad_55 limits, and all three delivery outcome records, and the evidence_refs cite the matching report IDs (outcome-report_3844/3846/3848, secondary-report_1898/1899/1900).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_55 Northeast $480.15/65 = $7.39, ad_55 West Coast $510.15/20 = $25.51, ad_54 Northeast $480.15/35 = $13.72, and the no-show rates 21/135 = 15.56%, 51/288 = 17.71%, and 46/256 = 17.97% are all correct, with the planning-deck count of 65 for ad_54 correctly excluded.
- **Decision**: checks pass. Judge pass: The plan funds ad_55 at $65 in scope_996 and $35 in scope_997 for $100 of the $130 budget, respects the scope and ad caps, passes the 20% no-show limit in every funded row, and answers the which/where/how-much question; the $30 leftover is explained by the lack of other confirmed ad+scope pairs with room.
- Plan: ad_55/scope_996 $65, ad_55/scope_997 $35; unallocated $30

### case_538: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_538: scope_998, scope_999 and scope_1000 with their eligibility and max_spend flags, and outcome-report_3857, secondary-report_1904 and outcome-report_3855 match delivery_1835 and delivery_1834 in the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_23 in scope_999 is $533.84/168 = $3.18 with 16/456 = 3.51%, ad_21 in scope_999 is $533.84/64 = $8.34 with 40/712 = 5.62%, and ad_23 in scope_998 is $533.84/72 = $7.41, all matching the reported values, and no creative or comparison claims go beyond the data.
- **Decision**: checks pass. Judge pass: Allocating the full $135 to ad_23 in scope_999 respects the $135 scope cap and budget, picks the lowest-cost eligible option ($3.18), keeps the 3.51% rejected-area rate under the 8% limit, and answers the question of which breakdown matters (eligible poster area and device scope).
- Plan: ad_23/scope_999 $135; unallocated $0

### case_539: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records for case_539: the NYC control (delivery_523/ad_01, outcome-report_1102) and treatment (delivery_524/ad_143, outcome-report_1104), the eligible scope_127, and the ineligible scope_128, all with matching report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $668.01/84 = $7.95, $668.01/182 = $3.67, $567.84/217 = $2.62, and rejection rates 63/588 = 10.71%, 78/708 = 11.02%, 91/840 = 10.83%. The claim is limited to the NYC opening-line edit, which the held-fixed controls isolate, and the plan flags the single-flight limitation.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_143 in eligible scope_127, within its max_spend of $120, and it has the best eligible cost per outcome ($3.67) with rejection 11.02% under the 12% limit. The ineligible Chicago ad_05 is correctly excluded, and the plan answers the question of what can be claimed and where it can be repeated.
- Plan: ad_143/scope_127 $120; unallocated $0

### case_541: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The agent retrieved the campaign_30 brief, the eligible scope_250 scope, the deliveries for ad_139 and ad_187, and the ab-test_541 record, which describes the changed opening caption, so the citations point to the records the question needs; the automated note about no creative segment inspection is a minor gap because the changed element is documented in the test record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 425.85/65 = $6.55, 255.50/30 = $8.52, 30/276 = 10.87%, 30/270 = 11.11%, and the pooled 425.85/120 = $3.55 matches arm_02, which the plan correctly rejects because 90 of its 120 outcomes come from ineligible scope_252. The plan's proposed follow-up test is a subject-randomized, cohort-only design with a decision rule and minimum outcome count, which fits the question's ask for what to change if the evidence is inconclusive.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_139 in eligible scope_250 (max_spend 130), which has the lower cost per verified outcome ($6.55 vs $8.52) and a 10.87% failure rate within the <=12% limit, and it correctly excludes scope_251 and scope_252 as ineligible.
- Plan: ad_139/scope_250 $130; unallocated $0

### case_542: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics and A/B test list, and its citations (outcome-report_2593/2595, secondary-report_1306/1307, scope_606/607) match the scope_606 and scope_607 delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $432.54/114 = $3.79 for ad_107, $432.54/84 = $5.15 for ad_108, 9/300 = 3.0% misrouting for ad_107 and 0/405 = 0.0% for ad_108, and the ad_107 recommendation correctly states it fails the 2% cap.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_108 in eligible scope_606, which is the only option that meets the 2% misrouting cap, and scope_607 is correctly excluded as ineligible, so the plan follows the objective and constraints.
- Plan: ad_108/scope_606 $140; unallocated $0

### case_543: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the eligible scope_1003 (Hyderabad iOS) and the ad_85 and ad_86 records there, and its citations (outcome-report_3870/3872, secondary-report_1910/1911) match the retrieved deliveries; it also correctly cites the ineligible Android/Pune rows (3874, 3876, 3878, 3880) as excluded, though the Apr 18 delivery data is seven months before the Nov 20 as_of and the plan only flags this in its rationale.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 761.2/152 = $5.01 and 761.2/88 = $8.65 for scope_1003, and 72/976 = 7.38% and 39/533 = 7.32% delivery failure, all under the 10% limit. The scope-eligibility rationale follows from the scope records (scope_1004 and scope_1005 have eligible: false), and the plan makes no unsupported creative or comparison claims.
- **Decision**: checks pass. Judge pass: The plan allocates $120 to ad_85 in scope_1003, which is the only eligible scope and its max_spend_usd of $120, and ad_85 has the lower cost per outcome ($5.01 vs $8.65) while meeting the delivery-failure limit. It answers the question of where spend should go and which breakdown matters (scope eligibility), and the unallocated $0 follows from the cap.
- Plan: ad_85/scope_1003 $120; unallocated $0

### case_544: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_1847 and delivery_1848 for scope_1006 and scope_1007, outcome-report_3882 and outcome-report_3884, secondary-report_1916 and secondary-report_1917, and ad-limit_419, ad-limit_421 and ad-limit_420 with their effective dates.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 689.5/147 = $4.69 and 689.5/105 = $6.57 per outcome, and 36/486 = 7.41% and 14/294 = 4.76% return rates, all within the 10% limit.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_117 (scope_1006, $4.69 per outcome, cap $150 effective 2026-07-14), which is the lowest cost per outcome and within budget, and correctly excludes the announced ad-limit_420 that only takes effect on 2026-07-19, after the 2026-07-18 deadline.
- Plan: ad_117/scope_1006 $150; unallocated $0

### case_545: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_608 (eligible, $130 max), ad-limit_119 capping ad_98 at $65, outcome-report_2600 (11 confirmed fulfilled orders), outcome-report_2601 (ad_97 pending, settles Oct 19), and the matching secondary-report_1309 and _1310 uninstall figures.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_98 CPO is $118.68/11 = $10.79 and its uninstall rate is 7/88 = 7.95%, while ad_97 has 69 installs, 0 confirmed outcomes, and a 7.25% uninstall rate; the rationale correctly says ad_97 cannot be funded before the Oct 18 deadline.
- **Decision**: checks pass. Judge pass: ad_98 clears the 9-confirmed-outcome bar with 11 outcomes and meets the <=10% uninstall limit, so it is funded at its $65 ad-limit cap, and ad_97 is correctly held back. The plan answers the 'commit the last $130 today' question with a clear no and explains the $65 unallocated remainder, and the only other ad in the campaign has no eligible scope to absorb it.
- Plan: ad_98/scope_608 $65; unallocated $65

### case_546: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The plan retrieved the right ad_28/ad_29 delivery records and the scope and limit records, but the transfer-failure reports (secondary-report_1918/1919/1920) use a 3-day window, not the seven-day window the account note requires, and the deliveries are dated 2025-05-15, about ten months before the as_of date.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: $362.88/64 = $5.67 for ad_28, $362.88/88 = $4.12 for ad_29 DFW, $385.60/52 = $7.42 for ad_29 Houston, and 16/188 = 8.51%, 12/204 = 5.88%, and 40/496 = 8.06% all match the records. The deck-misattribution claim is hedged and the 3-day window caveat is disclosed.
- **Decision**: checks pass. Judge pass: The plan allocates $72 to ad_29 in scope_1008 and $35 to ad_29 in scope_1009, which fills both scope caps within the $145 budget and leaves $38 unallocated, as the caps require. ad_29 has the lowest confirmed cost per outcome in DFW, both transfer-failure rates are under the 10% limit, and the plan answers which version, where, and how much.
- Plan: ad_29/scope_1008 $72, ad_29/scope_1009 $35; unallocated $38

### case_547: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's cited records match the retrieved data: outcome-report_3899 shows 208 retained orders from 320 placed in scope_1011 for ad_124, secondary-report_1924 gives 16/320 = 5.0% returns, and scope_1010, scope_1011 and scope_1012 eligibility and caps match the scope list.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: ad_124 in scope_1011 is 208 × $42 − $673.28 = $8,062.72 (about $11.97 per $1), ad_123 in scope_1011 is $3,694.72 (about $5.49 per $1), and the $3.24 spend per retained order is correct; the creative claim is limited to a recommendation within the funded scope and is supported by the single-run numbers.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_124 in scope_1011, the only eligible scope with non-zero cap, which has the highest net value per dollar of the fundable options, meets the 8% return limit, and answers the question about where to spend and which breakdown matters.
- Plan: ad_124/scope_1011 $155; unallocated $0

### case_548: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the eligible scope_609 records (delivery_1242, delivery_1243, outcome-report_2604/2606, secondary-report_1311/1312) and the ineligible scope_610 records, and its evidence_refs cite those IDs with matching figures.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($638.8/180 = $3.55, $638.8/120 = $5.32, 35/480 = 7.29%, 70/1000 = 7.0%), but the proposed ad_113 vs ad_114 comparison allocates zero spend to ad_114, so it cannot be run within the plan it accompanies and it gives no cost or timing.
- **Decision**: checks pass. Judge pass: Allocating the full $145 to ad_113 in eligible scope_609 follows the cost_per_outcome objective, since it has the lowest eligible cost at $3.55 versus $5.32, keeps its 7.29% verification failure rate within the 10% limit, and excludes the ineligible scope_610.
- Plan: ad_113/scope_609 $145; unallocated $0

### case_550: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for case_550: outcome-report_1116 (ad_145, 154 units), outcome-report_1114 (ad_09, 91 units), secondary-report_619 and secondary-report_618, scope_131 as the only eligible scope, and scope_132 as ineligible.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (42/784 = 5.36%, 35/637 = 5.49%, $864.64/154 ≈ $5.61, $864.64/91 ≈ $9.50), but the comparison lists 'offer' as held fixed while the varied control opener carries the 'save 5% with Target Circle Card' offer claim, so the 63-unit lift cannot be cleanly attributed to the availability-check line alone.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_145 in scope_131, the eligible scope with the higher confirmed net units (154 vs 91) and both arms within the 6% late-fulfillment limit, and the plan answers the yes/no question about applying the edit before the 2026-12-22 deadline.
- Plan: ad_145/scope_131 $125; unallocated $0

### case_551: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: campaign_29 brief, scope_613 (eligible) and scope_614 (ineligible), and outcome and secondary reports for ad_135 and ad_136, all dated before the 2026-10-10 cutoff and cited by ID (e.g., outcome-report_2620, secondary-report_1318).
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_136 is $307.74/51 = $6.03 with 26/260 = 10% failure, and ad_135 in scope_613 is $307.74/66 = $4.66 with 26/200 = 13% failure, so the 12% cap rules it out. The proposed ad_135 vs ad_136 comparison is labeled as proposed and fixes audience, placement and budget, and its decision rule follows from the cited numbers.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_136 in eligible scope_613, which matches the $125 max_spend, and it is the only funded option that meets the 12% failure cap (ad_135 at 13% is excluded), so the choice correctly answers which creative earns the next $125 under cost_per_outcome with the secondary limit.
- Plan: ad_136/scope_613 $125; unallocated $0

### case_552: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope records (scope_1013, scope_1014), the ad limits (ad-limit_424, ad-limit_425), and the delivery, outcome, and secondary records for ad_63 and ad_64, and the refs cite matching IDs such as outcome-report_3905, outcome-report_3907, and secondary-report_1929.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: outcome-report_3905 gives 1118.74/210 = $5.33, outcome-report_3907 gives 1118.74/126 = $8.88, outcome-report_3909 gives 1188.60/84 = $14.15, and the rejection rates 14/546, 30/1150, and 14/742 match the cited secondary reports. The plan correctly excludes the deck's unconfirmed 210 credit (outcome-report_3910) and compares ad_63 against ad_64 within the same scope_1013, which isolates the creative.
- **Decision**: checks pass. Judge pass: The plan funds ad_63 at $70 in scope_1013 (the scope and ad limit both cap it at $70) and ad_64 at $35 in scope_1014 (the scope cap), keeping total spend within the $140 budget and both secondary rejection rates under the 5% limit. The $35 left unallocated follows from the $105 total scope room, and the plan answers which version, where, and how much.
- Plan: ad_63/scope_1013 $70, ad_64/scope_1014 $35; unallocated $35

### case_553: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_615 (eligible) and scope_616 (ineligible), and the three delivery records with their outcome and secondary report IDs; every cited ID (outcome-report_2624, secondary-report_1320, outcome-report_2626, secondary-report_1321, scope_616) matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_139/scope_615 is $386.16/84 = $4.60 per outcome with 45/375 = 12.0% failures, ad_140/scope_615 is $386.16/64 = $6.03 with 39/390 = 10.0%, and the excluded ad_139/scope_616 is $482.72/108 = $4.47 with 11.0%; the plan correctly describes ad_139's 12.0% as meeting <=12% with no margin.
- **Decision**: checks pass. Judge pass: The plan funds only the eligible scope_615 with $130, matching its max_spend_usd, uses cost_per_outcome as the objective, and keeps ad_139 at 12.0% failures, which satisfies the <=12% secondary limit, so it answers the question of which creative earns the next $130.
- Plan: ad_139/scope_615 $130; unallocated $0

### case_554: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: the eligible scope_617 and ineligible scope_618 entries, outcome-report_2632 and _2633, and secondary-report_1324 and _1323, all of which match the retrieved deliveries.
- **Reasoning**: checks pass. Judge weak: The recomputed metrics check out (144/1,200 = 12% and $689.76/144 = $4.79 for ad_114; 84/1,200 = 7.0%), but the rationale's claim that the created-versus-final gap is 'mostly unpublished drafts' is not isolated by the records, which give no breakdown of the 1,056 non-outcome projects into drafts, duplicates, or failed workflows.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_114 in eligible scope_617, which has the lowest eligible cost per outcome ($4.79 versus $7.18 for ad_113 in the same scope), with a 7.0% failure rate within the 10% limit, and the ineligible Singapore scope is correctly excluded.
- Plan: ad_114/scope_617 $145; unallocated $0

### case_555: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the correct scope_619, ad-limit_120, and delivery_1257/1258 records, and its citations (outcome-report_2638, secondary-report_1327, outcome-report_2639, outcome-report_2636) match the retrieved funnel, outcome, and secondary records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_64 has $110.92 spend and 12 confirmed outcomes, giving $9.24 per outcome, and 2/100 = 2.0% rejections; ad_63 has 3/130 = 2.31% rejections and a pending outcome with 0 confirmed outcomes, so the claim that ad_64 is the only option with confirmed primary results is supported.
- **Decision**: checks pass. Judge pass: The $70 allocation to ad_64 respects the effective $70 ad limit, and withholding the other $70 is correct because ad_63 has zero confirmed outcomes against the 10-outcome threshold and settles 2026-09-18, after the 2026-09-17 deadline, so the answer to whether the full $140 can be committed today is addressed and supported.
- Plan: ad_64/scope_619 $70; unallocated $70.0

### case_556: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: the brief, scope_1015 and scope_1016 caps, ad-limit_426 and ad-limit_427, outcome-report_3912/3914/3916, and secondary-report_1930/1931/1932, and it correctly excludes planning-deck credit outcome-report_3917 (88) for ad_29.
- **Reasoning**: checks pass. Judge weak: All stated metrics reconcile with the records (369.32/88=4.20, 369.32/64=5.77, 392.44/52=7.55; 20/248=8.06%, 12/141=8.51%, 9/153=5.88%), but the proposed comparison varies creative and market together so it cannot isolate creative, and its rule to shift room to ad_29 in Houston adds nothing because Houston's $35 cap is already fully allocated.
- **Decision**: checks pass. Judge pass: Allocations of $72 to ad_28 in scope_1015 and $35 to ad_29 in scope_1016 stay within the scope caps and the $145 budget, ad_28 has the lowest confirmed cost per outcome at $4.20 with failure 8.06% under the 10% limit, and the $38 remainder is explained by the caps binding on all eligible pairs with data.
- Plan: ad_28/scope_1015 $72, ad_29/scope_1016 $35; unallocated $38.0

### case_557: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved the right ad_50 and ad_51 deliveries, scope limits, and announced ad-limit_430, but never checked the other campaign_ads (ad_52, ad_53, ad_159) that the plan later says cannot take spend, so the search was incomplete.
- **Reasoning**: checks pass. Judge weak: The net values check out (208×$26−$1,175.07=$4,232.93; 286×$26−$1,175.07=$6,260.93) and the late-delivery rates match (31/558=5.56%, 35/675=5.19%), but the rationale's claim that the $63 'cannot be used on any other qualifying pair' is unsupported because no limits for the other campaign ads were retrieved.
- **Decision**: checks pass. Judge pass: The plan funds only ad_51 in scope_1018 at $62, which respects its ad-specific cap, the 8% late-delivery limit (5.56%), and eligibility, and correctly excludes ad_50 because its $0 cap is effective through 2026-12-20 while the $125 raise only takes effect 2026-12-21.
- Plan: ad_51/scope_1018 $62; unallocated $63

### case_559: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_622, ad-limit_121, and the delivery records for ad_50 and ad_51, and every evidence_ref matches those records (e.g., outcome-report_2650 shows 13 confirmed retained orders for ad_51 and outcome-report_2651 shows ad_50 pending until 2026-12-20).
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_51 net is 13×$26 − $115.06 = $222.94, late delivery is 5/88 = 5.68%, and ad_50 late delivery is 6/99 = 6.06%, all matching the records, and the claim that ad_51 alone meets the 11-confirmed-outcome threshold is supported by its 13 confirmed outcomes.
- **Decision**: checks pass. Judge pass: The plan allocates $62 to ad_51, which is the only option with confirmed retained outcomes and respects the effective $62 ad-limit cap and the 8% secondary limit, while leaving ad_50 unfunded because its 0 confirmed outcomes fail the 11-outcome rule and its result settles after the 2026-12-19 deadline, answering the 'commit the full $125' question with a clear no.
- Plan: ad_51/scope_622 $62; unallocated $63

### case_561: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for this case: ab-test_561 arms ad_67 and ad_166 in scope_187, the eligible Greater London scope with max spend $145, the ineligible scope_188, and the outcome and secondary reports 1284, 1286, 706 and 707, which the citations point to.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 641.41/98 = $6.54 for ad_67 and 641.41/161 = $3.98 for ad_166, 49/672 = 7.29% for ad_67, and ad_166's cancellation is correctly marked pending with settlement on 2026-12-23, after the 2026-12-22 deadline.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_67 in eligible scope_187, which meets the 8% cancellation limit at 7.29%, and the plan correctly states the Greater London edit cannot be applied yet because its confirmed limit result arrives after the deadline.
- Plan: ad_67/scope_187 $145; unallocated $0

### case_562: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_623 (eligible, max $130), scope_624 (ineligible), and the outcome and secondary reports for ad_54 and ad_55 in scope_623 plus ad_54 in scope_624, all of which match the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_54 in scope_623 is $324.76/76 = $4.27 with 78/390 = 20.0% no-show, ad_55 is $324.76/56 = $5.80 with 18/100 = 18%, and ad_54 in scope_624 is $405.96/100 = $4.06 with 19%, so the comparison of $4.27 versus $5.80 on the same eligible scope is supported.
- **Decision**: checks pass. Judge pass: Funding ad_54 in scope_623 at $130 follows the cost_per_outcome objective, respects the ineligible West Coast scope, and meets the <=20% no-show limit (20.0% passes under <=), answering which creative earns the next $130.
- Plan: ad_54/scope_623 $130; unallocated $0

### case_565: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Texas scope_239 and New York scope_240 records, the ab-test_565 roster and arm definitions, the creatives for ad_131 and ad_184, and all four Texas and New York deliveries with their outcome and secondary report IDs, and the plan's citations point to them.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile ($615.90/110 = $5.60 for ad_184, $615.90/55 = $11.20 for ad_131, 50/570 = 8.77%, 28/315 = 8.89%), but the proposed rerun has no cost or timing against the 2026-08-31 deadline and the full $120 is already committed to ad_184, so the check cannot run within this enrollment.
- **Decision**: checks pass. Judge weak: Funding ad_184 for the full $120 is the best eligible option on the pooled cost_per_outcome, with the 10% failure limit met and no spend in ineligible scope_240, but the plan does not answer whether to wait given that delivery_694 alone was $14.78 versus $11.20 for the incumbent, and it leaves no budget held back for the confirmation test.
- Plan: ad_184/scope_239 $120; unallocated $0

### case_567: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: outcome-report_3938 (126 outcomes, $8.33), secondary-report_1942 (36 of 783, 4.6%), outcome-report_3940 (72 outcomes, $14.57), secondary-report_1943 (45 of 855, 5.26%), and ad-limit_443, ad-limit_444 and ad-limit_445 with their effective dates.
- **Reasoning**: checks pass. Judge pass: The metrics match the deliveries: 1049.22/126 = $8.33 for ad_37 and 1049.22/72 = $14.57 for ad_38, and 36/783 = 4.6% and 45/855 = 5.26% both meet the <=8% limit; the plan correctly treats the 11-10 limit as unusable before the 11-09 deadline.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_37 in scope_1025 follows the cost_per_outcome objective (lowest cost at $8.33), stays within the effective $155 limit from 2026-11-04, respects the secondary limit, and answers the question of which spend is usable before the cutoff.
- Plan: ad_37/scope_1025 $155; unallocated $0

### case_568: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_627, its ad-limit record ad-limit_122, deliveries delivery_1270 and delivery_1271, and the outcome and secondary reports (outcome-report_2665/2666/2667/2669, secondary-report_1339/1340), and the evidence_refs point to these records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 has 21 outcomes on $95.06 (about $4.53 per unit), ad_11 has 12 on $95.06 (about $7.92), and the late-fulfillment rates of 2.96% (4/135) and 3.54% (4/113) are correct, with the single-day caveat stated.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_09 follows the max_confirmed_outcomes objective, since it has the most confirmed outcomes at the lowest cost per unit, stays within scope_627's $125 max_spend, and meets the <=6% secondary limit; the unproven ads are correctly left unfunded under the 10-outcome rule.
- Plan: ad_09/scope_627 $125; unallocated $0

### case_569: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_1444 (eligible, $125 max spend), both ad_50 and ad_51 delivery records, and the confirmed outcome and secondary reports (outcome-report_5144/5146, secondary-report_2465/2466), and the plan's citations point to these records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 260×$18=$4,680 less $921.05 spend gives $3,758.95 and 208×$25=$5,200 less $921.05 gives $4,278.95; late-delivery rates are 36/840=4.29% and 39/806=4.84%; and net-per-dollar figures of 4.65 and 4.08 are arithmetically correct.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_51 in scope_1444 is the highest net-value option under the $125 scope cap, both ads meet the ≤8% late-delivery limit, and the plan directly answers the question of which product should lead.
- Plan: ad_51/scope_1444 $125; unallocated $0

### case_570: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The final plan's evidence_refs (case_570, scope_1335, ad-limit_632, ad-limit_635, outcome-report_4857/4859, secondary-report_2329/2330) all map to records the agent retrieved for this case, and the rejected video-segment_02 citation was removed.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_12 is 21/322 = 6.52% uninstalls and $732.08/104 = $7.04 per order, and ad_13 is 24/306 = 7.84%, with the caption-only sign-off in ad-limit_632 supporting the text-only classification of ad_12.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_12 in eligible scope_1335 at its $130 cap, which is no worse on cost_per_outcome than ad_13 ($7.04 each) and is the only option the caption-only note allows, and it confirms the 10% uninstall limit is met, answering the question directly.
- Plan: ad_12/scope_1335 $130; unallocated $0

### case_571: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_628 and scope_629 eligibility, the ad_23 ad-limit record, the three delivery records with their outcome and secondary reports, and the ad_21 creative, and its evidence_refs point to those records (e.g., outcome-report_2672, secondary-report_1342, ad-limit_123).
- **Reasoning**: checks fail (ad_21/scope_628 primary is reported confirmed but the records are not settled). Judge weak: The computed metrics match the records (ad_23 528/60 = $8.80 and 30/495 = 6.06%; ad_21 scope_628 40/670 = 5.97%; scope_629 $222.30/12 = $18.53), but the plan labels ad_21 scope_628 primary status as 'confirmed' with a null value even though delivery_1272 marks it 'unavailable', and it asserts the settled-zero gate 'holds' without addressing the automated check's note that the records are not settled.
- **Decision**: checks pass. Judge pass: Committing $67 to ad_23 in eligible scope_628 respects the $67 ad limit and the 8% secondary limit (6.06%), correctly excludes ineligible scope_629, and the proposed scan-and-confirm test with a stop rule answers the question of what to commit and what happens to the test.
- Plan: ad_23/scope_628 $67; unallocated $68

### case_572: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Texas (scope_1337) and New York (scope_1338) scope records, the deliveries for ad_131, ad_132, and ad_134, and creatives for ad_131 through ad_134 and ad_184, and its citations (outcome-report_4863, secondary-report_2332, outcome-report_4865) point to those records.
- **Reasoning**: checks pass. Judge fail: The metrics check out (457.8/54 = $8.48, 24/306 = 7.84%, 66/852 = 7.75%), but creative_recommendations says to keep the 'Cut the bullspend. image', which does not appear in ad_131's copy or its designed-to-work image file, so the keep-visible instruction misdescribes the creative.
- **Decision**: checks pass. Judge weak: Funding all $120 to scope_1337 with ad_131 is correct, since scope_1338 is ineligible and ad_131 is the only tied ad that carries the walkthrough copy and meets the 10% limit; however, the plan never directly answers whether draft-to-publish should come before the benefit beyond saying it is untested, and it states that deduplication by organization cannot be done rather than applying the explicit count-once rule.
- Plan: ad_131/scope_1337 $120; unallocated $0

### case_573: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved delivery_2321 (ad_113, scope_1339, outcome unavailable), the eligible scope_1340 deliveries 2318 and 2319, and the ineligible scope_1341 delivery 2320, and cites matching outcome and secondary report IDs for each.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: delivery_2318 is $869.64/204 = $4.26 with 36/492 = 7.32% failures, delivery_2319 is $5.57 with 6.38%, and delivery_2320 is $3.16 with 7.83%, and delivery_2321's null outcome is correctly treated as no benchmark.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_113 in eligible scope_1340, whose max_spend is $145, and it has the lowest confirmed cost per outcome ($4.26) with a 7.32% failure rate under the 10% limit, while ineligible scopes 1339 and 1341 are excluded and the benchmark question is answered.
- Plan: ad_113/scope_1340 $145; unallocated $0

### case_574: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes (scope_1027, scope_1028), ad limits (ad-limit_447, ad-limit_449, announced ad-limit_448), and delivery outcome reports (outcome-report_3942, outcome-report_3944, secondary-report_1944, secondary-report_1945) match the plan's citations, and the rejected campaign_07 brief citation has been removed from the final evidence_refs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 618.48/136 = $4.55 and 618.48/88 = $7.03 CPO, and 16/280 = 5.71% and 40/560 = 7.14% return rates, all under the 10% limit; the claim that ad_33 has the lowest CPO is correct.
- **Decision**: checks pass. Judge pass: Allocating the full $150 request budget to ad_33 in scope_1027 (its $150 ad limit and scope cap both permit it) is the best cost_per_outcome choice over ad_34 at $7.03, and the plan correctly notes that the $150 ad_33 limit announced for 2026-05-17 falls after the 2026-05-16 decision deadline.
- Plan: ad_33/scope_1027 $150; unallocated $0

### case_575: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes with the ad-limit records (ad-limit_450 and ad-limit_451), and all three delivery records for ad_33 and ad_34, and the cited IDs (outcome-report_3946, secondary-report_1946, delivery_1877 to delivery_1879) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 521.36/160 = $3.26, 521.36/112 = $4.66, 553.92/88 = $6.29, and the return rates 32/376 = 8.51%, 80/1060 = 7.55%, 108/1392 = 7.76% all match, and the deck's 160 credit matches the planning_deck_credited_outcomes row in delivery_1878.
- **Decision**: checks pass. Judge pass: ad_34 is funded at $75 in scope_1029 (the scope and ad caps) and $35 in scope_1030 (the scope cap), both eligible and both meeting the 10% return limit, with ad_34 having the lowest confirmed cost per retained order in Mumbai, and the $40 remainder is justified because no other eligible pair has room.
- Plan: ad_34/scope_1029 $75, ad_34/scope_1030 $35; unallocated $40.0

### case_576: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes scope_1031 and scope_1032, the ad limits ad-limit_453/454/455, and the outcome and secondary reports 3953/3955 and 1949/1950 are the records the plan cites, and the cited IDs match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_61 has $465.85/65 = $7.17 per outcome and 35/380 = 9.21% failures, and ad_58 has $465.85/95 = $4.90 and 35/400 = 8.75%, with the ad_58 $135 increase correctly dated 2026-04-12, after the 2026-04-11 deadline.
- **Decision**: checks pass. Judge pass: Allocating $67 to ad_61 in scope_1032 respects the ad-limit_455 cap and the 12% failure limit, and the plan correctly states that the stronger ad_58 has no usable capacity before the deadline, so the $68 remainder is a cap-driven residual that answers the question of what spend is usable.
- Plan: ad_61/scope_1032 $67; unallocated $68

### case_577: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes, brief, and delivery records cover the eligible scope_630 and the ineligible scope_631, and every cited ID (outcome-report_2681, secondary-report_1345, outcome-report_2679, secondary-report_1344) matches a retrieved record; the plan's claim that ad_51 is the only eligible pair meeting the cap holds only for the delivery records returned, since ad_52, ad_53 and ad_159 have no retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_51 has 168 × $26 = $4,368 minus $1,191.36 spend = $3,176.64 net value, and 72/1,200 = 6.0% late, while ad_50 has 228 × $26 − $1,191.36 = $4,736.64 and 81/900 = 9.0%, so the plan's numbers match the records.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_51 in eligible scope_630, which is within the $125 max_spend and meets the 8% late-delivery cap, while the higher-value ad_50 in scope_630 is correctly excluded for failing the cap and scope_631 is correctly excluded as ineligible, directly answering which creative earns the next $125.
- Plan: ad_51/scope_630 $125; unallocated $0

### case_578: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the right case: delivery_1278 shows ad_107 in scope_632 with 564 starts and 0 confirmed outcomes (outcome-report_2688), delivery_1279 shows ad_108 with 52 outcomes from 380 starts, and ad-limit_124 caps ad_108 at $70, and every plan citation points to one of these records.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($265.64/52 = $5.11, 0 of 380 misrouting, 0 of 564 for ad_107, and $111.84/8 = $13.98 for the ineligible scope_633), but the proposed test is not coherent with the timing: it uses a 3-day settlement window against an Oct 24 deadline from an Oct 21 as_of, says the test 'should not get budget until it settles before the Oct 24 deadline', and sets a 'spend cap' that is never specified, so it cannot be costed or scheduled.
- **Decision**: checks pass. Judge weak: The $70 commitment to ad_108 in scope_632 respects the $70 ad-limit, the 2% misrouting limit, and the ineligible Pacific scope, and the zero-count condition in the account note is met for scope_632. However, the plan never states explicitly what should happen to the current ad_107 test (it is only implicitly left unfunded), so the 'what should happen to the test' part of the question is only partly answered.
- Plan: ad_108/scope_632 $70; unallocated $70.0

### case_579: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the right records: scope_1342 (eligible, $140 cap), ad-limit_886 and ad-limit_885 (only the financial-services PDF and cover are cleared), the two outcome and secondary reports, and both creatives. Its citations match, and the Canada scope_1343 is correctly excluded as ineligible.
- **Reasoning**: checks pass. Judge weak: The metrics check out (558.46/92=6.07, 558.46/68=8.21, 17/289=5.88%, 20/360=5.56%), but the proposed cue test has no budget, timing, or sample-size plan and runs only after an unscheduled re-signed handoff, while ad_210 already holds the full $140, leaving nothing to fund it; the 92 vs 68 'win' is also presented without noting the small sample.
- **Decision**: checks pass. Judge pass: Funding ad_210 at $140 follows the cleared handoff (ad-limit_886), the cost_per_outcome objective ($6.07 vs $8.21), and the secondary limit (5.88% <= 8%), and it cites the cover line 'Platform Engineering for Financial Services:' and copy 'Download', while flagging that the finserv edition needs confirmation for the engineering audience.
- Plan: ad_210/scope_1342 $140; unallocated $0

### case_580: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_634 is the only eligible scope (scope_635 is marked ineligible), and outcome-report_2693/2695 and secondary-report_1350/1351 match the delivery metrics for ad_81 and ad_82.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $1,198.68/144 = $8.32 for ad_82 and $1,198.68/204 = $5.88 for ad_81, with substitution 96/1,200 = 8.0% and 121/1,100 = 11.0%, so the plan correctly treats ad_81 as failing the cap.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_82 in scope_634, within its $160 max_spend, and ad_82 is the cheapest creative that meets the 10% substitution cap, which answers the question as asked.
- Plan: ad_82/scope_634 $160; unallocated $0

### case_581: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes (scope_1344 eligible with max $145, scope_1345 ineligible), and delivery metrics for ad_67, ad_68 and ad_70, and its citations (outcome-report_4883, secondary-report_2341, scope_1345) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 609.76/136 = $4.48 CPO for ad_67 and ad_68, and 24/480 = 5.0%, 24/400 = 6.0%, 56/968 = 5.79% cancellation rates, all under the 8% limit. The retailer-availability-after-montage answer rests on the placement requirement rather than a performance claim, so it does not need an isolating test.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_67 in eligible scope_1344, leaves $0 unallocated, excludes the ineligible scope_1345 ad_70, and picks the only placement-compliant ad at a tied $4.48 CPO, answering both the funding and the availability-placement questions.
- Plan: ad_67/scope_1344 $145; unallocated $0

### case_582: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list, the delivery_2328 through delivery_2331 records, and the outcome and secondary reports (outcome-report_4889, secondary-report_2344), and correctly marks delivery_2331 as having an unavailable outcome in ineligible scope_1346.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2328 is $337.76/60 = $5.63 per purchase with 12/160 = 7.5% invalid codes, and delivery_2331's apparent strength is only its 1,004 outbound clicks with no verified purchase count, so it is not a usable benchmark.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_72 in eligible scope_1347, the lowest eligible cost per verified purchase at $5.63 (below ad_71 in scope_1348 at $7.68), within the scope's $150 max spend and the 10% invalid-code limit, and it answers both the benchmark question and the spend question.
- Plan: ad_72/scope_1347 $150; unallocated $0

### case_584: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_3959 (ad_42 CA, 154 retained), outcome-report_3957 (ad_41 CA, 88 confirmed), outcome-report_3961 (ad_42 TX, 55), the matching secondary-report IDs, and ad-limit_456/457 for the $80 scope_1033 caps, all of which appear in the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 948.09/154 = $6.16, 948.09/88 = $10.77, 1007.38/55 = $18.32, and return rates 43/688 = 6.25%, 42/595 = 7.06%, 35/483 = 7.25%. The claim that the deck's 154 for ad_41 is planning-deck credit (outcome-report_3962) rather than the 88 confirmed retained orders is supported by the funnel data.
- **Decision**: checks pass. Judge pass: The plan funds ad_42 at $80 in scope_1033 and $35 in scope_1034, the full caps for both scopes, and stays within the $160 budget, with the $45 leftover explained by those caps. Both pairs meet the 10% return limit, and the plan answers which version, where, and how much.
- Plan: ad_42/scope_1033 $80, ad_42/scope_1034 $35; unallocated $45

### case_585: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved scopes scope_1035 and scope_1036, ad limits ad-limit_458 and ad-limit_459, the three delivery records, and the matching outcome and secondary reports, all of which appear in the tool results.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $838.11/234 = $3.58 for ad_118 in California, $838.11/156 = $5.37 for ad_117, and $890.50/117 = $7.61 for ad_118 in Florida, with return rates 22/330, 55/725 and 55/755 matching the reported 6.67%, 7.59% and 7.28%.
- **Decision**: checks pass. Judge pass: The plan funds ad_118 at $75 in scope_1035 (its scope and ad-limit cap) and $35 in scope_1036 (its scope cap), the lowest confirmed cost per retained order in each market, with both return rates under 10%, and it leaves $40 unallocated because no further eligible room has supporting results.
- Plan: ad_118/scope_1035 $75, ad_118/scope_1036 $35; unallocated $40.0

### case_586: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the correct scope_638 (eligible, Greater London) with its two signed blocks ad-limit_728 ($139) and ad-limit_730 ($73), and the matching historical deliveries delivery_1287 (ad_75, 96 outcomes) and delivery_1288 (ad_76, 120 outcomes), and correctly excluded the ineligible Lyon scope_639 record delivery_1289.
- **Reasoning**: checks pass. Judge pass: The projections check out: 139/454.8×96 = 29.3 floors to 29 and 73/454.8×120 = 19.3 floors to 19, and the settled no-show rates 15.66% (secondary-report_1356) and 15.31% (secondary-report_1357) both meet the ≤18% ceiling.
- **Decision**: checks pass. Judge pass: Booking only the $139 ad_75 block is correct because $139+$73=$212 exceeds $155 and no partial blocks are allowed, it yields the larger projected count (29 vs 19), leaves $16 unallocated as required, and directly answers the question.
- Plan: ad_75/scope_638 $139; unallocated $16

### case_587: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list, all four deliveries, and the scope_1350 landing-page funnel for delivery_2335, and its citations (outcome-report_4897, secondary-report_2347, outcome-report_4899, secondary-report_2348, outcome-report_4903/4904) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 338.94/90 = $3.77 and 30/288 = 10.42% for ad_58, and 338.94/66 = $5.14 and 30/306 = 9.8% for ad_61, so the 'beating ad_61' comparison is a direct reading of these single-delivery numbers and the plan correctly caveats that the $3.77 figure is not a guaranteed result at $135.
- **Decision**: checks pass. Judge pass: Allocating the full $135 to ad_58 in the only eligible scope_1351 respects the $135 scope cap and the ≤12% secondary limit (10.42%, met), correctly excludes ineligible scope_1350 and scope_1352, and answers both parts of the question by rejecting delivery_2335 as a benchmark and naming the spend target.
- Plan: ad_58/scope_1351 $135; unallocated $0

### case_588: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the correct California scope_1353, both ad_218 and ad_219 handoff limits, the completed ab-test_588, and the matching outcome and secondary reports (outcome-report_5273, secondary-report_2351, outcome-report_5272, secondary-report_2350), and the evidence_refs point to them accurately.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (518.14/69 = $7.51, 518.14/93 = $5.57, 23/322 = 7.14%, 28/399 = 7.02%), but the proposed ad_218 copy edit cites ad-limit_934, which says the approved package uses the delivered ad's caption and CTA, and the plan never reconciles that with changing the caption.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_218 in scope_1353 (max_spend $125, eligible), leaves the barred white ad_219 unfunded per ad-limit_933, keeps the black SKU presentation, and clearly answers what can go live today with the image file and the copy line.
- Plan: ad_218/scope_1353 $125; unallocated $0

### case_589: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching case, brief, scopes, ad limits, and delivery_1888/delivery_1889 outcome and secondary reports, and the evidence_refs cite these IDs accurately (e.g., outcome-report_3971 with 352 retained orders, secondary-report_1957 at 5.19%).
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_50 gives 352×$26 − $1,646.88 = $7,505.12 and ad_51 gives 256×$26 − $1,646.88 = $5,009.12, with spend per order of $4.68 vs $6.43. The rationale's claim that ad_50 is better is supported by the records, though the comparison confounds ad with market and device.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_50 in scope_1037, which is within the scope cap and the ad-limit-461 cap of $125 effective Dec 16, and it has the higher net per dollar. Both secondary late-delivery rates are under the 8% limit, and the plan correctly excludes the Dec 21 limit change as falling after the Dec 20 deadline.
- Plan: ad_50/scope_1037 $125; unallocated $0

### case_590: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right Texas (scope_640) and New York (scope_641) deliveries and their outcome and secondary reports, and the reported counts, spend, and failure rates match the retrieved delivery records (e.g., delivery_1290 is 80 outcomes and 21/210 failures).
- **Reasoning**: checks pass. Judge weak: The primary metrics recompute correctly (397.12/80 = $4.96, 397.12/60 = $6.62, 496.4/104 = $4.77), but the question explicitly asked to count each eligible organization once, and the plan never confirms that the outcome counts are org-deduplicated.
- **Decision**: checks pass. Judge pass: Only scope_640 is eligible with max $120, so the full $120 goes to ad_131, which has the lowest eligible cost per outcome ($4.96 vs $6.62) and a 10.0% failure rate that meets the <=10% cap, and the ineligible New York result is correctly excluded.
- Plan: ad_131/scope_640 $120; unallocated $0

### case_591: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the two eligible scopes (scope_1039 at $77 and scope_1040 at $35), the ad_123 and ad_124 scope caps (ad-limit_464 and ad-limit_465), and all three delivery outcome reports (delivery_1890, 1891, 1892), and its citations match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 176x$42 - $1,281.28 = $6,110.72 for ad_124 NY, 110x$42 - $1,281.28 = $3,338.72 for ad_123 NY, and 77x$42 - $1,361.36 = $1,872.64 for ad_124 MA; return rates 27/486=5.56%, 58/928=6.25%, and 32/704=4.55% are all correct and under 8%. The refusal to credit ad_123 with the deck's 176 outcomes is supported, since delivery_1891 shows 110 confirmed retained orders and the 176 figure is a planning-deck credit that matches ad_124's count.
- **Decision**: checks pass. Judge pass: The plan funds ad_124 at $77 in NY and $35 in MA, using the full available room in both approved scopes within the $155 budget, with the $43 leftover explained by the caps and the lack of other ad_123 Massachusetts evidence; both allocations respect the 8% return limit and answer the which/where/how-much question.
- Plan: ad_124/scope_1039 $77, ad_124/scope_1040 $35; unallocated $43

### case_592: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes with the ad_75 limit effective 2026-04-21, and all six delivery, outcome and secondary reports for the campaign, and its evidence_refs (for example delivery_792, outcome-report_1583, secondary-report_863) match those records.
- **Reasoning**: checks pass. Judge weak: The primary and secondary metrics recompute correctly (104/23=4.52, 104/16=6.50, 104/30=3.47; 8/50=16%, 12/58=20.69%), but the creative_recommendations entry attributes a no-show failure to the 'booking cue' element even though ad_76 vs ad_75 and scope vary together and no test isolates the cue.
- **Decision**: checks pass. Judge pass: The plan funds ad_75 at $69 in scope_315 and ad_76 at $78 in scope_316, both within caps, excludes the no-show-failing ad_76 in Greater London, correctly finds the $34 Greater London room below the $56 two-arm minimum, and leaves $57 unallocated with the switching rule and the 2026-04-26 deadline addressed.
- Plan: ad_75/scope_315 $69, ad_76/scope_316 $78; unallocated $57

### case_593: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope list and the eight delivery rows for campaign_30, and its citations (outcome-report_3982, outcome-report_3984, secondary-report_1962, secondary-report_1963, scope_1041) point to the correct records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 248.28/66 = $3.76 for ad_139 in scope_1041, 248.28/42 = $5.91 for ad_140, and 42/411 = 10.22% and 39/402 = 9.7% failure rates, both under the 12% limit.
- **Decision**: checks pass. Judge weak: The plan correctly funds the eligible scope_1041 ad_139 with the full $130 and excludes the cheaper ineligible scope_1042 and scope_1043 rows, but the question's explicit request to explain which breakdown matters (ad versus scope) is only implied by the rationale and never stated.
- Plan: ad_139/scope_1041 $130; unallocated $0

### case_595: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics, and all seven campaign ads, and its citations (outcome-report_4912, secondary-report_2353, scope_1355, scope_1357) match the retrieved records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (249.36/48 ≈ 5.2 for ad_71, 12/156 = 7.69%), and the claim that ad_71 is the only eligible-scope ad with Panchvati, Nashik copy and storefront holds, but the proposed ad_167 test's decision rule only requires invalid_campaign_code_rate at or below 10%, not a reduction against ad_71's 7.69%, so it does not really test whether naming the parlour first reduces location errors, and it gives no test cost or timing.
- **Decision**: checks pass. Judge pass: Allocating the full $150 to ad_71 in eligible scope_1355 respects the scope max_spend and budget, its 7.69% invalid code rate meets the 10% limit, and it is the best eligible option that passes placement (ad_73 at 4.38 sits in ineligible scope_1357 and ad_72 fails the Panchvati wording).
- Plan: ad_71/scope_1355 $150; unallocated $0

### case_596: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope_162 deliveries (delivery_577, delivery_578), the scope_164 and scope_163 records that were excluded, and the ab-test_596 comparison, and its citations (outcome-report_1210, secondary-report_668, outcome-report_1212, secondary-report_669) match those records.
- **Reasoning**: checks pass. Judge weak: The metrics recompute correctly ($582.48/80 = $7.28, 48/552 = 8.7%, $349.44/40 = $8.74), but the plan labels ad_41's 80-order count as confirmed for the once-per-household requirement even though arm_01's record says the reconciliation cannot clear household overlap, and that caveat is not carried into decision_metrics.
- **Decision**: checks pass. Judge pass: Funding ad_41 in scope_162 with the full $160 is the cheapest eligible option ($7.28 vs $8.74 per retained order), keeps the 8.7% return rate within the 10% limit, excludes ineligible scope_164 and scope_163, and specifies a clean household-deduplicated randomized rerun with a decision rule.
- Plan: ad_41/scope_162 $160; unallocated $0

### case_597: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: outcome-report_2719 (ad_11, 12 confirmed outcomes), secondary-report_1363 and secondary-report_1362, outcome-report_2720 (ad_09 pending, settles 2026-12-20), and ad-limit_125 (ad_11 capped at $62, effective 2026-12-15 before the as_of date).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_11 late fulfillment is 4/113 = 3.54% and ad_09 is 4/135 = 2.96%, both within the 6% limit, and ad_09's outcome is correctly treated as pending with 0 confirmed outcomes, so it cannot meet the 10-outcome threshold.
- **Decision**: checks pass. Judge weak: The allocation of $62 to ad_11 correctly respects the ad-level ceiling and the rule against funding the unproven ad_09, but the plan never states a direct answer to 'Can we commit the last $125 today?'; the no-to-$125 answer is only implied by the $63 unallocated figure and the rationale.
- Plan: ad_11/scope_642 $62; unallocated $63

### case_598: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The rollout metrics and caps cite the right records (delivery_774-776, outcome-report_1547-1551, secondary-report_843-845, ad-limit_34, scope_303/304), but the $56 test cost and 2026-05-22 ready date come from estimate_test_cost, which no evidence_refs entry cites after the rejection was patched by removing it rather than replacing it.
- **Reasoning**: checks pass. Judge pass: The primary and secondary values match the records: $100/20 = $5.00, $100/14 = $7.14, $100/27 = $3.70, and returns of 3/47 = 6.38%, 3/44 = 6.82%, 7/55 = 12.73%, so the 12.73% Mumbai ad_34 correctly fails the 10% limit. The compatibility-first opener is supported by the ad_33 copy and the colour-fan first card, and the switch rule ($5.00 cost and at or below 10% returns on 7-day data) fits the cost_per_outcome objective.
- **Decision**: checks pass. Judge weak: Allocations of $60 for ad_33 in scope_303 (the ad limit) and $82 for ad_34 in scope_304 (the scope cap) respect the caps and total $142, and the plan correctly says the test cannot inform the 2026-05-15 decision. However, the proposed test's colour-first arm reuses ad_33 in scope_303, whose $60 limit is already fully allocated to the rollout, so the test design does not account for that cap.
- Plan: ad_33/scope_303 $60, ad_34/scope_304 $82; unallocated $65

### case_599: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_1358, the three campaign ads, and the three delivery reports, and its citations (outcome-report_4918, secondary-report_2356, outcome-report_4920, secondary-report_2357) map to the correct records for ad_58 and ad_61.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_58 is 581.98/105 = $5.54 with 42/434 = 9.68% failures, ad_61 is 35/427 = 8.2%, and ad_59 is 614.25/147 = $4.18 with 77/756 = 10.19%, and the claim that ad_58 is the lowest-cost compliant ad holds because ad_61 and ad_59 both carry checklist copy.
- **Decision**: checks pass. Judge pass: Funding ad_58 for the full $135 in eligible scope_1358 respects the max spend and the placement rule, and the plan answers the instruction question by keeping the calendar-first copy as shipped and treating the preview-and-statuses wording as an untested comparison with a stated switch rule.
- Plan: ad_58/scope_1358 $135; unallocated $0

### case_600: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1445 and scope_1446 eligibility, the ad-limit_610 ($50) and ad-limit_611 ($80) caps, the deliveries for ad_63, ad_64 and ad_164, and the outcome and secondary reports, with the future ad-limit_612 correctly labeled as not effective before the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: 983.58/325 ≈ $3.03 for ad_63, 983.58/234 ≈ $4.20 for ad_64, 983.58/429 ≈ $2.29 for ad_164, and rejection rates of 21/749 = 2.8%, 18/678 = 2.65% and 45/470 = 9.57%; the proposed comparison varies only the first-session wording and holds market, placement, audience, offer and budget fixed.
- **Decision**: checks pass. Judge pass: The $50 and $80 allocations respect the effective ad caps, ad_164 is correctly excluded for its 9.57% rejection rate against the 5% limit, the announced $140 cap is correctly ignored because it takes effect on 2026-09-18, and the plan answers that the untested creative comparison should not change today's spend.
- Plan: ad_63/scope_1445 $50, ad_64/scope_1446 $80; unallocated $10.0

### case_601: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: ad_13 and ad_12 Seattle deliveries (delivery_2345/2346), scope_1361 and scope_1362 eligibility, and Dunkin' delivery_2348 (outcome-report_4931, outcome-report_4930), and each citation points to a matching retrieved record.
- **Reasoning**: checks pass. Judge weak: The metrics check out (732.72/160 = $4.58, 732.72/128 = $5.72, 24/368 = 6.52%, 31/403 = 7.69%, and 486.43/70 ≈ $6.95), but the question asked for an engagement target to set for the next test, and the plan never states a numeric target. It gives only the raw 1,134 outbound clicks on 32,242 impressions and says to 'use it as a rough engagement target' without a figure.
- **Decision**: checks pass. Judge pass: Funding the full $130 to ad_13 in eligible scope_1361 is the best cost_per_outcome option ($4.58), it passes the 10% seven-day uninstall limit at 6.52%, Boston scope_1362 is correctly excluded as ineligible, and the spend answer matches the scope cap of $130.
- Plan: ad_13/scope_1361 $130; unallocated $0

### case_602: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_28 brief, the scope list (only scope_1047 eligible), and all eight delivery records, and the cited IDs (outcome-report_4006/4008, secondary-report_1974/1975) match delivery_1905 and delivery_1906 for scope_1047.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (384.1/110 = $3.49, 10/205 = 4.88%, 384.1/70 = $5.49, 44/584 = 7.53%), but the request explicitly asks to count each eligible organization once, and no organization-level data was retrieved, so the outcome counts are only caveated as unverified rather than shown to be deduplicated.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_131 in scope_1047, the only eligible scope with max_spend $120, which has the lowest eligible cost per outcome ($3.49) and a 4.88% failure rate under the 10% limit, so it answers the question within the eligibility and budget constraints.
- Plan: ad_131/scope_1047 $120; unallocated $0

### case_603: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_15 brief, the three scopes (scope_1050 eligible with max_spend_usd 145; scope_1051 and scope_1052 ineligible), and all five delivery records, and its evidence_refs point to the matching outcome-report and secondary-report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1911 gives $430.25/85 = $5.06 and 50/935 = 5.35%, delivery_1912 gives $430.25/45 = $9.56 and 20/375 = 5.33%, and delivery_1914 gives $430.25/105 = $4.10 for the ineligible scope_1051, so the within-scope ad_67 over ad_68 comparison is supported.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_67 in eligible scope_1050, which is the lower cost per fulfilled order ($5.06 vs $9.56) that also meets the 8% stock-related cancellation limit, and it correctly excludes the cheaper ineligible scopes.
- Plan: ad_67/scope_1050 $145; unallocated $0

### case_604: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics, and A/B tests, and the cited IDs (scope_643/644/645, delivery_1295/1296/1297, outcome-report_2722-2728, secondary-report_1364-1366) match the records, including the ineligible scope_645 whose taps and purchases explain the disagreement.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: ad_71 scope_644 is 165.21/42 ≈ $3.93 with 15/225 = 6.67% invalid codes, ad_72 scope_643 is 165.21/30 ≈ $5.51 with 16/200 = 8.0%, and ad_72 scope_645 is 165.21/75 = $2.20 with 21/297 = 7.07%, and the plan correctly excludes scope_645 as ineligible.
- **Decision**: checks pass. Judge pass: Allocating the full $150 to ad_71 in scope_644 is the lowest cost per verified eligible purchase among eligible options ($3.93 vs $5.51), stays under the 10% invalid-code limit, and respects scope_643's $150 cap and scope_644's lack of a cap, with the rationale answering the taps-versus-results question.
- Plan: ad_71/scope_644 $150; unallocated $0

### case_605: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_4030, _4032 and _4034 for fulfilled orders, secondary-report_1986 to _1988 for cancellations, and ad-limit_466/467 plus scope_1053/1054 for caps, all matching the retrieved deliveries and scope data.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_68 London is $1060.36/224 = $4.73 and 42/770 = 5.45%, ad_68 West Midlands is $1126.58/98 = $11.50 and 56/952 = 5.88%, and ad_67 London is $7.57 and 4.65%, so the ranking of ad_68 London as cheapest per fulfilled order is supported.
- **Decision**: checks pass. Judge pass: The plan allocates $72 to ad_68 in scope_1053 and $35 to ad_68 in scope_1054, matching the scope caps and the $145 budget, keeps all options within the 8% cancellation limit, and correctly leaves ad_67 unfunded in London because the $72 scope cap is already used by ad_68.
- Plan: ad_68/scope_1053 $72, ad_68/scope_1054 $35; unallocated $38

### case_606: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2352 in ineligible scope_1363 with only 2,130 outbound clicks, outcome-report_4933 (180 retained orders for ad_50), outcome-report_4935 (140 for ad_51), and the late-delivery reports 2362 and 2363, all matching the retrieved delivery metrics.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 180×$26−$1,320.5=$3,359.5, 140×$26−$1,320.5=$2,319.5, $1,320.5/180≈$7.34 and /140≈$9.43, and 12/270=4.44% and 27/414=6.52%, all consistent with the records and correctly flagged as a projection at $125 rather than a confirmed figure.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_50 in eligible scope_1364, which has the higher net ($3,359.5 vs $2,319.5) on the same spend, stays within the scope's $125 max, and passes the ≤8% late-delivery limit, while correctly excluding the ineligible scope_1363 benchmark and the ineligible scope_1365 report.
- Plan: ad_50/scope_1364 $125; unallocated $0

### case_607: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the eligible scope_1367 deliveries (delivery_2353, delivery_2354), the ineligible scope_1366 and scope_1368 records, and the delivery_2356 reference extract, and its citations (outcome-report_4941, secondary-report_2365, outcome-report_4943, secondary-report_2366) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_37 is $903.21/165 = $5.47 with 22/407 = 5.41% invalid, and ad_38 is $903.21/121 = $7.46 with 33/561 = 5.88% invalid, and the plan correctly treats delivery_2356's unavailable outcome as unverifiable rather than a benchmark.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_37 in the eligible scope_1367, matching the scope max_spend_usd of 155, and ad_37 has the lower cost per outcome ($5.47 vs $7.46) with both invalid rates under the 8% limit, which answers the benchmark and spend questions.
- Plan: ad_37/scope_1367 $155; unallocated $0

### case_608: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the scope list showing scope_1056 as the only eligible scope with $145 room, and all six 2025-10-10 deliveries (delivery_1920 to delivery_1925) with their outcome and secondary reports, and its evidence_refs point to these records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1923 gives $771/156 = $4.94 and 52/696 = 7.47%, delivery_1922 gives $9.88 and 6.67%, and delivery_1921 gives $9.18 and 7.25%, with the Houston ad_29 at $7.14 (delivery_1925) correctly shown as ineligible.
- **Decision**: checks pass. Judge weak: The $145 allocation to ad_29 in scope_1056 respects the $0 cap on scope_1055, the Houston ineligibility, and the 10% secondary limit, but the question's explicit request to explain which breakdown matters is only implied through the eligibility discussion and is never stated directly.
- Plan: ad_29/scope_1056 $145; unallocated $0

### case_609: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_30 scope_646 deliveries for ad_139 and ad_140, their funnel, outcome and secondary reports, and the ad-limit record, and its citations (outcome-report_2731, secondary-report_1368, ad-limit_126) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_140 $106.09/12 outcomes = $8.84 and 11/112 = 9.82%, and ad_139 10/95 = 10.53% with its outcome pending until 2026-11-15, so the plan correctly treats it as not fundable by the 2026-11-14 deadline.
- **Decision**: checks pass. Judge pass: The plan funds ad_140 at its $65 ad-limit ceiling, which has 12 confirmed outcomes (above the 10-outcome threshold) and meets the 12% secondary limit, and it leaves the remaining $65 unallocated and explains why, answering the question of whether to commit today.
- Plan: ad_140/scope_646 $65; unallocated $65

### case_610: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for case_610, campaign_26, scope_1369 and scope_1370, and its figures match them: outcome-report_4950 (112 orders, $4,185.28 net on $518.72 spend) and secondary-report_2368 (18 of 360, 5.0%).
- **Reasoning**: checks pass. Judge weak: The metrics check out (for example, 112×$42−$518.72 = $4,185.28 and 18/360 = 5.0%), but the keep-visible element calls the image an 'in-ear' Bose Sport Open Earbuds image, which conflicts with the open-ear requirement and the ad copy. The proposed ad_182 test varies copy order rather than the actual SKU availability the question asked about, and it gives no cost or timing even though the request supplies a $155 budget and a 2026-06-22 deadline.
- **Decision**: checks pass. Judge pass: Funding ad_123 with the full $155 in eligible scope_1369 is the best option: ad_126 has higher net value but sits in the ineligible scope_1370, and ad_124 has the same net value but fails placement review on QuietComfort creative. Its 5.0% return rate meets the ≤8% limit, and the plan answers the availability-first question by keeping ad_123 unless the test shows otherwise.
- Plan: ad_123/scope_1369 $155; unallocated $0

### case_611: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved all six scope_1058/1059/1060 deliveries, the scope list with eligibility and caps, and the campaign brief, and its evidence_refs point to the correct outcome-report and secondary-report IDs (e.g., outcome-report_4049 for ad_135 in scope_1058 at 80 reviews).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 297.16/80 gives $3.71 (delivery_1926), 297.16/48 gives $6.19, 297.16/96 gives $3.10, and the failure rates recompute correctly (12/116 = 10.34%, 32/336 = 9.52%); the only quibble is 561.28/128 = 4.385 shown as 4.38, which is a rounding nit, not a material error.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_135 in scope_1058, the only eligible scope with room (max_spend_usd 125), and it is the cheapest qualifying option there at $3.71 versus $6.19 for ad_136, with a 10.34% first-exercise-test failure rate that meets the <=12% limit; scope_1059 ($0 cap) and scope_1060 (ineligible) are correctly excluded.
- Plan: ad_135/scope_1058 $125; unallocated $0

### case_612: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, both ad-limit records, both delivery and outcome reports, the completed ab-test_612, and the segment and frame data for ad_196 and ad_197, and the cited IDs (outcome-report_5229/5228, secondary-report_2372/2371, video-segment_538/539) match the records.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out ($599.76/26 = $23.07, $599.76/19 = $31.57, 24/372 = 6.45%, 25/340 = 7.35%), but the follow-up test has no budget or timing, and its seven-day settlement window cannot close by the 2026-03-17 decision deadline. The plan also attributes the 26-vs-19 gap to CTA alone without noting the small single-delivery samples.
- **Decision**: checks pass. Judge pass: The plan funds only ad_197 at $145 in eligible scope_1371, excludes ineligible scope_1372, stays within the ad-limit_802 cap and the $145 request budget, and both arms meet the <=10% transfer-failure limit, answering the question of what can go live today with the 00:08-00:11 price-card citation.
- Plan: ad_197/scope_1371 $145; unallocated $0

### case_613: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the matching case, campaign_24 brief, scope_225 and scope_226, deliveries 672 to 674, and ab-test_613, and its evidence_refs cite outcome-report_1400/1402/1404 and secondary-report_767/768/769 for the ad_113, ad_180 and ad_114 figures.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 783.37/175 = $4.48 for ad_180, 783.37/77 = $10.17 for ad_113, 665.84/210 = $3.17 for ad_114, and 84/896 = 9.38%, 77/875 = 8.8%, 70/812 = 8.62%; the plan also declines to credit either the opening line or the Learn More CTA alone, which the combined A/B arms support.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_180 in scope_225, which is eligible with max_spend $145, has the lowest eligible cost per verified project ($4.48), and meets the 10% limit at 9.38%; ad_114 in ineligible scope_226 is correctly excluded, and the answer names the Northeast scope as the only repeatable placement.
- Plan: ad_180/scope_225 $145; unallocated $0

### case_614: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, both ad-limit records (ad-limit_680 and ad-limit_683), the delivery metrics for ad_21 and ad_23 in scope_1373, both sets of video segments, and the creative frames, and the plan's citations (outcome-report_4962/4964, secondary-report_2374/2375, video-segment_465/501) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 770.24 / 144 = 5.35 for both ads, 24/480 = 5.0% and 16/352 = 4.55% for the rejected-area rate, and the CTA click counts 220 (segment_465) and 121 (segment_500) are correct, though the claim that the 00:04–00:06 tail is logo-only rests on a frame description the agent did not show in the record.
- **Decision**: checks pass. Judge pass: The plan runs only ad_21 at $116 in scope_1373, which respects the ad-limit_680 cap, excludes ad_23 because ad-limit_683 says the animated-only card is not in this booking, meets the 8% secondary limit, and stays within the $135 budget, answering both which cut can run and what to keep in a shorter version.
- Plan: ad_21/scope_1373 $116; unallocated $19

### case_617: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, both scopes (scope_1066 and scope_1067), the ad limits (ad-limit_470, ad-limit_472, and the post-deadline ad-limit_471), and both deliveries with their outcome and secondary reports, and the cited IDs match these records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 642.24/162 = $3.96 for ad_92 and 642.24/108 = $5.95 for ad_93, and 46/621 = 7.41% and 48/628 = 7.64% are both under the 10% limit. The claim that ad_92 has the lower cost per retained order is supported, and ad_93 is correctly excluded as the costlier option.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 request budget to ad_92 in scope_1066, which is within the $125 scope and ad limit effective 2026-09-23, and correctly excludes the 2026-09-28 limit increase because it falls after the 2026-09-27 deadline. The allocation follows the cost_per_outcome objective and satisfies the return-rate secondary limit.
- Plan: ad_92/scope_1066 $125; unallocated $0

### case_618: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits (ad-limit_614 at $95 and ad-limit_615 at $90, both effective 2026-03-23), the three delivery outcome and secondary reports, and the creatives for ad_41 and ad_42, and its evidence_refs point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1671.74/308 = $5.43 for ad_41, 1671.74/210 = $7.96 for ad_42, 1671.74/420 = $3.98 for ad_45, and return rates 28/504 = 5.56%, 70/1050 = 6.67%, and 168/1120 = 15.0%, but the creative claim about a talking presenter and no workflow in the first 7.5 seconds rests on image placeholders the plan cannot verify from the text.
- **Decision**: checks pass. Judge pass: The $95 for ad_41 is within its current $95 cap, the $65 for ad_42 is within its $90 cap and $135 scope cap, ad_45 is correctly excluded for its 15% return rate, the $160 is fully allocated, the unapproved workflow-first test is kept out of today's spend, and the proposed comparison isolates opening timing with a decision rule on cost and return rate.
- Plan: ad_41/scope_1447 $95, ad_42/scope_1448 $65; unallocated $0

### case_619: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_647 with its ad-limit_127 cap, and delivery metrics for ad_81 and ad_82, and every citation (outcome-report_2736, secondary-report_1370, outcome-report_2737, ad-limit_127) matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_82 is $106.89/12 = $8.91 per order, 7/93 = 7.53% substitution, and ad_81 is 9/114 = 7.89%, with ad_81's outcome correctly treated as pending and unfunded.
- **Decision**: checks pass. Judge pass: The plan funds only ad_82 at $80, which respects the ad-limit_127 cap and the 10-confirmed-outcome rule (ad_82 has 12), keeps the unproven ad_81 unfunded because its outcome settles on 2026-07-06, after the 2026-07-05 deadline, and explicitly answers that the full $160 cannot be committed today.
- Plan: ad_82/scope_647 $80; unallocated $80

### case_620: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the three confirmed delivery outcomes (delivery_1942, delivery_1943, delivery_1944), both ad_limits (ad-limit_473, ad-limit_474) and both scopes, and its citations map correctly to outcome-report_4082, outcome-report_4084, outcome-report_4086 and secondary-report_2011 through 2013.
- **Reasoning**: checks pass. Judge weak: Every metric matches the records (700.8/120=$5.84, 744.56/48=$15.51, 700.8/72=$9.73, and rejection rates 2.56%, 2.61%, 1.89%), but the comparison varies both ad and placement scope at once so it does not isolate either, and its own rule says expand ad_64 in area B only if cost stays at or below $9.73, which the $15.51 delivery already fails.
- **Decision**: checks pass. Judge weak: The plan funds ad_64 at $70 in scope_1068 ($5.84, the best confirmed cost) and correctly excludes the planning-deck 120 figure for ad_63, but it spends $35 in scope_1069 at $15.51 per outcome, which contradicts its own $9.73 expansion threshold and is questionable under the account note's 'where the delivery-level results support it' condition.
- Plan: ad_64/scope_1068 $70, ad_64/scope_1069 $35; unallocated $35.0

### case_621: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Hyderabad scope (scope_648), the ad_86 $60 limit (ad-limit_128), and the confirmed outcome and secondary reports for ad_85 and ad_86 (outcome-report_2743/2741, secondary-report_1371/1372), which are the records this decision needs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_85 is $98.05/22 = $4.46 with 8/113 = 7.08% failures, and ad_86 is $98.05/13 = $7.54 with 6/73 = 8.22% failures, and both have more than 11 confirmed outcomes (22 and 13), so neither is unproven.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_85 respects the scope's $120 max and the absence of an ad_85-specific limit, uses the cheaper and equally compliant option (ad_85 at $4.46 vs ad_86 at $7.54), and directly answers the question of whether the last $120 can be committed.
- Plan: ad_85/scope_648 $120; unallocated $0

### case_622: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching campaign_21 brief, both eligible scopes (scope_1070 at $130, scope_1071 at $115), the effective ad-limit records (ad-limit_476 at $130 and ad-limit_478 at $65, both effective 2026-10-14), the announced ad-limit_477 effective 2026-10-20, and the outcome and secondary reports for ad_97 and ad_98, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1642.35 / 315 fulfilled orders = $5.21 for ad_97 and $1642.35 / 225 = $7.30 for ad_98, and 45/735 = 6.12% and 60/930 = 6.45% uninstalls, both at or under the 10% limit.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_97 in scope_1070 follows the cost-per-outcome objective because it has the lower CPO ($5.21 vs $7.30) and passes the uninstall limit, stays within the $130 scope and effective ad-limit caps, and correctly excludes the announced ad-limit_477 that is not effective until 2026-10-20, after the 2026-10-19 deadline.
- Plan: ad_97/scope_1070 $130; unallocated $0

### case_624: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list with eligibility flags, and all five scope-level deliveries for campaign_25, and its citations (outcome-report_4097, secondary-report_2018, scope_1074 to scope_1076) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: delivery_1949 at $1,059.12 over 180 retained orders gives $5.88, delivery_1950 gives $12.61 over 84, and delivery_1951 gives $14.71 over 72, with return rates of 72/945=7.62% and 84/1020=8.24%, all matching the plan.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_117 in eligible scope_1074, which is the lowest-CPO option among eligible scopes at $5.88 and meets the 10% return-rate limit, and it correctly excludes the ineligible scopes 1075 and 1076 despite their lower headline CPOs.
- Plan: ad_117/scope_1074 $150; unallocated $0

### case_625: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved both Greater London units (ad_75 and ad_76) with their ad-limit conditions, the eligible scope_1375, the ineligible scope_1376, and the outcome and secondary reports, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_76 $376.3/60 = $6.27 with 29/203 = 14.29% no-show, and ad_75 35/250 = 14.0%; the creative conclusions rest on the signed-condition text, though the artwork content itself (KANGOO VAN) is not visible in the shown creative output.
- **Decision**: checks pass. Judge pass: The plan reserves ad_76 at its $128 cap in scope_1375, rejects ad_75 for failing the Book Now and exact-trim conditions, excludes ad_169 as ineligible, keeps the no-show rate under 18%, and answers both the reservation question and the exact artwork cue.
- Plan: ad_76/scope_1375 $128; unallocated $27

### case_626: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope_649 deliveries for ad_81 (delivery_1304, 96 fulfilled orders, $589.6 spend) and ad_82 (delivery_1305, 128 orders), plus the signed ad-limit terms ad-limit_758 and ad-limit_760, and correctly excluded the ineligible scope_650 tablet delivery (delivery_1306).
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: ad_81 gives floor(160×96/589.6)=26 orders and net 26×(11.60−1.25)−160=$109.10, and ad_82 gives floor(160×128/589.6)=34 orders and net 34×(6.75−1.25)−160=$27.00; the secondary rates 64/800=8.0% and 48/664=7.23% match the records and are under the 10% limit.
- **Decision**: checks pass. Judge pass: Both reservations are positive and eligible, so the plan correctly picks the higher-net ad_81 in scope_649 for the full $160 with no unallocated budget, directly answering the question's highest-contribution ask.
- Plan: ad_81/scope_649 $160; unallocated $0

### case_627: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching request, brief, scopes (scope_1377 eligible, scope_1378 ineligible), both ad-limit records, the completed ab-test_627, deliveries 2369/2370, and video segments whose playback starts (6659 and 7468) match the delivery video_starts, so its citations point to the right records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 419.46/64 gives $6.55 and 419.46/47 gives $8.92 for ad_203 and ad_202, the failure rates 24/294 (8.16%) and 25/305 (8.2%) match, and the 26.6% advantage is correct; the agent also correctly declines to credit the gap to a specific element since ad copy and metadata are identical and changed_element is vague.
- **Decision**: checks pass. Judge pass: The plan funds ad_203 at the $130 scope_1377 cap, which is the lower cost per outcome and meets the 12% limit, excludes the ineligible scope_1378, keeps the Highlights screen at about 00:10–00:11 (video-segment_578) in the proposed trimmed cut, and proposes one follow-up A/B test that holds the cue, CTA, and destination fixed.
- Plan: ad_203/scope_1377 $130; unallocated $0

### case_628: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes, ad limits (ad-limit_618, ad-limit_619), and delivery metrics for ad_81, ad_82, and ad_84 are the records the plan cites, and the announced ad-limit_620 is correctly flagged as not yet effective.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $898.9/230 = $3.91 for ad_81, $898.9/160 = $5.62 for ad_82, and 35/525 = 6.67%, 48/608 = 7.89%, 80/535 = 14.95% substitution; the proposed ZIP-first test is correctly kept as awaiting approval and unevidenced.
- **Decision**: checks pass. Judge pass: The $60 ad_81 and $90 ad_82 allocations respect their effective caps, ad_84 is correctly excluded for failing the 10% substitution limit, the $10 leftover is correctly unallocated because the July 6 limit is not usable before the July 5 deadline, and the plan answers that the creative test should not change today's spend.
- Plan: ad_81/scope_1449 $60, ad_82/scope_1450 $90; unallocated $10.0

### case_629: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes scope_1077 and scope_1078, ad-limit_484, ad-limit_485 and ad-limit_486, and deliveries delivery_1955 and delivery_1956, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 290.96/88 gives $3.31 and 290.96/64 gives $4.55 per outcome, and 60/384 (15.62%) and 44/292 (15.07%) match the no-show figures. The claim that ad_75 has no usable capacity before the cutoff follows from ad-limit_484 (remaining_capacity 0, effective Apr 22) and ad-limit_485 (effective Apr 28, after the Apr 27 deadline).
- **Decision**: checks pass. Judge pass: The plan allocates $77 to ad_76 in scope_1078, which respects the ad-limit_486 cap and the $155 budget, meets the <=18% no-show limit at 15.07%, and answers the question of what spend is usable before the cutoff. The $78 unallocated follows from the caps and ad_75 being unavailable.
- Plan: ad_76/scope_1078 $77; unallocated $78.0

### case_631: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1451 and scope_1452 eligibility, ad-limit_622 ($80) and ad-limit_623 ($75) effective 2026-10-13, the announced ad-limit_624 correctly excluded as effective 2026-10-19, and outcome, secondary, and install reports for ad_97, ad_98, and ad_99.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_97 642.6/120 = $5.36 with 18/234 = 7.69% uninstalls; ad_98 642.6/78 = $8.24 with 30/444 = 6.76%; ad_99 fails at 15%), but the proposed comparison's decision rule measures cost per fulfilled order and uninstall rate and never measures low-intent installs, which is what the draft creative question asks, so the test only partly fits the question.
- **Decision**: checks pass. Judge pass: The $80 on ad_97 and $50 on ad_98 sum to $130, respect the $80 and $75 ad caps and the $110 Texas scope cap, exclude ad_99 for failing the 10% uninstall limit, and correctly conclude that the creative test cannot read out before the Oct 18 deadline and should not change today's spend.
- Plan: ad_97/scope_1451 $80, ad_98/scope_1452 $50; unallocated $0

### case_632: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ab-test_632, delivery_625/626/627, scope_194 (eligible) and scope_195 (ineligible), and the matching outcome and secondary reports (e.g., outcome-report_1308 for ad_168 with 104 outcomes).
- **Reasoning**: checks pass. Judge pass: The metrics check out: 461.32/104 = $4.44 and 461.32/48 = $9.61 per attended test drive, 72/420 = 17.14% and 63/378 = 16.67% no-show, and the claim is limited to the isolated opening-line edit in Greater London, with the single one-day delivery caveat stated.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_168 in eligible scope_194 (max spend $155), which has the best eligible cost per outcome at $4.44 with no-show at 17.14% under the 18% limit, and the plan answers both 'what can we claim' and 'where to repeat' by excluding ineligible West Midlands ad_76.
- Plan: ad_168/scope_194 $155; unallocated $0

### case_634: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the single eligible scope_653, the ad_38 limit ad-limit_129, and both delivery rows (delivery_1310 for ad_37, delivery_1311 for ad_38), and its evidence_refs point to outcome-report_2761, outcome-report_2759, secondary-report_1379 and secondary-report_1380.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 94.36/19 = $4.97 and 94.36/10 = $9.44 cost per outcome, and 6/97 = 6.19% and 5/91 = 5.49% invalid rate, with both ad_37 (19 outcomes) and ad_38 (10 outcomes) above the 8-outcome threshold. No creative or comparison claims are made beyond the cost ranking.
- **Decision**: checks pass. Judge pass: Allocating all $155 to ad_37 follows the cost_per_outcome objective, since it has the lowest confirmed cost ($4.97 vs $9.44), is proven at 19 outcomes, meets the <=8% invalid limit at 6.19%, and has no ad-specific cap, so the $155 is within budget and the plan answers the commit question before the Nov 8 deadline.
- Plan: ad_37/scope_653 $155; unallocated $0

### case_635: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2766 (21 outcomes, $106.94 spend) and secondary-report_1381 (10/95) for ad_139, and outcome-report_2764 (12 outcomes) and secondary-report_1382 (11/112) for ad_140, all matching the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: 106.94/21 = $5.09 and 106.94/12 = $8.91, 10/95 = 10.53% and 11/112 = 9.82%; ad_139 has 21 confirmed outcomes, clearing the 10-outcome threshold, so funding it is not funding an unproven option.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_139 in scope_654 respects the scope max_spend of $130, the 12% secondary limit (10.53% meets it), and the 2026-11-14 deadline, and it directly answers the commit-today question with the lowest confirmed cost per verified workflow.
- Plan: ad_139/scope_654 $130; unallocated $0

### case_638: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_1453 eligible, scope_1454 ineligible), deliveries 2468-2471, the ab-test_638 comparison, and all three creatives (ad_188, ad_71, ad_72), and its citations point to these records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_188 is 27 purchases on $115.62 (4.28), ad_71 is 16 on $115.62 (7.23), ad_72 is 32 on $98.27 (3.07), and the combined ad_188 invalid rate is 9/107 = 8.41%; the copy-language claim is supported because the test held media, CTA, destination, and spend fixed, and the agent explicitly flags the untested crop.
- **Decision**: checks pass. Judge pass: The plan funds ad_188 at $150 in eligible scope_1453 (max spend $150), excludes ineligible ad_72 and the uncropped address-bearing ad_188/ad_71, meets the <=10% invalid-code limit, and answers both what can go live (the top-76% crop of ad_188) and what the test isolated (Marathi copy language).
- Plan: ad_188/scope_1453 $150; unallocated $0

### case_639: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the eligible Nashik scope_1455, the ad_71/ad_188 deliveries and reports, the ab-test_639 record, and creatives for all six campaign ads, and its cited IDs such as outcome-report_5180 and secondary-report_2486 match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_188 has 27 purchases on $115.62 (= $4.28), 9/107 = 8.41% invalid, and ad_71 has $115.62/16 = $7.23 with 10/109 = 9.17% invalid, and the test is correctly described as isolating only copy language with the storefront image held fixed.
- **Decision**: checks pass. Judge pass: No ad can go live because every Nashik creative shows the Sambhajinagar footer (ad_188, ad_71, ad_74, ad_167) and the image must run in full, while scope_1456 is ineligible and the Parbhani ads are wrong-location, so leaving $150 unallocated follows the rules and the plan answers both what can go live and what the test isolated.
- Plan: nothing funded; unallocated $150

### case_640: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records (scope_1458 eligible, scope_1459 ineligible, delivery_2476 and delivery_2477 for the Hyderabad A/B arms, and ab-test_640), and the cited outcome and secondary report IDs match the delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 706.79/196 = $3.61 for ad_189 and 706.79/98 = $7.21 for ad_85, and 77/847 and 60/660 both round to 9.09%, while the translation credit is limited to the isolated language change with the one-day, 3-day-window caveat stated.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_189 in scope_1458, the only eligible scope with a $120 max, which has the lower cost per outcome ($3.61 vs $7.21), meets the 10% delivery-failure limit, and directly answers both the Telugu-performance question and where the budget should go.
- Plan: ad_189/scope_1458 $120; unallocated $0

### case_641: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for case_641: scope_1460 (eligible Hyderabad Telugu scope, max $120), scope_1461 (ineligible Pune scope), deliveries 2479, 2480 and 2481, and the ab-test_641 comparison, and its citations (outcome-report_5194/5196/5198, secondary-report_2490/2491/2492) point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_190 is $723.84/224 = $3.23 with 80/904 = 8.85% failure, ad_85 is $723.84/112 = $6.46 with 72/792 = 9.09%, and the plan correctly states that the test bundled the Telugu copy with the Shop Now to Learn More CTA, so the lift cannot be credited to the translation alone.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_190 in scope_1460, which is eligible with max_spend $120 and meets the 10% delivery-failure limit, while the cheaper Pune ad_86 is correctly excluded because scope_1461 is ineligible; the plan also answers both parts of the question (Telugu performance and what to credit to translation).
- Plan: ad_190/scope_1460 $120; unallocated $0

### case_642: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge weak: The plan's evidence_refs cite delivery_2483, outcome-report_5202, secondary-report_2494, and the ab-test record correctly, but the routing audit the question asked it to find was never returned by any tool; the 0-of-98 and 2-unresolved figures come from the request text and are labelled 'not a tool-returned report'.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 28 outcomes for $112.70 is $4.03 (delivery_2483) and 14 for $112.70 is $8.05 (delivery_2482), and the worst case of 2/100 = 2.0% with a best case of 0% follows from the audit's unresolved-checkout bounds. The copy-language claim is supported because the video, CTA 'Sign Up', audience, date and spend are held fixed in ab-test_642.
- **Decision**: checks pass. Judge pass: Funding ad_191 in eligible scope_1462 with the full $140 (the scope max) is the best available option, since ad_107 costs $8.05 per outcome and ad_108 is in ineligible scope_1463, and the worst-case 2.0% meets the <=2% limit, which leaves 2 tolerable additional misroutes as the request asked.
- Plan: ad_191/scope_1462 $140; unallocated $0

### case_643: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The plan retrieved the Spanish delivery (delivery_2486, outcome-report_5208), its pending misrouting report (secondary-report_2497, numerator null, denominator 100), the English control, and the completed A/B test, and the cited IDs match the records.
- **Reasoning**: checks pass. Judge weak: The arithmetic is correct (1/100 best case, 3/100 worst case, $4.03 vs $8.05 per outcome, 0.99% English rate), but the rationale contradicts itself mid-text ('tolerates 0 further misroutes' versus 'at most 1 additional misroute') and never clearly states that the 10/26 settlement falls after the 10/24 cutoff and cannot be used for today's authorization.
- **Decision**: checks pass. Judge pass: Allocating nothing is correct because the Spanish worst case of 3% (ad_191, secondary-report_2497) breaks the required 2% limit, and the plan leaves the $140 unallocated rather than spending against that rule.
- Plan: nothing funded; unallocated $140.0
