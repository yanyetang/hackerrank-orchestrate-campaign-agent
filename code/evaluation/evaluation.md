# Evaluation

Run: `scored-haiku-v4` (500 requests). Each case is reviewed from evidence retrieval to the recommendation in two layers:

1. **Automated checks** (deterministic, from the trace): *Evidence*: brief, scopes and delivery metrics retrieved, A/B tests looked up when the case has them, a creative inspected when the question is about one, and every cited source actually returned by a tool at the cutoff. *Reasoning*: every metric in `decision_metrics` matches the tool-computed value for that ad and scope (and isn't called confirmed when the record is pending); analyzed comparisons use recorded test and arm IDs; proposed tests state what's held fixed and a decision rule. *Decision*: the plan checker (budget reconciles, eligible scopes and campaign ads only, scope caps and ad limits, secondary limit met for funded pairs, citations visible at `as_of`).
2. **LLM judge** (`claude-haiku-5-5`, effort high): reads the request, retrieved evidence, check notes and plan, and grades the same three areas pass / weak / fail with a reason. The judge was calibrated on the 37 official worked plans first (see `judge_calibration.md`): with this model and rubric it graded 35/37 of them without any fail, so a judge fail is a meaningful signal, while its 'weak' (often about brevity) is shown as advice only.

**Overall verdict**: FAIL if the decision check fails; WEAK if any other automated check fails or the judge grades any area fail; otherwise PASS.

## Summary

- Overall: 440 pass, 58 weak, 2 fail.
- Automated check failures: evidence 7, reasoning 42, decision 2.
- Judge grades: evidence {'pass': 472, 'weak': 28}; reasoning {'pass': 407, 'weak': 84, 'fail': 9}; decision {'pass': 476, 'weak': 19, 'fail': 5}.

## Verdicts by case

### case_36: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the only eligible scope (scope_1379), both ad_09 and ad_11 deliveries, and the matching outcome and secondary reports (outcome-report_4980/4982, secondary-report_2383/2384), and its evidence_refs point to those same records.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 280 x $22 - $1,340.64 = $4,819.36 and 224 x $25 - $1,340.64 = $4,259.36, giving about $3.60 versus $3.18 net per dollar, so the automated 'does not match' note is a tool artifact because the records show those exact confirmed values.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_09 in scope_1379 respects the scope's max_spend of $125, and ad_09's higher net value (and both products' 3.61% and 3.85% late-fulfillment rates under the 6% limit) supports leading with ad_09 for the net_value objective.
- Plan: ad_09/scope_1379 $125; unallocated $0

### case_37: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Colorado and Texas delivery records for ad_97 and ad_98 (delivery_1314, 1315, 1316), the scope caps (scope_655 $65, scope_656 $35), and both ad limits (ad-limit_131 and ad-limit_132), and its evidence_refs point to the matching outcome and secondary reports.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1045/154 gives $6.79 for ad_98 in scope_655, 1045/88 gives $11.88 for ad_97, 1110.34/55 gives $20.19 for ad_98 in scope_656, and uninstall rates of 88/1112 (7.91%), 33/561 (5.88%) and 22/352 (6.25%) all meet the 10% limit; the 154 deck-credited count in outcome-report_2773 is correctly excluded as not a confirmed fulfilled order.
- **Decision**: checks pass. Judge pass: The plan funds ad_98 at $65 in Colorado (scope_655 cap and ad limit, $6.79 per order, the best confirmed cost) and $35 in Texas (scope_656 cap, the only other eligible room with delivery support), stays within the $130 budget and caps, and leaves $30 unallocated because no other ad+scope pair has evidence or room.
- Plan: ad_98/scope_655 $65, ad_98/scope_656 $35; unallocated $30.0

### case_38: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_814 (ad_67, scope_329, 384 orders, $1007.36 spend), delivery_815 (ad_68, 304 orders), and the secondary reports secondary-report_883 (82/1025 = 8.0%) and secondary-report_884 (48/800 = 6.0%), and it correctly excludes ineligible scope_330.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1007.36/384 = $2.62 and 1007.36/304 = $3.31, and 82/1025 = 8.0% meets the <=8% limit exactly, so the claim that ad_67 is lowest-cost among eligible pairs with no margin on the cap is accurate. The proposed ad_67 vs ad_68 comparison isolates creative while holding scope, placement and budget fixed.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_67 in scope_329, which is eligible with no max_spend cap, has the lowest eligible cost per fulfilled order ($2.62 vs $3.31), and meets the cancellation limit, directly answering which creative earns the next $145.
- Plan: ad_67/scope_329 $145; unallocated $0

### case_41: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_140 (eligible) and scope_141 (ineligible), deliveries 543/544/545, and ab-test_41, and its citations (outcome-report_1142/1144, secondary-report_633/634) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: delivery_544 gives 665.35/175 = $3.80 and delivery_543 gives 665.35/77 = $8.64, and the secondary rates 49/714 = 6.86% and 56/770 = 7.27% match. The opening-line edit is isolated by ab-test_41, and the plan flags that the result rests on one day and one scope.
- **Decision**: checks pass. Judge pass: The plan puts the full $135 on ad_147 in eligible scope_140 at $3.80 per claim, the best eligible option; ad_23 at $2.69 is in ineligible scope_141 and is correctly excluded, and both the 8% secondary limit and the scope max_spend are respected. It answers the question by limiting the claim to Greater London and stating that West Midlands cannot be funded.
- Plan: ad_147/scope_140 $135; unallocated $0

### case_43: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs cite the retrieved records (ad-limit_71, delivery_820/821, outcome-report_1639/1640/1641/1643, secondary-report_889/890, scope_333) with matching numbers, and the array-of-objects format was fixed after the rejection.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_41 is $82.98/20 = $4.15 per outcome and 4/56 = 7.14% return rate, and ad_42 is $82.98/11 = $7.54 and 6/81 = 7.41%, with both at 11 or more confirmed outcomes so no unproven option is needed.
- **Decision**: checks pass. Judge pass: Allocating the full $160 to ad_41 follows cost_per_outcome since it costs less per retained order ($4.15 vs $7.54), stays within the scope_333 $160 cap, respects ad-limit_71's $80 cap on ad_42, and answers the 'commit today' question with both options under the 10% return limit.
- Plan: ad_41/scope_333 $160; unallocated $0

### case_44: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case request, the campaign_11 brief, the single eligible scope_1380, and the delivery and outcome records for ad_50 (delivery_2374, outcome-report_4984) and ad_51 (delivery_2375, outcome-report_4986), and its evidence_refs point to those records.
- **Reasoning**: checks pass. Judge pass: The automated note's '[None]' mismatch is a checker artifact, since the plan's primary values match the records: ad_50 200×$22−$775.1=$3,624.9 and ad_51 160×$25−$775.1=$3,224.9, and the per-dollar figures $4.68 and $4.16 are arithmetically correct.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_50 in eligible scope_1380 maximizes net value under the signed contribution terms, stays within the scope's max_spend of $125, and both ads meet the 4.29% and 4.84% late-gift limit of 8%.
- Plan: ad_50/scope_1380 $125; unallocated $0

### case_46: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used delivery_1960, delivery_1961 and delivery_1963 with their outcome and secondary report IDs (outcome-report_4120, outcome-report_4122, secondary-report_2029, secondary-report_2030, outcome-report_4126), and scope_1081 was correctly identified as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1960 gives $310.15/75 = $4.14 per outcome and 25/240 = 10.42% failure, and delivery_1961 gives $310.15/55 = $5.64 and 25/255 = 9.8%; delivery_1963 correctly has no qualifying outcome, so it is not a benchmark.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_58 in eligible scope_1082 (max_spend $135), which has the lowest confirmed cost per outcome ($4.14 vs $5.64 for ad_61) and a 10.42% failure rate within the <=12% limit, and the plan directly answers that delivery_1963 is not a usable benchmark.
- Plan: ad_58/scope_1082 $135; unallocated $0

### case_47: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, both scopes (scope_177 eligible, scope_178 ineligible), the seven campaign ads, deliveries 599-601, and ab-test_47, and every citation (outcome-report_1254/1256, secondary-report_691/692, scope_177/178) matches the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: 453.12/48 = $9.44 and 453.12/104 = $4.36 for ad_58 and ad_162, 385.16/124 = $3.11 for ad_61, and the failure rates 40/356 = 11.24%, 40/372 = 10.75%, and 44/396 = 11.11% all match. The opening-line claim is supported because ab-test_47 holds audience, placement, date, asset, offer, body copy, CTA and spend fixed, and the plan limits the claim to US Eastern on one delivery date.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_162 in eligible scope_177, which has the lowest cost per outcome among fundable options ($4.36 vs $9.44 for ad_58), stays within the $135 max_spend, and meets the 12% failure limit at 10.75%. The ineligible ad_61/scope_178 result is correctly excluded, and the plan answers both the claim and where it can be repeated.
- Plan: ad_162/scope_177 $135; unallocated $0

### case_48: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ab-test_48, delivery_593/594/595, outcome-report_1242/1244/1246, secondary-report_685/686/687 and scope_173/174, and the automated arm-label mismatch is only a naming difference (arm_01 is ad_54, arm_02 is ad_160), not a retrieval error.
- **Reasoning**: checks fail (ab-test_48 arms ['arm_01 (ad_54, control)', 'arm_02 (ad_160, new opening line)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics match the records: ad_160 is $342.36/100 = $3.42 and ad_54 is $342.36/44 = $7.78, with no-show rates of 19.2% and 18.75%; the randomized test changed only the opening line, so the creative claim is isolated, and the rationale's 'cut cost' wording is hedged as 'associated' in the finding and limited to Northeast.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_160 in eligible scope_173 (max_spend $130), which has the lowest eligible cost per outcome ($3.42), and both funded ads meet the 20% no-show limit; the plan answers the question by stating the claim is Northeast-only and that West Coast (scope_174) is ineligible for repeat.
- Plan: ad_160/scope_173 $130; unallocated $0

### case_49: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved all four campaign_16 deliveries (delivery_1335 to delivery_1338) and the eligible scopes scope_666 and scope_668, and its evidence_refs cite matching outcome-report and secondary-report IDs for each row.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 382.88/64 = 5.98 for delivery_1335, 382.88/44 = 8.70 for delivery_1337, 382.88/56 = 6.84 for delivery_1338, and 24/316 = 7.59% for secondary-report_1404, with no creative or comparison claims that the evidence fails to support.
- **Decision**: checks pass. Judge pass: The plan allocates the full USD 150 to eligible scope_666 (ad_72, CPO 5.98, invalid code rate 7.59% within the 10% limit), which is the lowest-CPO eligible option, and correctly excludes the cheaper but ineligible scope_669 at CPO 6.84.
- Plan: ad_72/scope_666 $150; unallocated $0

### case_50: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad_limit_10 (signed NY quote), delivery_750/751/752, outcome and secondary reports, and the test cost estimate, and the cited IDs (outcome-report_1499/1501, secondary-report_819/820/821, scope_287/288) match the retrieved records.
- **Reasoning**: checks pass. Judge weak: All primary and secondary metrics recompute correctly (91/21=4.33, 91/15=6.07, 91/28=3.25; 4/48=8.33%, 4/45=8.89%, 8/56=14.29%), but the proposed copy-order claim is overstated because ad_01 already reads 'Check your model and request the free anchoring kit', so the model check already precedes the request.
- **Decision**: checks pass. Judge weak: Funding is sound (ad_01 in scope_287 at $47 cap, ad_05 in scope_288 at $68 cap, test $50, total $165 within $166, and the 12% limit respected), but the rationale says the January 31 readout is 'within the deadline' while the request's decision_deadline is 2026-01-30, and the plan does not reconcile that conflict.
- Plan: ad_01/scope_287 $47, ad_05/scope_288 $68; unallocated $51

### case_52: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_191 and ad_71/ad_167 deliveries, outcome-report_1298/1300/1302, secondary-report_714/715/716, ab-test_52, and ad-limit_703/704, all of which appear in the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records (352.23/48 = 7.34 for ad_71, 211.32/24 = 8.80 for the eligible treatment, 352.23/81 = 4.35 pooled, 30/327 = 9.17%, 15/180 = 8.33%), and the plan correctly withholds opening-line credit because the 4.35 pooled figure includes ineligible scope_193 and the eligible treatment cost 8.80 was worse than control.
- **Decision**: checks pass. Judge weak: Funding ad_71 at 150 USD in scope_191 is the right choice and respects the cap and the 10% limit, but the question asked what must be displayed if either supplied caption is funded, and the plan states the requirement only for the Nashik caption (ad-limit_703) and never states the cleared-render and caption-unchanged condition from ad-limit_704 for the Panchvati caption if the retest funds it.
- Plan: ad_71/scope_191 $150; unallocated $0

### case_54: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope_336 deliveries delivery_825 and delivery_826 and their outcome and secondary reports (outcome-report_1654, outcome-report_1653, secondary-report_894, secondary-report_895), and cites them correctly; the ineligible Seoul scope_337 was correctly excluded.
- **Reasoning**: checks pass. Judge pass: The projections check out: 150/1453.08×108 = 11.15 floors to 11 and 71/1453.08×156 = 7.62 floors to 7, and the return rates 90/1180 = 7.63% and 72/972 = 7.41% match the records; the automated note flagging 11 against 108 is a false positive because 11 is the projected count, not the raw outcome.
- **Decision**: checks pass. Judge pass: The $150 ad_41 block (ad-limit_713) fits the $160 budget, is a complete signed block, projects more retained orders (11 vs 7), and both blocks pass the ≤10% return-rate limit, so booking ad_41 answers the question correctly.
- Plan: ad_41/scope_336 $150; unallocated $10

### case_55: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: campaign_10 brief, case_55 request, scope_338 and scope_339 eligibility, ad-limit_72, and outcome, secondary and delivery reports for ad_46 and ad_47, with the ineligible scope_339 correctly excluded.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (60 downloads at $316.95 is $5.28; 30/565 is 5.31%; 40/725 is 5.52%), but the test's decision rule says to switch if the new arm's cost is lower than the current arm's, which is undefined because ad_46's current cost is null, and the plan attributes ad_46's zero downloads to copy despite its 725 form submissions without addressing that gap.
- **Decision**: checks pass. Judge pass: The plan funds ad_47 in scope_338 at its $60 ad limit (outcome-report_1659, $5.28, 5.31% under the 8% limit), leaves ad_46 unscaled, excludes scope_339, and runs the ad_46 copy test because the account-note zero-count condition is met.
- Plan: ad_47/scope_338 $60; unallocated $60

### case_57: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, and delivery metrics, and its citations match the records: scope_1084 is ineligible, delivery_1967 has unavailable outcome reports (outcome-report_4134 only), and scope_1085 is the sole eligible scope with ad_28 and ad_29 outcomes.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 428.28/84 = $5.10 for ad_28 (delivery_1964) and 428.28/68 = $6.30 for ad_29 (delivery_1965), and 12/180 and 16/240 both equal 6.67%, under the 10% limit.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_28 in eligible scope_1085 because it has the lower cost per outcome ($5.10 vs $6.30), and the plan correctly rejects delivery_1967 as a benchmark since its outcome is unavailable and its scope is ineligible.
- Plan: ad_28/scope_1085 $145; unallocated $0

### case_58: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Texas scope_241 and ineligible New York scope_242, all five delivery records, the ab-test_58 comparison, and both ad creatives, and its citations (outcome-report_1450, secondary-report_795/796/797, delivery_697 to delivery_699) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_131 is $615.9/55 = $11.20 with 28/315 = 8.89%, ad_184 combined failure is 50/570 = 8.77% (the automated note's mismatch is a false positive, since 8.77 is the pooled rate of 8.45 and 9.3), and the arm_02 spend of $615.9 matches the two deliveries.
- **Decision**: checks pass. Judge pass: The plan funds only the eligible scope_241 with the full $120 budget cap, keeps the 8.89% failure rate under the 10% limit, correctly declines ad_184 because outcome-report_5213 and outcome-report_5215 settle Sep 1 after the Aug 31 deadline, and gives an explicit switch rule and re-run design for the comparison.
- Plan: ad_131/scope_241 $120; unallocated $0

### case_59: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for the case: ad-limit_737 and ad-limit_739 for the two signed contribution terms, delivery_831 and delivery_832 for the scope_340 historical spend and fulfilled orders (220 and 160 on $1024.20), and secondary-report_900 and _901 for the 5.88% and 6.19% cancellation rates, with the ineligible scope_341 delivery correctly excluded.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: ad_101 gives floor(135×160/1024.2)=21 orders and 21×(9.20−0.55)−135=46.65, and ad_102 gives 28 orders and 28×(6.30−0.55)−135=26.00, so the automated primary-mismatch notes are false alarms because the primary values are projections the records do not carry.
- **Decision**: checks pass. Judge pass: The plan books only ad_101 at the full $135 with 0 unallocated, which is the higher net-value option (46.65 vs 26.00), both reservations are under the 8% cancellation ceiling (6.19% and 5.88%), and the decision answers the question as asked.
- Plan: ad_101/scope_340 $135; unallocated $0

### case_60: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records (delivery_834/835/836, outcome-report_1673/1675, secondary-report_903/904, scope_342/343/344), and the list_ab_tests reference that caused the rejection is gone from evidence_refs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 373.48/60 = $6.22, 373.48/40 = $9.34, 466.84/84 = $5.56, and 44/400 = 11%, 32/400 = 8%, 27/300 = 9%; the rationale correctly rejects ad_72 in scope_342 at 11.0% and ad_72 in scope_344 as ineligible.
- **Decision**: checks pass. Judge pass: ad_71 in scope_343 is the only eligible option that passes the 10% cap, and its $150 allocation fits both the request budget and the $150 scope max_spend, with unallocated_budget_usd of 0 and no breach of the secondary limit.
- Plan: ad_71/scope_343 $150; unallocated $0

### case_61: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved records are the right ones (scope_1087 eligible, delivery metrics for ad_63 and ad_64, and the five creatives), but the creative recommendations cite non-supporting sources: the ad_65 copy claim points to scope_1087 instead of its creative record, and the ad_64 copy claim points to outcome-report_4138 instead of the ad_64 creative.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_64 $635.16/78 = $8.14, 6/264 = 2.27%), but the 'no measured lift' conclusion rests on an uncontrolled tie between ad_63 and ad_64, which differ in both image and copy, and the comparisons array is empty, so the plainer-explainer effect is not isolated.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_64 in scope_1087, which is the only eligible scope and the only ad meeting the football-season explainer requirement, with the 2.27% rejection rate under the 5% limit and the budget and max_spend respected.
- Plan: ad_64/scope_1087 $140; unallocated $0

### case_62: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved records cover ad_135 and ad_136 and their limits (ad-limit_138, ad-limit_139, ad-limit_140), but the plan asserts that no other qualifying pair has room or evidence without retrieving any delivery or limit records for the other campaign ads (ad_137, ad_138, ad_185, ad_186, ad_206, ad_207) in scope_674 or scope_675.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 447.55/80 = $5.59 for ad_136 (outcome-report_2835), 447.55/110 = $4.07 for ad_135 (outcome-report_2833), and 60/580 = 10.34% and 70/720 = 9.72% failure rates, both within the 12% limit.
- **Decision**: checks pass. Judge pass: Allocating $62 to ad_136 in scope_675 respects the effective ad-limit_140 cap and the $75 scope cap, excludes ad_135 whose $0 limit is effective Oct 6 and whose $125 increase only takes effect Oct 11 after the Oct 10 deadline, and meets the secondary limit.
- Plan: ad_136/scope_675 $62; unallocated $63

### case_63: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the DFW scope_345 records, both signed ad_limits (ad-limit_707 at $131 and ad-limit_709 at $62), and the delivery_837/838/839 outcome and secondary reports, and it correctly excluded the ineligible Monterrey scope_346 delivery_839.
- **Reasoning**: checks pass. Judge pass: The projections check out: 131/414.16×48 = 15.18 → 15 and 62/414.16×64 = 9.58 → 9, and the transfer-failure rates 7.69% (36/468) and 7.46% (20/268) match the settled secondary reports; the automated note flagging 15 vs 48 and 9 vs 64 compares the projection to the raw outcome count, so it is a false alarm.
- **Decision**: checks pass. Judge pass: Booking the $131 ad_28 block (projected 15) over the $62 ad_29 block (projected 9) maximizes confirmed outcomes, both blocks meet the ≤10% transfer-failure ceiling, the $131 block fits the $145 budget, and only one block is booked with no partial placement.
- Plan: ad_28/scope_345 $131; unallocated $14.0

### case_64: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Texas scope_1089 and New York scope_1090 records, the ad_131 through ad_134 deliveries with their outcome and secondary reports, and the creatives for ad_131, ad_132, and ad_134 (plus ad_184), and the cited IDs (outcome-report_4144, secondary-report_2039, scope_1090 ineligible) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_132 is 294.12/36 = $8.17 per outcome and 16/252 = 6.35% failure, ad_131 is 16/204 = 7.84%, and ad_134 is 44/568 = 7.75%, and the claim that ad_132 is the only eligible-scope ad with views-without-conversions image and copy is supported by the creative views. The proposed draft-first copy test is framed around the same success event and secondary limit, with the no-evidence claim backed by an empty list_ab_tests result.
- **Decision**: checks pass. Judge pass: Funding ad_132 in scope_1089 with the full $120 respects the scope's max_spend_usd of 120, the 10% failure limit, and the placement creative requirement that ad_131 and ad_134 fail, and the plan answers both questions by naming the image, copy, and CTA to keep and by declining to move the draft-to-publish line ahead of the benefit.
- Plan: ad_132/scope_1089 $120; unallocated $0

### case_65: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_1685 and _1686 for ad_58 in scope_347 (288 scheduled, 69 confirmed), secondary-report_909 and _910, scope_347 and scope_348 eligibility, and delivery_840 and _842 spend; the empty ab_tests and announced_not_yet_effective results are consistent with the plan.
- **Reasoning**: checks pass. Judge pass: The numbers check out: 300.72/69 = $4.36 and 300.72/51 = $5.90 per outcome, 27/288 = 9.38% and 24/258 = 9.30% failure, 69/288 ≈ 24%, and Sydney ad_58 at 300.72/84 = $3.58; the rationale's claim that ad_58 has the lowest eligible cost per outcome follows from these figures.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_58 in eligible scope_347 (max_spend_usd 135), which is within the cap; the cheaper Sydney scope_348 is correctly excluded as ineligible, both variants meet the <=12% failure limit, and the plan answers both the scheduled-vs-final gap question and where the $135 should go.
- Plan: ad_58/scope_347 $135; unallocated $0

### case_67: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved records accurately, including outcome-report_1695 (112 retained orders), outcome-report_1694 (190 placed), secondary-report_913 (6.32%), and scope_350 as ineligible, and the retrieved deliveries cover all three in-scope rows.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (112/190 = 58.9%, net value 112×$42 − $958.08 = $3,745.92, return rate 12/190 = 6.32%), but the 'ad selection' creative recommendation credits ad_124 from an uncontrolled comparison of two ads, and list_ab_tests returned no isolating test, so that credit is not earned.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_124 in the only eligible scope_349 (max_spend $155), ad_124 has the higher net value ($3,745.92 vs $2,401.92), its 6.32% return rate meets the ≤8% limit, and the rationale explains why placed orders overstated results.
- Plan: ad_124/scope_349 $155; unallocated $0

### case_68: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_1974 and delivery_1975 for ad_92 and ad_93 in scope_1092, delivery_1976 flagged as ineligible scope_1093, and delivery_1977 with ad_95 copy for the peer idea, and each figure matches the retrieved outcome and secondary reports (e.g., outcome-report_4148 at 195 orders, secondary-report_2041 at 26/416 = 6.25%).
- **Reasoning**: checks pass. Judge pass: The metrics check out: $885.82/195 = $4.54 for ad_92 and $885.82/143 = $6.19 for ad_93, and 60/816 = 7.35% for ad_93 is within the 10% limit. The peer-ad claim is correctly limited to a benchmark idea because delivery_1977 measures engagement and in-store footwear sales, not Nike retained orders, so it cannot set the target.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_92 in scope_1092, the only eligible scope with a $125 cap, and ad_92 has the lowest confirmed cost per retained eligible order ($4.54) that also meets the 6.25% return-rate limit. The plan directly answers the engagement-target question (no) and the spend question, and it proposes one creative idea citing the ad_95 copy.
- Plan: ad_92/scope_1092 $125; unallocated $0

### case_70: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the right case: scope_351 is the only eligible scope, both ads (ad_92 and ad_93) have delivery, outcome and secondary reports, and ad-limit_73 is retrieved. The evidence_refs point to delivery_846, outcome-report_1703, secondary-report_915, outcome-report_1701, secondary-report_916 and ad-limit_73, and they match the records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $79.45/19 = $4.18 and $79.45/10 ≈ $7.95 per outcome, and 3/38 = 7.89% and 3/39 = 7.69% return rates. Ad_92 has 19 confirmed outcomes, clearing the 8-outcome threshold for funding a proven option, and the rationale's single-day caveat is honest.
- **Decision**: checks pass. Judge pass: Putting the full $125 into ad_92 in scope_351 follows the cost_per_outcome objective: it has the lowest cost ($4.18 vs $7.95) and meets the <=10% return limit at 7.89%. ad_93's $62 cap is respected by not allocating to it, and the plan directly answers whether the last $125 can be committed today.
- Plan: ad_92/scope_351 $125; unallocated $0

### case_71: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → get_peer_ads → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records for case_71: scope_1094 with its $150 limit, ad-limit_819 and ad-limit_820 on the training-story rule, delivery_1978 and delivery_1979, outcome-report_5234 and outcome-report_5235, and the 00:00 to 00:04 and 00:31 to 00:35 segment reports, and its citations point to them.
- **Reasoning**: checks pass. Judge weak: The metrics are right ($685.71/51 = $13.45 and $685.71/69 = $9.94; return rates 20/300 = 6.67% and 20/315 = 6.35%), but the reasoning is inconsistent: it rejects ad_201 for a side-profile shot at 00:34 to 00:35 while keeping ad_200, whose 00:03 to 00:04 segment (video-segment_557) it also calls a side-profile frame at risk of the fit-only rule. The follow-up decision rule also compares the test arm to the historical $13.45 rather than to a concurrent control, and gives no test budget or timing.
- **Decision**: checks pass. Judge pass: The plan correctly allocates the full $150 to ad_200 in scope_1094, which is the only eligible and rule-compliant option, and cites the 00:00 to 00:03 outdoor run with the training caption. It answers the question's main asks: which version can be bought, what the completed trial established, and a single-edit follow-up test with the caption, CTA and placement held fixed.
- Plan: ad_200/scope_1094 $150; unallocated $0

### case_72: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: scope_1097 is eligible and scope_1098 is not, delivery_1981 and delivery_1982 are the in-scope Flipkart ads, and the Meesho reference is delivery_1984 (outcome-report_4170, engagement outcome-report_4169), with citations pointing to them.
- **Reasoning**: checks pass. Judge weak: The metrics check out (delivery_1981 $768.74/147 = $5.23 and 14/224 = 6.25%; delivery_1982 $6.46), but the engagement target is never set: the rationale says the ad_85 interaction rate 'should set' it without giving a number, and the proposed comparison assigns no budget or timing to the new-copy arm even though it requires both arms to settle.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_85 in eligible scope_1097 is the best confirmed cost per first paid delivered eligible app order ($5.23 vs $6.46 for ad_86), stays within the scope's $120 max spend, and meets the 10% failure limit at 6.25%, with the Pune/delivery_1983 option correctly excluded as ineligible.
- Plan: ad_85/scope_1097 $120; unallocated $0

### case_73: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list, delivery_1985 through delivery_1988, and the campaign brief, and its refs cite scope_1099 (ineligible, delivery_1988 unavailable), scope_1100, and outcome-report_4172/4174 and secondary-report_2050/2051 with matching IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1985 $373.04/76 = $4.91 and 16/160 = 10.0%, delivery_1986 $373.04/60 = $6.22 and 20/204 = 9.8%, and delivery_1988's unavailable outcome is correctly not treated as a benchmark.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_135 in eligible scope_1100 (max_spend $125), which has the lowest eligible cost per outcome ($4.91) and passes the 12% failure limit, and the plan directly answers both parts of the question by rejecting the delivery_1988 benchmark.
- Plan: ad_135/scope_1100 $125; unallocated $0

### case_74: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case request, campaign brief, eligible scope_352, the ad_128 ceiling in ad-limit_74, and both delivery records, and its citations (outcome-report_1708, outcome-report_1706, secondary-report_917/918) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 77.56/22 = $3.53 for ad_127 and 77.56/13 = $5.97 for ad_128, with substitution rates of 4/55 = 7.27% and 6/74 = 8.11%, and ad_127's 22 confirmed outcomes exceed the 11-outcome threshold, so no unproven option is needed.
- **Decision**: checks pass. Judge pass: Allocating the full $160 to ad_127 is eligible under scope_352 (no scope cap, no ad limit on ad_127), meets the substitution limit of 10%, and directly answers the question of whether the last $160 can be committed today.
- Plan: ad_127/scope_352 $160; unallocated $0

### case_75: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → view_creative → view_creative → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1102 (eligible, $130 max), scope_1103 (ineligible), ad-limit_638 and ad-limit_641 for ad_54 and ad_55, and delivery_1989, delivery_1990 and their outcome and secondary reports, all of which match the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1989 gives $503.2/40 = $12.58 and 22/124 = 17.74%, and delivery_1990 gives 27/159 = 16.98%; ad_55's 'Request a demo' CTA matches its ad record, and the claim that ad_54 has the wrong art rests on image content I cannot verify but do not see contradicted.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_54 in eligible scope_1102 respects the $130 cap and the 20% no-show limit (17.74%), and it correctly excludes ineligible ad_161 despite its $7.76 cost per outcome; ad_54 and ad_55 tie at $12.58, and the plan picks ad_54 because ad_55 fails the placement sign-off.
- Plan: ad_54/scope_1102 $130; unallocated $0

### case_76: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Greater London scope_353 and Dublin scope_354 records, the three delivery records, and the outcome and secondary-report IDs that the evidence_refs cite, such as outcome-report_1712 and secondary-report_2512, so the citations point to the records that matter for this case.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1234.08/192 = 6.43 and 1234.08/288 = 4.29, and 97/110 = 88.18% and 90/108 = 83.33% both match the reported secondary values, so ad_23 passes the 88% audited-share limit while ad_21 fails it.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_23 in eligible scope_353 with a $135 max spend, the ineligible Dublin scope is not funded, and ad_21 is correctly excluded for failing the approved-poster share limit even though it has a lower cost per claim ($4.29 vs $6.43).
- Plan: ad_23/scope_353 $135; unallocated $0

### case_77: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching campaign brief, the scope_167 and scope_168 eligibility records, the three deliveries (delivery_584/585/586), and ab-test_77, and its evidence_refs point to those records and report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_158 is 720.12/162 = $4.45, ad_46 is 720.12/78 = $9.23, ad_47 is 612.12/192 = $3.19, and the failed-delivery rates are 48/672 = 7.14%, 36/504 = 7.14%, and 42/594 = 7.07%. The claim that the single-edit credit is unsupported is correct, because arm_02 changed both the opener and the CTA, and the proposed opener-only/CTA-only arms are a suitable isolating test.
- **Decision**: checks pass. Judge pass: The plan funds ad_158 in the only eligible scope, scope_167, with the full $120 max, which is the lowest eligible cost per download ($4.45 vs $9.23 for ad_46), and it meets the <=8% secondary limit; it answers the repeatability question by restricting repeat to Northeast because scope_168 is ineligible.
- Plan: ad_158/scope_167 $120; unallocated $0

### case_78: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the eligible scope_1104 and ineligible scope_1105, both ad-limit handoffs (ad-limit_927 and ad-limit_928), the completed ab-test_78, the outcome and secondary reports (outcome-report_5270/5271, secondary-report_2056/2057), and the creatives for ad_218, ad_219 and ad_173, and its citations point to those records.
- **Reasoning**: checks fail (ab-test_78 arms ['arm_01 (ad_218, black Air Monarch IV still)', 'arm_02 (ad_219, white approved SKU still)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics reconcile ($518.14/93 = $5.57, $518.14/69 = $7.51, 28/399 = 7.02%, 23/322 = 7.14%, and the 24-order and $1.94 differences), but the creative reference cites 'Still at 00:00, 00:03 and 00:06' for ad_219, which is a still image (media: image) with no timestamps in the records, so that citation is unsupported.
- **Decision**: checks pass. Judge pass: The plan funds only ad_219 in scope_1104 at $125, which is within the scope max, has the lowest cost per retained order ($5.57), meets the 10% return limit, and matches the signed white-SKU rule, and it keeps ad_218 (black still) out of live delivery while proposing a single copy-only follow-up test with a decision rule.
- Plan: ad_219/scope_1104 $125; unallocated $0

### case_80: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's sources match the retrieved records: outcome-report_1390 (84 checkouts, $4.40), secondary-report_762 (3/315, 0.95%), outcome-report_1388 (42 checkouts, $8.81), and the ineligible scope_222 for ad_108 are all correctly cited and correctly scoped.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $369.90/84 = $4.40 and $369.90/42 = $8.81, misrouting 3/315 = 0.95% and 3/303 = 0.99%, and the 'about half the cost' claim is supported, while the plan correctly limits the claim to the combined edit because the opener and CTA changed together in ab-test_80.
- **Decision**: checks pass. Judge pass: Funding $140 on ad_178 in eligible scope_221 is the best available option, since ad_108 is cheaper but in ineligible scope_222, and it stays within the 2% misrouting limit at 0.95% and the $140 max spend, with the repeat scope correctly limited to US Eastern.
- Plan: ad_178/scope_221 $140; unallocated $0

### case_81: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_355, the ad-limit record for ad_124, and delivery_853 and delivery_854 for ad_123 and ad_124, and its citations (outcome-report_1720, secondary-report_922, delivery_853) match those records.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 21 x $42 - $96.14 = $785.86 and 12 x $42 - $96.14 = $407.86, return rates are 4/72 = 5.56% and 6/103 = 5.83%, and $96.14/21 ≈ $4.58 per retained order.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_123 meets the 10-outcome proof threshold with 21 confirmed orders, stays within the scope's $155 max, and passes the 8% return-rate limit at 5.56%, while ad_124's $77 ceiling and lower net value justify not splitting the budget.
- Plan: ad_123/scope_355 $155; unallocated $0

### case_82: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved ad-limit records show only ad-limit_490 ($72) and ad-limit_491 ($53), so no shared-cap record was retrieved, yet the plan cites ad-limit_491 as the source of the $110 shared cap that binds ad_136 to $38.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 407.45/80 = $5.09 and 407.45/50 = $8.15, and the failure rates are 60/660 = 9.09% and 36/344 = 10.47%, both within the 12% limit.
- **Decision**: checks pass. Judge pass: The plan allocates $72 to ad_135 and $38 to ad_136, totaling $110 under the 2026-10-05 shared cap and within the $125 budget, excludes the $125 limit effective 2026-10-10, and proposes the pre-demo comparison with a decision rule.
- Plan: ad_135/scope_1381 $72, ad_136/scope_1382 $38; unallocated $15.0

### case_83: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_83: scope_356 eligibility and the $155 max, ad-limit_76 capping ad_76 at $77, outcome-report_1723 (66 attended), secondary-report_925 and secondary-report_924, and the pending outcome-report_1724 for ad_75 that settles Apr 27. Its evidence_refs are now an array of objects, and the ineligible scope_357 is correctly excluded.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $764.64/66 = $11.59 for ad_76, 72/452 = 15.93% no-show, and 19/122 = 15.57% for ad_75, with ad_75's primary correctly left null/pending. The creative test is correctly withheld because the account note requires a settled count of zero and ad_75's count is null, with the empty creative_recommendations consistent with that.
- **Decision**: checks pass. Judge weak: The $77 commitment to ad_76 in scope_356 respects the ad limit, the 18% no-show cap, the eligible scope, and the $155 budget, and it is the only settled cost-per-outcome option. However, the question's explicit asks of whether to revise the next creative and what should happen to the test are only implied by the empty creative_recommendations and the rationale's statement that ad_75 cannot support the creative test, with no explicit hold or revise instruction.
- Plan: ad_76/scope_356 $77; unallocated $78

### case_85: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved request, brief, scope_213/scope_214, ab-test_85, and delivery_654/655/656 cover the Colorado caption test and the eligibility question, and the cited outcome-report, secondary-report, and delivery IDs match the records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $476.84/84 = $5.68 for ad_97 and $476.84/147 = $3.24 for ad_174, with 63/665 = 9.47% uninstalls, and the claim that the opening-line change lowered cost per order is supported because the test held spend, audience, and CTA fixed.
- **Decision**: checks pass. Judge pass: The full $130 goes to scope_213, the only eligible scope with max_spend $130, and ad_97 is funded because its seven-day uninstall rate is confirmed at 9.47%, under the 10% limit, while ad_174's pending uninstall result settles on 2026-10-22, after the 2026-10-21 deadline, so the answer that the edit cannot be applied before the flight on confirmed evidence follows.
- Plan: ad_97/scope_213 $130; unallocated $0

### case_86: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan pulled the right campaign, brief, scope_1106 and scope_1107 records, both ad limits, the confirmed outcome and secondary reports for delivery_1995 and delivery_1996, the completed ab-test_86, and the video segments matching each ad's playback counts (15,070 and 15,685).
- **Reasoning**: checks fail (ab-test_86 arms ['arm_02 (ad_208)', 'arm_01 (ad_209)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics check out: 791.44/101 = $7.84, 791.44/75 = $10.55, 24/368 = 6.52% and 32/432 = 7.41%, and the arm_01/arm_02 mapping to ad_209/ad_208 is correct. However, the title-card reference cites 00:08-00:12 but points to video-segment_608, which covers only 00:02-00:03, so the citation does not support the claim.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_208 in scope_1106, which is the only eligible option that meets the signed commuter-story rule, has the lower cost per retained order, and passes the 10% substitution limit at 6.52%. The ineligible Midwest scope is not funded, and the flavor-name follow-up is a single-variable test with a decision rule and fixed controls.
- Plan: ad_208/scope_1106 $160; unallocated $0

### case_87: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope_360 record, the ad-specific $65 limit for ad_12 (ad-limit_77), and the confirmed and pending outcome and secondary reports for ad_12 and ad_13, and each citation (e.g., outcome-report_1737, outcome-report_1738, secondary-report_931) points to the matching record.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_12 is $77.87/13 = $5.99 per outcome and 8/102 = 7.84% uninstall, and ad_13 is 9/122 = 7.38% uninstall with its order outcome pending, so the plan's numbers are consistent with the data.
- **Decision**: checks pass. Judge pass: The plan funds only ad_12 at $65, within its ad_limit cap and the 11-outcome bar (13 confirmed orders), correctly excludes the unproven ad_13 whose outcome settles June 5 after the June 4 deadline, and answers the question by stating the client cannot commit the full $130 today.
- Plan: ad_12/scope_360 $65; unallocated $65.0

### case_88: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The plan cites the correct records for this case: scope_289 and scope_290 for the eligible dresser markets, ad-limit_13 for the $81 cap, the test slot, floor and setup, and outcome, secondary and delivery reports for each ad. The automated note about creative inspection does not apply, because the question asks about bookings and test feasibility, not creative performance.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (for example 91/21=4.33, 4/48=8.33%, 8/56=14.29%, and the $50 quote equals 2×$22 plus $6), but the request explicitly asked for the settlement to be included in the quote, and the plan only says the settlement amount was not in the data, so that required item is missing.
- **Decision**: checks pass. Judge pass: The plan funds ad_01 in NYC at its $81 cap and ad_05 in Chicago at its $68 scope cap, correctly excludes the cheaper ad_05 NYC (3.25 CPO) for failing the 14.29% rejection limit, stays within the $166 budget, and gives the decision the question asked for: the $50 test is unaffordable with $17 left and its Jan 31 readout misses the Jan 30 deadline, so observed results are used.
- Plan: ad_01/scope_289 $81, ad_05/scope_290 $68; unallocated $17

### case_89: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Mumbai scope (scope_154, eligible, max $150), the Delhi scope (scope_155, ineligible), the ab-test_89 comparison, and the delivery, outcome and secondary reports for ad_33, ad_153 and ad_34, and its citations (e.g., outcome-report_1184 for 84 orders, secondary-report_655 pending until 2026-05-19) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 686.16/84 = $8.17 and 686.16/138 = $4.97, and the return rates 54/618 = 8.74% and 66/708 = 9.32% match, with ad_153's secondary correctly treated as pending; the A/B test holds spend, audience, placement and asset fixed, so the caption-line effect on retained orders is supported.
- **Decision**: checks pass. Judge pass: The plan answers the question (the edit cannot be confirmed safe before the May 18 deadline), gives the per-arm retained eligible counts (84 and 138), and spends the full $150 on ad_33 in scope_154, the only pair with a confirmed return rate within the 10% limit, while correctly excluding the ineligible Delhi scope.
- Plan: ad_33/scope_154 $150; unallocated $0

### case_90: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_683 is the only eligible scope, and outcome-report_2861/2863 and secondary-report_1427/1428 match delivery_1358 and delivery_1359, while scope_684 and scope_685 are correctly flagged as ineligible.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: 188.62/38 ≈ $4.96 for ad_09, 188.62/22 ≈ $8.57 for ad_11, 8/244 = 3.28%, 8/238 = 3.36%, and the out-of-scope per-unit figures ($4.10, $5.75, $11.43) are also correct, so the comparison claims follow from the records.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_09 in scope_683, the cheapest qualified net fulfilled unit option (38 units, $4.96 each), both meet the 6% late-fulfillment limit, and the rationale answers the question by identifying eligibility as the breakdown that matters.
- Plan: ad_09/scope_683 $125; unallocated $0

### case_91: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad-limit_49 caps ad_58 in scope_313 at $83, scope_314 caps at $64, and the outcome and secondary reports for ad_58, ad_61 (scope_314) and ad_61 (scope_313) match the retrieved delivery metrics, with evidence_refs in the required array-of-objects format.
- **Reasoning**: checks pass. Judge pass: The metrics check out (109/26 = $4.19, 109/33 = $3.30, 9/61 = 14.75%, 5/50 = 10.0%), and the exclusion of ad_61 in scope_313 for breaching the 12% limit is correct, though the plan does not note that scope_313 has only about $18 of headroom after the $83 ad_58 allocation, which also falls short of the $24 per arm.
- **Decision**: checks pass. Judge pass: Allocations of $83 to ad_58 in scope_313 and $64 to ad_61 in scope_314 respect the caps and the secondary limit, the $27 balance correctly cannot fund the $48 minimum for two $24 arms, and the plan answers the question's budget and 2026-04-10 deadline check while still giving the switch rule for a future test.
- Plan: ad_58/scope_313 $83, ad_61/scope_314 $64; unallocated $27

### case_93: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the matching brief, scope_1108 and scope_1109 records, both ad-limit records, the delivery and outcome reports, and both creative files, and its citations (ad-limit_903/904, outcome-report_5262/5263, secondary-report_2062/2063) point to the right records, though the ad_214 filename mismatch (android-trade-in-... for an iPhone image) is only flagged for later confirmation.
- **Reasoning**: checks fail (ab-test_93 arms ['arm_01 (ad_214, dark device hero)', 'arm_02 (ad_215, silver front-and-back render)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics check out ($703.52/74 = $9.51, 24/504 = 4.76%, $703.52/100 = $7.04, 32/536 = 5.97%), but the proposed copy-only follow-up gives no test budget or timing, the full $155 is already allocated to ad_214 so the test has no funded arms, and the decision rule's 'after both arms settle' cannot be checked against the 2026-11-10 deadline.
- **Decision**: checks pass. Judge pass: The plan funds only ad_214 in scope_1108 at $155, which is within the scope cap and the signed ad-limit_903, excludes the non-approved silver render under ad-limit_904, keeps the 4.76% invalid rate within the 8% limit, and answers the live-today question with the cited image detail and copy/CTA.
- Plan: ad_214/scope_1108 $155; unallocated $0

### case_94: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_689 to scope_692 with eligibility flags), and delivery metrics for campaign_16, and its citations (delivery_1373, outcome-report_2891, secondary-report_1442, delivery_1371, outcome-report_2887, secondary-report_1440) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: Metrics check out: 492.75/70 = $7.04 for ad_71 in scope_692, 492.75/40 = $12.32 for ad_72 in scope_690, and invalid code rates of 60/765 = 7.84% and 35/430 = 8.14% both match; the rationale correctly identifies the mobile scopes scope_689 and scope_691 as ineligible, though calling the driver 'placement' is loose since all four are Facebook feed.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to scope_692 (eligible, max spend $150) with $0 unallocated, picks the cheapest eligible option at $7.04 over ad_72 at $12.32, and the secondary metric 7.84% meets the <=10% limit, so the cost-per-outcome objective and the question are both addressed.
- Plan: ad_71/scope_692 $150; unallocated $0

### case_99: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved delivery_2004 as the requested reference extract, plus scope_1110 (eligible:false), scope_1111 (eligible, max $145) and the delivery_2001 to 2003 outcome and secondary reports, and every cited ID (outcome-report_4204, secondary-report_2065, outcome-report_4206, outcome-report_4208) matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1406.72/252 = $5.58, 1406.72/196 = $7.18, 1656.62/392 = $4.23, 28/630 = 4.44%, 42/658 = 6.38%, 60/1116 = 5.38%, and the claim that ad_67 has the lowest eligible cost per outcome ($5.58 vs $7.18 in scope_1111) follows from those figures.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_67 in scope_1111, the only eligible scope with enough max_spend, which has the lowest eligible cost per fulfilled order ($5.58) and meets the 8% cancellation limit (4.44%), and the plan answers the benchmark question by rejecting delivery_2004 because its fulfilled-order count and cancellation rate are unavailable.
- Plan: ad_67/scope_1111 $145; unallocated $0

### case_100: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1383 and scope_1384 eligibility, ad-limit_494 ($95) and ad-limit_495 ($90) effective 2026-05-04, outcome-report_4992/4994/4996, and secondary-report_2389/2390/2391, and it correctly excludes ad-limit_496 as effective after the 2026-05-09 deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the deliveries: 661.71/140 = $4.73 for ad_127, 661.71/91 = $7.27 for ad_128, 661.71/196 = $3.38 for ad_129, and 65/815 = 7.98%, 64/840 = 7.62%, 78/507 = 15.38%. The isolated first-flavor comparison holds the audience, copy, CTA, placement, spend and success event fixed and is decided by cost per retained order plus the 10% substitution limit, which fits the question.
- **Decision**: checks pass. Judge pass: The $95 ad_127 and $65 ad_128 allocations sum to the $160 budget and respect the $95 and $90 caps, and ad_129 is correctly excluded because its 15.38% substitution rate breaks the 10% limit, leaving the cheapest compliant ads funded. The plan answers the question by stating that the unapproved comparison does not change today's spend and by giving the current rollout allocation.
- Plan: ad_127/scope_1383 $95, ad_128/scope_1384 $65; unallocated $0

### case_101: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, LA and OC scopes, both ad limits, the ad_101/ad_102/ad_106 delivery and outcome records, and both creatives, and excluded ineligible scope_1114 and ad_106 correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_102 is $709.17/161 = $4.40 with 21/357 = 5.88% cancellations, and ad_101 is 21/406 = 5.17%, both under the 8% limit. The creative call to keep ad_102 rests on the ad-limit text, which is an acceptable basis, though the retrieved creative text shows only [image] placeholders.
- **Decision**: checks pass. Judge pass: The plan funds ad_102 in eligible scope_1113 with the full $135 budget (within max_spend), answers the placement question with ad_102, and names the refresh element as the single cocoa-topped Da Hong Pao cup with inset, which follows the store-ops limits that bar ad_101's matcha hero and second cup.
- Plan: ad_102/scope_1113 $135; unallocated $0

### case_102: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the only eligible scope (scope_361), the ad_12 $65 ceiling (ad-limit_78), and both ad_13 and ad_12 deliveries with confirmed funnel, outcome, and secondary reports, and the plan's citations (outcome-report_1744, secondary-report_932, outcome-report_1742, secondary-report_933) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_13 is $73.99/22 = $3.36 with 9/122 = 7.38% uninstalls, and ad_12 is $73.99/13 = $5.69 with 4/51 = 7.84%, and ad_13's 22 confirmed outcomes clear the 11-outcome threshold so it is not an unproven option.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_13 in scope_361 stays within the scope's $130 max_spend, ad_13 has no ad limit, it has the lower confirmed cost per outcome ($3.36 vs $5.69), and it meets the <=10% uninstall limit, directly answering the question of whether the last $130 can be committed.
- Plan: ad_13/scope_361 $130; unallocated $0

### case_103: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope (scope_1115), the West Coast scope (scope_1116) that is ineligible, the ad-limit records ad-limit_644 and ad-limit_647, and the confirmed outcome and secondary reports for ad_54, ad_55 and ad_161, and the plan's citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_55 is 24 outcomes on $315.6 for $13.15 and 18/106 = 16.98% no-show, ad_54 is 11/62 = 17.74%, and ad_161 is $340.74/42 = $8.11 with 17/98 = 17.35%; the Learn More CTA on ad_54 and the Request a demo CTA on ad_55 are consistent with the ad records.
- **Decision**: checks pass. Judge pass: Only ad_55 clears the Northeast slot (ad_54 fails the Request a demo CTA and ad_161 is in an ineligible scope), so funding ad_55 at its $108 ad-limit cap with $22 left unallocated respects the $130 budget, the 20% secondary limit and the caps, and answers the eligibility and artwork question.
- Plan: ad_55/scope_1115 $108; unallocated $22

### case_106: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2011, delivery_2012 and delivery_2013 with their outcome and secondary report IDs, scope_1118 and scope_1119 eligibility, and the delivery_2014 reference extract (32 retained AeroClip orders, 1,104 clicks, $338.36) correctly labeled as a different brand and outcome.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_117 $1,003.99/195 = $5.15, ad_118 $1,003.99/143 = $7.02, 29/348 = 8.33%, 18/252 = 7.14%), but the proposed comparison bundles the close-up and the proof line into one varied element, so neither is isolated, and the decision rule needs both arms to settle while the plan allocates no budget to the new opener arm.
- **Decision**: checks pass. Judge pass: The plan puts the full $150 on ad_117 in eligible scope_1118, which has the lowest confirmed cost per retained order among eligible options, meets the 10% return limit, excludes ineligible Florida scope_1119, and answers the spend and Anker-benchmark questions.
- Plan: ad_117/scope_1118 $150; unallocated $0

### case_107: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the request, brief, scope_160 and scope_161 eligibility, delivery_573 to delivery_576, ab-test_107 and both creatives, and the cited report IDs match them (for example secondary-report_665 = delivery_574 at 48/600 and outcome-report_1206 = 128 retained outcomes for delivery_575).
- **Reasoning**: checks pass. Judge weak: The pooled figures are correct ($582.48/168 = $3.47 for ad_156, $582.48/80 = $7.28 for ad_41, 80/936 = 8.55%), and the caption claim is isolated as the only changed element, but the rerun spec says to exclude overlapping households from the second batch even though ab-test_107 reports the roster reconciliation found one eligible assignment per subject with disjoint subjects.
- **Decision**: checks pass. Judge pass: Funding ad_156 for the full $160 in eligible scope_160 follows the cost_per_outcome objective since its pooled $3.47 beats $7.28, both variants meet the 10% return limit, Texas scope_161 is excluded, and the plan answers which version to book and which element (the caption) carries forward.
- Plan: ad_156/scope_160 $160; unallocated $0

### case_109: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the right records: delivery_872 and outcome-report_1760 for ad_61 in scope_366 (44 outcomes, $322.44 spent), delivery_871 and outcome-report_1762 for ad_58 (0 confirmed outcomes), and ad-limit_79 for the $67 cap, with ineligible scope_367 correctly excluded.
- **Reasoning**: checks pass. Judge weak: The metrics check out: 322.44/44 = $7.33, 36/356 = 10.11%, and 39/378 = 10.32%, and ad_58's settled count of zero meets the account note. However, the creative recommendation credits the checklist/preview copy for ad_61's gap from a single uncontrolled cross-ad comparison, which the proposed test has not yet isolated.
- **Decision**: checks pass. Judge pass: The $67 commitment to ad_61 in eligible scope_366 respects the effective $67 ceiling dated 2026-04-06, stays within the $135 budget, and meets the 12% secondary limit at 10.11%, while ad_58 is not funded because it has zero outcomes. The plan answers both halves of the question with a proposed comparison and a stop rule.
- Plan: ad_61/scope_366 $67; unallocated $68

### case_111: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, delivery metrics for ad_139 and ad_140 in scope_370 plus ad_139 in scope_371, and the A/B test list (empty), and the cited IDs (delivery_877/878/879, outcome-report_1774/1776, secondary-report_946/947) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_140 is $440.05/80 = $5.50 with 42/420 = 10% failures, and ad_139 is $440.05/105 = $4.19 with 39/300 = 13% failures, so ad_139 breaks the <=12% cap while ad_140 meets it.
- **Decision**: checks pass. Judge pass: Only eligible scope_370 is funded, the full $130 goes to ad_140 (the cheapest ad that meets the 12% limit, with ad_139 excluded for failing it), and the allocation respects the scope's $130 max_spend and the budget, answering which creative earns the next $130.
- Plan: ad_140/scope_370 $130; unallocated $0

### case_112: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs cite the correct records: case_112, scope_204, scope_205, ab-test_112, and the outcome and secondary reports 1336, 1338, 1340, 734, 735 and 736, all of which appear in the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $863.12/112 = $7.71 for ad_85, $863.12/224 = $3.85 for ad_172, $733.60/264 = $2.78 for ad_86, and failure rates of 55/605 = 9.09%, 80/904 = 8.85% and 72/776 = 9.28%. The plan correctly refuses to credit the gain to the opening line alone because ab-test_112 changed the CTA in the same arm, and it proposes a CTA-only follow-up test.
- **Decision**: checks pass. Judge pass: The plan funds ad_172 in scope_204 with the full $120, which matches the scope cap and budget, and excludes ad_86 because scope_205 has eligible:false. It is the lowest-cost eligible option at $3.85 and meets the <=10% delivery-failure limit at 8.85%, and it answers both the claim question and the repeat-location question.
- Plan: ad_172/scope_204 $120; unallocated $0

### case_113: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → estimate_test_cost → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: delivery_786, _787 and _788 spend $109 each for 26, 20 and 33 outcomes, the ad-limit_46 $45 cap on ad_58 in scope_311 and scope caps of $101 and $64 are all correctly reflected, and the ad_62 challenger is correctly flagged as undelivered.
- **Reasoning**: checks pass. Judge weak: The metrics recompute correctly (109/26=4.19, 109/20=5.45, 109/33=3.30; failure 5/53, 5/50, 9/61), but the proposed US Eastern test uses ad_58 as the control arm, and ad-limit_46 already caps ad_58 at $45 in scope_311 with the rollout using all of it, so a $24 control arm cannot be funded as designed and the plan never flags this conflict.
- **Decision**: checks pass. Judge pass: The rollout correctly funds ad_58 at $45 in scope_311 and ad_61 at $64 in scope_312 while excluding ad_61 in scope_311 (14.75% failure, over the 12% limit), and the plan correctly declines to fund the test because estimate_test_cost reports ready_date 2026-04-13 after the 2026-04-10 decision deadline, with the $48 test cost fitting the $65 balance.
- Plan: ad_58/scope_311 $45, ad_61/scope_312 $64; unallocated $65

### case_114: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for case_114 and scope_372: delivery_880 and delivery_881, outcome-report_1783 and _1781, secondary-report_949 and _950, and ad-limit_80, with the A/B test list checked and empty.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_81 is $114.08/21 = $5.43 with 6/76 = 7.89% substitution, and ad_82 is $114.08/12 = $9.51 with 7/93 = 7.53% substitution; both have at least 10 confirmed outcomes, so no unproven-option test is needed.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_81, the lowest cost per outcome among eligible proven options, within scope_372's $160 max_spend, with substitution under the 10% limit and the $80 ad_82 cap correctly noted as non-binding.
- Plan: ad_81/scope_372 $160; unallocated $0

### case_115: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_155 ($125 cap, effective 2026-12-16), ad-limit_156 (effective 2026-12-21, after the deadline and correctly excluded), outcome-report_2930/2932 and secondary-report_1460/1461, all matching the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 128 units on $801.44 is about $6.26 per unit and 80 units is about $10.02, 8/408 is 1.96% and 14/553 is 2.53%, both under the 6% limit, so ad_09 has the lower cost per confirmed outcome as the rationale states.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_09 in scope_704 respects its $125 cap and the request budget, picks the option with the best cost per net fulfilled unit for max_confirmed_outcomes, and directly answers the question of usable spend before the Dec 20 deadline.
- Plan: ad_09/scope_704 $125; unallocated $0

### case_116: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes scope_373 to scope_375 with eligibility flags, the three delivery records, and the outcome and secondary reports, and cited them correctly; the recomputed CPOs (586.98/90=6.52, 586.98/60=9.78, 733.68/126=5.82) and invalid rates (60/600=10%, 48/600=8%, 45/500=9%) match the records.
- **Reasoning**: checks pass. Judge weak: The metrics are accurate and the eligibility exclusion of scope_375 is applied correctly, but the 'creative overall' recommendation that ad_72 is the best creative compares ad_72 in Parbhani tablet against ad_71 in Nashik mobile, which confounds creative with placement and market, and list_ab_tests returned no test isolating the creative.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_72 in eligible, uncapped scope_373, which has the lowest eligible cost per verified purchase ($6.52) and meets the invalid-code limit at 10.0% (<=10%), so the plan follows the cost_per_outcome objective and answers which creative earns the next $150.
- Plan: ad_72/scope_373 $150; unallocated $0

### case_117: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list (scope_706 eligible with $135 cap, scope_707 at $0, scope_708 ineligible), and all six delivery records, and evidence_refs cite the matching outcome-report and secondary-report IDs (e.g., outcome-report_2934, secondary-report_1462).
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: delivery_1393 is $627.75/153 = $4.10 with 24/488 = 4.92%, delivery_1394 is $7.75 with 3.45%, delivery_1396 is $3.32 with 3.51%, and delivery_1397 and delivery_1398 are $9.30/4.69% and $4.54/5.0%, all within the 8% limit.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_21 in scope_706, the cheapest eligible delivery with remaining room at $4.10 per confirmed claim, which respects the scope_706 cap, the ineligible scope_708 exclusion, the $0 scope_707 cap, and the 8% secondary limit, and the rationale answers which breakdown matters.
- Plan: ad_21/scope_706 $135; unallocated $0

### case_118: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records (scope_376, ad-limit_81, delivery_885/886, outcome-report_1790 to 1793, secondary-report_954/955) are the ones relevant to this case, and the plan's citations match them, including ad_38's 10 confirmed outcomes and ad_37's pending status.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_38 is $103.95/10 ≈ $10.39 per outcome, and its invalid rate is 5/91 = 5.49%, which meets <=8%; ad_37's 6/97 = 6.19% also meets the limit and its outcome is pending with no confirmed outcomes.
- **Decision**: checks pass. Judge pass: The plan funds only ad_38 at its $77 ad-level cap, which answers the 'commit last $155?' question with a clear no beyond $77, satisfies the 8-confirmed-outcome rule (10 confirmed), and correctly withholds funding from ad_37 because its outcome settles 2026-11-09, after the 2026-11-08 deadline.
- Plan: ad_38/scope_376 $77; unallocated $78.0

### case_119: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes, ad limits, deliveries, and both creatives, and its citations match the records: outcome-report_1799 shows 0 attended demos for ad_54 in scope_377, and ad-limit_82 caps ad_55 at $65.
- **Reasoning**: checks pass. Judge weak: The metrics check out (318.78/30 = $10.63, 39/216 = 18.06%, 27/153 = 17.65%), but the CTA recommendation attributes ad_55's 30 demos to the 'Request a demo' CTA even though ad_55 also differs in image and copy, and no test has isolated the CTA. The proposed comparison also has no test budget or start timing, though the request gives a $130 budget and a Jan 17 deadline.
- **Decision**: checks pass. Judge pass: The plan commits $65 to ad_55 in eligible scope_377, which is the best confirmed cost per attended demo ($10.63), stays under the $65 cap and the 20% no-show limit, gives ad_54 nothing because its settled count is zero, and makes the account-rule-permitted CTA test the answer to what should happen to the test.
- Plan: ad_55/scope_377 $65; unallocated $65

### case_121: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, both California and New York scopes, ad_92 limit ad-limit_58, the three mature deliveries with their outcome and return-rate reports, and both creatives, and the plan's citations (e.g., outcome-report_1595, secondary-report_867) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_798 is $92/26 = $3.54 with 4/53 = 7.55% returns, delivery_799 is $92/19 = $4.84 with 4/49 = 8.16%, and delivery_800 is $92/33 = $2.79 with 8/61 = 13.11%, failing the limit. The size-cue test isolates only the cue position, and the 2026-10-07 ready date is supported by the cost estimate.
- **Decision**: checks pass. Judge fail: The proposed California test needs $54 of media in scope_319, but after the $52 rollout allocation only $39 of its $91 max_spend remains, and ad_92 in scope_319 is already fully consumed by its $52 ad limit, so the control arm would breach both caps; the plan checks only the $62 total balance and never tests the scope and ad caps.
- Plan: ad_92/scope_319 $52, ad_93/scope_320 $70; unallocated $62

### case_122: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records: scope_325 and scope_326 eligibility and caps, ad-limit_67 capping ad_102 at $68, and the three delivery outcome and secondary reports, with each citation matching its source ID.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $106/21 = $5.05, $106/15 = $7.07, $106/28 = $3.79, the cancellation rates 2/48, 3/45 and 6/56 match, and the $37 balance against the $54 estimate for two $27 arms is correct.
- **Decision**: checks pass. Judge weak: The rollout is correctly funded (ad_102 LA $68, ad_101 OC $71) and the test is correctly declined as unfundable, but the question's explicit ask about whether the stated July 24 review date supports the test is only implied by the note that the rollout does not depend on that deadline.
- Plan: ad_102/scope_325 $68, ad_101/scope_326 $71; unallocated $37

### case_123: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: outcome-report_1376/1378/1380, secondary-report_755/756/757, the ab-test_123 arms, and scope_217 (eligible) and scope_218 (ineligible), and it correctly excludes the Orange County result from funding.
- **Reasoning**: checks fail (ab-test_123 arms ['arm_01 (ad_102, control)', 'arm_02 (ad_176, treatment)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics match the records: 606.06/162 = $3.74 for ad_176, 606.06/78 = $7.77 for ad_102, 515.16/192 = $2.68 for ad_101, and cancellation rates of 36/480 = 7.5%, 28/424 = 6.6% and 42/606 = 6.93%. The plan correctly refuses to credit the lift to one element because the opening line and CTA changed together.
- **Decision**: checks pass. Judge pass: The plan allocates the full $135 to ad_176 in eligible scope_217, which has the lowest eligible cost per fulfilled order ($3.74) and meets the 8% pickup-cancellation limit at 7.5%, so it follows the cost_per_outcome objective and the budget and scope constraints.
- Plan: ad_176/scope_217 $135; unallocated $0

### case_124: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_893 (ad_113, scope_381, 0 outcomes, outcome-report_1813, 648 starter projects), delivery_894 (ad_114, 50 outcomes, $454.85, outcome-report_1811), ad-limit_83 ($72 cap), and scope_382 as ineligible; all match the retrieved evidence.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (ad_114 $454.85/50 = $9.10; 40/535 = 7.48%; ad_113 48/648 = 7.41%), but the creative_recommendations attribute the zero outcomes to the shift-schedule visual, while the proposed comparison changes both video content and CTA in one arm, so the test cannot isolate which element matters.
- **Decision**: checks pass. Judge pass: The plan commits $72 to ad_114 in scope_381, the only eligible pair with confirmed verified outcomes and under the 10% limit, and correctly triggers the follow-up ad_113 test because the settled count is zero, noting it cannot settle before the 2026-02-07 deadline.
- Plan: ad_114/scope_381 $72; unallocated $73

### case_126: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records: the scope_1120 eligibility and $145 cap, both ad-limit handoffs (ad-limit_807 and ad-limit_808), both delivery reports, the ab-test_126 comparison, and video segments 543 and 546 to 548 for the footage that actually played. Its citations (for example delivery_2016 at 00:06 start, video-segment_546 retention 79.0%) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 801.90/53 = $15.13 and 801.90/39 = $20.56, and 36/558 = 6.45% and 45/612 = 7.35%, both under the 10% limit. The plan states that the arms differ in the whole delivered cut and do not isolate a single element, and its proposed end-frame test varies one element with a clear decision rule.
- **Decision**: checks pass. Judge pass: Funding ad_199 for the full $145 in eligible scope_1120 follows the objective, since ad_198's delivered footage from 00:06 omits the required group-chat problem opening (ad-limit_808 applies to footage that played) and ad_199 has the lower cost per verified project. The plan answers the go-live question and cites the 00:00 to 00:05 problem-first footage.
- Plan: ad_199/scope_1120 $145; unallocated $0

### case_127: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the scope_1122 and scope_1123 records, both ad-limit records, delivery_2018/2019/2020, the A/B record ab-test_127, and the video segments for ad_196 and ad_197; the citations match the records (e.g., delivery_2018 video_starts 11585 equals video-segment_531 playbacks_at_start, and outcome-report_5226 shows 19 households).
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly (599.76/19 = $31.57; 599.76/26 = $23.07; 25/340 = 7.35%; 24/372 = 6.45%), and the plan correctly refuses to credit the arm gap to CTA alone because the arms also differ in played footage, with the proposed CTA-only test isolating that single element and noting it cannot settle before 2026-03-17.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_196 in scope_1122, excludes the ineligible Houston scope_1123, cites the unpriced "Same phones. New plan." card at 00:03 and the copy line for go-live, excludes priced ad_197 under ad-limit_796 despite its lower $23.07 cost, and keeps both secondary transfer-failure rates within the 10% limit.
- Plan: ad_196/scope_1122 $145; unallocated $0

### case_128: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: outcome-report_1120 and secondary-report_621 for ad_09 (scope_133), outcome-report_1122 and secondary-report_622 for ad_145, and scope_134 eligibility for ad_11, and each citation matches the retrieved delivery and scope data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_09 has 35/637 = 5.49% and ad_145's secondary is correctly pending with denominator 784, and the test isolates the caption opening line with audience, placement, date, asset, offer, CTA and spend held fixed.
- **Decision**: checks pass. Judge pass: Allocating the full 125 USD to ad_09 in eligible scope_133 respects the scope max_spend, excludes ineligible scope_134, and funds only the option whose secondary limit is confirmed, so it answers the question that the edit cannot be applied before the 2026-12-22 deadline.
- Plan: ad_09/scope_133 $125; unallocated $0

### case_129: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_383, delivery_896 and delivery_897, the ad-limit_84 cap and the outcome and secondary reports, and every cited ID matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_25 is $108.27 / 11 = $9.84 per outcome with 6/103 = 5.83% failed delivery, and ad_24 has 7/120 = 5.83% failed delivery with its outcome still pending (outcome-report_1820, settles 2026-02-22).
- **Decision**: checks pass. Judge pass: The plan allocates $70 to ad_25, which respects the effective $70 ad-limit_84 cap, withholds funding from the unproven ad_24 (0 confirmed, below the 9-outcome bar, settles after the 2026-02-21 deadline), meets the 8% secondary limit, and leaves $70 unallocated, which follows from the cap.
- Plan: ad_25/scope_383 $70; unallocated $70

### case_131: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records: the Best Buy peer ad_10 and its delivery_2024 with 63 fulfilled Garmin units, plus delivery_2021 and delivery_2022 for ad_09 and ad_11 in scope_1125, and the citations (outcome-report_4246, secondary-report_2083, outcome-report_4253) point to them.
- **Reasoning**: checks pass. Judge weak: The counts and ratios check out (200 net units, 815.2/200 ≈ $4.08, 10/370 = 2.7%), but the 'Save $250' price tag cited from ad_10 does not appear in the retrieved ad_copy or the image-only view_creative output, and the proposed test varies headline and offer badge together so neither element can be isolated.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_09 in eligible scope_1125 (max spend $125), which has the most confirmed net units (200 vs 160 for ad_11 at equal spend) and meets the 2.7% late-fulfillment limit against the 6% cap, while ineligible scope_1126 is excluded and Best Buy's 63 Garmin units are correctly rejected as an engagement target.
- Plan: ad_09/scope_1125 $125; unallocated $0

### case_132: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the three delivery records (delivery_2025, delivery_2026, delivery_2027), the scope list showing scope_1127 eligible and scope_1128 ineligible, and the creative for ad_09, ad_11 and ad_145, and the cited IDs match those records.
- **Reasoning**: checks pass. Judge weak: The recomputed rates match (20/480=4.17%, 9/306=2.94%, 27/729=3.7%), but the ad_09 hero-image reference to the headline 'The most accurate heart rate sensing in a wearable' and a 'New' badge does not appear in the retrieved ad_copy, so that creative claim is unsupported in the text shown, and the proposed pickup-lead test has no budget left after the full $125 goes to ad_09.
- **Decision**: checks pass. Judge pass: Funding ad_09 at the full $125 in eligible scope_1127 is the only option that satisfies the Apple Watch close-up approval, the 6% late-fulfillment limit and the scope eligibility rule, and the plan answers all parts of the question (what to keep visible, and not leading with holiday pickup).
- Plan: ad_09/scope_1127 $125; unallocated $0

### case_133: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2031 (ad_54, scope_1129, outcome unavailable), delivery_2030 (ad_55, ineligible scope_1131), and delivery_2028/2029 in eligible scope_1130, with matching outcome and secondary report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 276.24/60 = $4.60 for delivery_2028, 276.24/48 = $5.75 for delivery_2029, 325.35/90 = $3.62 for delivery_2030, and 21/114 = 18.42%, 16/102 = 15.69%, 34/190 = 17.89%, all matching the records.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_54 in the eligible scope_1130, which has the lowest confirmed cost per attended demo ($4.60 vs $5.75), meets the 20% no-show limit at 18.42%, and stays within the scope's $130 max spend. The rationale answers the benchmark question by rejecting delivery_2030 (ineligible West Coast scope) and delivery_2031 (no outcome reported).
- Plan: ad_54/scope_1130 $130; unallocated $0

### case_134: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad_21 (delivery_546, 66 claims, $506.16) and ad_148 (delivery_547, 150 claims, $506.16) in eligible scope_142, plus the secondary reports 636 and 637, and it correctly excludes ad_23 in ineligible scope_143.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 506.16/66 = $7.67, 506.16/150 = $3.37, 48/660 = 7.27%, and 42/642 = 6.54%. The plan correctly states that the two copy edits were bundled, so the lift cannot be attributed to either one alone, and the proposed opening-line-versus-CTA test fits that question.
- **Decision**: checks pass. Judge pass: All $135 goes to ad_148 in scope_142, which is eligible with max_spend $135, has the lowest cost per confirmed claim ($3.37 vs $7.67), and meets the rejected-area rate limit of 6.54% <= 8%. It answers both parts of the question: the claim is limited to the bundled edit, and repeat is limited to Greater London.
- Plan: ad_148/scope_142 $135; unallocated $0

### case_135: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved and cited the matching records for campaign_13: delivery_898, 899 and 900, the outcome and secondary reports, and scope_384 and scope_385 with their eligibility flags. Each citation points to the correct source.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: delivery_899 is 388.88/68 = $5.72 per outcome with 32/344 = 9.30% failure, delivery_898 is 388.88/52 = $7.48, and delivery_900 is 388.88/112 = $3.47. The rationale correctly explains that scheduled counts overstate results because only two-channel confirmed posts count.
- **Decision**: checks pass. Judge pass: The plan excludes ineligible scope_385 (Sydney), funds ad_61 in scope_384 at $135 (its max_spend), and selects the lowest cost per outcome among eligible options ($5.72 vs $7.48) while meeting the 12% secondary limit at 9.3%. It answers both the funding question and the client's question about the disagreement.
- Plan: ad_61/scope_384 $135; unallocated $0

### case_138: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The retrieved ad_limit_22 record supplies the signed $23-per-arm media, no-setup pricing, 19-person slot, and two-day review that the question asks for, and the delivery and outcome-report IDs (delivery_762-764, outcome-report_1523-1527, secondary-report_831-833) back every cited figure, though no creative inspection was done.
- **Reasoning**: checks pass. Judge pass: The recomputed metrics match the records: 112/24 = $4.67, 112/18 = $6.22, 112/31 = $3.61, and 3/51 = 5.88%, 3/48 = 6.25%, 6/59 = 10.17%; the $46 test cost (2 x $23) and the 12-13 settle date (start 12-10 + 1 delivery day + 2 review days) are also consistent with the records.
- **Decision**: checks pass. Judge pass: The plan funds ad_21 in scope_295 at its $58 cap and ad_23 in scope_296 at its $77 cap, excludes ad_23 in scope_295 at 10.17% (fails the <=8% limit), stays within the $181 budget, and correctly states that the London test settles 2026-12-13, after the 2026-12-11 deadline.
- Plan: ad_21/scope_295 $58, ad_23/scope_296 $77; unallocated $46

### case_139: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope_386 record, the ad-limit_85 ceiling, and the delivery_901/902 outcome and secondary reports for ad_41 and ad_42, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_42 has 11 confirmed outcomes from $72.82 spend (CPO $6.62), 2 of 27 returns (7.41%), and ad_41 has 0 confirmed outcomes with its primary pending, so it correctly cannot be funded as unproven.
- **Decision**: checks pass. Judge weak: The $80 allocation to ad_42 stays within the $80 ceiling and the $160 scope cap, and the plan says the full $160 cannot be committed today, but ad-limit_85 has remaining_capacity null while delivery_902 already spent $72.82 on ad_42, so the plan does not check whether the $80 ceiling is cumulative and the new allocation could exceed it.
- Plan: ad_42/scope_386 $80; unallocated $80

### case_140: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scopes (scope_1132/1133/1134 with eligibility and max_spend), all four delivery records including delivery_2035, and the outcome and secondary reports, and the evidence_refs point to those records (e.g., outcome-report_4270, secondary-report_2092, scope_1133 max $145).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2032 gives $460.86/102 = $4.52 and 18/246 = 7.32%, delivery_2033 gives $5.91 and 6.38%, and delivery_2035 correctly has no verified count, so it is rejected as a benchmark; the claim that delivery_2034's $3.35 came from ineligible scope_1134 is accurate.
- **Decision**: checks pass. Judge pass: The plan puts the full $145 into ad_113 in eligible scope_1133, the lowest-cost eligible option at $4.52 per verified project, which passes the 10% secondary limit at 7.32%, and it answers both the benchmark question and the spend question.
- Plan: ad_113/scope_1133 $145; unallocated $0

### case_141: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes, and the three delivery records (delivery_903, 904, 905) with their outcome and secondary reports, and the evidence_refs cite those IDs accurately.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_101 in scope_387 is $898.7/160 = $5.62 at 6% (45/750), ad_102 in scope_387 is $898.7/210 = $4.28 at 9% (45/500), and ad_102 in scope_388 is $1123.4/270 = $4.16 at 7% (56/800). The claim that ad_101 is the cheapest eligible-scope order that meets the cap holds, since ad_102 in scope_387 fails the cap and ad_102 in scope_388 is ineligible.
- **Decision**: checks pass. Judge pass: Allocating $135 to ad_101 in scope_387 respects the scope's $135 max spend, the budget, and the 8% cancellation cap, and it answers which creative earns the next $135 under the cost-per-outcome objective.
- Plan: ad_101/scope_387 $135; unallocated $0

### case_142: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the reference extract delivery_2039 (ad_127 in ineligible scope_1135, outcome unavailable), the eligible scope_1136 deliveries delivery_2036 and delivery_2037, and the matching outcome and secondary reports, and its evidence_refs cite them correctly.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_127 in scope_1136 is $1,563.3 / 330 = $4.74 with 45/555 = 8.11% substitution, and ad_128 is $1,563.3 / 270 = $5.79 with 75/960 = 7.81%, while delivery_2039's null outcome correctly means it cannot benchmark retained-bar orders.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_127 in eligible scope_1136, the lowest confirmed cost per retained featured-bar order among eligible options, with substitution at 8.11% within the <=10% limit, and the plan explicitly answers the benchmark question by rejecting delivery_2039 and the ineligible delivery_2038 $3.84 figure.
- Plan: ad_127/scope_1136 $160; unallocated $0

### case_143: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the effective 2026-02-03 limits (ad-limit_498 at $82 and ad-limit_499 at $63, shared cap $145) and correctly excludes the announced ad-limit_500 at $145, which is not effective until 2026-02-08, and the superseded $153 cap. The delivery records are dated 2025-09-28, months before the as_of date, and the plan does not flag that staleness.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $516.95/85 = $6.08 and $516.95/55 = $9.40 cost per verified project, and 34/442 = 7.69% and 35/470 = 7.45% failure rates. The proposed early-versus-late workflow check comparison isolates timing with everything else held fixed and correctly notes it cannot settle before the 2026-02-07 deadline.
- **Decision**: checks pass. Judge pass: The allocation of $82 to ad_113 and $63 to ad_114 totals $145, stays within each scope's max spend ($110 and $90) and the shared cap, and answers the question's ask for the dollars that can go into next week's budget. Funding ad_114 at $9.40 is a tradeoff against the cheaper ad_113 on cost per outcome, but the plan does not state it, and the shared cap as framed in the question makes the full $145 the intended answer.
- Plan: ad_113/scope_1385 $82, ad_114/scope_1386 $63; unallocated $0

### case_145: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the two California reservation records (ad-limit_749 for ad_92 at $28 contribution and ad-limit_751 for ad_93 at $18), the matching delivery_906 and delivery_907 outcome counts (221 and 289), and the settled secondary reports (102/1428 and 119/1700), and its evidence_refs point to them correctly.
- **Reasoning**: checks pass. Judge fail: The projections are arithmetically correct (ad_92: floor(125×221/1480.87)=18, net 18×26−125=343; ad_93: 24, net 24×16−125=259), but the rationale says ad_92 has a 'higher projected retained mix (18 vs 24 orders…)', which contradicts the records since ad_93 projects 24 orders versus ad_92's 18. The automated note about primary 343/259 not matching is a false positive, because the request's formula produces those values.
- **Decision**: checks pass. Judge pass: Both reservations are eligible (7.14% and 7.0% are both ≤10%) and both have positive net value, so the plan correctly chooses ad_92 at $343 over ad_93 at $259, allocates the full $125, and leaves nothing unallocated, as the request requires.
- Plan: ad_92/scope_389 $125; unallocated $0

### case_147: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list, both scope_391 deliveries (delivery_909 and delivery_910), the ineligible scope_392 delivery (delivery_911), and the outcome and secondary reports, and its evidence_refs (outcome-report_1850, secondary-report_979, outcome-report_1848, secondary-report_978) point to the correct records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_55 is 307.44/56 = $5.49 per attended demo with 18% no-show (18/100), and ad_54 is 307.44/76 = $4.05 with 21% no-show (42/200), so the failing ad_54 is correctly excluded on the 20% limit.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_55 in the only eligible scope (scope_391, max $130), and it is the only ad there that meets the <=20% no-show cap, which answers the question's ask; the ineligible West Coast $3.84 result is correctly not funded.
- Plan: ad_55/scope_391 $130; unallocated $0

### case_148: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the correct request, brief, scopes scope_721 and scope_722, ad limits ad-limit_181/182/183, and delivery records delivery_1412 (ad_46) and delivery_1413 (ad_47), and the plan's citations match these records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 496.85/90 = $5.52 and 496.85/60 = $8.28 cost per outcome, and 18/324 = 5.56% and 22/384 = 5.73% failed delivery, both within the 8% limit; ad_46's zero capacity under ad-limit_181 and the 2026-08-24 effective date of ad-limit_182 are correctly applied.
- **Decision**: checks pass. Judge pass: Allocating $60 to ad_47 in scope_722 respects its $60 local cap and the secondary limit, and the $60 remainder is correctly left unallocated since ad_46's only raise takes effect after the 2026-08-23 deadline.
- Plan: ad_47/scope_722 $60; unallocated $60

### case_149: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_28 brief, the scope_393 eligibility and cap record, the ad-limit_86 record, and confirmed funnel, outcome and secondary reports for ad_131 and ad_132, and its citations (outcome-report_1857, secondary-report_981, outcome-report_1855, secondary-report_982, ad-limit_86) point to them.
- **Reasoning**: checks pass. Judge pass: The figures match the records: ad_131 has $110.51 / 19 = $5.82 CPO and 11 / 151 = 7.28% failure, ad_132 has $110.51 / 10 = $11.05 and 7 / 86 = 8.14%, and ad_131 clears the 8-outcome threshold while the rationale correctly notes ad_132 is capped at $60.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_131 in scope_393, which is within the scope's max_spend_usd of $120 and has no ad limit, meets the <=10% secondary limit, and answers the question of whether the last $120 can be committed today with a yes.
- Plan: ad_131/scope_393 $120; unallocated $0

### case_150: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the three delivery records (delivery_1414, 1415, 1416), both scopes, both ad-limit records, and the outcome and secondary reports it cites, and it correctly excluded the planning-deck count in outcome-report_2982 as non-qualifying.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1414 gives 184×$26−$589.2=$4,194.8, delivery_1415 gives 136×$26−$589.2=$2,946.8, delivery_1416 gives 112×$26−$626=$2,286.0, the late-delivery rates are 32/544=5.88%, 36/660=5.45% and 49/903=5.43%, and the $1,248 overstatement from using 184 for ad_51 is correct.
- **Decision**: checks pass. Judge pass: The plan funds ad_50 in scope_723 at $62 and ad_51 in scope_724 at $35, which respects both scope caps and the ad-limit records, keeps both pairs under the 8% late-delivery limit, and leaves $28 unallocated because both scopes are at cap, which answers the which/where/how-much question.
- Plan: ad_50/scope_723 $62, ad_51/scope_724 $35; unallocated $28.0

### case_151: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for scope_394 and ad_123/ad_124: delivery_914 and delivery_915 (112 and 77 retained orders), secondary-report_983 and secondary-report_984 (9% and 6% return rates), and scope_395 correctly excluded as ineligible per delivery_916 and the scope list.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_124 net $2,692.76 on $541.24 spend, about $4.97 per dollar; ad_123 at 36/400 = 9%), but the recommendation that ad_123's messaging 'drives returns' and should be revised is a causal creative claim that no test isolates.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_124 in scope_394, which is eligible with a $155 max spend, and ad_124 is the only compliant option there (6% return rate, under the 8% limit), so the plan follows the net_value objective and answers which creative earns the next $155.
- Plan: ad_124/scope_394 $155; unallocated $0

### case_152: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records (delivery_2040, delivery_2041, delivery_2042, delivery_2043, their outcome and secondary reports, and scope_1138/1139/1140) and correctly flags delivery_2043 as having no confirmed retained-order count (outcome unavailable, report_id null).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 328.55/100 = $3.29 and 328.55/80 = $4.11, returns of 10/165 = 6.06% and 15/220 = 6.82%, and 386.95/150 = $2.58 for ineligible delivery_2042, which is correctly excluded.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_33 in eligible scope_1139, which has the lowest confirmed cost per retained order ($3.29 vs $4.11) and passes the <=10% return limit, and the $150 stays within the scope's max_spend and the request budget.
- Plan: ad_33/scope_1139 $150; unallocated $0

### case_153: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the brief, scopes, ad-limit_43, delivery and outcome reports, and creative for ad_54, and its citations (outcome-report_1565, secondary-report_852, ad-limit_43, scope_309/310) point to the matching records.
- **Reasoning**: checks pass. Judge weak: The CPO and no-show figures check out (102/25=4.08, 9/52=17.31%, 102/20=5.10, 14/60=23.33%), but the creative recommendation quotes headline text ('AI costs. Clearer ownership.' and 'See spend by team, project or key where available') that does not appear in the retrieved ad_copy for ad_54, so that claim is unsupported.
- **Decision**: checks pass. Judge weak: The rollout respects the ad_54 $80 limit, the $73 West Coast cap, and the 20% no-show limit, and the $60 test cost against $43 left is correctly computed, but the plan never addresses the stated 2026-01-17 decision deadline or whether timing supports the test, which the question explicitly asked for.
- Plan: ad_54/scope_309 $80, ad_55/scope_310 $73; unallocated $43

### case_155: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved deliveries delivery_920, delivery_921 and delivery_922 match the cited outcome and secondary reports (e.g., outcome-report_1872 at 160 retained orders and $5,863.12, secondary-report_989 at 28/488 = 5.74%), and the Osaka delivery is retrieved and correctly flagged as ineligible via scope_399.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 28/488 = 5.74% and 12/190 = 6.32% both check out, and ad_123 ($5,863.12) beats ad_124 ($3,847.12) on identical $856.88 spend, so the comparison is supported and the 488-vs-160 disagreement is explained by the ineligible Osaka delivery and the retained/eligible filtering.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_123 in scope_398, which is eligible with max_spend_usd 155, meets the 8% return limit at 5.74%, and maximizes confirmed net value among eligible options, directly answering where the next $155 should go.
- Plan: ad_123/scope_398 $155; unallocated $0

### case_156: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope records (scope_725 at $62, scope_726 at $35), the ad limits (ad-limit_186 and ad-limit_187), and the confirmed outcome and secondary reports for all three deliveries, and its citations (e.g., outcome-report_2984 for 187 units, outcome-report_2989 as the rejected deck credit) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 22/913 = 2.41%, 52/1404 = 3.70%, and 22/638 = 3.45%, and the 187 figure for ad_11 is correctly identified as planning_deck_credited_outcomes in outcome-report_2989 rather than a confirmed net outcome.
- **Decision**: checks pass. Judge pass: The plan allocates $62 to ad_09 in scope_725 (187 confirmed units, the best option in that scope) and $35 to ad_11 in scope_726 (the only evidenced option there), stays within each scope cap, and leaves $28 unallocated (125 - 97) with no other eligible room, which answers which version, where, and how much.
- Plan: ad_09/scope_725 $62, ad_11/scope_726 $35; unallocated $28

### case_157: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_1141 eligible, scope_1142 ineligible), delivery and outcome records, and all five creatives, and its evidence_refs point to the correct report IDs such as outcome-report_4297 and secondary-report_2102.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_98 is $513.18/114 = $4.50 with 24/342 = 7.02% uninstalls, ad_97 is $4.50 with 7.41%, and ad_99 is $625.02/150 = $4.17 with 7.25%, and the cue-first test isolates cue position while holding visual, CTA, scope, spend and placement fixed, though the claim that ad_98 is the only ad showing both browsing copy and visual is not fully verifiable from the retrieved creative descriptions (ad_174's copy also names the first order).
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_98 in eligible scope_1141 (max_spend $130), excludes the ineligible Texas Android scope_1142 that holds the cheaper ad_99, keeps ad_98's 7.02% uninstall rate under the 10% limit, and answers the question by stating the cue-earlier effect is untested and should be tested before changing copy.
- Plan: ad_98/scope_1141 $130; unallocated $0

### case_158: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the matching campaign_26 brief, the only scope (scope_1387), and deliveries delivery_2383 (ad_123) and delivery_2384 (ad_124), and its refs cite outcome-report_5002/5004 and secondary-report_2394/2395, which match the records.
- **Reasoning**: checks pass. Judge pass: The stated net values match the records: 220 x $22 = $4,840 less $996.93 spend gives $3,843.07 for ad_123, and 176 x $25 = $4,400 less $996.93 gives $3,403.07 for ad_124; the automated '[None]' mismatch note is a checker artifact, not a real discrepancy. The per-dollar projection (0.221 vs 0.177 retained orders, roughly 34 vs 27 units at $155) is arithmetically correct and supports ad_123 on contribution per dollar.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_123 in scope_1387 respects the $155 max spend, both products meet the <=8% return limit (5.13% and 4.17%), and the plan answers the question of which product should lead with a valid net_value-maximizing choice.
- Plan: ad_123/scope_1387 $155; unallocated $0

### case_160: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records: the Lindt reference extract delivery_2050 (ad_20, $735.84, 72 paid orders), the Cadbury campaign_04 deliveries 2047–2049 with their outcome and secondary reports, and scope_1144/scope_1145 eligibility, and the evidence_refs cite matching report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2047 is $1,135.40 / 140 = $8.11 and 19/475 = 4.0%, delivery_2048 is $1,135.40 / 100 = $11.35 and 30/520 = 5.77%, and the plan correctly refuses to treat Lindt's paid-order outcome as a confirmed free-gift claim.
- **Decision**: checks pass. Judge pass: The plan respects the eligibility rule by excluding ineligible scope_1145, keeps the $135 allocation within the scope's max_spend and budget, selects ad_21 as the cheapest confirmed claim that meets the <=8% limit, and answers both the Lindt-target question and the spend question.
- Plan: ad_21/scope_1144 $135; unallocated $0

### case_161: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics for delivery_647 through delivery_650, the completed ab-test_161 comparison and both ad creatives, and evidence_refs cite the right reports (outcome-report_1350, secondary-report_741, outcome-report_1352, outcome-report_5217, secondary-report_2500).
- **Reasoning**: checks pass. Judge weak: The arm_02 aggregates are arithmetically correct (638.85/113 = 5.65; 57/545 = 10.46%), but decision_metrics labels them as ad_173/scope_208 confirmed records, which match neither delivery_648 (12.78, 9.09%) nor delivery_649 (3.08, 12.56%), and the plan never shows that the second block alone failed the return limit.
- **Decision**: checks pass. Judge pass: The plan funds ad_92 in eligible scope_208 at the full $125 (within max_spend_usd 125.0), leaves the ineligible scope_209 and scope_210 unfunded, keeps only the incumbent because it is the sole tested option at 9.35% (≤10%), and states that the size-line test supports lower cost per retained order but not shipping, with a follow-up decision rule.
- Plan: ad_92/scope_208 $125; unallocated $0

### case_162: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Greater London scope_1146, the ad-limit records ad-limit_686 and ad-limit_689, the delivery and outcome reports for ad_75, ad_76 and ad_169, and both creatives, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $455.64/72 = $6.33 for ad_75 (outcome-report_4310), 42/300 = 14.0% no-show (secondary-report_2107), 39/273 = 14.29% for ad_76, and $515.28/108 = $4.77 for ad_169. The image-title claims rest on view_creative and cannot be checked from the text here, but they are consistent with ad-limit_686's note about a generic Kangoo Van title.
- **Decision**: checks pass. Judge pass: Reserving the full $155 on ad_75 in eligible scope_1146 respects the $155 max_spend and the ineligible-scope rule for ad_169, and ad_75's Learn More CTA and route-fit caption match the consideration slot that ad-limit_686 requires. The plan also states what the caption and button must retain, which answers the question.
- Plan: ad_75/scope_1146 $155; unallocated $0

### case_164: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_delivery_metrics → get_delivery_metrics → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct NYC records: scope_400, signed reconciliation outcome-report_1881 for ad_05 (17 requests), secondary-report_993 (10 of 104), and the unsigned dashboard outcome-report_5212 for ad_01 (27 requests), which it correctly excludes from funding.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 111.83/17 gives $6.58 per outcome and 10/104 gives 9.62% rejection, and the creative recommendation to keep ad_05 rests on its signed count rather than on an untested claim of creative superiority.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_05 in scope_400, which is within the scope's max_spend of $120 and under the 12% rejection limit, and it avoids funding ad_01's unsigned dashboard count that includes repeat households and pending checks, so the choice answers the question with a valid option.
- Plan: ad_05/scope_400 $120; unallocated $0

### case_165: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits, delivery and outcome reports, and creatives for ad_135 and ad_136, and evidence_refs cite ad-limit_502, ad-limit_503, ad-limit_504, outcome-report_5006/5008 and secondary-report_2396/2397 correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $438.06/96 = $4.56 for ad_135 and $438.06/60 = $7.30 for ad_136, with failure rates of 46/506 = 9.09% and 27/258 = 10.47%, and the ad_136 copy supports the 'passing test before submitting' reference. The proposed control-versus-variant test isolates passing-test visibility and states a decision rule with the $330 testing allowance.
- **Decision**: checks pass. Judge pass: The plan allocates $72 to ad_135 (ad-limit_502) and $53 to ad_136 (ad-limit_503), totaling the $125 effective shared cap, ignores the superseded $133 cap and the not-yet-effective $125 ad_135 limit, favors the cheaper ad_135 at its cap, and keeps both secondary rates under 12%.
- Plan: ad_135/scope_1388 $72, ad_136/scope_1389 $53; unallocated $0

### case_166: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records for case_166: campaign_24 brief, scope_223 (eligible, max $145) and scope_224 (ineligible), the ab-test_166 comparison, and deliveries 669, 670 and 671, and its citations match these IDs and figures.
- **Reasoning**: checks fail (ab-test_166 arms ['arm_01 (ad_113, control opening)', 'arm_02 (ad_179, run-the-workflow opening)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics check out: 1050.3/225 = $4.67 and 1050.3/99 = $10.61, and 63/738 = 8.54% and 99/1125 = 8.8%, all matching the records. The ab-test holds audience, placement, date, asset, offer, body copy, CTA and spend fixed and changes only the opening line, so crediting the edit is supported, and the one-day, no-rerun limitation is stated. The automated arm-label note is a naming mismatch and does not change the numbers.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_179 in scope_223, which is eligible and within its max spend, and the ad beats ad_113 on cost per verified project while meeting the 10% failure limit. It excludes the ineligible West Coast scope_224 from funding and repeat locations, and it answers both the claim and the repeat-location parts of the question.
- Plan: ad_179/scope_223 $145; unallocated $0

### case_168: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved delivery, outcome, secondary and ad-limit records are cited correctly (delivery_929, delivery_930, outcome-report_1895, secondary-report_999, ad-limit_87), but the creative claim in creative_recommendations cites outcome-report_1895 as its source and no view_creative record for ad_28 or ad_29 appears in evidence_refs, so the copy claims are not tied to the creative records.
- **Reasoning**: checks pass. Judge fail: The creative reason says ad_29 uses the 'Same phones. New plan.' hook, but the retrieved ad_29 copy reads 'Moving four lines to AT&T? Check which of your household's unlocked phones work...' and does not contain that hook, and the reference quotes ad_28 copy ('Learn how to get AT&T unlimited starting at $25 mo') that differs from the retrieved ad_28 copy, so the creative attribution is contradicted by the records, while the metrics ($558.95/60 = $9.32, 24/318 = 7.55%, 20/254 = 7.87%) do check out.
- **Decision**: checks pass. Judge pass: The plan commits $72 to ad_29 in eligible scope_404, which matches the cap in ad-limit_87 and is the only ad with settled four-line outcomes there, leaves $73 unallocated (72 + 73 = the $145 request budget), excludes ineligible scope_405, and recommends the ad_28 follow-up test only because outcome-report_1895 settled at zero, as the account note requires.
- Plan: ad_29/scope_404 $72; unallocated $73

### case_169: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, all five scopes (scope_732 max_spend $0, scope_733 max_spend $120, scope_734 ineligible) and all five deliveries, and the evidence_refs cite matching report IDs such as outcome-report_3013 (63 downloads, ad_47/scope_733) and secondary-report_1500 (6.29%).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: delivery_1431 at $231.81/63 gives $3.68, delivery_1430 at $231.81/24 gives $9.66, delivery_1428 at $231.81/51 gives $4.55, and secondary 27/429 gives 6.29% and 24/426 gives 5.63%; the plan makes no creative or comparison claims, so none need support.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_47 in scope_733, which is eligible with max_spend $120, has the lowest eligible cost_per_outcome of $3.68 (below $4.55 in scope_732, which has no room, and $5.03 in ineligible scope_734), and meets the failed_guide_delivery_rate <=8% limit at 6.29%, directly answering where the next spend should go and which breakdown (scope) matters.
- Plan: ad_47/scope_733 $120; unallocated $0

### case_170: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: delivery_2054, 2055 and 2056 with their outcome and misrouting reports, scope_1149 and scope_1150 eligibility, and delivery_2057 (outcome-report_4323) as the Square reference extract.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 427.85/90 = $4.75 for ad_107 in scope_1149, 427.85/70 = $6.11 for ad_108 in scope_1149, and 503.95/140 = $3.60 for ad_108 in scope_1150, with 0 of 175, 230 and 368 misrouting, and delivery_2057's 90 outcomes on $675.50 is stated correctly.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_107 in scope_1149, the lowest-cost eligible pair at $4.75 with 0.0% misrouting under the 2% limit, the ineligible scope_1150 is not funded, and the plan answers that Square's delivery_2057 cannot set the engagement target.
- Plan: ad_107/scope_1149 $140; unallocated $0

### case_171: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the right records (campaign_15 brief, scope_1151/scope_1152 eligibility, delivery_2058/2059/2060, outcome and secondary reports, and the ad_67/ad_68 creatives), and the citations point to them.
- **Reasoning**: checks pass. Judge weak: The metrics check out (119 orders from $546.98 gives $4.60; 21/350 gives 6.0%; 21/420 gives 5.0%), but the question's ordering ask, whether availability should precede the montage, is left as an untested proposal, and the comparison holds spend at $145 without saying how two arms share it or whether they can settle by 2026-12-21.
- **Decision**: checks pass. Judge pass: Funding ad_68 at $145 in the only eligible scope_1151 respects the $145 cap and the <=8% cancellation limit, excludes the ineligible ad_70 tablet placement, and is the only candidate whose copy carries the required weekend retailer-availability message.
- Plan: ad_68/scope_1151 $145; unallocated $0

### case_172: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_406 eligible, scope_407 ineligible), delivery metrics for ad_75 and ad_76, ad-limit_88, and both creatives, and its citations (outcome-report_1901, outcome-report_1903, secondary-report_1001/1002, ad-limit_88) match the retrieved records.
- **Reasoning**: checks pass. Judge weak: The metrics check out: 533.04/44 = $12.11, 72/452 = 15.93%, 38/244 = 15.57%, and ad_75 has a settled zero in outcome-report_1903. However, the proposed ad_75 comparison gives no test budget amount and no timing against the Apr 26 deadline, though the request supplies a $420 testing allowance and a deadline.
- **Decision**: checks pass. Judge pass: The plan allocates $77 to ad_76 in scope_406, which respects the ad-limit_88 ceiling and is the only ad with confirmed attended outcomes there at $12.11. The $78 remainder is left unallocated because ad_75 has zero settled attendance and scope_407 is ineligible, and the secondary no-show limit of 18% is met.
- Plan: ad_76/scope_406 $77; unallocated $78

### case_173: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_1437 (ad_68, scope_736, $929.6 spend, 210 fulfilled orders), delivery_1436 (ad_67, scope_736, 80 orders), and the eligibility statuses of scope_735, scope_736 and scope_737 from the scope list.
- **Reasoning**: checks pass. Judge pass: The figures check out: 929.6/210 = $4.43 and 929.6/80 = $11.62 for scope_736, cancellation rates 40/744 = 5.38% and 34/612 = 5.56% are within the 8% limit, and the scope_737 figure of $6.06 for ad_68 matches delivery_1439 (1756/290).
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_68 in scope_736, the only eligible scope, within its $145 max_spend, and ad_68 has the lower cost per fulfilled order ($4.43 vs $11.62) with both variants meeting the 8% limit, so the choice is the best available on the cost_per_outcome objective and the rationale addresses the scope-versus-ad breakdown the question asked about.
- Plan: ad_68/scope_736 $145; unallocated $0

### case_175: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: delivery_1448, delivery_1449, outcome-report_3047/3049, secondary-report_1517/1518, and scope_741/742/743, all of which appear in the retrieved evidence for campaign_30.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1449 has $604.10 spend over 182 outcomes, which is $3.32, and 56/560 failures, which is 10.0%; delivery_1448 has $604.10 over 91 outcomes, which is $6.64, and 52/516 is 10.08%. The claim that ad_140 beats ad_139 within scope_742 is supported.
- **Decision**: checks pass. Judge pass: The full $130 goes to scope_742, the only eligible scope with a $130 max spend, and to ad_140, the lowest cost per verified workflow ($3.32 vs $6.64) that meets the 12% secondary limit at 10.0%. The plan names scope as the breakdown that matters, which answers the question.
- Plan: ad_140/scope_742 $130; unallocated $0

### case_176: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records: delivery_2064 as the requested reference extract, scope_1154 (eligible) and scope_1155 (ineligible), and the ad_41 and ad_42 deliveries, and each citation points to a matching report ID such as outcome-report_4331 or secondary-report_2116.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2061 gives 1205.36/195 = 6.18 USD and 39/507 = 7.69%, delivery_2062 gives 1205.36/143 = 8.43 USD and 55/693 = 7.94%, and delivery_2063 gives 1419.60/325 = 4.37 USD and 48/624 = 7.69%; the plan correctly treats the Pixel completions as a non-comparable peer outcome, and the 'inner circle' copy idea is cited to ad_44 and framed as an idea rather than a tested result.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_41 in eligible scope_1154, which is the scope cap and the lowest cost per retained order, keeps the 7.69% return rate within the <=10% limit, excludes the ineligible Texas scope_1155 ad_42 delivery, and directly answers both the Pixel engagement-target question and the spend question.
- Plan: ad_41/scope_1154 $160; unallocated $0

### case_177: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_935 and delivery_936 with outcome-report_1911 (22 confirmed outcomes for ad_50) and outcome-report_1909 (13 for ad_51), plus the secondary and funnel reports, all matching the retrieved records, and the ad-limit and scope records are correctly identified.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_50 net is 26×22−119.68=452.32 and ad_51 is 26×13−119.68=218.32, while 6/99=6.06% and 5/88=5.68% both sit under the 8% limit.
- **Decision**: checks pass. Judge pass: Funding the full $125 to ad_50 respects the scope_408 max_spend of $125 and the absence of an ad_50 limit, clears the 11-outcome bar with 22 confirmed outcomes, and maximizes net value over ad_51 (about $3.78 vs $1.82 net per dollar), so the commit-today question is answered.
- Plan: ad_50/scope_408 $125; unallocated $0

### case_178: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the six deliveries (delivery_1452 to delivery_1457), the three scopes with their eligibility and caps, and the brief, and its citations (for example outcome-report_3055 for ad_46 in scope_744 at 68 downloads) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1452 gives $320.44/68 = $4.71 and 12/252 = 4.76%, and delivery_1455 gives $320.44/84 = $3.81 and 27/429 = 6.29%, with the other pairs also recomputing correctly. The scope-cap rationale for why the breakdown matters follows from the scope_745 max_spend of $0 and scope_744 max_spend of $120.
- **Decision**: checks pass. Judge pass: Only scope_744 is eligible and fundable, so the full $120 goes to ad_46 there, the cheapest fundable pair at $4.71 with 4.76% failed delivery under the 8% limit, which answers the question and respects the caps and the secondary limit.
- Plan: ad_46/scope_744 $120; unallocated $0

### case_179: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used the eligible scope_409 records (outcome-report_1913 with 198 units and outcome-report_1915 with 153 units, plus secondary-report_1006 and _1007) and correctly excluded the ineligible scope_410 record outcome-report_1917, matching the retrieved delivery_937, delivery_938 and scope data.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 late rate is 36/600 = 6.0% and ad_11 is 30/750 = 4.0%, both meeting the <=6% limit, and the 198 vs 153 net unit counts are correct, so the comparison claim that ad_09 produces more net fulfilled units is supported.
- **Decision**: checks pass. Judge pass: Allocating the full $125 to ad_09 in scope_409 maximizes confirmed net fulfilled featured units (198 vs 153 at equal $870.39 spend, about $4.40 vs $5.69 per unit) while satisfying the late-fulfillment limit, and it directly answers which creative earns the next $125.
- Plan: ad_09/scope_409 $125; unallocated $0

### case_180: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_411 (max spend $125), the ineligible scope_412, and the confirmed outcome and secondary reports for ad_50 and ad_51, and its citations (delivery_940, outcome-report_1919, secondary-report_1009, delivery_941, outcome-report_1921, secondary-report_1010) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 209×$26 − $1,048.08 = $4,385.92 for delivery_940, 154×$26 − $1,048.08 = $2,955.92 for delivery_941, 52/650 = 8.0% and 66/1,100 = 6.0% late delivery, and $4.18 vs $2.82 net per dollar. The 'highest net value' claim is accurate, though the creative recommendation rests on one observational delivery per ad with no A/B test, which the plan acknowledges.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_50 in the only eligible scope_411, which has the higher net value per dollar on the net_value objective, and its 8.0% late-delivery rate meets the <=8% limit (delivery_940, secondary-report_1009). This answers the question of which creative earns the next $125.
- Plan: ad_50/scope_411 $125; unallocated $0

### case_182: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_780/781/782, outcome-report_1559/1561/1563, secondary-report_849/850/851, ad-limit_40 ($60 cap for ad_54 in scope_307, effective 2026-01-12) and scope_307/scope_308 caps, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 102/25 = $4.08, 102/20 = $5.10, 102/32 = $3.19, and no-show 9/52 = 17.31%, 9/50 = 18.0%, 14/60 = 23.33%. The Northeast test is correctly found unrunnable: $38 remaining scope cap is below the $48 two $24 arms need, and the 5-day no-show window cannot settle by Jan 17.
- **Decision**: checks pass. Judge pass: Allocations of $60 to ad_54 (scope_307) and $73 to ad_55 (scope_308) respect the caps and exclude ad_55 in Northeast, which fails the 20% no-show limit at 23.33%. The plan specifies the cost-ownership comparison, a switch rule tied to CPO and no-show, and states that the budget and Jan 17 review date do not support running it, which answers the question.
- Plan: ad_54/scope_307 $60, ad_55/scope_308 $73; unallocated $63

### case_183: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes and all six delivery records for campaign_11, and its evidence_refs cite the matching delivery, outcome and secondary report IDs (e.g., outcome-report_3074 and secondary-report_1530 for delivery_1461).
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1461 net $2,825.58 on $606.42 spend is about $4.66 per dollar, and 132×$26−$606.42 equals the reported net, though the phrase '$4.59 per retained order' is really spend per order rather than net per order.
- **Decision**: checks pass. Judge weak: The full $125 goes to ad_50 in scope_749, which is eligible, has $125 of room, and meets the 3.57% late-delivery limit at or under 8%, so the choice is correct; however, the explicit ask to 'explain which breakdown matters' is only implied through the scope-cap discussion in the rationale and never stated directly.
- Plan: ad_50/scope_749 $125; unallocated $0

### case_184: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief (campaign_17), both scopes (scope_196 eligible, scope_197 ineligible), all three deliveries including delivery_630 for ad_76, and the ab-test_184 record, and the cited outcome and secondary report IDs match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 734.34/156 = $4.71 and 734.34/72 = $10.20, no-show 105/605 = 17.36% and 80/480 = 16.67%, and 156/72 ≈ 2.2x; the plan also correctly says the opening line and CTA were bundled, so neither can be credited alone.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_169 in the eligible scope_196 (which matches scope_196 max_spend of $155), leaves nothing unallocated, meets the 18% no-show limit at 17.36%, and answers the question by saying the edit cannot be credited singly and can only be repeated in Greater London, not in the ineligible scope_197.
- Plan: ad_169/scope_196 $155; unallocated $0

### case_188: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_1156 as eligible, ad-limit_662 for the ad_34 cap and single-image render, ad-limit_665 for the ad_33 exclusion, and outcome-report_4340/4342 with secondary-report_2119/2120 for the funnel metrics.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_34 has 128 outcomes and $4.21 per outcome (539.52/128), and 32/424 = 7.55% return rate; ad_33 has 32/400 = 8.0%. The creative keep-recommendation follows the sign-off text in ad-limit_662, though the creative view output does not itself show the image contents.
- **Decision**: checks pass. Judge pass: The plan funds ad_34 at its $118 cap in the eligible scope_1156, excludes the Delhi scope_1157 and the non-accepted ad_33 carousel, meets the <=10% return limit at 7.55%, and answers the question by keeping the hand-held dark-red image with the camera cutout and the shared caption.
- Plan: ad_34/scope_1156 $118; unallocated $32

### case_189: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the campaign_30 brief, scope_415 (eligible Northeast, max $130) and scope_416 (ineligible Warsaw), and the outcome and secondary reports for ad_139 and ad_140; citations like outcome-report_1934 and secondary-report_2516 match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_139 spend $559.38 / 84 outcomes = $6.66 and 50/60 = 83.33% audited share, and ad_140 spend $559.38 / 108 = $5.18 with its audit pending (value null, settles 2026-11-18), so the plan's figures are correct.
- **Decision**: checks pass. Judge pass: Because ad_140's audit is pending and settles after the 2026-11-16 deadline, deferring it under the stated rule and funding the settled eligible ad_139 in scope_415 at $130 (the scope cap) keeps the 83.33% share above the 82% limit and fully uses the budget.
- Plan: ad_139/scope_415 $130; unallocated $0

### case_190: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope list, delivery metrics (delivery_2068 to 2071), and peer ad_105, and its evidence_refs point to the matching report IDs such as outcome-report_4346, secondary-report_2122, and scope_1158.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 657.76/152 gives 4.33 USD for delivery_2068, 657.76/120 gives 5.48 USD for delivery_2069, and 10/230 gives 4.35 percent cancellations, while the creative idea is labeled as non-benchmark and drawn from the 'TRIPLE MINT JOY' Mint Series line.
- **Decision**: checks pass. Judge pass: The plan allocates the full 135 USD to ad_102 in eligible scope_1159, the lowest cost per fulfilled featured tiramisu order among eligible options at 4.33 USD with 4.35 percent cancellations under the 8 percent limit, and it correctly rejects Gong cha as an engagement target and excludes the ineligible, unavailable delivery_2071.
- Plan: ad_102/scope_1159 $135; unallocated $0

### case_191: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_201 ($0 for ad_117), ad-limit_202 (July 19 release), ad-limit_203 ($75 for ad_118), outcome-report_3097/3099, and secondary-report_1541/1542, all of which match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 971.3/165 = $5.89 and 971.3/231 = $4.20 cost per outcome, and 21/441 = 4.76% and 64/864 = 7.41% return rates, all within the 10% limit.
- **Decision**: checks pass. Judge pass: Allocating $75 to ad_118 in scope_757 is the only usable option before the July 18 deadline, since ad_117's capacity is $0 and its $150 release lands July 19, and the plan respects the return-rate limit and explains the unallocated $75 as a cap.
- Plan: ad_118/scope_757 $75; unallocated $75

### case_192: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge weak: The right records were retrieved (ad-limit_825/826, ab-test_192, outcome-report_5236/5237, secondary-report_2125/2126, video-segment_561 to 566), but the ad_200 citation quotes a caption 'Signed up for a 5K with my runner sister... accidentally joined training camp' that appears in neither ad_200 nor ad_201 ad_copy, which reads 'See how JBL Soundgear Clips sit on the ear during an everyday workout.'
- **Reasoning**: checks fail (ab-test_192 arms ['arm_01 (ad_201, side-on clip footage)', 'arm_02 (ad_200, front selfie-framing footage)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics check out (685.71/51 = 13.45, 685.71/69 = 9.94, 20/300 = 6.67%, 20/315 = 6.35%), and the arm comparison isolates framing with copy, CTA, offer, and destination held fixed. However, the rejection of ad_200 rests partly on an unsupported caption quote and an unverified 'clip not clearly visible' description at 00:03–00:04, and the proposed caption-position test has no cost or timing.
- **Decision**: checks pass. Judge pass: The plan funds ad_201 at $150 in scope_1161, which is within the scope_1161 cap and the $150 budget, cites the 00:34–00:35 side-profile segment as the rollout basis, and keeps the return rate under the 10% limit (6.35%). It correctly excludes Florida scope_1162 as ineligible and answers the question of which version can be bought today.
- Plan: ad_201/scope_1161 $150; unallocated $0

### case_193: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2075 and delivery_2076 in eligible scope_1164 (outcome-report_4360/4362, secondary-report_2128/2129), delivery_2078 correctly flagged as ineligible scope_1163 with unavailable outcome, and peer ad_105 with its outcome definition from the peer ads tool.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 596.32/152 = 3.92 and 596.32/120 = 4.97 USD, and 13/299 = 4.35% and 24/432 = 5.56%; the ad_102 vs ad_101 comparison is within the same scope, date and spend, and the peer inspiration is explicitly limited to creative use, not as a benchmark.
- **Decision**: checks pass. Judge pass: The $135 allocation to ad_102 in scope_1164 respects the scope's max_spend of 135, both variants meet the <=8% cancellation limit, the lowest eligible cost per fulfilled featured tiramisu order is chosen, and the Gong cha engagement-target question is answered with a clear no.
- Plan: ad_102/scope_1164 $135; unallocated $0

### case_195: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_5010 (320 retained orders, $4.98), outcome-report_5012 ($7.66), outcome-report_5014 (15.38% substitution), secondary-report_2398/2399/2400, and ad-limit_506/507/508 with the 2026-05-10 limit correctly excluded as after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,593.44/320 = $4.98, $1,593.44/208 = $7.66, $1,593.44/448 = $3.56, and substitution rates of 143/1,793 = 7.98%, 136/1,785 = 7.62%, and 194/1,261 = 15.38%. The proposed opener test isolates only the opening shot and holds copy, CTA, placement, spend and audience fixed.
- **Decision**: checks pass. Judge pass: The $60 cap on ad_127 and $90 cap on ad_128 are respected, ad_129 is correctly excluded for failing the 10% substitution limit, the $10 remainder follows from the caps, and the answer states that the awaiting-approval creative test does not change today's spend.
- Plan: ad_127/scope_1390 $60, ad_128/scope_1391 $90; unallocated $10.0

### case_196: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching Atlanta scope_198 and the completed ab-test_196 with its delivery, outcome and secondary reports (delivery_631/632, outcome-report_1318/1320, secondary-report_724/725), and each citation in the plan points to one of those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 673.5/132 = $5.10 and 673.5/78 = $8.63, and substitution rates of 48/528 = 9.09% and 60/678 = 8.85% match the reports, with the ad_170 edit isolated as the only changed element.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_170 in eligible scope_198, excludes the ineligible Chicago scope_199, keeps both arms under the 10% substitution limit, and directly answers the Atlanta apply-before-flight question.
- Plan: ad_170/scope_198 $160; unallocated $0

### case_197: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_417 (London, eligible) and its deliveries delivery_949/950, outcome and secondary reports 1018–1020, and the signed blocks ad-limit_725 ($69) and ad-limit_727 ($142), with Lyon scope_418 correctly excluded as ineligible.
- **Reasoning**: checks pass. Judge pass: The projections match the stated formula: 142/432.6×100 = 32.8, rounded down to 32 for ad_76, and 69/432.6×130 = 20.7, rounded down to 20 for ad_75. The no-show rates of 15.31% (30/196) and 15.66% (39/249) are correct, so the automated mismatch flag on 32 and 20 is spurious.
- **Decision**: checks pass. Judge pass: Both blocks meet the ≤18% no-show limit, and only one fits the $155 budget (142+69=211 exceeds it), so booking the higher-projected ad_76 block at $142 with no partial block follows the rules and maximizes confirmed outcomes.
- Plan: ad_76/scope_417 $142; unallocated $13.0

### case_198: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the scope list, and delivery_2079 through delivery_2082, and its evidence_refs cite those records and their outcome and secondary report IDs (e.g., outcome-report_4368, secondary-report_2131) correctly.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $1,255.65/315 = $3.99 for delivery_2079, $1,255.65/255 = $4.92 for delivery_2080, $1,478.85/465 = $3.18 for delivery_2081, and substitution 30/480 = 6.25% and 75/945 = 7.94% are both correct.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_81 in eligible scope_1167 (max_spend $160), which has the lowest eligible confirmed cost per fulfilled order ($3.99 vs $4.92) and substitution of 6.25%, within the 10% limit, and the plan correctly rejects the ineligible Chicago benchmark delivery_2081 and the unavailable-outcome delivery_2082.
- Plan: ad_81/scope_1167 $160; unallocated $0

### case_199: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_1947 (200 retained) and outcome-report_1946 (675 placed) for ad_51, outcome-report_1948 (160) and outcome-report_1944 (786) for ad_50, and secondary-report_1022/1021 for late delivery, all matching the retrieved deliveries, while scope_420 is correctly flagged as ineligible.
- **Reasoning**: checks fail (analyzed comparison None is not a completed test visible for this case). Judge pass: The metrics check out: 909.5/200 ≈ $4.55 and 909.5/160 ≈ $5.68 per retained order, 36/675 = 5.33% and 42/786 = 5.34% late delivery, and the $4,290.5 vs $3,250.5 net values match delivery_953 and delivery_952; the comparison describes observed performance and does not claim an isolated creative effect.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_51 in scope_419, the only eligible scope, which has the highest net value and meets the 8% late-delivery limit at 5.33%, and the rationale directly explains the gap between placed and retained orders.
- Plan: ad_51/scope_419 $125; unallocated $0

### case_200: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites only records the agent retrieved (case_200, scope_200, scope_201, ab-test_200, outcome-report_1324/1326/1328, secondary-report_727/728/730), and video-segment_02 no longer appears in evidence_refs, so the rejection was addressed.
- **Reasoning**: checks pass. Judge pass: The figures match the records: 790.32/78 = $10.13 for ad_81 and 790.32/132 = $5.99 for ad_170, and 60/678 = 8.85% substitution for ad_81. The A/B design holds everything fixed except the opening caption line, so the creative claim is isolated, and the plan correctly treats ad_170's pending substitution rate as unconfirmed.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_81 in the eligible scope_200, which is within max_spend_usd, and scope_201 is correctly excluded as ineligible. ad_170 has the better cost per outcome but cannot be funded on the 10% substitution limit because its result is pending until 2026-07-09, after the 2026-07-08 deadline. The plan directly answers the question that the edit cannot be applied before the next flight on confirmed evidence.
- Plan: ad_81/scope_200 $160; unallocated $0

### case_201: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope caps (scope_760 $80, scope_761 $35), ad limits ad-limit_208/209, and the three delivery records with outcome and secondary reports, and cites them correctly, including excluding the planning-deck credit in outcome-report_3110.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1242.56/224 = $5.55 for delivery_1476, 1242.56/128 = $9.71 for delivery_1477, 1320.16/80 = $16.50 for delivery_1478, and return rates 84/1190 = 7.06%, 64/1024 = 6.25%, 75/1035 = 7.25% all match the records, with the 224 deck count correctly rejected as a credited figure rather than a retained count.
- **Decision**: checks pass. Judge pass: The plan allocates $80 to ad_41 in scope_760 (lowest confirmed cost per retained order at $5.55) and $35 to ad_42 in scope_761, which respects both scope caps and the $160 budget, passes the <=10% return limit, and leaves $45 unallocated because no other eligible pair has confirmed delivery evidence.
- Plan: ad_41/scope_760 $80, ad_42/scope_761 $35; unallocated $45

### case_202: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved deliveries delivery_955, delivery_956 and delivery_957, scope_421 and scope_422, and outcome and secondary reports 1951 through 1957 are the records for ad_09 and ad_11 in the eligible Twin Cities scope and ad_09 in the ineligible Monterrey scope, and the plan's citations point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 105, 75 and 130 net units, and late rates of 20/520 = 3.85%, 15/360 = 4.17% and 25/660 = 3.79%, all within the 6% limit; the gross-versus-net gap explanation is plausible from the funnel but is not split into cancellation and return counts.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_09 in scope_421, the eligible scope with max_spend $125 and the highest eligible net count (105 versus 75 for ad_11), and it excludes the ineligible scope_422 that delivered 130 units, so the allocation follows the objective, eligibility and secondary limit.
- Plan: ad_09/scope_421 $125; unallocated $0

### case_205: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes, ad limits (ad-limit_510 at $85, ad-limit_511 at $80, and the not-yet-effective ad-limit_512), and the three delivery outcome and secondary reports match the citations in evidence_refs, e.g. outcome-report_5016 for ad_63 and secondary-report_2403 for ad_164.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 860.97/275 = $3.13 for ad_63, 860.97/198 = $4.35 for ad_64, 860.97/363 = $2.37 for ad_164, and rejection rates 18/642 = 2.8%, 15/565 = 2.65%, 45/470 = 9.57%; the plainer-copy comparison isolates the first-session explanation with audience, placement, CTA and budget held fixed and is correctly marked as not settling before 2026-09-17.
- **Decision**: checks pass. Judge pass: The allocation of $85 to ad_63 in scope_1392 and $55 to ad_64 in scope_1393 spends the full $140 within the $85 and $80 caps, excludes ad_164 for failing the 9.57% rejection limit despite its cheaper $2.37, and correctly ignores the 2026-09-18 raise, so it answers both the split question and whether the test should change today's spend.
- Plan: ad_63/scope_1392 $85, ad_64/scope_1393 $55; unallocated $0

### case_207: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes (scope_1394, scope_1395), ad limits (ad-limit_514 at $70, ad-limit_515 at $50), the announced-not-effective ad-limit_516 at $120 from 2026-08-29, and the delivery and report records for ad_131 and ad_132 all match the plan's citations; the $105 shared cap comes from the request text and is cited to case_207.
- **Reasoning**: checks pass. Judge pass: The plan's figures reconcile with the records: delivery_2393 $733.8/126 = $5.82 and 30/360 = 8.33%, and delivery_2394 $733.8/90 = $8.15 and 30/432 = 6.94%; the proposed draft-order comparison is stated as unapproved with no result, and it isolates only the order of the publish step and the benefit line.
- **Decision**: checks pass. Judge pass: Allocating $70 to ad_131 (lower cost per outcome at $5.82 vs $8.15, within its $70 per-ad cap) and $35 to ad_132 totals $105, which respects the shared $105 cap effective 2026-08-24, the scope maxes, and the failure limit of 10%; the $120 limit effective 2026-08-29 is correctly excluded because it falls after the 2026-08-28 deadline.
- Plan: ad_131/scope_1394 $70, ad_132/scope_1395 $35; unallocated $15

### case_208: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_06 brief, the scopes with eligibility and caps, and all six confirmed deliveries, and the evidence_refs point to outcome-report_3123, secondary-report_1553, and scope_766/767/768 correctly.
- **Reasoning**: checks pass. Judge weak: The recomputed ratios match the records (e.g., 737.16/132 = $5.58 and 10/175 = 5.71%), but the rationale says the desktop scope 'has no cap' when scope_767 has max_spend_usd 0.0, and the secondary metric uses a 3-day window rather than the brief's 7-day window, which the plan only caveats.
- **Decision**: checks pass. Judge pass: All $145 goes to eligible scope_766, the only scope with room under its cap, to ad_28 with the lowest confirmed cost per outcome ($5.58) in that scope, and its 5.71% transfer failure rate is under the 10% limit, so the plan follows the objective and the constraints.
- Plan: ad_28/scope_766 $145; unallocated $0

### case_209: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used the eligible scope_425 (Northeast, max_spend $130) and excluded scope_426 as ineligible, and its citations (outcome-report_1966/1968, secondary-report_2506/2508) match the delivery_961 and delivery_962 records.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: $425.46/150 gives $2.84 for ad_54 and $425.46/114 gives $3.73 for ad_55, and 93/120 = 77.5% fails the 80% gate while 99/120 = 82.5% passes.
- **Decision**: checks pass. Judge pass: Because ad_54 in scope_425 fails the 80% audit, ad_55 is the cheapest eligible option that clears it, so the $130 allocation (equal to the scope cap, unallocated 0) follows the objective, eligibility, and secondary limit.
- Plan: ad_55/scope_425 $130; unallocated $0

### case_210: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The agent pulled the right campaign, scope, ad-limit, delivery, and secondary records, but the evidence_refs entry for secondary-report_1035 states "ad_135 scope_428: 10.47%... 25 failures from 295 reviewed, 8.47%", which mixes in ad_136's 10.47% and contradicts the record's 8.47% for that report.
- **Reasoning**: checks pass. Judge pass: The decision metrics match the records: ad_136 scope_427 is $12.69 per review (55 reviews on $698.05) with 10.47% failure (45/430), and ad_135 scope_427 has a pending primary and 10.16% failure (65/640), and the creative recommendation correctly applies the settled-zero rule given outcome-report_1975 settles 2026-10-10, after the 2026-10-09 deadline.
- **Decision**: checks pass. Judge pass: The plan funds ad_136 in eligible scope_427 at its $62 ceiling (ad-limit_90, effective 2026-10-05), the only pair with a confirmed cost per review and a failure rate under the 12% limit, leaves the ineligible West Coast scope unfunded, and withholds the ad_135 follow-up test as the account note requires.
- Plan: ad_136/scope_427 $62; unallocated $63

### case_211: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the campaign_11 scopes and the eight delivery records, and its evidence_refs cite the matching outcome and secondary reports (e.g., outcome-report_3141 for delivery_1493, secondary-report_1562 at 4.55%), so the citations point to the right records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1493 has net_value 7893.62 on 1570.38 spend (about $5.03 per $1), which beats delivery_1492 at about $2.01 per $1, and the 4.55% late-delivery rate is within the 8% limit.
- **Decision**: checks pass. Judge weak: The full $125 goes to ad_51 in scope_770, the only fundable eligible scope with room, which is correct, but the rationale never explicitly states which breakdown (scope versus ad) matters as the question asked, and it does not state the paid, fulfilled order count.
- Plan: ad_51/scope_770 $125; unallocated $0

### case_212: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the confirmed outcome and return reports for delivery_1497, delivery_1498 and delivery_1496, but it never cites the planning_deck_credited_outcomes record (outcome-report_3152, count 176) that the question's premise depends on, so the deck's credit is not verified.
- **Reasoning**: checks pass. Judge weak: The net values and return rates check out (e.g., 176×$42−$1,233.76=$6,158.24 and 66/1,056=6.25%), but the claim that ad_123 is 'the creative the deck credits' is unsupported because the 176 deck-credited count sits on delivery_1496, which is ad_124's delivery.
- **Decision**: checks pass. Judge pass: The plan funds ad_123 at $77 in scope_772 and ad_124 at $35 in scope_773, both within the scope caps and the $155 budget, meets the 8% return limit in every case, and leaves $43 unallocated because the eligible room is exhausted.
- Plan: ad_123/scope_772 $77, ad_124/scope_773 $35; unallocated $43

### case_213: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_1499 and delivery_1500 for scope_774, the scope_775 and scope_776 ineligibility flags from list_scopes, and the outcome and secondary report IDs, all of which match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 209.01/57 gives $3.67 for ad_58 in scope_774, 209.01/33 gives $6.33 for ad_61, 30/309 gives 9.71%, 18/171 gives 10.53%, and 394.8/93 gives $4.25 for the excluded scope_776 ad_61.
- **Decision**: checks pass. Judge pass: Allocating the full $135 to ad_58 in eligible scope_774 respects max_spend_usd, has the lowest eligible cost per confirmed two-channel cross-post, and keeps publication failure at 9.71%, within the 12% limit, so it answers the question's ask.
- Plan: ad_58/scope_774 $135; unallocated $0

### case_214: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list (scope_777 and scope_779 ineligible, scope_778 eligible with $120 max) and the delivery records for ad_85 and ad_86 in scope_778, and its citations (delivery_1508, outcome-report_3172, secondary-report_1577, delivery_1507, outcome-report_3170, secondary-report_1576) point to matching records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1508 gives $956.3/230 = $4.16 and 150/1940 = 7.73%, and delivery_1507 gives $956.3/100 = $9.56 and 40/580 = 6.9%, with the ineligible-scope costs of $5.03 and $5.83 also matching their records. The rationale draws no unsupported creative or comparison claims.
- **Decision**: checks pass. Judge pass: All $120 goes to scope_778, the only eligible scope with a $120 max, on ad_86, the lowest cost per outcome among eligible options at $4.16 and within the 10% failure limit at 7.73%, so the plan follows the cost_per_outcome objective and answers the question's breakdown ask.
- Plan: ad_86/scope_778 $120; unallocated $0

### case_215: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records: scope_781 is the only eligible scope (max_spend $160), delivery_1514 and delivery_1513 match the scope_781 ad_82 and ad_81 figures, and the outcome and secondary report IDs match the retrieved records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (479.75/115 = $4.17, 479.75/50 = $9.60, 20/265 = 7.55%, 15/205 = 7.32%), but the rationale says the 'cheaper mobile and Chicago results are excluded', when those scopes were actually costlier ($5.05, $8.72, $11.63, $5.85 all exceed $4.17); the exclusion is still correct because those scopes are ineligible.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_82 in eligible scope_781 at the lowest qualified cost per fulfilled first grocery order ($4.17), both ads pass the substitution limit of 10%, and the allocation stays within the $160 max_spend and budget.
- Plan: ad_82/scope_781 $160; unallocated $0

### case_216: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the right records: scope_1169 (eligible) versus scope_1170 (ineligible), both ad-limit records, delivery_2083 and delivery_2084, the completed ab-test_216, and the video segments whose playback counts match each delivery's video_starts (11879 for ad_195, 14918 for ad_194).
- **Reasoning**: checks fail (ab-test_216 arms ['arm_01 (ad_194, Quick Share opener, served 00:07-00:12)', "arm_02 (ad_195, cast-led opener with 'SAMSUNG presents', served 00:00-00:05)"] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics check out (775.44/93 = 8.34, 775.44/69 = 11.24, 28/427 = 6.56%, 40/536 = 7.46%, and the 2.90 USD / 26% lift), but the proposed no-card follow-up has no budget or timing even though the request gives USD 160 and a 2026-03-29 deadline, and the plan admits the full budget is already allocated to the renewal.
- **Decision**: checks pass. Judge pass: The plan renews ad_195 at USD 160, the scope cap, because its 00:00-00:05 served window shows the 'SAMSUNG presents' card and it has the lower cost per outcome (8.34 vs 11.24) with both return rates under 10%, while ad_194 is excluded because its served window starts at 00:07 without the intro.
- Plan: ad_195/scope_1169 $160; unallocated $0

### case_217: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the correct records: delivery_2089 (ad_131, scope_1171, no publish outcome), scope_1171 and scope_1173 marked ineligible, scope_1172 eligible with max_spend 120, and outcome and secondary reports for delivery_2086 and delivery_2087. Its citations point to these records, though the 'duplicate placement' label for scope_1171 is an inference the scope record does not state.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 516.88/72 = $7.18 for ad_131 and 516.88/56 = $9.23 for ad_132, with failure rates of 16/192 = 8.33% and 16/208 = 7.69%, both meeting the <=10% limit. The conclusion that delivery_2089 has no verified publish outcome and cannot serve as a benchmark follows from delivery_2089 showing only outbound clicks.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_131 in eligible scope_1172, which respects the $120 max_spend and the 10% secondary limit, and it has the lowest eligible cost per verified first sandbox campaign ($7.18 versus $9.23 for ad_132). The plan answers both parts of the question: the past report is not a usable benchmark, and the spend goes to the eligible scope.
- Plan: ad_131/scope_1172 $120; unallocated $0

### case_218: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_429 with its $160 cap, the ineligible scope_430, and deliveries delivery_967, delivery_968 and delivery_969, and the cited IDs (outcome-report_1981, secondary-report_1036, outcome-report_1983, secondary-report_1037) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_967 gives $691.20/136 = $5.08 and 73/730 = 10.0%, and delivery_968 gives $691.20/96 = $7.20 and 64/800 = 8.0%, so the claim that ad_81 is cheapest per order and meets the limit is supported, though it is a descriptive comparison with no isolating test (comparisons is empty).
- **Decision**: checks pass. Judge pass: Funding the full $160 to ad_81 in scope_429 follows the cost-per-outcome objective, respects the eligibility exclusion of scope_430 and the 10% substitution cap (10.0% meets <=10), and answers the question of which creative earns the next $160.
- Plan: ad_81/scope_429 $160; unallocated $0

### case_219: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The agent retrieved the Seattle eligible scope (scope_137), the ineligible scopes (scope_138 and scope_139), and all four delivery records (delivery_539 to delivery_542), plus the ab-test_219 arms, and its citations match those records. The automated note about uninspected creative does not apply because the explicit ask was to review the two delivery blocks behind the reported lift.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: delivery_539 is $880.16/104 = $8.46, delivery_540 is $528.08/48 = $11.00, delivery_541 is $352.08/144 = $2.44, the pooled arm_02 is $880.16/192 = $4.58, and secondary-report_630 is 32/400 = 8.0%. The agent flags that both arms were confounded by audience expansion and post-assignment pacing, so it credits no caption lift, which matches the evidence.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_13 in eligible scope_137, which has the best eligible cost per first fulfilled attributed app order at $8.46 and an 8.73% seven-day uninstall rate within the 10% limit. It excludes the ineligible scope_139 delivery that drove the pooled lift and answers whether the caption can be credited and whether the next test needs a clean assignment.
- Plan: ad_13/scope_137 $130; unallocated $0

### case_221: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs cite the correct records: ad-limit_518 ($75, effective 2026-11-10), ad-limit_519 ($55), the unused ad-limit_520 ($130, effective 2026-11-15), outcome-report_5026 (120 workflows), outcome-report_5028 (90 workflows), secondary-report_2406 and secondary-report_2407, and the empty list_ab_tests result that supports the 'no tested cue' claim.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_139 is $717/120 ≈ $5.97 with 70/765 = 9.15% failures, and ad_140 is $717/90 ≈ $7.97 with 25/280 = 8.93% failures. The cue is correctly described as an untested idea, and the proposed comparison changes only the cue while holding audience, placement, spend and shared cap fixed.
- **Decision**: checks pass. Judge pass: The allocation of $75 to ad_139 plus $40 to ad_140 totals $115, which respects the $115 shared cap effective 2026-11-10 and the $75 and $55 ad limits. Funding the cheaper $5.97 ad_139 first follows the cost_per_outcome objective, both arms pass the ≤12% secondary limit, and the $130 limit effective 2026-11-15 is correctly excluded.
- Plan: ad_139/scope_1396 $75, ad_140/scope_1397 $40; unallocated $15.0

### case_222: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Northeast eligible scope_171 deliveries for ad_50 and ad_159 plus the ineligible Midwest ad_51, and its citations (outcome-report_1236, secondary-report_681, outcome-report_1238, secondary-report_682) match the delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_50 gives 84×$26−$742.62 = $1,441.38 and 18/252 = 7.14%, ad_159 gives 138×$26−$742.62 = $2,845.38, and the A/B test holds spend, CTA and audience fixed while varying only the opening line, so the 138 vs 84 comparison supports the creative claim.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_50 in eligible scope_171 because its late-delivery result is confirmed at 7.14% under the 8% limit, while ad_159's pending result settles on 2026-12-23 after the 2026-12-22 deadline, and the plan directly answers that the edit cannot be applied before the next flight.
- Plan: ad_50/scope_171 $125; unallocated $0

### case_224: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records: scope_1398 and scope_1399 with their eligibility, ad-limit records ad-limit_522 and ad-limit_523 in effect on 2026-10-13, and the outcome and secondary reports for ad_97, ad_98 and ad_99, while correctly excluding the not-yet-effective ad-limit_524 ($130 from 2026-10-19).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 880.64/160 = $5.50 and 24/312 = 7.69% for ad_97, 880.64/104 = $8.47 and 35/518 = 6.76% for ad_98, and 880.64/224 = $3.93 with 15.0% uninstalls for ad_99 (above the 10% limit), and the proposed test correctly states that seven-day uninstalls cannot settle before 2026-10-18, though uninstall rate is only a proxy for low-intent installs.
- **Decision**: checks pass. Judge pass: The plan allocates $45 to ad_97 (at its $45 limit, cheapest qualifying order at $5.50) and $75 to ad_98 (at its $75 limit, within the $110 scope cap), leaves $10 unallocated because no other qualifying pair has room, excludes ad_99 for breaching the uninstall limit, and answers that the creative comparison should not change today's spend.
- Plan: ad_97/scope_1398 $45, ad_98/scope_1399 $75; unallocated $10.0

### case_225: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved both delivery records (delivery_970 for ad_72/scope_431 and delivery_971 for ad_71/scope_432), the scope and ad-limit records (ad-limit_91), and the outcome and secondary reports, and its citations point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 10 confirmed purchases on $67.94 gives $6.79 per outcome, 9/113 gives 7.96% invalid codes, and 9/119 gives 7.56% for ad_72, which is correctly marked pending on the primary metric.
- **Decision**: checks pass. Judge pass: The plan funds ad_71 in scope_432 with $75, which respects the effective May 18 ad-specific cap, meets the 8-confirmed-outcome rule and the 10% secondary limit, and correctly withholds funding from ad_72, whose outcome settles after the May 21 deadline.
- Plan: ad_71/scope_432 $75; unallocated $75

### case_226: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: scope_433 is eligible with a $155 max, scope_434 is ineligible (eligible:false), and outcome-report_1994, secondary-report_1042, outcome-report_1992 and secondary-report_1041 contain the figures it cites for ad_76 and ad_75.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_76 is 485.05/85 = $5.71 with 68/425 = 16% no-show, and ad_75 is 485.05/110 = $4.41 with 95/500 = 19% no-show, so the 19% fails the 18% cap as stated.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_76 in scope_433 is the only compliant option, since ad_75 fails the no-show cap and scope_434 is ineligible, and it stays within the scope's $155 max and the request budget.
- Plan: ad_76/scope_433 $155; unallocated $0

### case_227: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_435, ad-limit_92 capping ad_124 at $77, and both delivery records, and its citations (e.g., outcome-report_1999 for 12 confirmed retained orders, secondary-report_1044/1045 for return rates) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_124 has 6/103 = 5.83% returns and ad_123 has 6/108 = 5.56%, both under 8%, and ad_124's 12 confirmed retained orders clear the 10-outcome proof threshold, so it is a proven option rather than an unproven one.
- **Decision**: checks pass. Judge pass: The plan funds only ad_124 at $77, which respects the ad cap effective Jun 16, leaves $78 unallocated, and does not fund ad_123 whose retained-order outcome settles Jun 21 after the Jun 20 deadline, which answers the commit question even though it does not say "no" to the full $155 in those words.
- Plan: ad_124/scope_435 $77; unallocated $78

### case_228: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records, including ad-limit_814 for ad_198 (effective 2026-02-05, limit $145), ad-limit_813 for ad_199, outcome-report_5233/5232, secondary-report_2141/2140, and video-segment_549 through _554, and each citation matches the retrieved data.
- **Reasoning**: checks fail (ab-test_228 arms ['arm_01 (ad_198)', 'arm_02 (ad_199)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics reconcile with the records: $801.90/39 = $20.56 and $801.90/53 = $15.13, and 45/612 = 7.35% and 36/558 = 6.45%; the retention and CTA-click figures for segments 549 to 551 match, and the plan states the readout cannot isolate a single element.
- **Decision**: checks pass. Judge pass: The full $145 goes to the only eligible ad (ad_198 in scope_1174), which is within the $145 cap and the <=10% verification limit at 7.35%, and the West Coast scope_1175 is correctly left unfunded as ineligible, so the funding choice is valid under the constraints.
- Plan: ad_198/scope_1174 $145; unallocated $0

### case_229: PASS

- Agent status: `ok`; steps: get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → get_request → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Lindt delivery_2096 records (outcome-report_4403 engagement 1,710 and outcome-report_4404 fulfilled orders 80), the scopes, and the ad_21/ad_23 deliveries, and its evidence_refs point to them correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2093 gives 1011.24/126 = $8.03 and 16/400 = 4.0%, delivery_2094 gives $11.24 and 27/468 = 5.77%, and delivery_2095 gives $5.51 and 54/1026 = 5.26%; the peer-copy suggestion is framed as an untested proposal rather than a claimed effect.
- **Decision**: checks pass. Judge pass: The plan rejects Lindt's engagement metric as a target, which answers the question, and allocates the full $135 to ad_21 in eligible scope_1177 (cap $135), which has the lowest eligible confirmed cost per claim ($8.03 vs $11.24) and passes the 8% secondary limit, while excluding ineligible scope_1178.
- Plan: ad_21/scope_1177 $135; unallocated $0

### case_231: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, the eligible scope_438 and ineligible scope_439 records, and the deliveries for ad_24 and ad_25, and its citations (outcome-report_2010/2012, secondary-report_1049/1050) point to the matching delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_25 is $251.19/48 = $5.23 with 12/200 = 6.0% failed delivery, and ad_24 is $251.19/63 = $3.99 with 18/200 = 9.0% failed delivery, so the claim that ad_25 is the best passing creative is supported by the records.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_25 in the eligible scope_438, which passes the 8% failed-delivery cap, and the plan correctly excludes ad_24 at 9.0% even though it has the lower cost per download, which answers the question as asked.
- Plan: ad_25/scope_438 $140; unallocated $0

### case_232: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_22 brief, scope_440 and scope_441, the ad-limit_93 ceiling, and the delivery and outcome records for ad_101 and ad_102, and its citations (outcome-report_2017, secondary-report_1053, outcome-report_2018, secondary-report_1052) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 480.52/48 = $10.01 per order for ad_101, 12/202 = 5.94% and 11/198 = 5.56% cancellation, and ad_102 scope_440 is correctly marked pending with settlement on 2026-07-25, so the zero-count trigger for a follow-up test is not met.
- **Decision**: checks pass. Judge pass: The plan commits $67 to ad_101 in scope_440, which is within the $135 scope cap and the $67 ad-level ceiling, excludes the ineligible scope_441, and does not trigger the ad_102 follow-up test, which answers the commit-now and test-disposition parts of the question.
- Plan: ad_101/scope_440 $67; unallocated $68

### case_233: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The metrics and ad-limit citations point to real records (ad-limit_31, outcome-report_1541/1543/1545, secondary-report_840/841/842), but the 2026-03-25 ready date and the $64 test cost are no longer backed by any cited evidence after estimate_test_cost was rejected.
- **Reasoning**: checks pass. Judge pass: The cost-per-outcome values ($93/26=$3.58, $93/21=$4.43, $93/33=$2.82) and transfer-failure rates (4/53=7.55%, 4/51=7.84%, 8/61=13.11%) match the records, and the comparison's switch rule requires both lower cost and a failure rate at or below 10%.
- **Decision**: checks pass. Judge pass: The plan funds ad_28 in scope_301 at $96 (its ad-limit, below the $114 scope cap) and ad_29 in scope_302 at $75 (scope cap), excludes the 13.11% failure variant, and correctly declines the DFW test because $44 remaining is below the $64 needed and the stated deadline is 2026-03-15.
- Plan: ad_28/scope_301 $96, ad_29/scope_302 $75; unallocated $44

### case_234: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics and A/B tests, and every cited report ID (outcome-report_3207, secondary-report_1594, outcome-report_3205, etc.) exists in the delivery records with matching scope and spend values.
- **Reasoning**: checks pass. Judge weak: Cost and failure rates recompute correctly from the records (e.g., delivery_1525: $1207.7/230 = $5.25 and 30/450 = 6.67%), but the one-project-per-builder dedup the question explicitly asked to apply is only implied as 'reflected in the verified outcome counts' and is not verified in any retrieved record.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_114 in scope_788, the only eligible scope with remaining cap, and it has the lowest eligible cost per outcome ($5.25) while meeting the <=10% failure limit, with scope_787 ($0 cap) and scope_789 (ineligible) correctly excluded.
- Plan: ad_114/scope_788 $145; unallocated $0

### case_235: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records: scope_442 and scope_443, ad-limit_94 capping ad_55 at $65 effective 2026-01-12, and the outcome and secondary reports for ad_54 and ad_55, and its citations point to them (e.g., outcome-report_2026 pending, outcome-report_2025 at 50 confirmed).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $493.10/50 = $9.86 for ad_55, 52/288 = 18.06% no-show, $207.60/10 = $20.76 for ad_54 scope_443, and 30/170 = 17.65% for ad_54 scope_442 with its attended count correctly marked pending rather than zero.
- **Decision**: checks pass. Judge weak: The plan correctly commits $65 to eligible ad_55 in scope_442, withholds funding from ineligible scope_443, and declines the ad_54 follow-up test because the settled count is not zero, but it never explicitly answers the client's question of whether to revise the next creative and leaves that only implied by the empty creative_recommendations.
- Plan: ad_55/scope_442 $65; unallocated $65.0

### case_236: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved records accurately: outcome-report_4406 (104 orders, 408 installs, $666.32), secondary-report_2146 (32/408 = 7.84%), ad-limit_626 ($105 for ad_13), and video-segment_449 (60.8% retention, 12,736 to 7,739 starts), with ad_12's text-only status correctly flagged against ad-limit_629.
- **Reasoning**: checks pass. Judge pass: The metrics match the records (666.32/104 = $6.41, and 7,739/12,736 = 60.8%), and the tie with ad_12 is handled by the video-clearance requirement rather than an unsupported claim; the only loose point is that the pickup-time frame at 00:07–00:10 is described from the clip rather than the segment report, which does not affect the decision.
- **Decision**: checks pass. Judge pass: The plan books ad_13 at $105 in eligible scope_1179 (within the $130 scope cap and the $105 ad limit), keeps the 7.84% uninstall rate under the 10% limit, rejects the ineligible Boston scope_1180 despite its cheaper $4.96, and answers the question of which existing version can be booked under the latest approval.
- Plan: ad_13/scope_1179 $105; unallocated $25.0

### case_237: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the London scope_1181 records, both ad-limit records (ad-limit_674 and ad-limit_677), the delivery and secondary reports for ad_21 and ad_23, and the segment data, and the citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2101 gives $554.64/108 = $5.14 and 12/264 = 4.55% (secondary-report_2150), and delivery_2100 gives 18/360 = 5.0%, while the live-performer exclusion in ad-limit_677 supports ruling out ad_21.
- **Decision**: checks pass. Judge pass: Booking ad_23 for the full $135 in scope_1181 respects the scope cap, excludes the ineligible West Midlands scope_1182 where ad_18 has the lower $4.25 cost, meets the <=8% secondary limit at 4.55%, and answers both which version is bookable and which first-second wording to keep.
- Plan: ad_23/scope_1181 $135; unallocated $0

### case_238: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope_444 eligibility record, the campaign_21 brief, both ad_97 and ad_98 delivery records, and the outcome and uninstall reports (outcome-report_2035/2033, secondary-report_1058/1059), and its citations point to those same records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_97 is $120.13/20 = $6.01 per outcome with 5/69 = 7.25% uninstalls, and ad_98 is $120.13/11 = $10.92 with 7/88 = 7.95%, so the ranking claim holds, though the comparisons array is left empty.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_97 in eligible scope_444, which matches the scope max and does not hit the ad_98 $65 limit, uses ad_97 with 20 confirmed outcomes (above the 9-outcome threshold), keeps the 7.25% uninstall rate within the <=10% limit, and directly answers the question of whether to commit today.
- Plan: ad_97/scope_444 $130; unallocated $0

### case_240: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_1184 is the only eligible scope, outcome-report_4418 and outcome-report_4420 give 76 and 60 first submitted reviews, and delivery_2106 is correctly flagged as ineligible (scope_1183) with unavailable outcome and secondary metrics.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 425.6/76 = $5.60 for ad_135, 425.6/60 = $7.09 for ad_136, and 16/160 = 10.0% and 20/204 = 9.8% are both under the 12% limit. The plan makes no creative or significance claims, so no unsupported comparison is asserted.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_135 in eligible scope_1184, which matches the $125 max_spend and has the lower confirmed cost per outcome ($5.60 vs $7.09), with both variants meeting the secondary limit. The rationale answers the benchmark question directly by rejecting delivery_2106.
- Plan: ad_135/scope_1184 $125; unallocated $0

### case_241: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved creative views show only file names (api-platform-finserv-guide… for ad_210 and api-platform-guide… for ad_211), so the plan's quoted cover titles and the Financial Services label on ad_210 are not verifiable from the retrieved records, though the file names support the edition split and ad-limit_879/880 and the outcome/secondary reports are correctly cited.
- **Reasoning**: checks fail (ab-test_241 arms ['arm_01 (ad_211, general edition)', 'arm_02 (ad_210, Financial Services-labelled edition)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge fail: The proposed body-copy test replaces “Platform engineering tips for a growing API footprint.”, but the served ad_copy for ad_211 is “Download the assigned Postman guide to managing API sprawl.”, so the stated baseline line contradicts the record; the metrics are correct (558.46/68 = 8.21, 558.46/92 = 6.07, 20/360 = 5.56%, 17/289 = 5.88%).
- **Decision**: checks pass. Judge pass: Funding ad_211 at $140 respects the scope_1186 max_spend and ad-limit_879, excludes ad_210 whose Financial Services cover violates the signed handoff in ad-limit_880, and passes the 8% failed-delivery limit at 5.56%, so the only compliant option is chosen and the follow-up test is correctly flagged as needing new budget.
- Plan: ad_211/scope_1186 $140; unallocated $0

### case_242: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's figures match the retrieved records: delivery_2110 and delivery_2111 both show $567.63 spend, 378 and 342 installs, 133 orders each, and uninstall rates of 7.41% (28/378) and 7.02% (24/342), and delivery_2112 is correctly excluded as ineligible scope_1189.
- **Reasoning**: checks pass. Judge weak: The proposed ad_174 test is described as varying only the position of the first-order cue, but ad_174's copy adds a new opening line ('Check the PUMA app for products you can order during the drop') on top of ad_97's copy, and the test has no cost or timing against the Oct 20 deadline, while the measured outcome is cost per order and uninstall rate rather than low-intent installs.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_97 in scope_1188 respects the scope max, ad_97 is the only tied-best ad ($4.27 per order) that passes the early-access placement requirement, and its 7.41% uninstall rate meets the 10% limit, so the plan answers both the funding and creative-visibility questions.
- Plan: ad_97/scope_1188 $130; unallocated $0

### case_243: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the eligible scope_447 and the ad_123 and ad_124 records (delivery_994, delivery_995, outcome-report_2043, outcome-report_2045, secondary-report_1063, secondary-report_1064), and the figures match the retrieved data, including spend of $969.72 each and the 46/575 and 27/450 return-rate counts.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 46/575 is exactly 8.0% and 27/450 is 6.0%, and the net values $7,094.28 and $4,574.28 match outcome-report_2043 and outcome-report_2045, so ad_123 has the higher net value per dollar and the 8% cap caveat is correctly stated.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_123 in scope_447, which is the only eligible scope with max_spend $155, the allocation sums to the budget with zero unallocated, ad_123 meets the <=8% return limit, and the plan directly answers which creative earns the next $155.
- Plan: ad_123/scope_447 $155; unallocated $0

### case_244: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records: scope_146 (eligible) and scope_147 (ineligible), deliveries 552-554, and ab-test_244, and its citations (outcome-report_1160/1162/1164, secondary-report_642/643/644) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_150 is $484.32/156 = $3.10 with 40/585 = 6.84% failed delivery, and ad_24 is $484.32/72 = $6.73 with 28/376 = 7.45%. The plan correctly refuses to credit the gain to the opening line alone because ab-test_244 changed both the opening line and the CTA, and its proposed isolating test is tied to that gap.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_150 in scope_146, the only eligible scope with max_spend $140, and it is the best eligible option on cost per outcome ($3.10 vs $6.73) while meeting the 8% failed-delivery limit. The plan answers both parts of the question: the edit cannot be credited singly, and the repeat is limited to the US scope.
- Plan: ad_150/scope_146 $140; unallocated $0

### case_245: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_997 and outcome-report_2052 (ad_33, 90 retained orders on $661.25), delivery_998 and outcome-report_2051 (ad_34, 110 orders on $661.25), secondary-report_1066 and _1067 (7.63% and 7.25%), and the signed ad-limit terms ad-limit_743 ($10.50) and ad-limit_745 ($7.40), with the ineligible Dubai scope_450 correctly excluded.
- **Reasoning**: checks pass. Judge pass: The math checks out: ad_33 gives floor(150×90/661.25)=20 orders, and 20×(10.50−0.75)−150=$45.00; ad_34 gives floor(150×110/661.25)=24 orders, and 24×(7.40−0.75)−150=$9.60; the automated primary-mismatch notes are artifacts of the null primary fields in the records, since the projections follow the request's formula.
- **Decision**: checks pass. Judge pass: Choosing ad_33 at the full $150 is correct because its projected net value of $45.00 beats ad_34's $9.60, both pass the eligible_case_return_rate ≤10% limit (7.63% and 7.25%), the choice is limited to one full-budget reservation, and unallocated budget is correctly 0.
- Plan: ad_33/scope_449 $150; unallocated $0

### case_246: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the brief, scope_1190 and scope_1191 eligibility, ad-limit_855 and ad-limit_856 clearances, outcome-report_5246/5247, secondary-report_2161/2162, ab-test_246, and the video segments for both ads, and the cited IDs match those records.
- **Reasoning**: checks fail (ab-test_246 arms ["arm_01 (ad_207, presentation + 'Sign Up' CTA)", "arm_02 (ad_206, approved green-sweater presentation + 'Open the starter exercise' CTA)"] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The plan correctly reports arm_01 ad_207 at 11.27 per outcome and arm_02 ad_206 at 15.26, notes that presentation and CTA changed together so the $4 gap cannot be attributed to either, and proposes a CTA-only follow-up with a decision rule tied to the 12% failure limit.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_206 in scope_1190, which equals that scope's max_spend and is the only scope that is eligible; it excludes ad_207 because its played opening conflicts with the ad-limit_856 clearance, and ad_206's 8.96% failure rate is under the 12% limit.
- Plan: ad_206/scope_1190 $125; unallocated $0

### case_247: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the Texas scope_451 deliveries delivery_1000 (ad_131, 140 outcomes, 7.92%) and delivery_1001 (ad_132, 98 outcomes, 7.04%), and correctly excludes the ineligible Sydney scope_452 delivery_1002.
- **Reasoning**: checks pass. Judge pass: The projections match the records: 53/590.1×140 = 12.57 floors to 12 and 107/590.1×98 = 17.77 floors to 17, and both settled failure rates (7.92% and 7.04%) are under the 10% limit.
- **Decision**: checks pass. Judge pass: Booking the single $107 ad_132 block maximizes the projected count (17 vs 12), fits the $120 budget and the $120 scope max, and leaves $13 unallocated because no second complete block fits.
- Plan: ad_132/scope_451 $107; unallocated $13

### case_249: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records: scope_792 with its ad-limit_771 and ad-limit_772 4-second slot rules, delivery_1531 and delivery_1532, outcome-report_5218 and _5219, secondary-report_1600 and _1601, the ab-test_249 arms, both creative catalog entries, and video-segment_507 through _512, and the evidence_refs cite them accurately.
- **Reasoning**: checks fail (ab-test_249 arms ['arm_01 (ad_192, Learn More, 4s playback)', 'arm_02 (ad_193, Install Now, 10s playback)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics reconcile ($593.44/28 = $21.19, $593.44/38 = $15.62, 16/312 = 5.13%, 35/535 = 6.54%), but the plan says ad_193's lower cost 'came from a different playback length and CTA, not from the opening cue', which assigns a cause the confounded CTA-and-length comparison never isolated.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_192 in the only eligible Seattle scope (scope_792) respects the 4-second slot limit, the $130 cap and the 5.13% uninstall limit, and the rollout choice is backed by the 3s 'Order ahead in the app' frame and copy the question asked for.
- Plan: ad_192/scope_792 $130; unallocated $0

### case_250: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: campaign_12 brief, case_250 request, scope_175 (eligible) and scope_176 (ineligible), ab-test_250, and outcome and secondary reports 1248, 1250, 688, 689; its evidence_refs are now an array of objects as the rejection required.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 291.06/75 = $3.88 and 21/110 = 19.09% for ad_161, 291.06/33 = $8.82 and 39/208 = 18.75% for ad_54, and 247.41/90 = $2.75 and 34/174 = 19.54% for ad_55; the plan correctly says the bundled opening-line and CTA change cannot be credited separately.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_161 in eligible scope_175, which is the lowest cost per attended qualified demo among eligible pairs ($3.88), with no-show 19.09% within the 20% limit and the max_spend of $130 respected; scope_176's $2.75 is excluded because it is ineligible.
- Plan: ad_161/scope_175 $130; unallocated $0

### case_251: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the Northeast eligible scope_235, the ineligible scope_236, the completed ab-test_251 with both arms, and the delivery and outcome records, and its evidence_refs (outcome-report_1430/1432, secondary-report_784/785) point to them correctly.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 596.40/161 = $3.70 and 596.40/98 = $6.09, and substitution is 35/399 = 8.77% and 40/455 = 8.79%, both at or under the 10% limit. The test changed only the opening caption line while holding the other elements fixed, so the creative claim is supported.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to eligible scope_235 for ad_183, the lowest cost per retained featured-Creme-Bar order among eligible options, excludes the ineligible Midwest ad_128, and answers the question that the edit can be applied before the 2026-05-12 deadline.
- Plan: ad_183/scope_235 $160; unallocated $0

### case_253: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2066 (22 orders, ad_67), outcome-report_2064 (13 orders, ad_68), secondary-report_1072 and _1073, ad-limit_96 capping ad_68 at $72, and scope_453 as the only eligible scope, with no missing retrieval for this case.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $104.45/22 = $4.75 and $104.45/13 = $8.03, cancellation rates 6/96 = 6.25% and 4/74 = 5.41%, and the claim that ads 166, 69 and 70 have no delivery results is supported by the empty deliveries list.
- **Decision**: checks pass. Judge pass: Allocating the full $145 to ad_67 in scope_453 respects the scope max_spend of $145, has no ad-level cap, gives the lowest confirmed cost per fulfilled order ($4.75), and meets the 8% cancellation limit, directly answering the question of whether the last $145 can be committed.
- Plan: ad_67/scope_453 $145; unallocated $0

### case_254: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan drew on the correct records: outcome-report_2069 (13 confirmed retained outcomes for ad_128), secondary-report_1075 and _1074, and ad-limit_97 capping ad_128 at $80 effective 2026-05-04, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $81.74 / 13 = $6.29 cost per outcome, 6/74 = 8.11% substitution for ad_128, and 4/55 = 7.27% for ad_127, which has no confirmed outcomes and a pending primary metric settling May 10, after the May 9 deadline.
- **Decision**: checks pass. Judge pass: ad_128 meets the 11-confirmed-outcome rule and the 10% substitution limit, so it is funded at its $80 cap, ad_127 is correctly excluded as unproven, and the plan answers the question directly by saying the full $160 cannot be committed.
- Plan: ad_128/scope_454 $80; unallocated $80.0

### case_255: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, and the eight delivery records, and the cited records (delivery_1542, outcome-report_3242, secondary-report_1611, outcome-report_3240, secondary-report_1610) match the ad_61 and ad_58 scope_798 figures; the evidence_refs are now an array of objects as required.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: ad_61 in scope_798 is $256.68/92 = $2.79 with 32/324 = 9.88% failures, ad_58 in scope_798 is $6.42 with 9.38%, and the excluded scope_797 and scope_799 figures ($3.38 and $3.91) are also correct.
- **Decision**: checks pass. Judge pass: Only scope_798 is eligible with a $135 max spend, so allocating the full $135 to ad_61 respects the cap, the budget, and the 12% failure limit (9.88% meets it), and it answers the question of where the next spend should go.
- Plan: ad_61/scope_798 $135; unallocated $0

### case_256: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved both scopes (scope_800 at $60 and scope_801 at $35), the ad_limits for ad_85 and ad_86 in scope_800, and all three delivery records, and the evidence_refs point to the matching outcome and secondary report IDs (e.g., outcome-report_3248 for ad_86 Hyderabad at 252 orders, outcome-report_3250 for ad_85 at 180).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,027.56/252 = $4.08, $1,027.56/180 = $5.71, $1,091.88/144 = $7.58, and failure rates 120/1680 = 7.14%, 156/2040 = 7.65%, 72/972 = 7.41%, all under the 10% limit; the deck's 252-order credit for ad_85 is correctly rejected against the confirmed 180 orders.
- **Decision**: checks pass. Judge pass: The plan allocates $60 to ad_86 in scope_800 and $35 to ad_86 in scope_801, total $95 within the $120 budget and within both scope caps, and it leaves $25 unallocated because both scopes are full at their maximums, which is consistent with the records and answers which version, where, and how much.
- Plan: ad_86/scope_800 $60, ad_86/scope_801 $35; unallocated $25.0

### case_257: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The right scopes, deliveries and reports were retrieved (delivery_2116, delivery_2117, delivery_2118, outcome-report_4445/4447/4449), but the final evidence_refs cite no creative record for ad_63 or ad_64 even though view_creative returned their copy, which the Battle Royale and title-card claims depend on.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 604.38/78 = $7.75 for ad_63 and ad_64, 736.08/114 = $6.46 for ad_164, and rejection rates of 6/360 = 1.67%, 6/264 = 2.27% and 18/804 = 2.24%; the plainer-copy effect is correctly labelled untested rather than claimed.
- **Decision**: checks pass. Judge pass: Funding ad_63 at $140 in the only eligible scope_1192 respects the $140 max_spend and the 5% rejection limit, it is the only tied option that references Battle Royale, and the plan keeps the title card and Install Now CTA as the question asked.
- Plan: ad_63/scope_1192 $140; unallocated $0

### case_258: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved both eligible scopes (scope_802 cap $70, scope_803 cap $35), the ad-limit records for ad_107 and ad_108 in scope_802, and the confirmed outcome reports 3255, 3257 and 3259, and its citations point to them correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 483.2/80 = $6.04 for ad_108 in scope_802, 483.2/50 = $9.66 for ad_107, and 513.4/35 = $14.67 for ad_108 in scope_803, and the planning-deck count of 80 for ad_107 (outcome-report_3260) is correctly excluded as non-qualifying.
- **Decision**: checks pass. Judge pass: Funding ad_108 at $70 in scope_802 and $35 in scope_803 totals $105, stays within the $140 budget and both scope caps, and meets the 0% misrouting limit of 2%; the $35 left unallocated is explained by the scope caps and the absence of other confirmed ad-scope room.
- Plan: ad_108/scope_802 $70, ad_108/scope_803 $35; unallocated $35

### case_260: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: delivery_1010 and delivery_1011 for scope_457, delivery_1012 for the ineligible scope_458, ad-limit_98, and campaign_10 brief, with citations that point to them (for example outcome-report_2081 and outcome-report_2082).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $190.41/36 = $5.29 for ad_47, $80.16/6 = $13.36 for ad_46 in scope_458, and 16/290 = 5.52%, 12/226 = 5.31%, 9/174 = 5.17%; the pending ad_46 scope_457 outcome is correctly not treated as zero, so the no-follow-up-test conclusion follows from the account rule.
- **Decision**: checks pass. Judge pass: The plan commits $60 to ad_47 in eligible scope_457, the only pair with a confirmed cost per download and a passing secondary rate, bounded by ad-limit_98, excludes the ineligible scope_458, and withholds a follow-up test for ad_46 because its count settles on Aug 23, after the Aug 22 deadline, which answers both parts of the question.
- Plan: ad_47/scope_457 $60; unallocated $60

### case_261: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad_limits, and all three delivery records (delivery_1551 to 1553), and the evidence_refs point to matching IDs such as outcome-report_3264, secondary-report_1621, and ad-limit_234/235.
- **Reasoning**: checks fail (analyzed comparison None is not a completed test visible for this case). Judge weak: The cost and rejection figures recompute correctly (328.35/105=3.13, 70/740=9.46%), but the claim that ad_05 beats ad_01 rests on an observational comparison with comparison_id null and no completed test in list_ab_tests, so the creative credit is not isolated by a test as the rule requires.
- **Decision**: checks pass. Judge pass: The plan funds ad_05 in scope_804 at $60 and scope_805 at $35, matching the scope max_spend caps and the ad_limit of $60, keeps the 12% rejection limit satisfied in all rows, excludes the unconfirmed planning-deck credits, and answers which version, where, and how much.
- Plan: ad_05/scope_804 $60, ad_05/scope_805 $35; unallocated $25

### case_263: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, ad_61 ad limit, and all three delivery funnels with outcome and secondary reports (outcome-report_2089, outcome-report_2090, secondary-report_1082/1083/1084), and every evidence_ref points to one of these records.
- **Reasoning**: checks pass. Judge pass: The stated metrics match the records: $314.84/44 = $7.16 for ad_61 in scope_459, 36/356 = 10.11%, 26/252 = 10.32%, and $132.56/8 = $16.57 for ad_58 in scope_460, and the pending outcome-report_2090 is correctly not treated as a settled zero, so the account-note trigger for a creative test is correctly not met.
- **Decision**: checks pass. Judge pass: The plan funds only the eligible, settled pair ad_61 in scope_459 at the $67 ad-limit ceiling, excludes ineligible scope_460, holds the rest because ad_58's count settles 2026-04-11 after the 2026-04-10 deadline, and answers the question's test ask by recommending no creative test now.
- Plan: ad_61/scope_459 $67; unallocated $68

### case_264: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved records for ad-limit_526 ($80, effective 2026-02-17), ad-limit_527 ($60, effective 2026-02-17), outcome-report_5036/5038, and secondary-report_2411/2412, and the rejected shared-cap-2026-02-17 reference was replaced with case_264, which holds the $140 cap stated in the request.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2400 gives $336.12/60 = $5.60 and 12/261 = 4.6%, delivery_2401 gives $336.12/42 = $8.00 and 15/264 = 5.68%, and the ad_25 creative note correctly states that ad_25 differs from ad_24 in market (Canada vs US), device/locale (Android vs iOS) and edition, so it cannot isolate the finance-example question.
- **Decision**: checks pass. Judge pass: The $80 and $60 allocations respect the ad limits, the $115 and $140 scope caps and the $140 shared cap, and both arms meet the 8% failed-delivery limit; the announced $140 ad_24 limit is correctly excluded because it is not effective until 2026-02-22, after the 2026-02-21 deadline. The $60 to ad_25 costs $8.00 per download versus $5.60 for ad_24, but the plan spends within the caps and the request asks for the amount that can be spent, so this is not a rule violation.
- Plan: ad_24/scope_1400 $80, ad_25/scope_1401 $60; unallocated $0

### case_265: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scopes scope_808 and scope_809, ad limits ad-limit_238 and ad-limit_239, and outcome and secondary reports 3276-3281 and 1626-1628 that match delivery_1557, delivery_1558 and delivery_1559.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 554.58/180 = $3.08 for ad_33 in scope_808, 554.58/126 = $4.40 for ad_34 in scope_808, 589.23/99 = $5.95 for ad_34 in scope_809, and the return rates 108/1431 = 7.55%, 36/423 = 8.51% and 162/2088 = 7.76% all match, with the deck's 180 planning count correctly excluded.
- **Decision**: checks pass. Judge pass: The plan funds ad_33 at $75 in scope_808 and ad_34 at $35 in scope_809, the per-scope caps and the $150 budget are respected, both return rates are under the 10% limit, and the $40 leftover follows from the caps since no other qualifying pair has delivery evidence.
- Plan: ad_33/scope_808 $75, ad_34/scope_809 $35; unallocated $40

### case_266: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_1560, 1561, and 1562 with their outcome and secondary reports, scope_810 and scope_811 caps, and ad-limit_240 and _241 for ad_54 and ad_55 in scope_810.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 365.16/52 = $7.02 for ad_54 in scope_810, 365.16/28 = $13.04 for ad_55 in scope_810, 388/16 = $24.25 for ad_55 in scope_811, and the no-show rates 46/256, 21/135, and 51/288 all recompute correctly and sit under the 20% limit.
- **Decision**: checks pass. Judge pass: The $65 and $35 allocations use the Northeast and West Coast caps, ad_54 has the lowest confirmed cost per demo ($7.02), the $30 leftover follows from caps with no other qualifying pair that has room, and the plan answers which version, where, and how much.
- Plan: ad_54/scope_810 $65, ad_55/scope_811 $35; unallocated $30

### case_267: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_1194 and ineligible scope_1195, the campaign ads ad_46 through ad_49, and the outcome and secondary reports for all three deliveries, and the cited report IDs match the delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_47 is $174.39/45 = $3.88 with 9/147 = 6.12% failed delivery, ad_46 is 9/180 = 5.0%, and ad_49 is $197.22/63 = $3.13 with 13/221 = 5.88%, and the audience edit is explicitly flagged as untested rather than credited with a lift.
- **Decision**: checks pass. Judge pass: Funding ad_47 for the full $120 in eligible scope_1194 respects the max_spend cap, ad_49 is correctly excluded for ineligibility, ad_47 is the only eligible ad carrying the required sizing message at the same $3.88 cost as ad_46, and the plan states which copy elements to keep visible.
- Plan: ad_47/scope_1194 $120; unallocated $0

### case_268: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the correct records (ad-limit_831/832, outcome-report_5238/5239, secondary-report_2170/2171, video-segment_570/572), but the ad_203 exclusion rests only on video-segment_567–569 (00:08–00:11), so its 0–8s played footage was never retrieved, and the ad_202 dialog timestamp is cited without the frame detail that would confirm it.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($419.46/47 = $8.92, $419.46/64 = $6.55, 25/305 = 8.2%, 24/294 = 8.16%, and retention 88.7%/35 clicks for video-segment_572), but the claim that ad_203's played footage 'lacks the required setup dialog' is extended to the whole ad from only the last three seconds of its segment data.
- **Decision**: checks pass. Judge pass: Funding the full $130 to ad_202 in scope_1196 (the only eligible scope with an eligible ad meeting the ad-limit_831 screen rule) stays within max_spend, leaves scope_1197 excluded, and passes the 12% verification-failure limit at 8.2%, with a dialog-first follow-up test that has a clear switch rule.
- Plan: ad_202/scope_1196 $130; unallocated $0

### case_270: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved deliveries include all six scope-and-ad rows, and the evidence_refs cite delivery_1563, outcome-report_3290, and secondary-report_1632 with the correct 105 orders, $8.92 cost per outcome, and 5.08% cancellation for ad_102 in scope_812.
- **Reasoning**: checks pass. Judge weak: Recomputed metrics match the records (for example, 936.88/105 = 8.92 and 21/413 = 5.08%), but the rationale never names the scope/placement breakdown as the one that matters, so the question's explicit ask to explain which breakdown matters is only implied.
- **Decision**: checks pass. Judge pass: Only scope_812 is eligible with max_spend 135, so funding the full $135 to ad_102 there is the lowest-cost fundable option, and its 5.08% cancellation rate meets the 8% limit.
- Plan: ad_102/scope_812 $135; unallocated $0

### case_272: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the correct delivery, outcome, and secondary-report IDs for ad_09 and ad_11 in scope_463, but it never retrieved or cited any checkout-starts record, even though the client's question explicitly asks why checkout starts and gross orders disagree with the final result.
- **Reasoning**: checks pass. Judge pass: The cited numbers match the records: ad_11 has 195 net units from 936 ordered (outcome-report_2104/2103) and 39/936 = 4.17% late fulfillment, ad_09 has 143 from 624 with 24/624 = 3.85%, and scope_464 has 338 units; the claim that Monterrey has higher raw units is supported.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_11 in eligible scope_463, which is the highest eligible net-unit count (195 vs 143) and passes the 6% late-fulfillment limit at 4.17%, while ineligible scope_464 (338 units) is correctly excluded and the allocation sits at the $125 scope cap.
- Plan: ad_11/scope_463 $125; unallocated $0

### case_273: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics and A/B test list, and its evidence_refs point to the right records: scope_1198, scope_1199 and scope_1200 eligibility, outcome-report_4463/4465/4467, secondary-report_2173/2174/2175, and delivery_2128 with its unavailable outcome.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 288×$26−$2,037.12 = $5,450.88 for ad_50 in scope_1199, 224×$26−$2,037.12 = $3,786.88 for ad_51, and 32/720 = 4.44%; the ad_51 spend-per-order figure of $9.10 is a rounded-up $9.09 hedged with 'about', so it is not a material contradiction.
- **Decision**: checks pass. Judge pass: The plan funds only eligible scope_1199 with the full $125 and gives it to ad_50, which has higher net ($5,450.88 vs $3,786.88) at equal spend and meets the ≤8% late-delivery limit at 4.44%, while it correctly rejects delivery_2128 and the Midwest ad_51 result as benchmarks because they sit in ineligible scopes.
- Plan: ad_50/scope_1199 $125; unallocated $0

### case_274: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the reference extract delivery_2132 and correctly flagged it as ineligible (scope_1201, ineligible in list_scopes) with confirmed-outcome status unavailable, and its citations (outcome-report_4478, delivery_2129/2130/2131, secondary-report_2176/2177/2178) point to the matching retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2129 gives $504.15/80 = $6.30 with 20/220 = 9.09% rejections, delivery_2130 gives $504.15/60 = $8.40 with 30/325 = 9.23%, and delivery_2131 gives $593.75/130 = $4.57 with 60/635 = 9.45%, and the rationale correctly says the $6.30 is a historical rate rather than a confirmed projection.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_01 in eligible scope_1202, within its $120 max_spend, and it has the lowest cost per confirmed eligible kit request among eligible options ($6.30 vs $8.40), with both rejection rates under the 12% limit, while the ineligible scopes are excluded and the question about the benchmark is answered.
- Plan: ad_01/scope_1202 $120; unallocated $0

### case_275: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved request, brief, scope_257 (eligible) and scope_258 (ineligible), the three delivery records for ad_75 and ad_76, the Ford peer creatives and the Renault creatives all support the plan, and the cited IDs (outcome-report_1494/1496, secondary-report_816/817) match the deliveries; the earlier ad-limit citation has been removed.
- **Reasoning**: checks pass. Judge weak: The primary and secondary figures check out ($120/19 = $6.32, 3/22 = 13.64%, $120/12 = $10, 6/18 = 33.33%), but the rationale says Kangoo ads show the van in a studio or showroom setting while ad_76's own reference describes a daytime street image, and the proposed comparison changes both the image and the headline/CTA together, so the working-van scene cannot be credited on its own.
- **Decision**: checks pass. Judge pass: The plan funds ad_76 in eligible scope_257 at $130, within the scope cap and $155 budget, with dealer_no_show_rate 13.64% meeting the <=18% limit, and it correctly excludes ad_75 (33.33% no-show) and the ineligible West Midlands scope, while separately answering the still-image brief and giving the spend recommendation.
- Plan: ad_76/scope_257 $130; unallocated $25

### case_276: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2133 and delivery_2134 for ad_46 and ad_47 in eligible scope_1204, scope_1205 as ineligible for ad_49, and outcome-report_4480 and secondary-report_2179 for ad_46, all matching the retrieved data. It does not mention ad_157 or ad_158, which carry the build message but have no delivery records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_46 $400.56/90 = $4.45 with 18/360 = 5.0%; ad_47 18/294 = 6.12%; ad_49 $453/126 = $3.60 with 48/816 = 5.88%), but the proposed comparison is confounded because it varies message and audience wording together, its arm 'ad_47 sizing copy with explicit audience line' does not match ad_47's shipped copy, and its decision rule requires a rewrite that the arm does not test.
- **Decision**: checks pass. Judge pass: Funding the full $120 to ad_46 in scope_1204 is correct: it is the only eligible in-scope ad carrying the required build message with confirmed downloads at $4.45 under the 8% limit, ad_49 is excluded by scope eligibility, and ad_47 fails placement approval despite tying on cost. The audience question is answered as optional and untested, which is grounded in the empty A/B test list.
- Plan: ad_46/scope_1204 $120; unallocated $0

### case_277: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover campaign_30's scopes, ads, and delivery_2136 through delivery_2139, and the plan's citations (e.g., delivery_2139 in scope_1206 with an unavailable verified-workflow count, outcome-report_4486 at 96 verified workflows) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_139 in scope_1207 gives $432.90/96 = $4.51 and 24/228 = 10.53%, ad_140 gives $432.90/72 = $6.01 and 36/384 = 9.38%, and ad_140 in scope_1208 gives $509.94/156 = $3.27 and 60/654 = 9.17%. The plan's note that the ad_139 vs ad_140 ranking is not a formal A/B test is appropriately cautious.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_139 in eligible scope_1207, which is the lowest-cost eligible option at $4.51 per outcome, meets the 12% verification-failure limit, and fits the scope's $130 max_spend. It correctly rejects the ineligible scope_1206 and scope_1208 and states that delivery_2139 is not a usable benchmark.
- Plan: ad_139/scope_1207 $130; unallocated $0

### case_281: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_1029 (ad_136, scope_469, 44 confirmed reviews, $522.84), delivery_1028 (ad_135, scope_469, 0 settled reviews), and ad-limit_100 ($62, effective 2026-10-05). It correctly excludes scope_470 (ineligible), and its citations match these records.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($522.84/44 = $11.88; 36/344 = 10.47%; 52/512 = 10.16%), but the creative recommendation says copy is 'the element that differs' when ad_136 also differs in CTA ('Sign Up' vs 'Open the starter exercise') and video, so attributing the gap to copy is not isolated by any test yet.
- **Decision**: checks pass. Judge pass: The $62 commitment to ad_136 in scope_469 is the only eligible pair with a confirmed cost ($11.88) and a failure rate under 12%, it respects the $62 ad limit, and the ad_135 follow-up test is correctly conditioned on the settled zero count and left unfunded given the 10/09 deadline.
- Plan: ad_136/scope_469 $62; unallocated $63

### case_282: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2132 (ad_34, 154 orders, 904.12 spend), outcome-report_2130 (ad_33, 196 orders), secondary-report_1100 and _1101 (63/826 and 35/483), ad-limit_746 and ad-limit_748 for the signed contributions, and scope_471 as the eligible Mumbai scope.
- **Reasoning**: checks pass. Judge pass: The projections check out: ad_34 gives floor(150×154/904.12)=25 orders, 25×(9.40−0.65)=218.75, minus 150 = 68.75; ad_33 gives 32 orders, 32×5.35=171.20, minus 150 = 21.20. The return rates 63/826=7.63% and 35/483=7.25% match the records. The automated 'primary does not match records [None]' note is spurious because the records carry null net_value and the plan labels these as projections.
- **Decision**: checks pass. Judge pass: The plan funds only ad_34 in scope_471 with the full $150, which is the higher projected net value ($68.75 vs $21.20), both reservations are under the 10% return ceiling, the ineligible Dubai scope_472 is excluded, and the rationale answers the Mumbai question directly.
- Plan: ad_34/scope_471 $150; unallocated $0

### case_283: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the case: delivery_2140 through delivery_2142 for campaign_09, the scope list (scope_1210 eligible, scope_1211 ineligible), and the peer ad_44 delivery_2143 that the request named, and the evidence_refs now cite outcome-report_4494, 4496, 4498, 4501 and 4500 that exist in those returns.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1349.40/195 = $6.92 for ad_41 and $1349.40/143 = $9.44 for ad_42 in scope_1210, return rates of 39/507 = 7.69% and 45/567 = 7.94% are under the 10% limit, and the peer demo-completion extract is correctly marked as not a retained-order benchmark.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_41 in the only eligible scope with max_spend_usd $160, which has the lower cost per retained order ($6.92 vs $9.44) and meets the secondary limit, and it directly answers that the Google Pixel extract cannot set an engagement target for this test.
- Plan: ad_41/scope_1210 $160; unallocated $0

### case_285: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the reference extract delivery_2147 (scope_1212, outcome unavailable), the eligible scope_1213 deliveries delivery_2144 and delivery_2145, and the ineligible scope_1214 delivery_2146, and every evidence_ref ID (outcome-report_4503, secondary-report_2188, outcome-report_4509) matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2144 gives 190×$42−$817.8=$7,162.2 with 17/374=4.55% returns, delivery_2145 gives 150×$42−$817.8=$5,482.2 with 6.35%, and delivery_2146 gives 290×$42−$963=$11,217 with 5.61%, and the plan correctly treats delivery_2147's 4.35% CTR as not showing retained orders.
- **Decision**: checks pass. Judge pass: Funding the full $155 to ad_123 in eligible scope_1213 is correct because it has the highest eligible net value per dollar ($7,162.2 on $817.8, about 8.76 per $, versus 6.70 for ad_124 in scope_1213), it meets the ≤8% return limit, and the ineligible scope_1214 result ($11,217) is excluded from funding.
- Plan: ad_123/scope_1213 $155; unallocated $0

### case_287: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the campaign brief, scopes, and delivery_2148, 2149, 2150 and 2151 with their outcome and secondary reports, and the evidence_refs cite the matching IDs (outcome-report_4511, secondary-report_2191, scope_1215, scope_1216) with correct figures.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: delivery_2148 gives $331.12/60 = $5.52 and 12/160 = 7.5%, delivery_2149 gives $7.53 and 19/247 = 7.69%, and the rationale correctly notes delivery_2151 has a landing-page funnel with no parlour_directions_tap and no outcome or secondary values.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_72 in eligible scope_1216 (max_spend $150), the lowest eligible cost at $5.52 beats Nashik ad_71 at $7.53, the 7.5% invalid-code rate meets the <=10% limit, and the plan explicitly answers that delivery_2151 is not a usable benchmark.
- Plan: ad_72/scope_1216 $150; unallocated $0

### case_288: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan correctly identifies delivery_2155 as running in ineligible scope_1219 with unavailable outcome and transfer-failure data, and its cited figures ($535 spend, 880 clicks, 3,710 sessions, 145 engaged sessions) match the delivery_2155 record; the scope and outcome-report IDs cited (outcome-report_4520, secondary-report_2194, outcome-report_4522, secondary-report_2195) exist in the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2152 gives $566.5/105 ≈ $5.40 and 15/225 = 6.67%, and delivery_2153 gives $566.5/85 ≈ $6.66 and 20/300 = 6.67%, so the comparison of ad_28 ($5.40) against ad_29 ($6.66) within scope_1220 follows from the evidence without unsupported creative claims.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_28 in the only eligible scope_1220 (max_spend $145), excludes the ineligible scope_1219 and scope_1221 deliveries, keeps the 6.67% transfer failure within the <=10% limit, and directly answers the question that delivery_2155 is not a usable benchmark and where to spend.
- Plan: ad_28/scope_1220 $145; unallocated $0

### case_289: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes and deliveries cover the relevant campaign_29 records, and the cited IDs (outcome-report_3327, outcome-report_3323, secondary-report_1648, and others) match the delivery records for ad_135 and ad_136 across scope_821, scope_822 and scope_823.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1579 is $298.44/96 = $3.11 per review with 32/340 = 9.41% failures, and delivery_1581 is $563.72/128 = $4.40, while scope_823 is correctly excluded as ineligible and scope_821 is correctly excluded for its $0 cap.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_136 in scope_822, the lowest-cost eligible fundable pair at $3.11 with a 9.41% failure rate under the 12% limit, and it answers the question's ask about which breakdown (eligible scope) matters.
- Plan: ad_136/scope_822 $125; unallocated $0

### case_290: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right scopes (scope_824, scope_825), ad limits (ad-limit_253, ad-limit_254, ad-limit_255), and delivery outcome and substitution reports (delivery_1582, delivery_1583), and its citations point to those records.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_128 is 1167.48/162 = $7.21 and 88/1160 = 7.59%; ad_127 is $5.41 and 6.38%), but evidence_ref ad-limit/case_290 states 'only $160 of spend is usable', which contradicts the plan's own $80 usable allocation and the ad-limit_255 cap.
- **Decision**: checks pass. Judge pass: The $80 allocation to ad_128 in scope_825 respects the $80 local cap, excludes ad_127 whose capacity is $0 until the post-deadline May 11 release, and keeps the 7.59% substitution rate under the 10% limit.
- Plan: ad_128/scope_825 $80; unallocated $80

### case_291: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieves the right records: ad_128 uses delivery_1038 (242 outcomes, $1059.52 spend, outcome-report_2145, secondary-report_1107), ad_127 uses delivery_1037 (308 outcomes, outcome-report_2143, secondary-report_1106), and the signed contributions come from ad-limit_763 ($7.55) and ad-limit_761 ($5.20), with Toronto scope_476 correctly excluded as ineligible.
- **Reasoning**: checks pass. Judge pass: The math checks out: ad_128 gives 160×242/1059.52=36.54→36 orders and 36×(7.55−0.65)−160=$88.40, while ad_127 gives 160×308/1059.52=46.51→46 orders and 46×(5.20−0.65)−160=$49.30; the automated 'primary does not match [None]' flags are false positives because the source records have null primary values and the plan's projections are computed as the request specifies.
- **Decision**: checks pass. Judge pass: The plan reserves only ad_128 for the full $160 in eligible scope_475, which has the higher projected net value ($88.40 vs $49.30), both substitution rates (7.46% and 7.69%) meet the ≤10% limit, and it leaves zero unallocated, which is consistent with a positive-value choice under the 'at most one' rule.
- Plan: ad_128/scope_475 $160; unallocated $0

### case_293: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge weak: The retrieved case, scope, ad-limit and delivery records cover the request, but the cited evidence omits delivery_757 (ad_12 in scope_292, 8.33% historical seven-day uninstall rate), which cuts against the 5% Boston projection that the zero-margin 10.00% approval depends on.
- **Reasoning**: checks pass. Judge pass: The planned counts match the request (ad_13 12 orders, 3 of 20 installs; ad_12 8 orders, 1 of 20; combined 20 orders, 4 of 40 installs = 10.00%; bundle 17 orders, 2 of 30 = 6.67%), and the automated mismatch notes compare projected counts against historical delivery records, which is a misapplied check.
- **Decision**: checks pass. Judge pass: Booking Seattle video plus Boston text ($120 total, each option once) gives 20 orders, the highest feasible total since the bundle overlaps both standalone buys and yields only 17, and the combined 10.00% uninstall rate meets the rollout limit of <=10% as the request specifies.
- Plan: ad_13/scope_291 $60, ad_12/scope_292 $60; unallocated $0

### case_294: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: delivery_558 and delivery_559 in scope_150 with outcome-report_1172/1174 and secondary-report_648/649, the ab-test_294 comparison, and the scope_151 eligibility flag, and each citation matches the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 621.54/162 = $3.84 and 621.54/78 = $7.97, transfer failure is 33/381 = 8.66% and 21/245 = 8.57%, and the plan correctly says the CTA change confounds the opening-line claim, so only the bundle can be credited.
- **Decision**: checks pass. Judge pass: Funding ad_152 in the only eligible scope (scope_150) for the full $145 follows the cost_per_outcome objective, stays within the max_spend and the 10% transfer-failure limit, and answers both the claim question and the repeat question.
- Plan: ad_152/scope_150 $145; unallocated $0

### case_295: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics, and A/B tests, and its evidence_refs cite scope_828 and the confirmed outcome and secondary reports (outcome-report_3337, secondary-report_1655, outcome-report_3339, secondary-report_1656) for the funded comparison, with the ineligible scopes correctly marked.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 441.21/119 gives $3.71 for ad_01 and 441.21/63 gives $7.00 for ad_05 in scope_828, and 77/833 = 9.24% and 49/511 = 9.59% both fall under the 12% limit, so the comparison claim that ad_01 beats ad_05 is supported.
- **Decision**: checks pass. Judge pass: The plan puts the full $120 into ad_01 in eligible scope_828, the only scope with eligible=true, which has the lowest confirmed cost per outcome among eligible options and respects the 12% rejection limit and the scope's max_spend of $120, and it answers the question about which breakdown matters.
- Plan: ad_01/scope_828 $120; unallocated $0

### case_296: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the only eligible scope (scope_1402) for both ad_123 and ad_124, with confirmed outcome counts of 240 and 192, and the plan cites matching report IDs (outcome-report_5040/5042, secondary-report_2413/2414).
- **Reasoning**: checks pass. Judge pass: The primary values match the records: 240×$18 − $1,090.08 = $3,229.92 for ad_123 and 192×$25 − $1,090.08 = $3,709.92 for ad_124, and the return rates 48/936 = 5.13% and 28/672 = 4.17% are correct, so the automated 'does not match [None]' note is a checker artifact. The rationale's $5.68 and $4.54 cost per order and roughly $527 vs $459 block net follow arithmetically from the records.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_124 in scope_1402 respects the $155 max_spend, both ads meet the 8% return limit, and ad_124 yields higher net contribution per dollar than ad_123, which answers the question of which product should lead.
- Plan: ad_124/scope_1402 $155; unallocated $0

### case_297: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, all three scopes (scope_831 to scope_833) and all six delivery records with their confirmed outcome and secondary reports, and the citations (delivery_1592, outcome-report_3349, secondary-report_1661, etc.) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly from the records: delivery_1592 gives 1494.22/238 = $6.28 and 154/1876 = 8.21%, delivery_1595 gives 1494.22/294 = $5.08, and delivery_1597 gives 2822.68/406 = $6.95; the claim that ad_127 beats ad_128 within scope_831 ($6.28 vs $11.86) holds, though calling the breakdown 'ad by placement' is loose wording for a market/platform/device scope.
- **Decision**: checks pass. Judge pass: Allocating the full $160 to ad_127 in scope_831 is the best fundable option, since scope_832 has a $0 max spend and scope_833 is ineligible, and ad_127's 8.21% substitution rate is within the 10% limit, so the plan follows the cost-per-outcome objective and answers the question.
- Plan: ad_127/scope_831 $160; unallocated $0

### case_298: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching request, campaign_07 brief, scope_477 as the only eligible scope, ad-limit_101 capping ad_34 at $75, and the ad_33/ad_34 delivery records, and its evidence_refs point to those records (e.g., outcome-report_2151 for ad_34's 13 confirmed orders, outcome-report_2152 for ad_33's pending result).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_34 has $115.66 / 13 confirmed outcomes = $8.90 and 8/100 = 8.0% return rate, and ad_33 has 8/108 = 7.41% with zero confirmed retained outcomes and a pending primary value, as the plan states.
- **Decision**: checks pass. Judge pass: The plan books only ad_34's $75 cap, which is supported by ad-limit_101, and holds back ad_33 because it has 0 confirmed outcomes against the 11-outcome bar; the $75 remainder is left unallocated because no other ad has eligible scope or confirmed results in the retrieved data.
- Plan: ad_34/scope_477 $75; unallocated $75.0

### case_299: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, and deliveries for campaign_29, and the plan's citations (delivery_1042, outcome-report_2155, secondary-report_1111, delivery_1043, and the scope_479 exclusion) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 688.24/154 = $4.47 and 688.24/119 = $5.78 for ad_135 and ad_136 in scope_478, and 54/450 = 12.0% and 49/490 = 10.0% for the failure rates, which both meet the <=12% limit.
- **Decision**: checks pass. Judge pass: Funding ad_135 in the only eligible scope (scope_478) with the full $125 gives the lowest cost per first submitted review of passing change ($4.47), stays within the scope's $125 max spend, and meets the secondary limit, which answers the question.
- Plan: ad_135/scope_478 $125; unallocated $0

### case_300: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_1223 and scope_1224, deliveries 2156-2159, and the Square peer ad_110 record, and its citations (outcome-report_4529, secondary-report_2197, outcome-report_4536) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 470.28/108 = $4.35 for delivery_2156 and 470.28/84 = $5.60 for delivery_2157, with 0/210 and 0/276 misroutes; the copy idea quotes ad_110 accurately and the plan frames it as an idea, not a proven lift.
- **Decision**: checks pass. Judge pass: The plan funds ad_107 in eligible scope_1223 with the full $140 because it has the lower confirmed cost per outcome, excludes the ineligible scope_1224 ad_108 record, stays within the 2% misrouting limit, and states that delivery_2159 cannot set an engagement target.
- Plan: ad_107/scope_1223 $140; unallocated $0

### case_302: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the case, brief, California and Florida scopes, the three delivery records, and ab-test_302, and its citations (outcome-report_1412/1414, secondary-report_773/774, scope_229/230) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $896.07/84 = $10.67 for ad_117, $896.07/147 = $6.10 for ad_181, and 55/590 = 9.32% return rate, with ad_181's return rate correctly marked pending until 2026-07-21.
- **Decision**: checks pass. Judge pass: Funding all $150 to the confirmed, limit-meeting California control ad_117 respects the 10% secondary limit, excludes ineligible scope_230, and the answer that the edit cannot be applied before the 2026-07-20 deadline follows from the pending return rate.
- Plan: ad_117/scope_229 $150; unallocated $0

### case_303: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes scope_1225 and scope_1226, ad-limits ad-limit_668 and ad-limit_671, deliveries delivery_2160 to delivery_2162, and creatives ad_33, ad_34 and ad_153, and its citations (e.g. outcome-report_4538, secondary-report_2200) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2160 gives $495.46/112 = $4.42 and 28/350 = 8.0%, delivery_2161 gives 28/371 = 7.55%, and delivery_2162 gives $603.47/154 = $3.92 and 70/973 = 7.19%; the card-order and in-hand claims follow from ad-limit_668, though the card contents themselves are shown only as image placeholders and could not be checked directly.
- **Decision**: checks pass. Judge pass: The plan funds the full $150 to ad_33 in the only eligible scope, scope_1225, which is within max_spend $150 and the 8.0% return rate meets the <=10% limit, while ad_34 is excluded because ad-limit_671 forbids a stand-alone tile and ad_153 is excluded because scope_1226 is ineligible, so the plan answers the gallery-versus-in-hand question directly.
- Plan: ad_33/scope_1225 $150; unallocated $0

### case_304: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → get_peer_ads → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1227 is eligible, scope_1228 is not, and delivery_2164 (ad_124) has 84 orders, $3,132.78 net value, and a 4.84% return rate (15/310), all matching the retrieved data and the report IDs it cites.
- **Reasoning**: checks pass. Judge fail: The creative_recommendations reason says ad_124 is 'the only campaign creative that shows QuietComfort Coastal Collection headphones', but ad_126 uses the same QuietComfort copy and the same 13.07s video per the retrieved creative records, and the plan's own evidence_refs label ad_126 a 'QuietComfort creative'. The availability test also has no timing against the 2026-06-22 deadline, so its 'after both arms settle' rule may never be met in time.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_124 in scope_1227, which is within max_spend and the only eligible QuietComfort placement; ad_124's 4.84% return rate meets the <=8% limit; and the plan answers both questions by naming the elements to keep visible and saying availability-first copy is untested.
- Plan: ad_124/scope_1227 $155; unallocated $0

### case_305: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: delivery_2166 and delivery_2167 for ad_213 and ad_212 in scope_1229, outcome-report_5258/5259, secondary-report_2206/2207, the ab-test_305 comparison, and the trafficking limits ad-limit_891/892, with scope_1230 correctly excluded as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $689.43/49 = $14.07 and $689.43/36 = $19.15, while 42/476 = 8.82% and 35/357 = 9.8%. The headline test is tied to a single varied element with a clear switch rule, though it has no cost or timing because no budget is allotted to it.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_213 in scope_1229 (max_spend $120), which is the only compliant served creative with the lower cost per confirmed request ($14.07 vs $19.15) and rejection within the 12% limit, and it keeps ad_212's tilt visual out as the trafficking note requires.
- Plan: ad_213/scope_1229 $120; unallocated $0

### case_306: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan correctly identifies delivery_2172 as ad_63 in ineligible scope_1231 with spend $1,220.52, 4,900 clicks, and an unavailable outcome, and its citations (outcome-report_4556, secondary-report_2209, outcome-report_4558, secondary-report_2210, outcome-report_4560) match the retrieved delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $1,292.20/266 = $4.86 for ad_63 in scope_1232, $1,292.20/210 = $6.15 for ad_64 in scope_1232, $1,521.94/406 = $3.75 for ad_64 in scope_1233, and 14/546 = 2.56% and 14/672 = 2.08% rejection rates, all within the 5% limit, so the benchmark rejection rationale holds.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_63 in eligible scope_1232 (max_spend $140, lowest eligible confirmed cost per open at $4.86 versus $6.15 for ad_64 in the same scope), the ineligible scope_1233 is correctly excluded, and the plan directly answers that delivery_2172 is not a usable benchmark.
- Plan: ad_63/scope_1232 $140; unallocated $0

### case_307: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the California scope_480 records, both bookings (ad-limit_716 at $75 and ad-limit_718 at $151), and the matching delivery and outcome/secondary reports for ad_41 (delivery_1045) and ad_42 (delivery_1046), and its citations point to them.
- **Reasoning**: checks pass. Judge pass: The projections match the records: 130 × 151/1041.5 = 18.85, floored to 18 for ad_42, and 190 × 75/1041.5 = 13.68, floored to 13 for ad_41; the return rates 7.41% (60/810) and 7.63% (81/1062) are correctly reported, and the automated note flagging 18 vs [130] is a checker artifact of the formula, not a plan error.
- **Decision**: checks pass. Judge pass: Booking only ad_42 at $151 respects the $160 budget and the one-block rule, it projects more orders than ad_41's 13, both settled secondary rates are within the 10% limit, and the $9 remainder is correctly left unallocated because no further block fits.
- Plan: ad_42/scope_480 $151; unallocated $9

### case_308: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The evidence_refs cite the retrieved records (ad-limit_734/736, delivery_1048/1049, outcome-report_2171/2170, secondary-report_1117/1118, scope_482) and no longer cite the projection the rejection flagged.
- **Reasoning**: checks pass. Judge pass: The projections check out: ad_131 gives 112/617.33×70≈12.7→12 and ad_132 gives 55/617.33×98≈8.7→8, and the 7.92% (16/202) and 7.04% (30/426) failure rates match the records; the automated note comparing 12 to the raw 70 misreads the projection and is not a real error.
- **Decision**: checks pass. Judge pass: Booking the single complete ad_131 block at $112 (projected 12 vs 8 for ad_132 at $55) is within the $120 budget, meets the ≤10% failure ceiling, excludes ineligible Sydney scope_483, and leaves $8 unallocated with no partial block.
- Plan: ad_131/scope_482 $112; unallocated $8

### case_309: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the eligible scope_484 and ineligible scope_485, and all three delivery records (delivery_1051, delivery_1052, delivery_1053), and its cited report IDs such as outcome-report_2177 and secondary-report_1121 match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_37 is 1450.96/266 = $5.45 with 126/1400 = 9.0% invalid, and ad_38 is 1450.96/196 = $7.40 with 84/1400 = 6.0% invalid, so ad_37 is correctly ruled out by the 8% cap and ad_38 is the only feasible choice.
- **Decision**: checks pass. Judge pass: The plan allocates exactly $155 to ad_38 in scope_484, which is the eligible scope with max_spend $155, excludes ineligible scope_485, and answers the question of which creative earns the next $155 under the 8% invalid-rate limit.
- Plan: ad_38/scope_484 $155; unallocated $0

### case_311: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_486 (eligible, $120 max), ad-limit_102 ($60 cap on ad_132, effective 2026-08-24), outcome-report_2182 (10 confirmed outcomes for ad_132), and outcome-report_2183 (ad_131 pending, settling 2026-08-29), and each citation matches the retrieved data.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (104.7/10 = $10.47; 7/86 = 8.14%; 11/151 = 7.28%), but the question's explicit rule to count each eligible organization once is only implied by the 10-outcome count and is never verified or mentioned in the rationale.
- **Decision**: checks pass. Judge pass: Funding ad_132 at its $60 cap is the only option with 10 confirmed outcomes, which meets the 8-outcome threshold, and its 8.14% failure rate is within the 10% limit; holding the remaining $60 is correct because ad_131 is unproven (pending until 2026-08-29, after the 2026-08-28 deadline).
- Plan: ad_132/scope_486 $60; unallocated $60

### case_312: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_269 (ad_67, scope_838, $145, effective 2026-12-16), ad-limit_270 (effective 2026-12-21, correctly excluded), delivery_1602/1603, and outcome-report_3369/3371 with secondary-report_1671/1672.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $941.05/198 = $4.75 and 44/792 = 5.56% for ad_67, and $941.05/132 = $7.13 and 44/693 = 6.35% for ad_68, with both within the 8% limit.
- **Decision**: checks pass. Judge pass: Allocating the full $145 to ad_67 in scope_838 is the lowest cost per fulfilled featured multipack order that meets the cancellation limit and respects the in-effect $145 cap, which answers the question of usable spend before the 2026-12-20 deadline.
- Plan: ad_67/scope_838 $145; unallocated $0

### case_313: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes scope_1403 and scope_1404, ad limits ad-limit_530 and ad-limit_531, the three delivery records, and the empty A/B test list, and it correctly excluded the not-yet-effective ad-limit_532 (effective 2026-07-06). Each citation maps to a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2404 is $1,321.46/322 = $4.10 with 42/630 = 6.67% substitution, delivery_2405 is $1,321.46/224 = $5.90 with 75/950 = 7.89%, and delivery_2406 is $3.04 with 192/1,284 = 14.95%, which fails the 10% limit. The proposed comparison makes no effect claim, and its statement that results would not settle by July 5 is a reasonable reading of the brief's settlement-window requirement, though not stated as a record value.
- **Decision**: checks pass. Judge pass: The plan allocates $95 to ad_81 (at its $95 ad limit) and $65 to ad_82 (under its $90 ad limit and $100 scope cap), totaling $160 with $0 unallocated. It excludes ad_84 for failing the substitution limit, correctly answers that the unapproved ZIP-versus-basket comparison should not change today's spend, and proposes a comparison with a clear decision rule.
- Plan: ad_81/scope_1403 $95, ad_82/scope_1404 $65; unallocated $0

### case_314: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes (scope_1234 ineligible, scope_1235 eligible at $130 max), delivery metrics including delivery_2176 with its unavailable outcome, and the outcome and secondary reports (outcome-report_4564/4566, secondary-report_2212/2213) that its evidence_refs cite accurately.
- **Reasoning**: checks pass. Judge pass: Metrics check out: delivery_2173 is $290.04/64 = $4.53 and 16/152 = 10.53%, and delivery_2174 is $290.04/48 = $6.04 and 21/224 = 9.38%, so ad_139 in scope_1235 has the lower cost per verified workflow among eligible options and both meet the 12% limit.
- **Decision**: checks pass. Judge pass: The plan allocates $130 (the full budget and the scope_1235 max_spend) to ad_139 in scope_1235, excludes ineligible scope_1234 and scope_1236 (delivery_2175's lower $3.28 cost is correctly not fundable), and answers the benchmark question by rejecting delivery_2176 as unusable because its outcome is unavailable.
- Plan: ad_139/scope_1235 $130; unallocated $0

### case_315: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case, brief, scope_487, ad-limit_103, and delivery_1056/1057, and the evidence_refs cite these IDs (outcome-report_2185/2187/2189, secondary-report_1125/1126) accurately, with the ad_118 $75 ceiling correctly noted.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1056 gives $85.12/20 = $4.26 and 2/28 = 7.14%, and delivery_1057 gives $85.12/11 = $7.74 and 4/50 = 8.0%, so the ad_117-is-cheaper comparison is supported and ad_118 clears the 9-outcome threshold with 11 confirmed.
- **Decision**: checks pass. Judge pass: Allocating the full $150 to ad_117 in scope_487 (max_spend $150, no ad limit on ad_117) follows the cost_per_outcome objective, both ads meet the <=10% return limit, and the plan answers the question of whether to commit the budget today before the Jul 17 deadline.
- Plan: ad_117/scope_487 $150; unallocated $0

### case_316: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scopes, ad list and delivery metrics for campaign_05, and its citations match the records: outcome-report_3379 shows 105 downloads and $269.55 spend, and secondary-report_1676 shows 25 of 500 failed deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 269.55/105 = $2.57, 269.55/75 = $3.59, 269.55/115 = $2.34 and 269.55/90 = $3.00; failed-delivery rates of 5.0% (25/500) and 5.56% (25/450) are under the 8% limit; scope_843 has the lowest CPO among eligible, fundable scopes.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_25 in scope_843, the lowest-cost eligible placement that passes the secondary limit, while scope_840 ($0 cap) and scope_842 (ineligible) are correctly excluded, and the rationale answers the question about which breakdown matters.
- Plan: ad_25/scope_843 $140; unallocated $0

### case_317: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records (ab-test_317, outcome-report_1166/1168, secondary-report_645/646, scope_148/149), and the figures match: 108 outcomes on $475.56 is $4.40, 52 on $475.56 is $9.15, and transfer failure is 44/504 = 8.73% and 24/280 = 8.57%.
- **Reasoning**: checks pass. Judge pass: The claim that the 'Check all four devices' opening line drove the lift is supported because ab-test_317 holds CTA, body copy, offer, asset, date and spend fixed, and the plan correctly limits the claim to DFW, one date, and the 3-day transfer window.
- **Decision**: checks pass. Judge pass: Funding ad_151 in eligible scope_148 at the full $145 cap respects the scope max_spend, the 10% transfer-failure limit (8.73%), and the cost-per-outcome objective, since ad_29 at $3.16 is ineligible in scope_149 and ad_151 is the cheapest eligible option.
- Plan: ad_151/scope_148 $145; unallocated $0

### case_318: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_156 and scope_157, delivery_567/568/569, and ab-test_318, and the plan's citations (outcome-report_1190/1192, secondary-report_658/659) match those records.
- **Reasoning**: checks fail (ab-test_318 arms ['arm_01 (ad_37, control caption)', 'arm_02 (ad_154, opening-line edit)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics check out (574.98/66 = $8.71, 574.98/150 = $3.83, 32/456 = 7.02%, 48/696 = 6.9%), and the claim is limited to the one California cell, but the question's 'where could we repeat it' is only implied by 'needs an eligible scope and test' and never names a concrete repeat location or test design.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_154 in eligible scope_156 (max_spend $155), the lowest confirmed cost per outcome among funded options, with invalid rate 6.9% within the 8% limit, and ineligible scope_157 is correctly excluded.
- Plan: ad_154/scope_156 $155; unallocated $0

### case_319: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records for this case: delivery_2407 (ad_37, scope_1405), delivery_2408 (ad_38, scope_1406), and delivery_2409 (ad_154, scope_1405), with the matching ad-limit records ad-limit_534 and ad-limit_535, and it correctly excludes the not-yet-effective ad-limit_536 (Nov 9).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $1,084.09/133 = $8.15 for ad_37, $1,084.09/84 = $12.91 for ad_38, $1,084.09/189 = $5.74 for ad_154, 28/448 = 6.25%, 63/1,127 = 5.59%, and 91/679 = 13.4%. The proposed model-check comparison isolates the explicit-line variable with held-fixed factors and a clear decision rule, and its timing claim is an inference that no test record contradicts.
- **Decision**: checks pass. Judge pass: The $92 to ad_37 (its $92 cap, $8.15 per outcome) and $63 to ad_38 (remaining budget under its $88 cap, $12.91 per outcome) sum to the $155 budget, and ad_154 is correctly excluded because its 13.4% invalid estimate rate breaks the 8% secondary limit. The plan also answers the question directly: the unapproved creative test should not change today's spend.
- Plan: ad_37/scope_1405 $92, ad_38/scope_1406 $63; unallocated $0

### case_320: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2410, delivery_2411 and delivery_2412, outcome-report_5056/5058/5060, secondary-report_2421/2422/2423, ad-limit_538/539/540 and scope_1407/1408, and it correctly excludes ad-limit_540 because it takes effect on 2026-07-18, after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 349.35/110 gives $3.18, 349.35/75 gives $4.66, 10/155 gives 6.45%, 15/225 gives 6.67% and 65/435 gives 14.94%. The ear-fit comparison is marked proposed with a clear decision rule and no claim that it has run, and the creative claim about the opening frames is only a proposed change.
- **Decision**: checks pass. Judge pass: The plan funds ad_117 at its $55 ad limit and ad_118 at its $85 limit, which is the maximum allowed, and leaves $10 unallocated because the only other eligible option is capped. It excludes ad_121 for failing the 14.94% return limit despite its lower cost, keeps the creative test out of today's spend, and answers the question asked.
- Plan: ad_117/scope_1407 $55, ad_118/scope_1408 $85; unallocated $10.0

### case_322: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover all three ad_102/ad_101 deliveries and both scopes (scope_488 eligible, scope_489 ineligible), and the plan's citations (outcome-report_2191, secondary-report_1127, outcome-report_2193, secondary-report_1128, scope_489) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1058 gives $1,002.10/231 = $4.34 and 70/875 = 8.0%, delivery_1059 gives $5.69 and 54/900 = 6.0%, and delivery_1060 gives $4.22 and 77/1100 = 7.0%, so the plan's numbers match the records and the creative claim that ad_102 is cheapest among eligible pairs is supported.
- **Decision**: checks pass. Judge pass: The plan allocates the full $135 to ad_102 in scope_488, which is eligible with max_spend $135, has the lowest eligible cost per outcome ($4.34 vs $5.69), and meets the <=8% cancellation cap (8.0%, flagged as at the limit), so it follows the cost-per-outcome objective and the secondary limit.
- Plan: ad_102/scope_488 $135; unallocated $0

### case_323: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the signed reconciliation outcome-report_2199 for ad_05 (delivery_1062, 17 requests) and secondary-report_1131 (10 of 104), which match the retrieved records, and it correctly rejects the operational export outcome-report_5211 for ad_01.
- **Reasoning**: checks fail (ad_01/scope_490 primary None does not match the records [4.14]). Judge weak: The derived metrics check out (111.83/17 = 6.58, 10/104 = 9.62%, 111.83/27 = 4.14), but decision_metrics reports ad_01's primary cost as null/unavailable even though outcome-report_5211 lists it as confirmed at 4.14, and no signed snapshot for delivery_1061 is shown to confirm that choice.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_05 in scope_490 respects the scope's max_spend of 120, the eligible NYC scope, the one-per-household signed count, and the secondary limit (9.62% <= 12%), and it answers which creative should get the money.
- Plan: ad_05/scope_490 $120; unallocated $0

### case_325: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the brief, scopes (scope_1237/1238/1239 with eligibility flags), and delivery records; its citations match the records, e.g. delivery_2177 for ad_46 in scope_1238 and delivery_2180 as an ineligible, unavailable-outcome reference.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 291.36/60 = $4.86 for ad_46 in scope_1238, 291.36/48 = $6.07 for ad_47, 343.17/90 = $3.81 for ad_47 in scope_1239, and 4/98 = 4.08%, 9/147 = 6.12%, 7/127 = 5.51%, so the claim that the eligible-scope ad_46 has the lowest confirmed CPO and meets the 8% limit holds.
- **Decision**: checks pass. Judge pass: The plan allocates $120 to ad_46 in eligible scope_1238, which matches the $120 scope cap and budget, and it correctly rejects the ineligible delivery_2179 and delivery_2180 as benchmarks, directly answering the question.
- Plan: ad_46/scope_1238 $120; unallocated $0

### case_326: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, delivery metrics and all three campaign creatives, and its citations match: outcome-report_4584 and secondary-report_2219 point to ad_61 in scope_1240 (45 outcomes, 15 of 183 failures), and ad_58 and ad_59 are correctly tied to their delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_61 is $216.54/45 = $4.81 per outcome and 15/183 = 8.2% failure, ad_58 is 18/186 = 9.68%, and both are under the 12% limit; the untested instruction-line change is explicitly labeled as a proposal rather than a supported claim.
- **Decision**: checks pass. Judge pass: Funding ad_61 with the full $135 respects the scope_1240 max_spend of $135, the ineligible scope_1241 gets no spend, and ad_61 is the only eligible ad with the required preview-and-checklist wording, so the placement rule holds and the question's ask for which ad to fund and what to keep visible is answered.
- Plan: ad_61/scope_1240 $135; unallocated $0

### case_327: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: outcome-report_2205 (13 confirmed outcomes for ad_86), outcome-report_2204 (73 starts), secondary-report_1134 (6 of 73), ad-limit_104 ($60 cap on ad_86), and outcome-report_2206 (ad_85 pending, settles 2026-11-21).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 82.23/13 = $6.33 cost per outcome for ad_86, 6/73 = 8.22% delivery failure under the 10% limit, and ad_85's primary metric is correctly null/pending with 0 confirmed outcomes.
- **Decision**: checks pass. Judge pass: Funding ad_86 at $60 respects its ad limit and the 11-confirmed-outcome rule (13 confirmed), while ad_85 is correctly excluded because its outcome settles after the 2026-11-20 deadline, so the remaining $60 is correctly left unallocated rather than funding an unproven option.
- Plan: ad_86/scope_492 $60; unallocated $60

### case_328: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_25 brief, the scopes and ad limits effective 2026-07-13 (ad-limit_542 and ad-limit_543), the 2026-07-18 limit correctly excluded as after the deadline, and the three delivery reports (delivery_2413 to 2415); the list_ab_tests result was empty and the plan labels the test as proposed with comparison_id null, which is consistent.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_117 is 751.77/198 = $3.80 with 18/279 = 6.45% returns, ad_118 is 751.77/135 = $5.57 with 27/405 = 6.67%, and ad_121 is 751.77/270 = $2.78 with 91/609 = 14.94%, which fails the 10% limit. The proposed comparison isolates the opening shot with the use case held fixed in the rest of the ad, and its decision rule is tied to cost and return rate.
- **Decision**: checks pass. Judge pass: The $90 for ad_117 matches its $90 cap and the $60 for ad_118 is below its $85 cap and the Florida $130 scope limit, summing to the full $150. ad_121 is correctly excluded for failing the return-rate limit, and the plan states the proposed creative test should not change today's spend, which answers the question.
- Plan: ad_117/scope_1409 $90, ad_118/scope_1410 $60; unallocated $0

### case_329: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list (scope_493/494/495 with scope_495 marked eligible:false), and all three delivery records, and each evidence_ref points to a matching report_id or scope_id.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 335.76/120 = $2.80, 335.76/84 = $4.00, 335.76/150 = $2.24, invalid rates 26/325 = 8.0%, 30/450 = 6.67%, and 42/594 = 7.07%, and the 325+450+594 = 1,369 taps reconcile the disagreement to the ineligible scope_495.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_72/scope_493, the lowest-cost eligible pair at $2.80 with 8.0% invalid codes under the 10% limit and within scope_493's $150 max_spend, and it explicitly excludes the ineligible scope_495 that caused the taps-versus-results gap.
- Plan: ad_72/scope_493 $150; unallocated $0

### case_330: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_848 and scope_849 caps, ad-limit_278 and ad-limit_279 for ad_21 and ad_23 in London, and outcome-report_3392, 3394 and 3396 with their matching secondary reports, all of which match the retrieved metrics and limits.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 905.5/140 = $6.47, 905.5/80 = $11.32, 962.1/50 = $19.24, and the rejected-area rates 20/490 = 4.08%, 40/760 = 5.26% and 30/490 = 6.12%; the 140 deck figure is correctly traced to the planning-deck report outcome-report_3397 rather than confirmed claims.
- **Decision**: checks pass. Judge pass: ad_21 at $67 is the best confirmed cost per claim in London, ad_23 at $35 is the only qualifying pair with data in West Midlands, both are within caps and under the 8% secondary limit, and the $33 remainder follows from caps with no eligible room left.
- Plan: ad_21/scope_848 $67, ad_23/scope_849 $35; unallocated $33

### case_331: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_2184, 2185 and 2186 for campaign_19, the secondary-report_2221 to 2223 failure counts, and the peer delivery_2187 and ad_91 copy from get_peer_ads, and all of these match the retrieved records.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile (778.61/147 = $5.30, 14/224 = 6.25%, and the other ad_85 and ad_86 figures), but the proposed ad_85 copy 'Get up to 35% off your first order' imports Meesho's discount, which appears nowhere in the Flipkart brief or records, so the creative suggestion asserts an offer the client has not shown it can make.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_85 in scope_1243, which is eligible with max_spend $120 and has the lowest confirmed cost per outcome ($5.30) among eligible options, with a 6.25% failure rate under the 10% limit; the ineligible scope_1244 is correctly excluded and the plan answers both the engagement-target and spend questions.
- Plan: ad_85/scope_1243 $120; unallocated $0

### case_332: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's refs now cite retrieved records (ad-limit_546, ad-limit_547, ad-limit_548, outcome-report_5068/5070, secondary-report_2427/2428, scope_1411/1412) and drop the rejected shared-cap-2026-08-18 ID; the $105 shared cap is attributed to case_332, the request text that states it, which is acceptable.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 464.12/96 = $4.83, 464.12/72 = $6.45, 4/132 = 3.03% and 20/380 = 5.26%, and the ad_47 copy's 'infrastructure team' versus the scope_1412 'data center planners' audience supports a proposal that isolates the audience line with image, CTA and scope held fixed.
- **Decision**: checks pass. Judge pass: The $70 ad_46 plus $35 ad_47 allocation totals $105, which matches the effective shared cap and stays within the $70 and $50 ad limits and the $85 scope cap. It excludes the $120 limit effective 2026-08-23, which falls after the 2026-08-22 deadline, and both secondary values are at or below 8%.
- Plan: ad_46/scope_1411 $70, ad_47/scope_1412 $35; unallocated $15.0

### case_333: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the campaign brief, both eligible scopes, ad_71 and ad_72 deliveries with outcome and secondary reports, the 05-18 ad limits, and the not-yet-effective 05-22 limit, and the evidence_refs cite these IDs accurately.
- **Reasoning**: checks pass. Judge weak: The primary and secondary metrics check out (677.65/130=$5.21, 677.65/100=$6.78, 30/375=8.0%, 15/165=9.09%), but the proposed comparison's decision rule uses cost per purchase and invalid-code rate, not location errors, which the question explicitly asked about, and the claimed image addresses are not verifiable from the transcript.
- **Decision**: checks pass. Judge pass: The allocation of $85 to ad_72 and $50 to ad_71 totals $135, which matches the 05-18 shared cap and stays within each ad limit, funds the lower cost-per-outcome ad_72 to its maximum, excludes the 05-22 limit that is after the 05-21 deadline, and leaves the test pending approval.
- Plan: ad_72/scope_1413 $85, ad_71/scope_1414 $50; unallocated $15.0

### case_334: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_1616, delivery_1617, delivery_1618, outcome-report_3399/3401/3403, secondary-report_1685/1686/1687, scope_850/851 and the ad-limit records, all of which match the retrieved evidence.
- **Reasoning**: checks pass. Judge weak: The metrics check out (1119.43/182 = 6.15, 1189.5/65 = 18.30, 52/988 = 5.26%), but the plan calls the deck's 182 planning_deck_credited_outcomes a 'non-confirmed' count when outcome-report_3404 shows status 'confirmed', so the label contradicts the record even though excluding it is justified because it is not the confirmed_eligible_gift_claim event.
- **Decision**: checks pass. Judge pass: The plan funds ad_23 at 67 USD in scope_850 and 35 USD in scope_851, matching the scope max_spend caps, keeps the 5.26% and 6.12% rejection rates under the 8% limit, and leaves 33 USD unallocated because no other ad has delivery evidence with room.
- Plan: ad_23/scope_850 $67, ad_23/scope_851 $35; unallocated $33

### case_335: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The revised evidence_refs no longer cite list_ab_tests and instead point to retrieved records: ad-limit_285 and ad-limit_283/284 from list_scopes, and outcome-report_3406/3408 and secondary-report_1688/1689 from get_delivery_metrics.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1620 gives 530.74/77 = $6.89 and 35/490 = 7.14%, and delivery_1619 gives 530.74/119 = $4.46 and 14/245 = 5.71%. The plan makes no creative or A/B comparison claims, so none need isolation.
- **Decision**: checks pass. Judge pass: The plan allocates $75 to ad_34 in scope_853, which is eligible, under ad-limit_285's $75 cap, and within the 10% return limit at 7.14%. It correctly excludes ad_33 because ad-limit_283 is $0 and ad-limit_284 takes effect May 17, after the May 16 deadline, and it answers the question of what spend is usable before the cutoff.
- Plan: ad_34/scope_853 $75; unallocated $75

### case_336: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes, delivery metrics, peer ads and A/B tests, and its evidence_refs point to delivery_2191 (outcome-report_4603/4604), scope_1245/1246/1247, outcome-report_4597/4599 and secondary-report_2224/2225, which match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2188 gives $741.6/171 = $4.34 and delivery_2189 gives $741.6/135 = $5.49, and the rejection rates 9/351 = 2.56% and 9/432 = 2.08% match, while delivery_2191 has no confirmed outcome count so it is correctly rejected as a benchmark.
- **Decision**: checks pass. Judge pass: Funding ad_63 in the eligible scope_1246 with the full $140 is the lowest confirmed cost per eligible first app open ($4.34 vs $5.49 for ad_64), both meet the <=5% rejection limit, and the plan correctly declines to fund the ineligible scope_1245 and scope_1247 and answers the benchmark question.
- Plan: ad_63/scope_1246 $140; unallocated $0

### case_337: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the request, brief, scopes, delivery metrics and the ab-test_337 record, and its evidence_refs (delivery_549, delivery_550, outcome-report_1154/1156, secondary-report_639/640) point to the matching records, with ineligible scope_145 correctly excluded.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $525.42/72 = $7.30 and $525.42/156 = $3.37, failed delivery 35/470 = 7.45% and 45/620 = 7.26%, and the 2.2x lift is 156/72. The ab-test isolates the opening line with all other elements held fixed, and the plan limits the claim to one US test on one day.
- **Decision**: checks pass. Judge pass: The plan allocates the full $140 to ad_149 in eligible scope_144, which has the lowest cost per confirmed download ($3.37) and meets the 8% failed-delivery limit at 7.26%, and it answers both parts of the question: what can be claimed (the opening-line edit, for this US test only) and where to repeat it (US scope_144 only).
- Plan: ad_149/scope_144 $140; unallocated $0

### case_339: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, and all three delivery records (delivery_1072, 1073, 1074) with their outcome, funnel, and secondary reports, and the evidence_refs point to the matching report IDs.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (390×$26−$1,368.15=$8,771.85; 300×$26−$1,368.15=$6,431.85; 91/1,703=5.34%; 60/1,125=5.33%), but the rationale says Toronto had a 'higher headline order count' when its ad_50 placed-order count (1,274) is below Northeast's 1,703, so only its retained count (465) is higher, and the sentence doesn't say which metric it means.
- **Decision**: checks pass. Judge pass: The plan puts the full $125 into eligible scope_498 (max_spend $125) on ad_50, which has the highest net value among eligible options ($8,771.85 vs $6,431.85), keeps the late-delivery rate under the 8% limit, excludes the ineligible Toronto scope, and answers the placed-versus-retained question.
- Plan: ad_50/scope_498 $125; unallocated $0

### case_340: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's cited IDs (outcome-report_3410/3412/3416/3420 and secondary-report_1690/1691/1693) match the retrieved deliveries delivery_1621, 1622, 1624 and 1626, and scope_854/855/856 eligibility and caps match the scopes record.
- **Reasoning**: checks pass. Judge pass: The recomputed cost per outcome (902.96/152=5.94, 902.96/88=10.26, 902.96/184=4.91, 1705.52/248=6.88) and failure rates (32/496=6.45%, 64/840=7.62%, 24/360=6.67%) match the records, and the scope-level comparison claim that the cheapest result sits in a zero-cap scope is supported by scope_855 max_spend_usd 0.0.
- **Decision**: checks pass. Judge pass: The plan funds the full $145 into ad_113 in scope_854, the cheapest fundable option at $5.94 with 6.45% verification failure within the <=10% limit, and it correctly excludes scope_855 ($0 cap) and scope_856 (ineligible).
- Plan: ad_113/scope_854 $145; unallocated $0

### case_342: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, all five delivery records for campaign_22, and the scope list, and its evidence_refs cite matching IDs such as delivery_1633, outcome-report_3435 and secondary-report_1702 with correct figures ($1,006.48 spend, 152 orders, 65/1,165 cancellations).
- **Reasoning**: checks pass. Judge weak: The metrics check out ($1,006.48/152 = $6.62 and 65/1,165 = 5.58%), but the rationale calls the Orange County ($8.80) and Los Angeles iOS ($8.39) results 'lower-cost' even though both are higher than the chosen $6.62, which misstates the comparison.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_101 in scope_860, the only eligible scope with room (max_spend $135) and the lowest fundable cost at $6.62, with cancellation at 5.58% under the 8% limit, and the plan answers the question about which breakdown matters (scope/device eligibility).
- Plan: ad_101/scope_860 $135; unallocated $0

### case_343: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for both reservations: ad-limit_757 ($9.40 contribution) and ad-limit_755 ($6.10), delivery_1076 (128 orders, $683.04 spend) and delivery_1075 (176 orders, $683.04 spend), plus the confirmed secondary-report_1145 (7.23%) and secondary-report_1144 (8.0%) substitution rates.
- **Reasoning**: checks pass. Judge pass: The projections recompute correctly: 160×128/683.04=29.98 gives 29 orders and net 29×8.60−160=$89.40 for ad_82, and 160×176/683.04=41.23 gives 41 orders and net 41×5.30−160=$57.30 for ad_81. The automated primary-value flags are false positives because the delivery records have null primary values, and the plan labels these figures as projected.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_82 in eligible scope_500, which has the higher projected net value ($89.40 vs $57.30), and both substitution rates are within the ≤10% limit. Only one reservation is used, and the budget is fully allocated because the net value is positive.
- Plan: ad_82/scope_500 $160; unallocated $0

### case_346: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_1082 and delivery_1081 for scope_504 with outcome-report_2246 (153 orders) and outcome-report_2244 (207 orders), the settled secondary-report_1151 (7.0%) and secondary-report_1150 (7.14%), and ad-limit_754 and ad-limit_752 for the contribution figures.
- **Reasoning**: checks pass. Judge pass: Recomputing gives floor(125×153/899.19)=21 and (27.85−3)×21−125=396.85 for ad_93, and floor(125×207/899.19)=28 and (17.80−3)×28−125=289.40 for ad_92, both matching the plan; the automated primary-mismatch notes are a null-record artifact because the request asks for projections.
- **Decision**: checks pass. Judge pass: Both alternatives meet the ≤10% return ceiling, ad_93 has the higher projected net value of $396.85 versus $289.40, so allocating the full $125 to ad_93 with zero unallocated follows the net_value objective and the one-alternative rule.
- Plan: ad_93/scope_504 $125; unallocated $0

### case_347: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the correct campaign_08 deliveries, scope_158 (eligible) and scope_159 (ineligible), and the ab-test_347 record, and its citations (outcome-report_1196/1198, secondary-report_661/662) match the retrieved values.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 475.92/66 = 7.21, 475.92/150 = 3.17, 28/399 = 7.02%, 35/515 = 6.8%, and the plan correctly declines to credit either the opening line or the CTA alone because ab-test_347 changed both at once.
- **Decision**: checks pass. Judge pass: Funding ad_155 in scope_158 with the full 155 USD is the best eligible option at 3.17 USD per outcome with 6.8% invalid estimates (under the 8% limit), ad_38 in ineligible scope_159 is correctly rejected, and the plan answers both what can be claimed and where it can be repeated.
- Plan: ad_155/scope_158 $155; unallocated $0

### case_348: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2254 for ad_33 (22 outcomes, delivery_1084 spend $135.61), outcome-report_2252 for ad_34 (13 outcomes), secondary-report_1153 and secondary-report_1154 for return rates, and ad-limit_105 for the ad_34 $75 cap, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 135.61/22 = $6.16 and 135.61/13 = $10.43, and the return rates 8/108 = 7.41% and 8/100 = 8.0% match the numerators and denominators. The plan makes no creative or comparison claims beyond the ranking, which follows from the cost figures.
- **Decision**: checks pass. Judge pass: The plan funds ad_33 with the full $150, which has the lowest confirmed cost per retained eligible order ($6.16) and a 7.41% return rate within the 10% limit, and no unproven option is funded since both ads exceed 11 outcomes. It answers the commit-today question directly, and the $150 allocation has no scope or ad cap to violate.
- Plan: ad_33/scope_506 $150; unallocated $0

### case_349: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes (scope_507 eligible, scope_508 ineligible), the three delivery records, and the A/B test list, and its citations (outcome-report_2256/2258, secondary-report_2501/2502, delivery_1086/1087) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 631.08/126 = $5.01 and 631.08/90 = $7.01, and the audited shares are 93/120 = 77.5% (fails) and 104/130 = 80.0% (meets the >=80% limit).
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_25 in eligible scope_507 respects the $140 max spend and the 80% audit floor, and ad_24 is correctly excluded despite its lower $5.01 cost because its 77.5% audited share fails the limit.
- Plan: ad_25/scope_507 $140; unallocated $0

### case_350: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan correctly identifies delivery_2195 as sitting in ineligible scope_1248 with no fulfilled-order count (outcome-report_4612 shows only 3,770 outbound clicks), and its citations match the retrieved records, e.g. outcome-report_4606 (273 orders), secondary-report_2227 (26/416) and outcome-report_4608 (221 orders).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 960.57/273 = $3.52 and 960.57/221 = $4.35, and substitution 26/416 = 6.25% and 65/819 = 7.94%, both under the 10% limit. The claim that ad_81 in scope_1249 is cheapest per outcome is supported by those figures.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_81 in eligible scope_1249, which has max_spend $160 and the lowest cost per outcome ($3.52 vs $4.35 for ad_82). The plan answers both parts of the question: delivery_2195 is not a usable benchmark, and the spend goes to scope_1249.
- Plan: ad_81/scope_1249 $160; unallocated $0

### case_351: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the scope list showing scope_865 as the only eligible scope with a $155 max spend, and all eight delivery records, and its evidence_refs point to those records (e.g., outcome-report_3454, secondary-report_1711, outcome-report_3452).
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1642 gives $743.3/190 = $3.91 per outcome and 28/462 = 6.06% invalid rate, and delivery_1641 gives $743.3/60 = $12.39 and 49/924 = 5.3%, so the plan's figures match the records.
- **Decision**: checks pass. Judge pass: The plan funds only the eligible scope_865 (ineligible scope_864 and scope_866 are excluded), allocates exactly the $155 cap to ad_38, which has the lowest eligible cost per outcome ($3.91) and meets the invalid_estimate_rate <=8% limit at 6.06%, and so follows the cost_per_outcome objective.
- Plan: ad_38/scope_865 $155; unallocated $0

### case_352: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites scope_299 ($114 max, $69 ad-limit_28), scope_300 ($75 max), and outcome-report_1535/1537/1539 with secondary-report_837/838/839, all of which match the retrieved delivery and scope records, and the rejected estimate_test_cost citation has been removed.
- **Reasoning**: checks pass. Judge weak: The cost and transfer-failure figures check out (93/26=3.58, 93/21=4.43, 93/33=2.82; 4/53=7.55%, 4/51=7.84%, 8/61=13.11%), but the creative recommendation attributes the ad_29 DFW transfer failures to 'transfer process / qualification messaging' without any test isolating that element.
- **Decision**: checks pass. Judge pass: The plan allocates $69 to ad_28 in DFW at its ad limit and $75 to ad_29 in Houston at its scope cap, excludes ad_29 DFW for failing the <=10% transfer limit, and correctly declines the test because the DFW balance of $45 is below the $64 two-arm minimum and results (2026-03-25) land after the 2026-03-15 deadline.
- Plan: ad_28/scope_299 $69, ad_29/scope_300 $75; unallocated $71

### case_353: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct scopes (scope_867 at $70, scope_868 at $35), ad limits ad-limit_290 and ad-limit_291, and outcome and secondary reports (outcome-report_3460, 3462, 3464; secondary-report_1714 to 1716) that match the retrieved delivery records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $305.07/48 = $6.36 for ad_107 Eastern, $305.07/30 = $10.17 for ad_108 Eastern, and $324.12/21 = $15.43 for ad_108 Pacific, with 0 misroutes on all three, and the deck's 48-outcome credit on ad_108 is supported by the planning_deck_credited_outcomes funnel line in delivery_1646.
- **Decision**: checks pass. Judge pass: ad_107 in scope_867 is the cheapest confirmed option at $6.36 and takes the full $70 room, ad_108 takes the $35 Pacific room at $15.43, every allocation sits within its scope and ad cap, the $35 leftover follows from the caps, and the 0% misrouting result meets the <=2% limit.
- Plan: ad_107/scope_867 $70, ad_108/scope_868 $35; unallocated $35

### case_354: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2199 (outcome null, 536 outbound clicks, scope_1251 ineligible), outcome-report_4614 and outcome-report_4616 for the eligible scope_1252 ads, and the secondary-report_2230 and _2231 no-show reports, all of which match the retrieved delivery metrics and scope list.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_54 scope_1252 is $394.40/80 = $4.93 and 28/152 = 18.42%, and ad_55 is $394.40/64 = $6.16 and 32/204 = 15.69%, so the plan correctly rejects delivery_2199 as a benchmark because its attended-demo count is unavailable.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_54 in scope_1252, the only eligible scope with a $130 cap, and it has the lower confirmed cost per attended qualified demo ($4.93 vs $6.16) while meeting the 20% no-show limit, so the funding choice follows the cost_per_outcome objective and the eligibility rules.
- Plan: ad_54/scope_1252 $130; unallocated $0

### case_355: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_355 (scope_248 eligible, scope_249 ineligible, ab-test_355, outcome-report_1469 to 1476, secondary-report_805 to 807, and both ad creatives), and the evidence_refs match the retrieved IDs and figures.
- **Reasoning**: checks fail (ab-test_355 arms ['arm_01 (incumbent, ad_139)', 'arm_02 (new opening line, ad_187)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The arm-level figures reconcile with the records: ad_187 is $425.85/120 = $3.55 with 55/525 = 10.48% failure, ad_139 is $425.85/65 = $6.55 with 30/276 = 10.87%, and installs of 317 vs 525 give about 20% vs 23% verified per install, with the 'within noise' claim consistent with a two-proportion test (z ≈ 0.8).
- **Decision**: checks pass. Judge weak: The $130 allocation to ad_187 in eligible scope_248 respects the cap and the 12% limit and is the cheaper option on cost_per_outcome, but it rests on a split-delivery aggregate where delivery_708 alone costs $8.52 per completion, and it conflicts with the plan's own rule to keep the incumbent unless the gap is clear and fund the cheaper ad only after install-level matching.
- Plan: ad_187/scope_248 $130; unallocated $0

### case_358: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope_509 and Warsaw scope_510 records plus all three delivery outcome and secondary reports, and its citations (e.g., outcome-report_2264 at 375 installs, secondary-report_2521 at 76/90) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 76/90 = 84.44% for ad_140, 68/87 = 78.16% for ad_139, and $496/90 = $5.51 and $496/120 = $4.13 cost per verified workflow, so ad_139 is correctly rejected by the 82% floor and ad_140 is the only eligible Northeast creative.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_140 in scope_509, which matches the scope's max_spend and the request budget, excludes ineligible scope_510, and answers which creative to extend; the cost ranking is only implicit, but with one eligible ad it does not change the outcome.
- Plan: ad_140/scope_509 $130; unallocated $0

### case_359: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_2200 through delivery_2202 for JBL campaign_25, scope_1255 and scope_1256 eligibility, and the Anker delivery_2203 extract as the reference, with citations such as outcome-report_4622 (165 orders) and secondary-report_2233 (33 of 396) matching the retrieved data; the only slip is that the engagement-window detail is attributed to outcome-report_4629 when it comes from outcome-report_4628.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $779.13/165 = $4.72 for ad_117, $779.13/121 = $6.44 for ad_118 in scope_1255, $917.62/275 = $3.34 in ineligible scope_1256, and return rates 33/396 = 8.33%, 30/420 = 7.14%, 77/1012 = 7.61%; the peer-copy idea is presented only as a test, and the engagement-target answer is supported by the product and window mismatch.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_117 in eligible scope_1255, which has the lowest eligible cost per retained order ($4.72) and passes the 10% return limit at 8.33%, while the ineligible Florida placement is excluded, so the decision follows the cost_per_outcome objective, budget, and eligibility rules and answers the spend and engagement-target questions.
- Plan: ad_117/scope_1255 $150; unallocated $0

### case_360: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records for this case: scope_511 (eligible) and scope_512 (ineligible) from list_scopes, plus delivery_1092, delivery_1093 and delivery_1094 with their outcome and secondary reports, and the citations (e.g., outcome-report_2272, secondary-report_1162) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_67 in scope_511 is $786.76/312 = $2.52 with 72/800 = 9% cancellations (fails the 8% cap), ad_68 is $786.76/247 = $3.19 with 39/650 = 6% (passes), and ad_67 in scope_512 is $983.45/390 = $2.52 with 7%, so the stated figures and cap comparisons are consistent with the records.
- **Decision**: checks pass. Judge pass: Only scope_511 is eligible, and ad_67 is disqualified there by the 9% cancellation rate, so funding the full $145 to ad_68 in scope_511 (the only cap-compliant option) follows the cost_per_outcome objective and the secondary limit and directly answers which creative earns the next $145.
- Plan: ad_68/scope_511 $145; unallocated $0

### case_361: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope_513 and scope_514 scopes and the delivery_1095, delivery_1096 and delivery_1097 records with their outcome and secondary reports, and the evidence_refs cite outcome-report_2276, secondary-report_1164 and the other matching IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $708.62/187 = $3.79 for ad_85 in scope_513, $708.62/132 = $5.37 for ad_86, and 87/870 = 10.0% for ad_85 meets the <=10% limit, while the rationale's claim that it is the lowest eligible cost per order holds.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_85 in scope_513, which is eligible with a max_spend of $120, excludes the ineligible scope_514 (eligible=false), and answers the question of which creative earns the next $120.
- Plan: ad_85/scope_513 $120; unallocated $0

### case_362: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_1656 and delivery_1657 (scope_874), the scope rows showing scope_875 and scope_876 as ineligible, and the outcome and secondary reports 3483, 3485, 1725 and 1726, all of which match the retrieved data, though evidence_refs wrongly describes ad_37 and ad_38 in scope_876 as 'lower-looking' when ad_37 there was $12.67 per outcome.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1656 is $684.08/120 = $5.70 and 40/705 = 5.67% invalid, and delivery_1657 is $684.08/56 = $12.22 and 28/546 = 5.13%, both under the 8% limit, so choosing ad_37 at $5.70 over ad_38 at $12.22 is supported, and no creative or comparison claims are made beyond that.
- **Decision**: checks pass. Judge pass: The full $155 goes to scope_874 ad_37, which is the only eligible scope, fits the scope_874 max_spend_usd of 155, and is the lowest cost per outcome among eligible options, meeting the secondary limit, while the plan states that the breakdown that matters is market and device eligibility as the question asked.
- Plan: ad_37/scope_874 $155; unallocated $0

### case_364: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2207 in ineligible scope_1257 with unavailable outcomes, delivery_2204 with outcome-report_4631 (266 orders) and secondary-report_2236 (25 of 550), and delivery_2205 with outcome-report_4633 (210 orders) and secondary-report_2237 (40 of 630).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 266×$42−$1,148.28 = $10,023.72 and 210×$42−$1,148.28 = $7,671.72, and the return rates 25/550 = 4.55% and 40/630 = 6.35% match. The net-per-dollar comparison (about 8.7x for ad_123 versus 6.7x for ad_124) supports choosing ad_123, and the plan correctly caveats that the past spend level differs from $155.
- **Decision**: checks pass. Judge pass: All $155 goes to ad_123 in eligible scope_1258 with max_spend $155, which is the option with higher net value, and both candidates meet the 8% return limit (4.55% and 6.35%). The plan correctly declines to use the ineligible delivery_2207 as a benchmark because its outcomes are unavailable.
- Plan: ad_123/scope_1258 $155; unallocated $0

### case_365: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_877/ad_127 and scope_878/ad_128 delivery and outcome reports (outcome-report_3495, _3497, secondary-report_1731, _1732), the ad-limit records (ad-limit_297, _298, _299), and the request and brief.
- **Reasoning**: checks pass. Judge pass: All metrics match the records: ad_127 gives 1609.58/336 = $4.79 and 42/658 = 6.38%, and ad_128 gives 1609.58/252 = $6.39 and 110/1450 = 7.59%. The ad-limit_298 change (effective 2026-05-11) is correctly treated as after the 2026-05-10 deadline, and the plan makes no unsupported creative or test claims.
- **Decision**: checks pass. Judge pass: Allocating the full $160 to ad_127 is the lowest cost per retained featured-bar order ($4.79 vs $6.39) that meets the <=10% substitution limit, and it stays within the ad_127 $160 cap effective 2026-05-05, so it answers the question correctly.
- Plan: ad_127/scope_877 $160; unallocated $0

### case_366: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records for scope_517 and scope_518, including delivery_1101, delivery_1102, the ad_29 cap (ad-limit_106), the pending outcome-report_2291 for ad_28, and the transfer-failure reports, and its citations point to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_29 scope_517 is 615.8/60 = $10.26 and 40/530 = 7.55%, ad_28 scope_517 is 50/635 = 7.87%, and ad_28 scope_518 is 259.3/10 = $25.93 and 24/292 = 8.22%, and the rationale correctly treats the pending ad_28 Dallas outcome as not comparable.
- **Decision**: checks pass. Judge weak: The $72 commitment to ad_29 in eligible scope_517 respects its effective ceiling, the secondary limit, and the no-zero-count rule (outcome-report_2291 is unsettled until 2026-03-16), but the question's explicit ask of whether to revise the next creative is only implied and creative_recommendations is empty.
- Plan: ad_29/scope_517 $72; unallocated $73

### case_367: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the two settled deliveries (delivery_1664 for ad_13/scope_879 and delivery_1665 for ad_12/scope_880), the ad limits ad-limit_301, ad-limit_302 and ad-limit_303, and both scope records, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 742.91/133 = $5.59 and 742.91/91 = $8.16 cost per outcome, and 42/567 = 7.41% and 14/217 = 6.45% seven-day uninstalls, all within the 10% limit.
- **Decision**: checks pass. Judge pass: The plan allocates the $65 ad-limit_303 allows on ad_12 in scope_880, correctly excludes ad_13 because ad-limit_301 sets its cap to $0 before the 2026-06-05 deadline and ad-limit_302 only takes effect on 2026-06-06, and leaves the remaining $65 unallocated because no other ad has retrieved outcome evidence.
- Plan: ad_12/scope_880 $65; unallocated $65.0

### case_370: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, both scopes (scope_883 and scope_884), the ad limits including ad-limit_309, ad-limit_310 and ad-limit_311, and delivery_1668 and delivery_1669 with their outcome and secondary reports, and every evidence_ref maps to one of these records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $679.84/168 = $4.05 for delivery_1668 and $679.84/120 = $5.67 for delivery_1669, and the return rates are 25/315 = 7.94% and 16/328 = 4.88%, all matching the cited report IDs.
- **Decision**: checks pass. Judge pass: The plan allocates the only usable $80 to ad_42 in scope_884, correctly excludes ad_41 because ad-limit_309 sets remaining capacity to zero and ad-limit_310 is effective 2026-03-29 after the 2026-03-28 deadline, keeps the secondary limit met at 4.88% and 7.94%, and leaves the remaining $80 unallocated because no other eligible pair has capacity.
- Plan: ad_42/scope_884 $80; unallocated $80

### case_371: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_1261 and scope_1262 eligibility, delivery_2208 to delivery_2210 metrics, the delivery_2211 peer reference, and the ad_75 and ad_78 creatives, and its citations (e.g., outcome-report_4640, secondary-report_2239, delivery_2211) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 600.88/120 gives $5.01 for delivery_2208, 600.88/88 gives $6.83 for delivery_2209, 707.68/200 gives $3.54 for delivery_2210, and no-show rates of 25/175 (14.29%), 27/192 (14.06%) and 66/429 (15.38%) match. The Ford Pro UK peer is correctly treated as a creative idea source, not an engagement benchmark, because its outcome is a qualified E-Transit enquiry.
- **Decision**: checks pass. Judge pass: The plan answers no to the Ford Pro UK engagement-target question and allocates the full $155 to ad_75 in the only eligible scope_1261, which has the lowest eligible cost per attended test drive ($5.01) and meets the 18% no-show limit, while excluding the ineligible scope_1262 result.
- Plan: ad_75/scope_1261 $155; unallocated $0

### case_372: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes and deliveries match the citations: scope_886 is the only eligible scope (eligible true, max_spend 150), delivery_1673 shows ad_118 with 209 retained orders and 550 placed, and delivery_1672 shows ad_117 with 66 retained orders and 407 placed.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 979.77/209 ≈ $4.69 and 979.77/66 ≈ $14.84 per retained order, and 33/550 = 6.0% and 33/407 ≈ 8.11% return rates, all under the 10% limit; the plan makes no creative or comparison claims that the evidence fails to support.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_118 in eligible scope_886, the lowest-cost eligible option at $4.69, and correctly excludes ineligible scope_885 and scope_887 despite their lower or similar costs, while explicitly identifying the eligible-scope breakdown as the one that matters.
- Plan: ad_118/scope_886 $150; unallocated $0

### case_374: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_37 ($88 cap on ad_33 in scope_305, effective 2026-05-12), scope_305/306 max spends, and delivery_777/778/779 with their outcome and secondary report IDs, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: Metrics reconcile with the records: $100/20 = $5.00, $100/14 = $7.14, $100/27 = $3.70, and returns 3/47 = 6.38%, 3/44 = 6.82%, 7/55 = 12.73%, with the 12.73% correctly flagged as failing the 10% limit.
- **Decision**: checks pass. Judge pass: Allocations of $88 to ad_33 in scope_305 and $82 to ad_34 in scope_306 respect the applicable caps, and excluding ad_34 in Mumbai for its 12.73% return rate follows the secondary limit; the $56 test need exceeds the $37 remainder, so the test is correctly marked not runnable against the May 15 review.
- Plan: ad_33/scope_305 $88, ad_34/scope_306 $82; unallocated $37

### case_375: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the right records: scope_1415 and scope_1416 caps, ad-limit_554 and ad-limit_555 effective 2026-02-03, the not-yet-effective ad-limit_556 correctly excluded, and outcome and secondary reports for delivery_2420 and delivery_2421.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 664.2/102 = $6.51 and 664.2/66 = $10.06 per verified project, and 42/546 = 7.69% and 42/564 = 7.45% failure rates. The timing-only comparison isolates the workflow-check question, and its decision rule uses the primary and secondary metrics.
- **Decision**: checks pass. Judge pass: The plan allocates $82 to ad_113 (the cheaper arm at $6.51, within its $82 ad limit) and $48 to ad_114, totalling the $130 shared cap effective 2026-02-03, with both ads under the 10% failure limit. It leaves the $145 limit for 2026-02-08 unused, which is correct since it is not effective before the 2026-02-07 deadline.
- Plan: ad_113/scope_1415 $82, ad_114/scope_1416 $48; unallocated $15.0

### case_376: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's figures match the records: delivery_2212/ad_205 shows $362.20 spend and 46 outcomes (outcome-report_5242), delivery_2213/ad_204 shows 34 outcomes (outcome-report_5243), and ad-limit_843 and ad-limit_844 clear both ads at $140 in scope_1263.
- **Reasoning**: checks pass. Judge weak: The cost-per-outcome math is right ($362.20/46 = $7.87 and $362.20/34 = $10.65) and the confounding of presentation and CTA is correctly flagged, but the proposed opener follow-up has no cost or timing, and it cannot be funded from the plan since the full $140 is already allocated with unallocated_budget_usd 0 before the 2026-10-26 deadline.
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_205 in scope_1263 respects the eligible scope, the per-ad cap, and the 2% misrouting limit (0/220), and it is the better of the eligible options, since ad_204 cost $10.65 and ad_178 is excluded as ineligible.
- Plan: ad_205/scope_1263 $140; unallocated $0

### case_377: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Starbucks scope list, delivery_2215/2216/2217, the Dunkin' peer record delivery_2218 and the ad_12/ad_13 creative, and each citation (e.g., outcome-report_4655 for 320 orders, secondary-report_2245 for 39/598) matches the retrieved records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (1414.72/320 = 4.42, 1296/37016 = 3.50%, 555.20/80 = 6.94), but the plan cites an on-image overlay 'trying Dunkin's $6 Meal Deal' for ad_17 that does not appear in the retrieved view text, and it gives only a 'provisional benchmark' rather than an explicit engagement target for the next test.
- **Decision**: checks pass. Judge pass: The plan funds the full 130 USD on ad_13 in eligible scope_1266 (lowest eligible cost per order at 4.42 vs 5.53), excludes ineligible scope_1267 and respects the 10% uninstall limit (6.52%), which answers the spend question under cost_per_outcome.
- Plan: ad_13/scope_1266 $130; unallocated $0

### case_378: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records for this case (delivery_657/658 for scope_215, delivery_659 for the ineligible scope_216, ab-test_378) and its citations match them; the cited outcome-report and secondary-report IDs carry the correct counts and cancellation rates, with 637.14/78 = $8.17, 637.14/162 = $3.93 and 40/540 = 7.41%.
- **Reasoning**: checks pass. Judge pass: The claimed gain ($8.17 to $3.93, 78 to 162 orders) and the 7.41% cancellation rate match the records, and the claim is limited to the randomized LA test on one day with a 3-day window, which the plan states. The order-ID deduplication the request asked for is only implied by the confirmed outcome-report counts, but nothing in the evidence contradicts it.
- **Decision**: checks pass. Judge pass: The plan spends the full $135 on ad_175 in eligible scope_215 (matching max_spend_usd), excludes the ineligible scope_216 Orange County result, keeps cancellation under the 8% limit, and answers both the 'what can we claim' and 'where can we repeat it' parts of the question.
- Plan: ad_175/scope_215 $135; unallocated $0

### case_379: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge weak: The right records were retrieved and the ad_207 cost ($473.16/42 = $11.27) and failure-rate figures (36/414 = 8.7%) check out, but the creative_recommendations reference cites "00:00–00:02" while its source_id is video-segment_600, whose range is 00:00–00:00 (0–960 ms).
- **Reasoning**: checks fail (ab-test_379 arms ["arm_01 (ad_206, discussion-only opening, CTA 'Open the starter exercise')", "arm_02 (ad_207, open-laptop work-session opening, CTA 'Sign Up')"] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics match the records and the confound between presentation and CTA is correctly flagged, but the 79.0%/78.5% retention claim is pinned to a mismatched segment range and the open-laptop frame description cannot be verified from the [image] placeholders.
- **Decision**: checks pass. Judge fail: Booking the full $125 on ad_207 in scope_1268 is correct, but the proposed CTA test arm 'Open the starter exercise' on ad_207 is outside ad-limit_862, which clears only the delivered ad's asset, caption, and CTA ('Sign Up'), so the follow-up test breaks a signed clearance rule.
- Plan: ad_207/scope_1268 $125; unallocated $0

### case_380: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Greater London scope_521 and Dublin scope_522 records, the delivery metrics for ad_21 and ad_23, and the audit reports (secondary-report_2513 at 106/120 and secondary-report_2514 at 98/120), and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $538.79/56 = $9.62 for ad_21 scope_521, $538.79/84 = $6.41 for ad_23, 106/120 = 88.33%, and 98/120 = 81.67%, and the rationale correctly rejects ad_23 on the 85% floor, with no unsupported creative or comparison claims.
- **Decision**: checks pass. Judge pass: ad_21 in scope_521 is the only eligible cut that meets the 85% audited rate (88.33%), so funding it at $135, the scope cap, is the correct choice, and the Dublin scope_522 cut is correctly excluded as ineligible.
- Plan: ad_21/scope_521 $135; unallocated $0

### case_382: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the right delivery and secondary-report records for ad_107 and ad_108 in scope_525, but the requested separate live-mode routing review was never retrieved; the 0.0% misroute figure appears only as an other_secondary field on delivery_1113, so the explicitly requested live-mode audit is only implied.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 632.03/91 ≈ $6.95 for ad_107 and 632.03/119 ≈ $5.31 for ad_108, 95/100 = 95% meets the >=95% floor, and 91/100 = 91% correctly fails it, so the claim that ad_108 is excluded on the floor is supported.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_107 in eligible scope_525 within its $140 max_spend, the ineligible São Paulo scope_526 is excluded, and ad_108's cheaper $5.31 is correctly rejected for failing the first-attempt floor, so the plan follows the cost-per-outcome objective within the rules.
- Plan: ad_107/scope_525 $140; unallocated $0

### case_383: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_558 ($70) and ad-limit_559 ($50) effective 2026-11-16, the outcome and secondary reports for both ads, and the scope records, while correctly excluding the not-yet-effective ad-limit_560 ($120, effective 2026-11-21).
- **Reasoning**: checks pass. Judge pass: The metrics check out: 456.88/216 = $2.12 and 456.88/168 = $2.72, and failure rates are 80/1004 = 7.97% and 48/616 = 7.79%. The proposed PIN-code copy test is isolated to the ad copy with the image, CTA, audience, offer, spend and window held fixed, and it has a clear decision rule tied to cost per outcome and the 10% limit.
- **Decision**: checks pass. Judge pass: The $70 to ad_85 and $50 to ad_86 allocation totals $120, matching both the remaining budget and the 2026-11-16 shared cap, and it respects each ad's effective limit and the scope max spend. Both ads meet the 10% secondary limit, and the plan answers both the rollout allocation and the later test question.
- Plan: ad_85/scope_1417 $70, ad_86/scope_1418 $50; unallocated $0

### case_384: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_20 brief, scopes 1271 and 1272, deliveries 2222 to 2224, peer ad_95 with reference extract delivery_2225, and the cited outcome and secondary report IDs match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: delivery_2222 is $1,061.70/225 = $4.72 with 30/480 = 6.25% returns, delivery_2223 is $1,061.70/165 = $6.43 with 55/748 = 7.35%, and delivery_2224 is $1,250.55/375 = $3.33 with 98/1,225 = 8.0%; the New Balance peer ad_95 is correctly treated as a creative idea only, not an engagement benchmark.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_92 in eligible scope_1271 (max_spend $125), which has the lowest eligible cost per retained order ($4.72) and meets the 10% return limit; the ineligible scope_1272 ad_93 result ($3.33) is correctly excluded, and the engagement-target question is answered with a clear no.
- Plan: ad_92/scope_1271 $125; unallocated $0

### case_385: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_385: scope_890 and scope_891, ad-limit_315, ad-limit_316 and ad-limit_317, and the outcome and secondary reports for ad_97 and ad_98, all of which were retrieved and match the request's campaign and success event.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_98 $7.98 and 6.45% = 48/744; ad_97 $5.70 and 6.12% = 36/588), but the rationale says 'no other ad has confirmed results or capacity' while ad_97 has confirmed results in outcome-report_3530, so that sentence is contradicted by the evidence.
- **Decision**: checks pass. Judge pass: The plan allocates $65 to ad_98 in scope_891, which respects the ad-limit_317 cap and the scope_891 $115 maximum, uses only capacity effective before the 2026-10-19 deadline, and meets the 10% uninstall limit, directly answering the question of usable spend before the cutoff.
- Plan: ad_98/scope_891 $65; unallocated $65

### case_386: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The cap, scope limit, and outcome records (case_386, ad-limit_562, ad-limit_563, ad-limit_564, outcome-report_5084, outcome-report_5086) are correctly retrieved, but no creative record was pulled, and the creative_recommendations entry cites outcome-report_5084, a cost report that does not support any claim about disclosure order.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (434.05/125 = $3.47, 434.05/95 = $4.57, 0/655 and 0/545 = 0.0%), but the claim that the current creative shows test mode after the first payment interaction is unsupported by any retrieved record, and the cost comparison between ad_107 (scope_1419) and ad_108 (scope_1420) is confounded by different geographies.
- **Decision**: checks pass. Judge pass: The allocation of $80 to ad_107 and $60 to ad_108 totals $140, respects the $140 shared cap effective 2026-10-20 and the per-scope caps, ignores the announced $140 limit effective 2026-10-25, meets the 2% misrouting limit at 0.0%, and answers both how much can be funded and how the second variant would be tested.
- Plan: ad_107/scope_1419 $80, ad_108/scope_1420 $60; unallocated $0

### case_387: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the correct eligible records (delivery_1681 and delivery_1682 in scope_892, plus outcome and secondary reports), but nothing retrieved shows the requested one-paid-fulfilled-order-per-eligible-customer count; that rule is only implied by the outcome event name.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 694.16/152 ≈ $4.57 and 694.16/88 ≈ $7.89 for ad_81 and ad_82 in scope_892, and substitution 48/660 = 7.27% and 60/756 = 7.94% both meet the ≤10% limit.
- **Decision**: checks pass. Judge pass: Only scope_892 is eligible, its max_spend of $160 matches the full allocation to ad_81, the lower-cost option among the eligible ads, and the plan correctly excludes the ineligible desktop and Android scopes despite their lower costs on ad_82.
- Plan: ad_81/scope_892 $160; unallocated $0

### case_388: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the campaign brief, scope_1273 and scope_1274, both ad-limit handoffs (ad-limit_915 and ad-limit_916), the ab-test_388 arms, and the creative copy for ad_216 and ad_217, which are the records this question depends on.
- **Reasoning**: checks fail (ab-test_388 arms ['arm_02 (ad_216, English caption)', 'arm_01 (ad_217, Telugu caption)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics recompute correctly: 509.04/93 = 5.47 and 509.04/69 = 7.38 USD per outcome, 35/469 = 7.46% and 35/448 = 7.81% delivery failure, and the 1.91 USD gap matches the stated difference; the claim that the comparison supports English on cost only is consistent with a caption-language change.
- **Decision**: checks pass. Judge pass: Releasing the full $120 to ad_216 in scope_1273 respects the $120 scope cap and the signed English-only handoff, holds the Telugu ad_217, excludes the ineligible Pune ad_90, and the proposed copy-order A/B test keeps language, offer, CTA, and audience fixed.
- Plan: ad_216/scope_1273 $120; unallocated $0

### case_389: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Northeast scope_527 and Singapore scope_528 records, plus delivery_1116 and delivery_1117 with their outcome and secondary reports (outcome-report_2327, outcome-report_2326, secondary-report_2509, secondary-report_2510), and its citations match those records, though secondary-report_2509 is listed twice.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 187.77/45 = $4.17 for ad_54 and 187.77/57 = $3.29 for ad_55, 60/80 = 75.0% for ad_54 meets the >=75% limit, and 72/100 = 72% for ad_55 fails it, so the rationale follows from the numbers.
- **Decision**: checks pass. Judge pass: Only eligible scope_527 is funded, ad_55 is correctly rejected for its 72% audited share, and ad_54 at $4.17 per attended qualified demo gets the full $130 within the scope cap, which answers the question and respects the secondary limit.
- Plan: ad_54/scope_527 $130; unallocated $0

### case_390: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case, brief, scope_529 (the only eligible scope), the ad_118 ad-limit_107 ceiling, and delivery_1119/1120, and its citations (outcome-report_2332, secondary-report_1189, secondary-report_1188, outcome-report_2333) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_118 is $82.11 / 11 confirmed outcomes = $7.46 and 4/50 = 8.0% returns, and ad_117 is 3/42 = 7.14% with its primary still pending, so the plan's numbers match the records and it makes no unsupported creative or comparison claims.
- **Decision**: checks pass. Judge pass: Funding ad_118 at its $75 ceiling is the only option that meets the 9-outcome rule and the 10% return limit, and holding back ad_117 (0 confirmed outcomes, settling Jul 18 after the Jul 17 deadline) respects that rule; the $75 leftover follows from the approved ceiling and the lack of any other eligible scope.
- Plan: ad_118/scope_529 $75; unallocated $75

### case_391: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → get_video_segments → view_creative → view_creative → get_peer_ads → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right scope_1275 records, both ad-limit clearances (ad-limit_939 and ad-limit_940), both outcome and substitution reports, and the six video-segment windows, and its evidence_refs point to them (for example video-segment_616 shows the table at 00:06-00:08 with 70 CTA clicks).
- **Reasoning**: checks fail (ab-test_391 arms ['arm_01 (ad_221, shared meal table)', 'arm_02 (ad_220, mug and kitchen scenes)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The cost, substitution and click figures reconcile with the records ($664.08/82 = $8.10, 24/376 = 6.38%), but the cited 'Low prices, every day' opener text and the 'doorway' and 'mug' scene descriptions appear in no retrieved record (the frames are bare [image] placeholders), and the claim that the table scene is where the measured difference sits is not isolated because the arms differ in several scenes at once.
- **Decision**: checks pass. Judge pass: Funding the full $160 to ad_221 in eligible scope_1275 respects the max_spend and the table-visible clearance, since ad_220's served footage lacks the table and is not cleared despite its lower $6.04 cost, and the plan names the 00:06 table frames and the 'Check delivery for your ZIP code…' copy as the go-live basis and proposes a follow-up test with an explicit decision rule.
- Plan: ad_221/scope_1275 $160; unallocated $0

### case_392: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The rejection flagged that evidence_refs cites the $125 shared cap effective 2026-02-17, which no tool returned, and the resubmitted plan keeps the same citation (source case_392) unchanged; the cap appears only in the request text, while retrieved ad-limit records ad-limit_566 ($80) and ad-limit_567 ($60) are separate per-ad limits.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 797.30/140 = $5.69 for delivery_2426 and 797.30/98 = $8.14 for delivery_2427, failed delivery 16/348 = 4.6% and 30/528 = 5.68%, and the $140 ad-limit_568 is correctly excluded because it is effective 2026-02-22, after as_of; the finance-example test isolates the example content with other elements held fixed.
- **Decision**: checks pass. Judge pass: Allocating $80 to ad_24 in scope_1421 (cost $5.69, passes the 8% limit) and $45 to ad_25 in scope_1422 uses the $125 shared cap, stays under scope max spend and the ad limits, leaves $15 unallocated as the caps imply, and answers the question of how many dollars go into next week's budget.
- Plan: ad_24/scope_1421 $80, ad_25/scope_1422 $45; unallocated $15.0

### case_393: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes (scope_129 eligible, scope_130 ineligible with null max_spend), the delivery metrics, and the ab-test_393 records are the right ones for this question, and every cited source_id and report_id in evidence_refs matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: $464.45/130 = $3.57 for ad_144, $464.45/60 = $7.74 for ad_01, $394.80/155 = $2.55 for ad_05, and the rejection rates 55/505 = 10.89%, 45/420 = 10.71%, 65/600 = 10.83% all match. The plan correctly says the bundled opening-line and CTA edit cannot be credited to either element alone, and the proposed single-change test has a clear decision rule.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_144 in scope_129, which is eligible with max_spend $120, and ad_144 has the lowest eligible cost per outcome ($3.57) among fundable options while meeting the 12% rejection limit. ad_05 is cheaper at $2.55 but sits in the ineligible scope_130, so excluding it is correct, and the plan answers both the claim and the repeat-location questions.
- Plan: ad_144/scope_129 $120; unallocated $0

### case_394: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the Seattle scope_896 pilot, both completed arms (delivery_1689/1690, outcome-report_5220/5221), the ad-limit and ad catalog frames for ad_192 and ad_193, and the video segments, and the refs cite them correctly (e.g., video-segment_516 shows playback ending near 00:03.9 for ad_192).
- **Reasoning**: checks fail (ab-test_394 arms ['arm_01 (ad_193, full 10s cut, Install Now)', 'arm_02 (ad_192, cut ending about 00:04, Learn More)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics match the records: 593.44/38 = $15.62 and 593.44/28 = $21.19, with uninstall rates of 35/535 = 6.54% and 16/312 = 5.13%; the plan also correctly states that the arms differ in both playback length and CTA, so the gap cannot be credited to one element.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_193 in scope_896 (cap $130, eligible), keeps both metrics under the 10% uninstall limit, and answers the question of which cut should run and what the test established, citing 00:05–00:08 selector frames and the 'Install Now' line.
- Plan: ad_193/scope_896 $130; unallocated $0

### case_395: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: delivery_1121 and delivery_1122 for ad_85 and ad_86 in scope_530, delivery_1123 for the ineligible scope_531, and the matching outcome and secondary reports (outcome-report_2336/2338, secondary-report_1190/1191), with the scope list and empty ad_limits supporting the eligibility claims.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $826.54/221 = $3.74 and 143/1300 = 11.0% for ad_85, and $826.54/156 = $5.30 and 104/1300 = 8.0% for ad_86, with ad_85 correctly excluded for breaching the 10% limit and the $3.46 scope_531 figure correctly discarded as ineligible.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_86 in scope_530, the only eligible scope with max_spend_usd $120, and ad_86 is the cheapest option that meets the <=10% delivery failure limit at 8%, which answers which creative earns the next $120.
- Plan: ad_86/scope_530 $120; unallocated $0

### case_396: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits, and all three delivery records (delivery_1693, delivery_1694, delivery_1695) with their outcome and secondary reports, and the evidence_refs cite them correctly.
- **Reasoning**: checks fail (analyzed comparison None is not a completed test visible for this case). Judge weak: The metrics match the records (for example, 478.38/133 = $3.60, 28/462 = 6.06%), but the comparison is labeled "analyzed" with comparison_id null, which the automated check flags as not a completed test, and its "varied" field lists market alongside creative, so the ad_46 over ad_47 creative claim is observational rather than isolated.
- **Decision**: checks pass. Judge pass: The plan funds ad_46 in scope_898 at $60 (the best $3.60 cost per download, within the $60 cap and the 8% limit) and ad_47 in scope_899 at $35 (the scope cap, with the only West Coast evidence), totaling $95 of $120 with the remaining $25 left unallocated because the scope caps are exhausted.
- Plan: ad_46/scope_898 $60, ad_47/scope_899 $35; unallocated $25

### case_397: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_1277 and its ad_limit_873/874 signed-placement rules, both delivery and outcome/substitution reports, both A/B arms, and the video segments for ad_208 and ad_209, and the plan's citations (e.g., outcome-report_5253, secondary-report_2261, video-segment_612) point to those records.
- **Reasoning**: checks fail (ab-test_397 arms ['arm_01 (ad_208, lifestyle subway opening)', 'arm_02 (ad_209, flavor-first wrapper opening)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics recompute correctly ($791.44/75 = $10.55 and /101 = $7.84; 32/432 = 7.41%, 24/368 = 6.52%), but the plan says the test varied only the opening presentation while ad_208 is 15.02s and ad_209 is 6.05s, a duration difference it never reports, so 'what actually changed' is incomplete.
- **Decision**: checks pass. Judge pass: Funding the full $160 to ad_209 in scope_1277 is correct because ad_208's lifestyle opening fails the signed flavor-first limit (ad-limit_873) and ad_209 meets it at 00:00–00:01, with both substitution rates under the 10% limit; the follow-up hold test's footage change is not checked against the signed approved-asset rule, but the live decision holds.
- Plan: ad_209/scope_1277 $160; unallocated $0

### case_398: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records for campaign_29 (scope_900 and scope_901, ad-limit_321, ad-limit_323, ad-limit_322, delivery_1696, delivery_1697, outcome-report_3565/3567 and secondary-report_1765/1766), and each evidence_ref points to one of them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 446.95/110 gives $4.06 and 446.95/80 gives $5.59, while 49/504 gives 9.72% and 39/377 gives 10.34%, all under the 12% limit.
- **Decision**: checks pass. Judge pass: ad_135 in scope_900 has the lowest cost per outcome ($4.06), passes the secondary limit, and receives $125, which equals its active 2026-10-06 cap and the full budget, while the announced 2026-10-11 limit is correctly excluded as falling after the 2026-10-10 deadline.
- Plan: ad_135/scope_900 $125; unallocated $0

### case_399: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the case, brief, New York and Massachusetts scopes, delivery_684/685/686 and ab-test_399, and its evidence_refs (e.g., outcome-report_1424 at 65 orders and $2,356.60, secondary-report_780 at 16/242) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 16/242 = 6.61% for ad_123 and net values of $2,356.60 vs $4,246.60 at equal $373.40 spend, and the A/B test isolates the caption opening line with audience, placement, date, asset, offer, CTA and spend held fixed, so the claim that the edit lifts net value is supported.
- **Decision**: checks pass. Judge pass: All $155 goes to the only eligible scope (scope_233, max $155) on ad_123, whose 6.61% return rate is confirmed within the 8% limit, while ad_182 has higher net value but a pending return-rate result that cannot confirm the limit before the 2026-06-23 deadline, and the plan directly answers that the edit cannot be applied before the flight decision.
- Plan: ad_123/scope_233 $155; unallocated $0

### case_400: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the correct records for ad_46/scope_902 (outcome-report_3569, secondary-report_1767) and ad_47/scope_903 (outcome-report_3571, secondary-report_1768), plus the effective ad-limit_325 and ad-limit_327 and the announced ad-limit_326 effective 2026-08-24, and its citations match those IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 631.86/108 = $5.85 and 24/432 = 5.56% for ad_46, and 631.86/72 = $8.78 and 33/576 = 5.73% for ad_47, both within the 8% limit; ad-limit_326 is correctly excluded because it takes effect after the 2026-08-23 deadline.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_46/scope_902 respects its $120 effective cap and beats ad_47 ($8.78 vs $5.85 per download) on cost_per_outcome, so it answers the question of which additional spend is usable before the cutoff.
- Plan: ad_46/scope_902 $120; unallocated $0

### case_401: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used the correct records: ad-limit_570 ($70, scope_1423), ad-limit_571 ($50, scope_1424), the superseded $120 shared cap, the announced-but-not-effective ad-limit_572, and outcome and secondary reports 5091–5094 and 2439–2440, all of which are cited in evidence_refs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 434.04/96 = $4.52 and 434.04/72 = $6.03 cost per outcome, 4/132 = 3.03% and 20/380 = 5.26% failed delivery, and the proposed copy-only comparison holds the image, CTA, and placement fixed to isolate the audience line.
- **Decision**: checks pass. Judge weak: The $70 + $50 = $120 allocation respects the effective $120 shared cap and the scope limits and correctly excludes the 2026-08-23 $120 limit, but the plan never states how many dollars can go into next week's budget, which the question asked directly; it allocates all $120 now and only says the test is funded from next week without a figure.
- Plan: ad_46/scope_1423 $70, ad_47/scope_1424 $50; unallocated $0

### case_402: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for both scopes (scope_1425, scope_1426), the ad limits ad-limit_574, ad-limit_575 and the future-dated ad-limit_576, and the delivery, outcome and secondary reports for ad_67, ad_68 and ad_70, and each citation matches the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $1,622.61 / 231 = $7.02 (delivery_2430), /154 = $10.54 (delivery_2431), /319 = $5.09 (delivery_2432), and cancellations 44/825 = 5.33%, 44/902 = 4.88%, 165/1,265 = 13.04%; the proposed opening-sequence test isolates order of availability versus montage while holding other elements fixed.
- **Decision**: checks pass. Judge pass: The allocation of $52 to ad_67 (London) and $83 to ad_68 (West Midlands) respects the currently effective caps, excludes ad_70 for failing the 8% cancellation limit, leaves $10 unallocated because the $145 London limit only takes effect 2026-12-20 after the deadline, and states that the creative test does not change today's spend, which answers the question; the claim that no other qualifying ad could take London's leftover room is asserted without retrieved data for ad_69 or ad_166, but it does not change the allocation.
- Plan: ad_67/scope_1425 $52, ad_68/scope_1426 $83; unallocated $10

### case_404: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan used the right records: scope_1427 and scope_1428 (both eligible), ad-limit_578 ($87) and ad-limit_579 ($83) effective 2026-12-15, the not-yet-effective ad-limit_580 ($145 from 2026-12-20), outcome-report_5102/5104/5106 and secondary-report_2444/2445/2446, with source IDs that match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: ad_67 is $1,137.92/168 = $6.77 with 32/600 = 5.33% cancellations, ad_68 is $1,137.92/112 = $10.16 with 32/656 = 4.88%, and ad_70 is $1,137.92/232 = $4.90 with 120/920 = 13.04%, which fails the 8% limit. The proposed comparison varies only the order of retailer availability and the montage, holding copy, CTA, offer, audience and spend fixed, so it isolates the element. Its results cannot settle before 2026-12-19, so the plan rightly says it should not change today's spend.
- **Decision**: checks pass. Judge pass: The plan allocates $87 to ad_67 (London, at its $87 cap, the best cost per outcome that passes the secondary limit) and $58 to ad_68 (West Midlands, under its $83 cap), totalling $145 with nothing unallocated. It excludes ad_70 for its 13.04% cancellation rate, does not use the Dec 20 cap increase, and answers the question of whether the creative comparison should affect today's spend with no.
- Plan: ad_67/scope_1427 $87, ad_68/scope_1428 $58; unallocated $0

### case_406: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs cite the correct records for this case: delivery_1128 and outcome-report_2349 for ad_114 (50 verified projects), outcome-report_2350 for ad_113's pending scope_534 outcome, and ad-limit_108 for the $72 cap, with scope_535 correctly marked ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_114 is $418.5/50 = $8.37 with 24/321 = 7.48% failures, ad_113 scope_534 is 34/459 = 7.41%, and ad_113 scope_535 is $176.25/10 = $17.62 with 16/220 = 7.27%. The no-test conclusion correctly follows from the account condition, since the ad_113 cohort outcome is pending rather than a settled zero.
- **Decision**: checks pass. Judge pass: The $72 commitment to ad_114 in eligible scope_534 respects the ad cap, the 10% failure limit, and the $145 scope max, and it is the only settled qualifying option. The $73 hold is justified because ad_113's outcome settles on 2026-02-08, after the 2026-02-07 deadline, and the plan answers both the commit question and the test question.
- Plan: ad_114/scope_534 $72; unallocated $73

### case_407: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_1279 eligible, scope_1280 ineligible), delivery metrics for ad_50, ad_51 and ad_53, and creatives for ad_50 through ad_53 and ad_159, and its evidence_refs point to matching IDs such as outcome-report_4699 and secondary-report_2264.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_51 21/427 = 4.92%, ad_50 21/364 = 5.77%, ad_53 49/805 = 6.09%), but the reason calls ad_51 the 'best' net value in scope_1279 when ad_50 ties at $1,315.51, and the proposed callout comparison gives no cost, no allocation of budget to the callout arm, and no timing against the 2026-12-21 decision deadline or the return window.
- **Decision**: checks pass. Judge pass: The plan funds ad_51 in eligible scope_1279 for the full $125 (max_spend $125), excludes ad_53 because scope_1280 is ineligible, keeps ad_51 at 4.92% under the 8% late-delivery limit, and answers the question about what to keep visible and whether a delivery callout helps.
- Plan: ad_51/scope_1279 $125; unallocated $0

### case_408: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, and delivery metrics, and correctly excluded ineligible scope_537 (delivery_1132) while citing outcome-report_2358 and secondary-report_1200 for ad_114 and outcome-report_2356 and secondary-report_1199 for ad_113.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_113 at $518.4/114 = $4.55 with 66/600 = 11.0% failures, and ad_114 at $518.4/84 = $6.17 with 40/500 = 8.0% failures, so the claim that ad_113 breaks the cap and ad_114 meets it is supported.
- **Decision**: checks pass. Judge pass: Because ad_113 fails the 10% cap, ad_114 is the cheapest eligible option that satisfies it, so funding the full $145 to ad_114 in scope_536 correctly answers the question and respects the secondary limit and eligibility.
- Plan: ad_114/scope_536 $145; unallocated $0

### case_409: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the correct request, brief, scope_1281 and scope_1282 records, ad limits ad-limit_897 and ad-limit_898, both delivery records, both outcome and secondary reports, and both creatives, and its citations (outcome-report_5260/5261, secondary-report_2266/2267) match those records.
- **Reasoning**: checks fail (ab-test_409 arms ['arm_01 (ad_213, family-context image)', 'arm_02 (ad_212, tilted-dresser image)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The arithmetic is correct ($689.43/49 = $14.07, $689.43/36 = $19.15, 42/476 = 8.82%, 35/357 = 9.8%), but the proposed overlay test edits the ad_212 image with a new headline, and the signed handoff clears only the delivered asset as served, so the claim that this edit is inside the clearance is not supported by the evidence.
- **Decision**: checks pass. Judge pass: Funding ad_212 at the full $120 scope_1281 cap is the only eligible choice, since ad_213's family-context image is outside the trafficking clearance and scope_1282 is ineligible, and ad_212 meets the 12% rejection limit at 9.8%.
- Plan: ad_212/scope_1281 $120; unallocated $0

### case_411: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records: the eligible scope_202 and ineligible scope_203, outcome-report_1330/1332/1334, and secondary-report_731/732/733, and the citations match the retrieved deliveries and A/B test ab-test_411.
- **Reasoning**: checks pass. Judge pass: The metrics check out (640.8/84 = 7.63, 640.8/168 = 3.81, 544.62/198 = 2.75, and 60/660, 66/726, 54/582 give 9.09%, 9.09%, 9.28%), and the opening-line credit is supported because ab-test_411 holds spend, asset, offer, body copy and CTA fixed, with the claim limited to Hyderabad on one day.
- **Decision**: checks pass. Judge pass: The full 120 USD goes to ad_171 in scope_202, the only eligible scope with the lowest confirmed cost per outcome (3.81 vs 7.63 for ad_85), it meets the 10% delivery-failure limit at 9.09%, and it stays within scope_202's max_spend of 120, while the plan correctly states that Pune cannot be funded.
- Plan: ad_171/scope_202 $120; unallocated $0

### case_412: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case request, brief, scope_135 (eligible) and scope_136 (ineligible), delivery_535 through delivery_538, ab-test_412, and both creatives, and its citations (outcome-report_1126, secondary-report_625, delivery_536/537, outcome-report_1128/1130, secondary-report_626/627) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 880.16/192 = $4.58 pooled, 64/720 = 8.89% uninstalls, delivery_537 at $2.44 on 144 orders, delivery_536 at $11.00 on 48 orders, and the install-to-order rates of about 24% vs 6% are correct, so the claim that the lift sits in one block is supported by the block split.
- **Decision**: checks pass. Judge pass: The full $130 goes to scope_135, the only eligible scope with max_spend $130, Boston is correctly not funded, ad_13 meets the 10% uninstall limit at 8.73%, the caption is not credited or promoted because the lift is not stable across blocks, and the proposed concurrent single-block split answers the question about the next test assignment.
- Plan: ad_13/scope_135 $130; unallocated $0

### case_413: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the request, brief, scope list, delivery_2241 through delivery_2244 and their outcome reports, and cites them correctly, including scope_1283 and scope_1285 as ineligible and delivery_2244's unavailable retained-order outcome.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2241 gives $923.49/198 = $4.66 per outcome and 27/333 = 8.11% substitution, delivery_2242 gives $923.49/162 = $5.70 and 35/448 = 7.81%, and both ad_127 and ad_128 sit in the same eligible scope_1284 with the same spend and date, so the comparison is fair.
- **Decision**: checks pass. Judge pass: The plan answers both parts of the question (delivery_2244 is not a usable benchmark because its scope is ineligible and its outcome is unavailable), keeps all $160 within the scope_1284 cap of $160, picks the lower cost-per-outcome ad (ad_127 at $4.66), and meets the 10% substitution limit.
- Plan: ad_127/scope_1284 $160; unallocated $0

### case_414: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: scope_321 and scope_322 caps, ad-limit_61 capping ad_92 at $73 in scope_321 effective 2026-09-22, and delivery_801, 802 and 803 with their outcome and secondary reports, and it correctly excludes delivery_803 on its 13.11% return rate.
- **Reasoning**: checks pass. Judge pass: All metrics match the records (92/26=$3.54, 92/19=$4.84, 92/33=$2.79, 4/53=7.55%, 4/49=8.16%, 8/61=13.11%), and the size-cue comparison holds everything fixed except cue placement, though the claim that the image lacks a size cue cannot be checked from the '[image]' placeholder.
- **Decision**: checks pass. Judge pass: The plan funds ad_92 at $73 and ad_93 at $70 within caps and the 10% limit, leaves $41 unallocated, and correctly finds the $60 test unfundable and unsettled by the 2026-09-26 deadline, while giving a clear switching rule.
- Plan: ad_92/scope_321 $73, ad_93/scope_322 $70; unallocated $41

### case_415: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Greater London A/B test (ab-test_415), the eligible scope_185 with its $145 cap, and the matching delivery and outcome records (delivery_611/612, outcome-report_1278/1280, secondary-report_703/704), and its citations point to those records; the ineligible scope_186 record is cited only to explain why ad_68 was not funded.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 584.94/138 = $4.24 and 584.94/84 = $6.96, and cancellations of 42/636 = 6.6% and 42/576 = 7.29% both meet the 8% limit. The caption opening line is the only changed element, with audience, placement, dates, asset, offer, CTA and spend held fixed, so the creative claim is isolated by the test.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 to ad_166 in the eligible Greater London scope, within the scope's max_spend of $145 and the request budget, and it excludes the ineligible West Midlands ad_68 despite its better $2.96 result. It answers the question directly, saying the edit can be applied in Greater London before the next flight, and the decision is made within the 2026-12-22 deadline.
- Plan: ad_166/scope_185 $145; unallocated $0

### case_416: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the correct ad_107/scope_1429 and ad_108/scope_1430 limits, the superseding $125 shared cap, and the confirmed outcome and misrouting reports (outcome-report_5108, outcome-report_5110, secondary-report_2447, secondary-report_2448), and correctly excluded the not-yet-effective $140 limit (ad-limit_584, effective 2026-10-25).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $361.72 / 100 = $3.62 and $361.72 / 76 = $4.76 for ad_107 and ad_108, misrouting is 0/497 and 0/416, and the allocations $80 + $45 = $125 respect the shared cap; the proposed comparison holds everything fixed except notice position, so it isolates the question.
- **Decision**: checks pass. Judge pass: The plan funds the lower-cost ad_107 first at its $80 limit, uses the remaining $45 of the $125 combined cap on ad_108, keeps the $15 unallocated, and leaves the pre-payment test as proposed and pending approval, which answers both the rollout allocation and the test question.
- Plan: ad_107/scope_1429 $80, ad_108/scope_1430 $45; unallocated $15

### case_417: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2368 and secondary-report_1205 for ad_24 in scope_540, outcome-report_2370 and secondary-report_1206 for ad_25, and the ineligible scope_541 rows (outcome-report_2372, secondary-report_1207), all matching the delivery metrics returned.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 335.84/84 = $4.00 and 335.84/64 = $5.25 for scope_540, 20/250 = 8.0% and 9/150 = 6.0% failed delivery, and 419.76/108 = $3.89 and 21/300 = 7.0% for the ineligible scope_541 row, so the comparison of ad_24 against ad_25 is supported.
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_24 in eligible scope_540 gives the lowest confirmed cost per unique download ($4.00 vs $5.25), and its 8.0% failed delivery meets the <=8% limit, so the plan follows the objective and respects eligibility and the secondary cap.
- Plan: ad_24/scope_540 $140; unallocated $0

### case_418: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_542 and scope_543 are eligible, delivery_1139 and delivery_1140 carry the outcome and secondary reports, and ad-limit_109 is correctly noted as capping ad_71 only, not ad_72.
- **Reasoning**: checks pass. Judge weak: The arithmetic checks out (71.84/19 = $3.78 and 9/119 = 7.56%; 71.84/10 = $7.18 and 9/113 = 7.96%), but the 'about half the cost' comparison pits ad_72 in Parbhani against ad_71 in Nashik, so market, OS and creative are confounded with no test isolating the creative effect.
- **Decision**: checks pass. Judge pass: The $150 allocation to ad_72 in scope_542 respects the scope's $150 max_spend, both options clear the 8-outcome threshold so no unproven option is funded, the 7.56% invalid-code rate meets the 10% limit, and the plan directly answers the question of whether to commit today.
- Plan: ad_72/scope_542 $150; unallocated $0

### case_419: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes, ad limits, and all three delivery records (delivery_1702, 1703, 1704) with their outcome and secondary reports, and the cited IDs (outcome-report_3577/3579/3581, secondary-report_1771/1772/1773, ad-limit_332/333) match the retrieved records, while the 63 deck credit is correctly flagged as unconfirmed (outcome-report_3582).
- **Reasoning**: checks fail (analyzed comparison None is not a completed test visible for this case). Judge weak: The metrics check out (224.19/63=$3.56, 224.19/45=$4.98, 238.20/36=$6.62; 35/370=9.46%, 21/224=9.38%, 22/226=9.73%), but the comparison block lists creative and market as varied together with a null comparison_id and no completed test, so the claim that ad_01 is the best creative rests on an observational same-scope NYC comparison rather than a test that isolates creative.
- **Decision**: checks pass. Judge pass: The plan funds ad_01 at $60 in scope_906, which is the scope and ad-limit cap, and ad_05 at $35 in scope_907, the only evaluated Chicago creative, for $95 of the $120 budget, with the $25 left unallocated because no further room exists; all pairs meet the 12% limit and the plan answers which version, where, and how much.
- Plan: ad_01/scope_906 $60, ad_05/scope_907 $35; unallocated $25

### case_421: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover scope_546, ad_24, ad_25, the outcome and secondary reports, and ad-limit_110, and every evidence_ref points to one of them with matching IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 107.67/20 = $5.38 and 107.67/11 = $9.79 cost per outcome, and 7/120 and 6/103 both round to 5.83% failed delivery, which meets the <=8% limit; no creative or significance claims are made.
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_24 is the lowest cost per confirmed download ($5.38 from 20 outcomes, above the 9-outcome threshold), stays within the $140 scope max, and meets the secondary limit, directly answering the commit question.
- Plan: ad_24/scope_546 $140; unallocated $0

### case_422: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_547, delivery_1146 and delivery_1147 with their outcome and secondary reports, and the ad-limit record, and evidence_refs cite these IDs (outcome-report_2393, outcome-report_2391, secondary-report_1215, secondary-report_1216, ad-limit_111) with matching values.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_01 is $83.53/20 = $4.18 and 10/105 = 9.52%, ad_05 is $83.53/11 = $7.59 and 8/81 = 9.88%, and the ad_05 $60 cap is effective 2026-01-26 and correctly treated as non-binding for the ad_01 allocation.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_01 in scope_547, the lowest-cost option that meets the 12% rejection limit and both ads clear the 9-outcome threshold, so no unproven option is funded, the budget reconciles to zero unallocated, and the plan answers the commit question.
- Plan: ad_01/scope_547 $120; unallocated $0

### case_423: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved both scopes, the ad-limit records (ad-limit_335, ad-limit_337, ad-limit_336), the delivery and outcome records for ad_63 and ad_64, and the secondary-report records, and every citation in the plan points to one of these records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1705 gives $486/126 = $3.86 and 18/708 = 2.54%, and delivery_1706 gives $486/90 = $5.40 and 12/624 = 1.92%, and the rationale correctly reads ad_63 as cheaper but unfunded.
- **Decision**: checks pass. Judge pass: The plan funds only the $70 that ad-limit_337 allows for ad_64 before the 2026-09-18 deadline, correctly excludes ad_63 because ad-limit_335 gives zero capacity and ad-limit_336 takes effect on 2026-09-19, and keeps both pairs within the 5% rejection limit, which answers the question asked.
- Plan: ad_64/scope_909 $70; unallocated $70

### case_424: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan drew on the correct records: request case_424, brief campaign_10, scopes scope_165 (eligible, $120 cap) and scope_166 (ineligible), deliveries 581-583, and the randomized test ab-test_424, with citations such as outcome-report_1218/1220 and secondary-report_672/673 pointing to them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 544.24/52 = $10.47 and 544.24/108 = $5.04 for ad_46 and ad_157, 24/336 = 7.14% and 28/396 = 7.07% for failed delivery, and the opening-line claim is supported because ab-test_424 held audience, asset, offer, CTA and spend fixed, so only the opening line varied.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_157 in eligible scope_165 with max_spend $120, which is the lowest cost per outcome among eligible options ($5.04 versus $10.47), meets the 8% limit at 7.07%, and correctly excludes ineligible scope_166 (ad_47 at $3.61) from funding and from the repeatability claim.
- Plan: ad_157/scope_165 $120; unallocated $0

### case_425: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list, the delivery metrics for delivery_2245 through delivery_2248, and the outcome and uninstall reports, and its evidence_refs cite the right IDs (outcome-report_4718, secondary-report_2272, scope_1286, scope_1287) with values that match the records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2245 has $951.36 spend over 168 orders, which is $5.66 CPO, and 48 uninstalls over 564 installs, which is 8.51%; delivery_2246 gives $7.93 CPO and 7.84%; delivery_2248 has no fulfilled-order count, so its outcome is correctly left unavailable.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_97 in the eligible scope_1287 at the $130 cap, which is the lowest confirmed CPO ($5.66 vs $7.93) and meets the 10% uninstall limit (8.51%), and the plan correctly rejects the ineligible scope_1286 and scope_1288 results as benchmarks.
- Plan: ad_97/scope_1287 $130; unallocated $0

### case_426: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → estimate_test_cost → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_297 and scope_298 caps, ad-limit_25 for the ad_21 cap and the talent-clearance date, and outcome-report_1529/1531/1533 with their secondary reports, all matching the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_765 is $112/24 = $4.67 with 3/51 = 5.88%, delivery_766 is $112/18 = $6.22 with 3/48 = 6.25%, and delivery_767 is $112/31 = $3.61 with 6/59 = 10.17%; the 2026-12-11 start plus 1 delivery day and 2 review days gives 2026-12-14, after the 12-13 review, matching the tool's ready_date.
- **Decision**: checks pass. Judge pass: The plan funds ad_21 in scope_297 at $58 (its ad cap) and ad_23 in scope_298 at $77 (its scope cap), excludes ad_23 in scope_297 for failing the 10.17% limit, and correctly answers that the poster-instruction test cannot inform the 12-13 review, leaving $46 unallocated.
- Plan: ad_21/scope_297 $58, ad_23/scope_298 $77; unallocated $46

### case_427: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_244 (eligible) and scope_245 (ineligible), delivery_701/702/703, the ab-test_427 record, and creatives ad_135 and ad_185, and its citations (outcome-report_1458/1460, secondary-report_799/800) match those records.
- **Reasoning**: checks fail (ab-test_427 arms ['arm_01 (ad_135, control)', 'arm_02 (ad_185, opening line added)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics check out: 36/212.49 gives $5.90, 78/212.49 gives $2.72, 33/309 gives 10.68%, and 30/276 gives 10.87%; the ad_185 copy differs from ad_135 only by the added opening line, so the claim is isolated, and the automated arm-label note is cosmetic because the plan's arm mapping matches the test record.
- **Decision**: checks pass. Judge pass: The plan spends the full $125 request budget on ad_185 in eligible scope_244 (max_spend $125), which has the lowest eligible cost per outcome ($2.72 vs $5.90), keeps both arms under the <=12% limit, excludes ineligible scope_245, and states that the repeat claim is limited to Northeast.
- Plan: ad_185/scope_244 $125; unallocated $0

### case_429: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2395 (ad_107, 115 outcomes), secondary-report_2524 (93/100), outcome-report_2397 (ad_108, 85 outcomes), secondary-report_2525 (92/100), and scope_548 as eligible, with the ineligible scope_549 correctly excluded.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $479.85/115 ≈ $4.17 and $479.85/85 ≈ $5.65, the first-attempt shares of 93% and 92% are below the 94% floor with meets_limit false, and the 0% live-mode misrouting rates are reported separately as the rationale states.
- **Decision**: checks pass. Judge pass: Because neither ad clears the 94% first-attempt floor, the plan correctly releases no budget and leaves the full $140 unallocated, which follows the request's rule to spend only if both safety checks pass and answers the question of whether either ad clears the floor.
- Plan: nothing funded; unallocated $140

### case_430: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the correct scopes (scope_913, scope_914), the ad limits for ad_67 and ad_68 in scope_913, and the three confirmed deliveries, and the evidence_refs point to those records (outcome-report_3600/3602/3604, secondary-report_1782/1783/1784); it correctly excluded the planning-deck credited count (outcome-report_3605).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1713 $1076.18/224 = $4.80, delivery_1714 $1076.18/140 = $7.69, delivery_1715 $1143.38/98 = $11.67, and the cancellation rates 28/602, 30/550 and 39/663 are 4.65%, 5.45% and 5.88%, all under the 8% limit. The phrase that ad_68 'costs more per fulfilled order in both markets' overstates the West Midlands comparison, since no ad_67 delivery exists there, but this does not change the decision.
- **Decision**: checks pass. Judge pass: The plan funds ad_67 at the $72 London cap (lowest fulfilled cost, $4.80) and ad_68 at the $35 West Midlands cap, which is the only eligible option there since no ad_67 limit exists for scope_914; allocations total $107 within the $145 budget, the $38 remainder follows from the caps, and the answer addresses which version, where and how much.
- Plan: ad_67/scope_913 $72, ad_68/scope_914 $35; unallocated $38

### case_431: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the three delivery records (delivery_1151, delivery_1152, delivery_1153), the scope records (scope_550 eligible, scope_551 ineligible), and the signed outcome and secondary reports (outcome-report_2405, secondary-report_2503, secondary-report_2504) that the plan cites.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $518.95/55 = $9.44 for ad_24 in scope_550, 108/126 = 85.71% for the audited share, and 96/122 = 78.69% for ad_25, which fails the 84% floor; the plan makes no creative or comparison claims that the evidence contradicts.
- **Decision**: checks pass. Judge pass: ad_24 in scope_550 is the only option that is both eligible and above the 84% floor, so reserving $140 (the scope cap and total budget) on it follows the cost-per-outcome objective and answers the question.
- Plan: ad_24/scope_550 $140; unallocated $0

### case_432: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: the request case_432, the campaign_04 brief, scope_552 eligible and scope_553 ineligible, ad-limit_112 capping ad_23 at $67, the ad_23 outcome and secondary reports (outcome-report_2410, secondary-report_1224), and the pending ad_21 outcome-report_2411.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_23 is 406.60/50 = $8.13 per claim and 30/495 = 6.06%, and ad_21 is 40/670 = 5.97%; the ad_21 cost stays null and pending, and the no-test recommendation correctly follows the account rule because outcome-report_2411 settles on 2026-12-12, after the 2026-12-11 deadline.
- **Decision**: checks pass. Judge pass: The $67 allocation to ad_23 in scope_552 respects the ad-limit cap and is the only confirmed eligible line, with the 6.06% rejected-area rate within the 8% limit; the $68 unallocated is 135 minus 67, the ad_21 line cannot be funded on a pending cost, and the plan answers both the commit and test questions.
- Plan: ad_23/scope_552 $67; unallocated $68

### case_433: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → estimate_test_cost → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved scope_253 (eligible US platform-engineering scope), ad-limit_698 with both slots, and outcome-report_1486/secondary-report_813, and its citations point to the matching records, with ineligible scopes 256 and 254 correctly labeled as rejected.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: outcome-report_1486 gives 17 downloads on $90 for $5.29 CPO, and secondary-report_813 gives 1 of 18 = 5.56%, while the Accelerated slot's Feb 23 delivery plus two review days settles Feb 25 as ad-limit_698 implies.
- **Decision**: checks pass. Judge fail: The unallocated_budget_usd of 52 is wrong because the $22 Accelerated test is reserved from the scope cap but is neither listed in allocations nor deducted from the $140 budget, so unallocated should be 140 - 88 - 22 = 30.
- Plan: ad_24/scope_253 $88; unallocated $52

### case_434: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved all four delivery_1716 to delivery_1719 records, the eligibility scopes, and the brief, and its citations (e.g., outcome-report_3613 for 195 opens, secondary-report_1788 for 13 of 494) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1107.47/195 = $5.68 for delivery_1719, 1107.47/117 = $9.47 for delivery_1717, 13/494 = 2.63%, and the ineligible scope_915 and scope_917 rows are correctly excluded from funding; the rationale's claim that the scope breakdown matters follows from this.
- **Decision**: checks pass. Judge pass: The plan puts the full $140 into scope_918 with ad_64, the lowest-cost eligible pair at $5.68 per eligible first app open, within its $140 max_spend and meeting the 2.63% rejection limit under 5%, which directly answers where the next spend should go.
- Plan: ad_64/scope_918 $140; unallocated $0

### case_435: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_video_segments → get_video_segments → view_creative → view_creative → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the right records for this case: scope_1289 (eligible), scope_1290 (ineligible, excluded), ad-limit_946 and ad-limit_945, outcome-report_5277 and 5276, secondary-report_2276 and 2275, and video-segment_624–626 for ad_220 and 621–623 for ad_221, with citations that match the retrieved data.
- **Reasoning**: checks fail (ab-test_435 arms ['arm_01 (ad_221, family table sequence)', 'arm_02 (ad_220, solo kitchen sequence)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics check out: 664.08/110 = $6.04 and 664.08/82 = $8.10 per fulfilled order, 32/432 = 7.41% and 24/376 = 6.38% substitution, and ad_220 CTA clicks of 50, 83 and 66 match video-segment_624–626, with 83 the highest in 00:06–00:08. The proposed order test is a single change with the other elements held fixed, though its cost and timing are not specified and the image-level claims cannot be verified from the placeholder frames.
- **Decision**: checks pass. Judge pass: Funding ad_220 with the full $160 stays within the scope_1289 cap and ad-limit_946, is the cheaper completed arm at $6.04 versus $8.10, meets the 10% substitution limit at 7.41%, and is the only arm matching the required solo kitchen sequence, while Chicago is correctly excluded as ineligible.
- Plan: ad_220/scope_1289 $160; unallocated $0

### case_436: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_919 and scope_920 from the scopes list, ad-limit_341 (ad_67 at $0), ad-limit_343 (ad_68 at $72), ad-limit_342 (effective 2026-12-21, after the deadline), and outcome-report_3615/3617 with secondary-report_1789/1790.
- **Reasoning**: checks pass. Judge pass: The metrics match the deliveries: delivery_1721 has $1344.72 / 156 = $8.62 per order and 52/819 = 6.35% cancellations, and delivery_1720 has $1344.72 / 234 = $5.75 per order and 41/738 = 5.56%. The plan makes no creative or comparison claims that the evidence fails to support.
- **Decision**: checks pass. Judge pass: Allocating $72 to ad_68 in scope_920 is correct because ad_67 has zero capacity until after the deadline, ad_68 is the only usable ad, and its 6.35% cancellation rate is within the 8% limit. The $73 left unallocated follows from the caps.
- Plan: ad_68/scope_920 $72; unallocated $73

### case_437: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_237 eligible, scope_238 ineligible), delivery metrics, and ab-test_437, and its evidence_refs point to outcome-report_1436/1438 and secondary-report_787/788 that match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $652.88/112 = $5.83 for ad_127 and $652.88/184 = $3.55 for ad_183, and 64/728 = 8.79% for ad_127; the ad_183 substitution rate is correctly marked pending, and the plan states that both arms changed the opener, so it does not claim an edit-versus-control isolation.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to the only eligible scope (scope_237) on ad_127, whose confirmed 8.79% substitution rate meets the 10% limit, and it answers the question directly: the ad_183 opener cannot be applied before the May 12 deadline because its substitution result settles May 13.
- Plan: ad_127/scope_237 $160; unallocated $0

### case_438: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: outcome-report_1262 (ad_163, 156 outcomes, $597.90) and outcome-report_1260 (ad_58, 72 outcomes) for scope_179, and scope_180 is correctly flagged as ineligible via scopes list, with its ad_61 records labelled not fundable.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 597.90/156 = $3.83, 597.90/72 = $8.30, 508.20/186 = $2.73, and 72/666 = 10.81%, 60/534 = 11.24%, 66/594 = 11.11%. The plan correctly refuses to credit the lift to either the opening line or the CTA alone, since arm_02 changed both together in ab-test_438.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_163 in eligible scope_179, which has the lowest confirmed cost per outcome ($3.83) and meets the 12% failure limit at 10.81%, and the plan directly answers both what can be claimed and where the edit can be repeated.
- Plan: ad_163/scope_179 $135; unallocated $0

### case_440: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the right case: the campaign_06 brief, scope_556 (eligible) and scope_557 (ineligible), the signed ad-limit blocks ad-limit_710 ($65) and ad-limit_712 ($138), and deliveries 1160, 1161 and 1162 with their outcome and secondary reports, and the plan's evidence_refs cite these IDs correctly.
- **Reasoning**: checks pass. Judge pass: The projections match the formula: 138/447.08×64 = 19.75 → 19 for ad_29 and 65/447.08×88 = 12.79 → 12 for ad_28, so the automated note comparing 19 and 12 to raw outcome counts [64] and [88] is a false flag; the secondary rates 7.46% (20/268) and 7.69% (36/468) also match the settled reports.
- **Decision**: checks pass. Judge pass: Booking only ad_29 at $138 is the correct choice because it projects 19 completed households versus 12 for ad_28, both blocks ($203) exceed the $145 budget, ad_29's 7.46% transfer failure rate meets the ≤10% limit, and the Monterrey scope is correctly excluded.
- Plan: ad_29/scope_556 $138; unallocated $7

### case_441: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: scope_921 and scope_922 at $60 and $35, ad-limit_344 and ad-limit_345, and outcome-report_3619/3621/3623 with secondary-report_1791/1792/1793, and it correctly excludes the 57 planning-deck credits in outcome-report_3624.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1723 gives 206.07/57 = $3.62, delivery_1724 gives 218.94/30 = $7.30, delivery_1722 gives 206.07/39 = $5.28, and the failed-delivery rates 8/137, 6/124 and 6/99 match 5.84%, 4.84% and 6.06%; the rationale's phrase 'cheaper-to-skip' is garbled but does not change the conclusion.
- **Decision**: checks pass. Judge pass: The plan allocates $60 to ad_47 in scope_921 and $35 to ad_47 in scope_922, which fills both scope caps, leaves $25 unallocated because no other ad has qualifying delivery evidence or room, keeps every funded pair under the <=8% failed-delivery limit, and answers the which/where/how-much question on the confirmed-download cost objective.
- Plan: ad_47/scope_921 $60, ad_47/scope_922 $35; unallocated $25.0

### case_442: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The plan retrieved the signed options, scope_293 and scope_294 caps, ad-limit_19 ($62 on ad_13), delivery reports, and secondary and outcome reports, and its citations (e.g., outcome-report_1517 at 23 orders from 50 installs, secondary-report_830 at 12.07%) match those records; no A/B test exists to isolate creative, so none was cited.
- **Reasoning**: checks pass. Judge pass: The projected counts of 10 and 7 match the bundle legs, the uninstall rates of 8.33% (1/12) and 5.56% (1/18) and combined 6.67% (2/30) are arithmetically correct, and the Seattle video standalone at 3/20 = 15% correctly breaches the 12% cap; the automated mismatches compare labeled projections against historical delivery records and are not true errors.
- **Decision**: checks pass. Judge pass: Booking the bundle ($42 on ad_13 in scope_293 plus $58 on ad_12 in scope_294, $100 total, 17 projected orders) respects the $120 budget, the $62 ad cap, the scope caps, and the 10% combined limit, and beats the only other feasible option (Boston text alone at 8 orders), which answers the question's ask for planned counts and the booking choice.
- Plan: ad_13/scope_293 $42, ad_12/scope_294 $58; unallocated $20

### case_443: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the right records for case_443: scope_923 and scope_924 with their limits (ad-limit_347, ad-limit_349, ad-limit_348), outcome-report_3626 and _3628, and secondary-report_1794 and _1795, and the cited IDs match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 986.15/231 = $4.27 for ad_63 and 986.15/165 = $5.98 for ad_64, and the rejection rates are 18/708 = 2.54% and 18/936 = 1.92%, all under the 5% limit, so the cheaper-per-outcome comparison of ad_63 over ad_64 is supported.
- **Decision**: checks pass. Judge pass: The plan allocates the full $140 to ad_63 in scope_923, which is within its $140 effective limit, meets the secondary limit, and is the lower cost per eligible first app open, while excluding the 2026-09-19 limit that falls after the 2026-09-18 deadline.
- Plan: ad_63/scope_923 $140; unallocated $0

### case_444: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes with ad limits (ad-limit_350/351), all three delivery records, and the A/B test list, and its citations (delivery_1727–1729, outcome-report_3630/3632/3634/3635, secondary-report_1796–1798) point to the matching records.
- **Reasoning**: checks pass. Judge pass: Recomputed values match the records: 562.73/147 = $3.83, 562.73/105 = $5.36, 597.94/84 = $7.12, and failure rates 91/1190 = 7.65%, 54/756 = 7.14%, 42/567 = 7.41%; the 147 deck credit is the planning_deck_credited_outcomes count on delivery_1727 (ad_86), so the creative claim that ad_85 beats ad_86 on cost per qualifying order holds.
- **Decision**: checks pass. Judge pass: The plan funds ad_85 at $60 in scope_925 (scope cap and ad limit both $60) and ad_86 at $35 in scope_926 (the only tested option there), totaling $95 within the $120 budget, with the $25 remainder explained by caps, and both funded arms meet the 10% delivery-failure limit.
- Plan: ad_85/scope_925 $60, ad_86/scope_926 $35; unallocated $25.0

### case_446: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes with caps, the ad_102 LA clearance (ad-limit_64, effective 2026-07-21, before the as_of date), all three mature deliveries, and both creatives, and the cited report IDs match the retrieved outcome and secondary reports.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $106/21 = $5.05 for ad_102 in LA, $106/15 = $7.07 for ad_101 in OC, $106/28 = $3.79 for ad_101 in LA, and cancellation rates of 2/48 (4.17%), 3/45 (6.67%) and 6/56 (10.71%) are correctly computed, so ad_101 in LA is correctly excluded for failing the 8% limit.
- **Decision**: checks pass. Judge pass: Allocations of $51 for ad_102 in scope_323 (the ad limit) and $71 for ad_101 in scope_324 (the scope cap) respect caps and the 8% secondary limit, leave $54 of the $176 budget, and the plan correctly shows that two $27 arms need $54 while LA has only $35 of room and the 2026-07-29 readout misses the 2026-07-24 deadline, so it specifies the comparison, switch rule and feasibility answer the question asked.
- Plan: ad_102/scope_323 $51, ad_101/scope_324 $71; unallocated $54

### case_447: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the scope list showing scope_930 as the only eligible scope with max_spend 120, and all six delivery records, and its citations (outcome-report_3650 at 84 outcomes, secondary-report_1805 at 27/258, outcome-report_3648 at 32 outcomes) match the retrieved records.
- **Reasoning**: checks pass. Judge fail: The metrics are correct (259.88/84 = $3.09; 27/258 = 10.47%), but the rationale says the cheapest outcomes sit in ineligible placements and that ad_05's $4.23 in Chicago is lower than the booked option, which is contradicted by the records: the cheapest outcome overall is $3.09 in eligible scope_930, and $4.23 is higher.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_05 in eligible scope_930 respects the scope max_spend of 120, the 12% rejection limit (10.47%), and the cost-per-outcome objective, since $3.09 is the lowest cost among eligible options and the question's main ask is answered.
- Plan: ad_05/scope_930 $120; unallocated $0

### case_448: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan pulls the right records: delivery_2255 (ad_97, scope_1291, fulfilled-order count unavailable), the eligible scope_1292 deliveries 2252 and 2253, and the scope list showing scope_1291 and scope_1293 as ineligible, with citations that match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: outcome-report_4733 gives 140 orders on $822.9 spend, which is $5.88 per order; secondary-report_2278 gives 40/470 = 8.51% uninstalls; ad_98 gives $8.23 and 28/357 = 7.84%; and the plan correctly treats delivery_2255 as unusable because its outcome is unavailable and its scope is ineligible.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_97 in eligible scope_1292, within its $130 max_spend, and it has the lowest cost per fulfilled first order among eligible options (ad_98 is $8.23, and scope_1293's $4.04 is ineligible) while meeting the 10% uninstall limit, so it answers both the benchmark question and the spend question.
- Plan: ad_97/scope_1292 $130; unallocated $0

### case_449: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, eligible scope_206 and ineligible scope_207, the completed ab-test_449 comparison, and the delivery metrics for ad_92 and ad_173, and the evidence_refs cite outcome-report_1342, secondary-report_737, outcome-report_1344/1346 and secondary-report_738/739 correctly.
- **Reasoning**: checks fail (ab-test_449 arms ['arm_01 (incumbent, ad_92)', 'arm_02 (size-check caption, ad_173)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The pooled metrics check out: ad_173 is $638.85/120 = $5.32 with 50/545 = 9.17% returns, and ad_92 is $638.85/65 = $9.83 with 50/535 = 9.35%; the automated mismatch flags compare pooled arm values against per-delivery rows, so they are false positives. The creative claim is isolated because only the caption's first sentence changed while image, CTA, offer, scope and dates were held fixed.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_173 in eligible scope_206, which matches the $125 max_spend, ignores ineligible scope_207, and picks the lower cost per retained order ($5.32 vs $9.83) while both arms stay under the 10% return limit. It also states what the test supports (size-check caption better and return-compliant, but the 0.18-point return difference is not meaningful) and proposes a fit-line follow-up with a clear decision rule.
- Plan: ad_173/scope_206 $125; unallocated $0

### case_450: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the campaign's scopes and all eight Apr 23 deliveries, and its evidence_refs cite the matching outcome and secondary reports (e.g., outcome-report_3662 for $4.99 on ad_128/scope_933 with 105 retained orders, secondary-report_1811 at 8.33%).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1742 is $523.8 / 105 ≈ $4.99 and delivery_1741 is $523.8 / 40 ≈ $13.09, and every decision_metrics entry matches its delivery's primary and secondary values.
- **Decision**: checks pass. Judge weak: The $160 goes to ad_128 in scope_933 (eligible, max $160) at $4.99 with 8.33% substitution, which beats the other fundable option, but the question's explicit ask to 'explain which breakdown matters' is only implied through the scope-eligibility rationale and is never stated.
- Plan: ad_128/scope_933 $160; unallocated $0

### case_451: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the campaign brief, the eligible scope_1294 and ineligible scope_1295 records, the three delivery records (delivery_2256 to 2258), and the creatives, and its citations (outcome-report_4741, secondary-report_2281, delivery_2256) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_50 is 88×$26−$719.12=$1,568.88 with 24/416=5.77% late delivery, ad_51 is 88×$26−$719.12=$1,568.88 with 24/488=4.92%, and ad_53 is 136×$26−$794.32=$2,741.68 with 49/805=6.09%; the claim that ad_159 has no delivery results is correct, so the callout is correctly called unproven.
- **Decision**: checks pass. Judge pass: Funding ad_50 in eligible scope_1294 with the full $125 respects the max_spend, is the only eligible-scope ad that meets the Cozy Cottage or gift-copy placement rule (ad_51 shows Country Home, ad_53 is in an ineligible scope), and satisfies the 8% late-delivery limit.
- Plan: ad_50/scope_1294 $125; unallocated $0

### case_452: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent viewed all six campaign ads, pulled delivery metrics for ad_71, ad_72 and ad_73 in scopes 1296-1298, and checked scope eligibility, so the Parbhani scope_1297 and ad_72 citations (outcome-report_4749, secondary-report_2285) point to the right records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_72 cost per outcome 488.52/96 = $5.09 and 24/300 = 8.0%), but the proposed name-first test's decision rule uses only cost and invalid-code rate and never measures location errors, so it cannot answer the question about reducing location errors, and it gives no test timing or spend split against the 2026-05-23 deadline.
- **Decision**: checks pass. Judge pass: Funding ad_72 in eligible scope_1297 with the full $150 is the only option that passes placement review (ad_71 fails the Parbhani wording rule, ad_73 is in ineligible scope_1298), and it stays within the 10% invalid-code limit at 8.0%.
- Plan: ad_72/scope_1297 $150; unallocated $0

### case_453: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list, and delivery metrics, and its evidence_refs cite the correct records (outcome-report_2431/2433/2435 and secondary-report_1232/1233/1234) with matching IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1164 gives $652.8/128 = $5.10 with 46/575 = 8.0% uninstalls, delivery_1163 gives 66/600 = 11.0% and fails the cap, and delivery_1165 is in ineligible scope_559 and is correctly excluded.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_98 in eligible scope_558, which has no max_spend cap and meets the 10% uninstall limit, while the cheaper ad_97 in scope_558 is correctly rejected for failing that limit; ad_99, ad_100, and ad_174 have no retrieved deliveries and are not addressed, but no data supports them.
- Plan: ad_98/scope_558 $130; unallocated $0

### case_454: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the right ad-limit, delivery, outcome, and secondary records for ad_214 and ad_215, but no retrieved record or citation covers the single verified trade-in estimate for an eligible model and condition that the request explicitly asked to count.
- **Reasoning**: checks fail (ab-test_454 arms ['arm_01 (ad_215, light silver hero)', 'arm_02 (ad_214, black titanium hero)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics match the records: $703.52/100 = $7.04 for ad_215 and $703.52/74 = $9.51 for ad_214, and invalid rates 32/536 = 5.97% and 24/504 = 4.76% are under the 8% limit; the proposed caption test isolates one line with CTA, audience, placement, and offer held fixed.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_215 in scope_1299 (eligible, max_spend $155) because ad-limit_910 clears the trade-in slot only for the light silver hero and the served image matches that finish, while ad_214 is excluded, so the decision respects eligibility, caps, and the secondary limit and answers what can go live today.
- Plan: ad_215/scope_1299 $155; unallocated $0

### case_455: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_delivery_metrics → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the Hyderabad scope_1301 deliveries for ad_216 and ad_217, the Telugu and English creatives, the two ad-limit handoffs (ad-limit_921 and ad-limit_922), and the ab-test_455 arms, and the cited IDs (outcome-report_5268/5269, secondary-report_2290/2291) match those records.
- **Reasoning**: checks fail (ab-test_455 arms ['arm_01 (ad_216, English body copy)', 'arm_02 (ad_217, Telugu body copy)'] don't match the recorded arms ['arm_01', 'arm_02']; ab-test_455 has no finding). Judge pass: The metrics check out (509.04/93 = $5.47, 509.04/69 = $7.38, 35/469 = 7.46%, 35/448 = 7.81%), the claim that English copy drives the lower cost is supported because ab-test_455 changed only caption language, and the proposed image test holds the Telugu copy, CTA, offer, destination and audience fixed.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_217 in scope_1301 respects the $120 cap and the Telugu body-copy requirement in ad-limit_922, meets the 10% delivery-failure limit at 7.81%, and is the best eligible option since the cheaper ad_216 fails the requirement and Pune scope_1302 is ineligible.
- Plan: ad_217/scope_1301 $120; unallocated $0

### case_456: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the brief, scope_1303 eligibility, both ad limits (ad-limit_790 and ad-limit_789), both delivery and outcome reports, the completed ab-test_456, and the played-segment reports (video-segment_525–530), and its citations match those records.
- **Reasoning**: checks fail (ab-test_456 arms ['arm_01 (ad_194, Quick Share at 00:10 in played footage)', 'arm_02 (ad_195, no Quick Share label in played footage 00:00–00:05)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics check out: $775.44/69 = $11.24 and $775.44/93 = $8.34; return rates 40/536 = 7.46% and 28/427 = 6.56%; the 26% gap is correct; and the claim that the ad_195 lift cannot be credited to the cue follows from its played window 00:00–00:05 lacking Quick Share.
- **Decision**: checks pass. Judge pass: Funding ad_194 at $160 matches the scope_1303 cap and the Quick Share condition in ad-limit_790, which the 00:10 Quick Share footage satisfies, while ad_195 is excluded by ad-limit_789; the single follow-up isolates only the opening lead-in and keeps the cue, copy, CTA, audience, placement, and offer fixed.
- Plan: ad_194/scope_1303 $160; unallocated $0

### case_457: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The revised plan's evidence_refs (case_457, scope_189, scope_190, ad-limit_705/706, ab-test_457, delivery_617-619, outcome-report_1290-1294, secondary-report_710-713) all match records returned by the retrieved tools, and the rejected video-segment_02 citation is gone.
- **Reasoning**: checks pass. Judge pass: The corrected figures reconcile: ad_167 pooled spend 211.32+140.91=352.23 over 24+57=81 purchases gives $4.35, and invalid codes 27/321 gives 8.41%, both matching the records; the plan also flags that the cropped render is an untested artwork version, so the opening-line credit is limited to the isolated A/B result.
- **Decision**: checks pass. Judge pass: The plan funds ad_167 in eligible scope_189 at the full $150 cap, which beats ad_71's $7.34 on cost per outcome, keeps invalid codes at 8.41% under the 10% limit, excludes ineligible scope_190, and answers the artwork question by requiring the top 76% crop with the Nashik caption and CTA and no Sambhajinagar address display.
- Plan: ad_167/scope_189 $150; unallocated $0

### case_458: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_587 and delivery_588 in scope_169, outcome-report_1230 and _1232 (98 and 161 retained orders), secondary-report_678 and _679, ab-test_458, and scope_169's eligibility with max_spend $125, all of which match the retrieved data.
- **Reasoning**: checks pass. Judge fail: The metrics check out (161×$26−$728.28=$3,457.72; 98×$26−$728.28=$1,819.72; 48/678=7.08%; 43/602=7.14%), but the comparison misdescribes the control: the plan says 'control: original copy' while the A/B record says Arm A also added an opening line ('Shopping for a Calico Critters fan?…'), so the test compares two added openers, not original versus edit, and the recommendation to replace 'the original opener' is not what was tested.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_159 in eligible scope_169 (max_spend $125), excludes ineligible scope_170 ad_51 despite its higher net, meets the late_gift_delivery_rate ≤8% limit, and answers the question that the edit can be applied before the 2026-12-22 deadline.
- Plan: ad_159/scope_169 $125; unallocated $0

### case_459: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the right records for this case: scope_1306 (eligible, $110 cap), ad_24 (the supported general guide), ad-limit_701 (the slot quotes), and outcome-report_4771 and secondary-report_2296, and its evidence_refs point to these, with the rejected estimate_test_cost citation removed.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $74.04 / 14 downloads = $5.29, and 2 failed of 43 = 4.65%; the Standard slot ready date of Feb 26 (2 delivery days plus 2 review days from Feb 22) and the Accelerated 13-user shortfall against its 16-user minimum both match ad-limit_701 and the estimate tool output.
- **Decision**: checks pass. Judge pass: The plan funds only the eligible US general guide at its $110 cap, leaving $30 unallocated as the caps require, and it directly answers the question that no valid opening-copy test can read by February 25, citing the Standard slot's Feb 26 readiness and the Accelerated slot's 13-user shortfall.
- Plan: ad_24/scope_1306 $110; unallocated $30

### case_460: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_26 delivery metrics for ad_123 and ad_124 across scope_935, scope_936 and scope_937, plus the scope eligibility records (scope_935 eligible with a $155 cap, scope_936 eligible with a $0 cap, scope_937 ineligible), and its citations (e.g., outcome-report_3668, secondary-report_1814) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: net_value equals 42 × retained orders minus spend for every row (e.g., delivery_1745 gives 286×42−1253.98=10758.02), return rates match the numerators and denominators (63/1092=5.77%), and the $4.38 per retained order for delivery_1745 is correct (1253.98/286).
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_123 in scope_935, the only eligible scope with room and the most efficient eligible pair there (net per dollar about 8.58 vs 5.10 for ad_124), with the 5.77% return rate under the 8% limit and the budget fully used, so it answers the question.
- Plan: ad_123/scope_935 $155; unallocated $0

### case_461: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved delivery_1166 (ad_97, scope_560) and delivery_1167 (ad_98, scope_560) records carry the fulfilled-order, install, and uninstall counts the plan cites, and scope_561 is correctly shown as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 775.40/210 = $3.69 and 67/670 = 10.0% for ad_97, and 775.40/160 = $4.85 and 40/500 = 8.0% for ad_98; the plan correctly treats 10.0% as meeting the <=10% limit.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_97 in eligible scope_560, which has the lowest confirmed cost per fulfilled first order that meets the uninstall cap, and the plan allocates the full budget with zero unallocated.
- Plan: ad_97/scope_560 $130; unallocated $0

### case_462: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes, ad_limits (ad-limit_355, ad-limit_356, ad-limit_357), and delivery reports for ad_09 and ad_11 are the records that bear on the usable-spend question, and every cited ID in the plan matches them.
- **Reasoning**: checks pass. Judge pass: The metrics check out: outcome-report_3682 gives 110 net units, and 18/711 = 2.53% and 11/561 = 1.96% match the secondary reports, so both are within the 6% limit.
- **Decision**: checks pass. Judge pass: The plan allocates $62, the only usable capacity before the 2026-12-20 deadline (ad-limit_357), correctly excludes ad_09 because ad-limit_355 is $0 and ad-limit_356 takes effect 2026-12-21, and leaves $63 unallocated, which follows from the caps.
- Plan: ad_11/scope_939 $62; unallocated $63

### case_463: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_1753, delivery_1754, delivery_1755, the scope_940 and scope_941 caps, ad-limit_358 and ad-limit_359, and the outcome and secondary reports 1822 through 1824, with the matching IDs and counts.
- **Reasoning**: checks fail (analyzed comparison None is not a completed test visible for this case; None has no finding). Judge weak: The primary and secondary numbers all reconcile (662.3/200=3.31, 662.3/140=4.73, 703.7/110=6.40, and return rates 16/240, 33/440, 9/189), but the comparisons block reports status "analyzed" with comparison_id null and varied creative and market even though list_ab_tests returned no completed test, so that claim is unsupported.
- **Decision**: checks pass. Judge pass: The plan funds ad_92 in scope_940 at $62, the best confirmed cost per retained order at $3.31, and ad_93 in scope_941 at $35, the next qualifying pair with room, leaving $28 unallocated because both approved caps are full, which fits the account note and the 10% return limit.
- Plan: ad_92/scope_940 $62, ad_93/scope_941 $35; unallocated $28

### case_464: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the scope list and deliveries delivery_1758 and delivery_1759 for scope_943, and its citations (outcome-report_3695, outcome-report_3697, secondary-report_1827, secondary-report_1828) match those records, including the ineligible scope_942 and scope_944 rows.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_11 in scope_943 has 92 units on $388.40 (about $4.22 per unit) and 12/360 = 3.33% late, while ad_09 has 40 units (about $9.71) and 15/432 = 3.47%, so the comparison and the rationale that eligibility by scope is the deciding breakdown both follow from the records.
- **Decision**: checks pass. Judge pass: Only scope_943 is eligible with a $125 max spend, so allocating the full $125 to ad_11 in scope_943 respects the cap, picks the lowest cost per net fulfilled unit among eligible delivery, and meets the 6% late-fulfillment limit.
- Plan: ad_11/scope_943 $125; unallocated $0

### case_465: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes, ad limits (ad-limit_586 at $57 and ad-limit_587 at $88, both effective 2026-11-03), and all three delivery outcome and secondary reports, and it correctly excluded the $155 limit in ad-limit_588 because it takes effect 2026-11-09, after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $1336.8/190 = $7.04 for ad_37, $1336.8/120 = $11.14 for ad_38, $1336.8/270 = $4.95 for ad_154, and the invalid rates 40/640 = 6.25%, 72/1288 = 5.59% and 117/873 = 13.4% match. The model-check comparison isolates one varied element with others held fixed, and its decision rule and timing are consistent with the deadline.
- **Decision**: checks pass. Judge pass: The plan allocates $57 to ad_37 in scope_1431 and $88 to ad_38 in scope_1432, which respects the effective ad caps, excludes ad_154 because its 13.4% invalid rate breaks the 8% limit, and leaves $10 unallocated because of caps; it also answers the question that the proposed creative comparison should not change today's spend.
- Plan: ad_37/scope_1431 $57, ad_38/scope_1432 $88; unallocated $10

### case_466: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the in-scope records (scope_562 eligible, scope_563 ineligible, outcome-report_2443/2445, secondary-report_1238/1239, delivery_1169/1170) and correctly excludes the Nov-27 Chicago delivery_1171, so the retrieved evidence matches the case.
- **Reasoning**: checks pass. Judge pass: The decision metrics match the records: ad_11 has 153 net fulfilled units at 4.0% late rate (30/750), and ad_09 has 198 units at 7.0% (49/700), so the rationale that ad_09 breaks the 6% cap is consistent with the data.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_11 in scope_562, which is the only eligible option that meets the <=6% late-fulfillment limit while producing confirmed net units, and the plan sums to the $125 budget with 0 unallocated.
- Plan: ad_11/scope_562 $125; unallocated $0

### case_467: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes scope_945 and scope_946, ad-limit_361/362/363, and delivery_1762/1763 with their outcome and secondary reports, and each citation matches those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 1320.44/209 is about $6.32 and 1320.44/143 is about $9.23 per order, 54/729 is 7.41% and 22/341 is 6.45% uninstalls, and the plan correctly treats ad-limit_362 as not effective until June 6, after the June 5 deadline.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_13 in scope_945, which has the lowest cost per first fulfilled attributed order ($6.32 vs $9.23), meets the 7.41% uninstall limit of 10%, and is within its $130 ad limit (ad-limit_361) and scope cap, so the plan answers the question of how much spend can be used before the cutoff.
- Plan: ad_13/scope_945 $130; unallocated $0

### case_468: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits including the effective ad-limit_365 cap of $155 and the not-yet-effective ad-limit_366 (2026-06-22), and the delivery metrics for ad_123 and ad_124, and its evidence_refs cite these IDs accurately.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 253×$42 = $10,626 minus $804.10 spend gives $9,821.90, and 187×$42 − $804.10 = $7,049.90; per-dollar figures are $12.22 and $8.77, and return rates 16/336 = 4.76% and 11/253 = 4.35% both meet the 8% limit.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_123 in scope_947, which is within the $155 ad limit and the request budget, has the higher net per dollar, and passes the return-rate limit, while ad_124 is correctly held back and the 06-22 limit is correctly excluded for the 06-21 deadline.
- Plan: ad_123/scope_947 $155; unallocated $0

### case_469: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes (scope_1308 ineligible, scope_1309 eligible, scope_1310 ineligible), and all deliveries including delivery_2278, and its citations match the records (outcome-report_4779 for delivery_2275, outcome-report_4781 for delivery_2276, secondary-report_2299 and _2300, and outcome-report_4785 for delivery_2278 with no completed-estimate count).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $796.6/150 = $5.31 for ad_37 and $796.6/110 = $7.24 for ad_38 in scope_1309, 20/370 = 5.41% and 28/476 = 5.88% are within the 8% limit, and delivery_2278 is correctly treated as having no confirmed outcome, so it cannot be a benchmark.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_37 in eligible scope_1309, which is the lowest confirmed cost per completed eligible estimate and meets the secondary limit, respects the scope max_spend of $155, and directly answers both parts of the question by rejecting delivery_2278 as a benchmark.
- Plan: ad_37/scope_1309 $155; unallocated $0

### case_470: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_1173 (ad_101, scope_564, 144 orders, outcome-report_2451, secondary-report_1242) and delivery_1172 (ad_102, scope_564, 108 orders, outcome-report_2452, secondary-report_1241), plus the signed ad-limit terms ad-limit_740 and ad-limit_742.
- **Reasoning**: checks pass. Judge pass: The projections check out: ad_101 gives 135×144/988.47=19.67→19 orders and 19×5.25−135=−35.25, and ad_102 gives 135×108/988.47=14.75→14 orders and 14×6.50−135=−44.00, with the secondary rates (6.19% and 5.88%) matching the records; the automated 'primary does not match [None]' note is a false alarm because the records have no net_value, so the projection is the correct value.
- **Decision**: checks pass. Judge pass: Both reservations have negative projected net value, so leaving the $135 unallocated with an empty allocations list follows the instruction, and both scope_564 bookings are eligible and under the 8% cancellation limit.
- Plan: nothing funded; unallocated $135

### case_471: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Mumbai scope (scope_152, eligible, $150 cap), the Delhi NCR scope (scope_153, ineligible), the ab-test_471 comparison, the brief, and the ad_153 creative, and the plan's citations (outcome-report_1178/1180, secondary-report_651/652) match the delivery records delivery_561 and delivery_562.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 981.6/184 = $5.33 and 981.6/112 = $8.76, and 64/696 = 9.2% and 72/824 = 8.74%, both under the 10% limit; the test holds audience, placement, date, media, offer, CTA and spend fixed while varying only the opening line, which supports the caption-line recommendation.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_153 in the only eligible scope (scope_152, cap $150), excludes ineligible scope_153 despite its lower cost, meets the return-rate limit, and answers the question directly (yes, apply before the next flight) while flagging that the evidence is a single December 2025 flight that should be rechecked.
- Plan: ad_153/scope_152 $150; unallocated $0

### case_472: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records for case_472: scope_949 and scope_950 (both eligible), ad-limit_368 and ad-limit_369 for scope_949, and the confirmed deliveries delivery_1766, delivery_1767 and delivery_1768, and its citations point to those IDs.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile with the records (e.g., ad_51 Northeast 184×$26−$553.6=$4230.4, $7.64 per $1; late-delivery 36/660=5.45%), but the rationale claims ad_51 ranks first on net value per dollar 'in both markets' when Midwest has no ad_50 delivery to compare against, so that comparison is unsupported.
- **Decision**: checks pass. Judge pass: The plan funds ad_51 at $62 in scope_949 (the scope cap shared with ad_50) and $35 in scope_950 (its cap), stays within the $125 budget with $28 unallocated because no other eligible ad+scope has room, and meets the 8% late-delivery limit at 5.45% and 5.43%.
- Plan: ad_51/scope_949 $62, ad_51/scope_950 $35; unallocated $28

### case_473: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_08 brief, both scopes (scope_951, scope_952), the ad limits including the effective-Nov-4 caps and the announced Nov-10 limit, and the delivery metrics for ad_37 and ad_38, and its cited IDs match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_38 is $789.53/56 = $14.10 with 34/646 = 5.26% invalid, and ad_37 is $789.53/98 = $8.06 with 28/609 = 4.6% invalid, and the rationale correctly treats ad_limit_372 ($155, effective 2026-11-10) as after the 2026-11-09 deadline.
- **Decision**: checks pass. Judge pass: The plan allocates only the $77 usable capacity on ad_38 (ad-limit_373, effective 2026-11-04), correctly refuses ad_37 at $0 capacity and the post-deadline $155 release, leaves $78 unallocated with an explanation, and keeps the invalid-estimate rate under the 8% limit, which answers the question of what spend is usable before cutoff.
- Plan: ad_38/scope_952 $77; unallocated $78

### case_474: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence set covers the right records: campaign_26 brief, scope_231 (eligible, max $155) and scope_232 (ineligible), delivery_681/682, ab-test_474, outcome-report_1418/1420 and secondary-report_777/778, and the ad_123/ad_182 creative views, with citations that match these IDs.
- **Reasoning**: checks pass. Judge pass: The reported figures reconcile with the records: 40/605 = 6.61% and 56/744 = 7.53%, $6,749.68 vs $3,725.68 net value, and 176 vs 104 orders at equal $642.32 spend, with the A/B held_fixed list matching the shared copy, CTA, media and spend. The creative claim is isolated to the added opening caption line in a randomized test, so it is supported.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_182 in scope_231, the only eligible scope with max_spend $155, and ad_182 has the higher net value (6749.68 vs 3725.68) with its return rate 7.53% within the <=8% limit. It answers the question directly: the edit can be applied in New York before the next flight, and the ineligible Massachusetts scope is excluded.
- Plan: ad_182/scope_231 $155; unallocated $0

### case_477: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Seattle scope_568 eligibility, both signed ad_limits (ad-limit_719 at $116 and ad-limit_721 at $57), and the matching historical deliveries delivery_1178 and delivery_1179, and its citations point to those records and their outcome and secondary reports.
- **Reasoning**: checks pass. Judge pass: The projections check out: 116/1183.49×187 = 18.33 → 18 and 57/1183.49×253 = 12.18 → 12, and the uninstall rates 55/770 = 7.14% and 99/1254 = 7.89% match the reports, so the automated 'primary does not match' notes compare projections to raw counts and are false flags.
- **Decision**: checks pass. Judge pass: Booking the single $116 ad_12 block is correct because it projects 18 orders versus 12 for ad_13, both pass the 10% uninstall ceiling, the $116 fits the $130 budget, and the $14 leftover follows from the indivisible block caps.
- Plan: ad_12/scope_568 $116; unallocated $14

### case_479: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_675/ad_117 (108 retained orders, 9.32% return on 44/472) and delivery_676/ad_181 (189 orders, 8.74% on 54/618), with scope_227 eligible at a $150 cap and scope_228 correctly excluded.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $1109.88/108 = $10.28 and $1109.88/189 = $5.87, the 43% reduction is correct, and both arms are isolated to the opening-line change with equal spend and shared delivery date and placement.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_181 in scope_227, which is the eligible California scope, respects its cap, meets the <=10% return limit, and is the cost-per-outcome winner, directly answering whether the edit can be applied in California.
- Plan: ad_181/scope_227 $150; unallocated $0

### case_480: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes, ad limits (ad-limit_379 at $135 for ad_58/scope_955, ad-limit_381 at $67 for ad_61/scope_956), and outcome and secondary reports for delivery_1773 and delivery_1774 match the plan's cited IDs, and the announced ad-limit_380 is correctly excluded as effective 2026-04-12, after the decision deadline.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 392.72/76 = $5.17 and 392.72/52 = $7.55 cost per outcome, and 28/320 = 8.75% and 28/304 = 9.21% failure rates, all under the 12% limit.
- **Decision**: checks pass. Judge pass: Allocating the full $135 to ad_58/scope_955 respects its $135 cap and the lower $5.17 cost per outcome versus ad_61's $7.55, and the plan answers the question of which spend is usable before the cutoff.
- Plan: ad_58/scope_955 $135; unallocated $0

### case_481: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for scope_572: delivery_1184 (ad_107, $283.20, 76 outcomes, outcome-report_2475, secondary-report_1253 at 7/350) and delivery_1185 (ad_108, 56 outcomes, outcome-report_2477, secondary-report_1254), and it correctly excludes scope_573 as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 283.20/76 = $3.73 and 283.20/56 = $5.06, and 7/350 = 2.0% meets the <=2% limit. The creative claim that ad_107 has the lowest eligible cost per outcome is supported, and the proposed ad_107 vs ad_108 comparison is only proposed, not run, so it does not overstate the evidence.
- **Decision**: checks pass. Judge pass: The plan allocates the full $140 to ad_107 in the eligible scope_572 with unallocated_budget_usd of 0, which follows the cost_per_outcome objective, keeps misrouting within the 2% limit, and answers which creative earns the next $140.
- Plan: ad_107/scope_572 $140; unallocated $0

### case_482: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved request, brief, scopes, ad-limit record (ad-limit_113, effective 2026-07-21) and delivery metrics cover the ad_101 and ad_102 cohorts, and the cited outcome-report and secondary-report IDs match the delivery records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_101 $540/48 = $11.25, ad_102 scope_574 18/324 = 5.56%, scope_575 $227.36/8 = $28.42), but the proposed revised-creative test has no cost or spend allocation and its decision rule requires a 3-day settled order before the 2026-07-24 deadline, which a creative launched after the 2026-07-22 cutoff cannot meet.
- **Decision**: checks pass. Judge pass: The $67 commitment to ad_101 in scope_574 respects the ad-limit_113 cap, the ineligible scope_575 is not funded, the 8% cancellation limit is met at 5.94%, and the plan answers both the funding question and the account-note condition that ad_102 has a settled count of zero.
- Plan: ad_101/scope_574 $67; unallocated $68

### case_483: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records: delivery_2282 (the reference extract, with no fulfilled-order count), the scope list showing scope_1311 ineligible and scope_1312 eligible at $145, deliveries 2279 and 2280, and their outcome and secondary reports, and its citations point to those IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2279 gives 999.8/180 = 5.55 USD and 20/450 = 4.44%, delivery_2280 gives 999.8/140 = 7.14 USD and 30/470 = 6.38%, and delivery_2282 correctly has no outcome to benchmark, so it cannot serve as a benchmark. The ad_67-beats-ad_68 claim is a descriptive comparison of observed numbers and does not claim a causal creative effect, so it is supported.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_67 in the only eligible scope_1312, which has the lowest cost per fulfilled order (5.55 vs 7.14), keeps both stock-related cancellation figures under the 8% limit, respects the scope cap, and directly answers both the benchmark question and the spend-location question.
- Plan: ad_67/scope_1312 $145; unallocated $0

### case_484: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_1775 (ad_63, scope_957, 153 opens), delivery_1777 (ad_64, scope_959, 108 opens), and the ineligible scope_958/scope_960 records, all of which match the retrieved delivery metrics and scope list.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 796.86/153 = $5.21, 796.86/108 = $7.38, 36/1350 = 2.67%, 35/1141 = 3.07%, and the rationale correctly identifies ad_64's $5.90 result in scope_960 as ineligible rather than fundable.
- **Decision**: checks pass. Judge pass: The full $140 goes to eligible scope_957 with max_spend_usd 140, the cheapest eligible option at $5.21 is chosen, the 2.67% rejection rate is within the 5% limit, and the plan answers the question about where the spend should go and which breakdown matters.
- Plan: ad_63/scope_957 $140; unallocated $0

### case_485: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes (scope_1314 eligible=false, scope_1315 eligible=true with max_spend 120), the deliveries including delivery_2286 with only outbound_click outcome-report_4801 and no outcome count, and the outcome and secondary reports for delivery_2283 and delivery_2284; the evidence_refs cite these IDs accurately.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2283 spend 383.76 / 80 downloads = $4.80 and 6/147 = 4.08%, and delivery_2284 spend 383.76 / 64 = $6.00 and 12/196 = 6.12%; the plan correctly states that delivery_2286 cannot yield a cost per download because its outcome is unavailable, and it presents the ad_46 vs ad_47 gap as observed performance rather than a test-isolated creative effect.
- **Decision**: checks pass. Judge pass: The plan allocates exactly the $120 budget and the scope_1315 max_spend of $120 to ad_46 in the only eligible scope, the choice of ad_46 ($4.80) over ad_47 ($6.00) is the lower cost per confirmed download, both options meet the failed_guide_delivery_rate <= 8% limit, and the plan explicitly answers that delivery_2286 is not a usable benchmark.
- Plan: ad_46/scope_1315 $120; unallocated $0

### case_486: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the scopes (scope_183 eligible, scope_184 ineligible), the three deliveries, and ab-test_486, and its citations (outcome-report_1272/1274, secondary-report_700/701) point to the matching records.
- **Reasoning**: checks pass. Judge weak: The metrics reproduce from the records ($614.18/189 = $3.25, $614.18/91 = $6.75, 24/552 = 4.35%) and the single-edit claim is correctly rejected because arm_02 changed both the opening line and the CTA, but the proposed isolation test gives no cost or timing even though the request sets a $140 budget and a 2026-09-20 deadline.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_165 in scope_183, the only eligible option with a lower cost per outcome than the control and an install rejection rate of 4.35% within the 5% limit, and the plan correctly states that the ad_64 result in ineligible scope_184 cannot be repeated there.
- Plan: ad_165/scope_183 $140; unallocated $0

### case_487: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad_05 outcome-report_2490 (11 confirmed), secondary-report_1260 (8 of 81), ad-limit_114 ($60 cap effective 2026-01-26), and ad_01's pending outcome-report_2491 and secondary-report_1259 (10 of 105).
- **Reasoning**: checks pass. Judge pass: The metrics check out: $89.35 / 11 = $8.12 cost per outcome for ad_05, 8/81 = 9.88% and 10/105 = 9.52% rejection rates, and the ad_01 primary is correctly left null and pending. The rationale's statement that ad_01 is 'below the 9-confirmed-outcome threshold' overstates the record, since its count is null rather than confirmed low, but the conclusion not to fund it still follows.
- **Decision**: checks pass. Judge pass: The plan funds only ad_05 at $60, which respects its effective ad-specific cap and the 12% rejection limit, and it does not fund the unproven ad_01 whose outcome settles after the 2026-01-30 deadline. It answers the question by explaining that only $60 of the $120 can be committed because of the cap.
- Plan: ad_05/scope_576 $60; unallocated $60

### case_488: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: ad-limit_383 ($155, effective 2026-04-22) and ad-limit_384 (effective 2026-04-28), outcome-report_3738/3740 (88 and 64 attended drives), and secondary-report_1848/1849 (55/352 and 44/292) all appear in the tool outputs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $283.92/88 = $3.23 and $283.92/64 = $4.44 for cost per outcome, and 55/352 = 15.62% and 44/292 = 15.07% for no-show, both under the 18% limit (15.625 rounds to 15.62 or 15.63, a negligible difference).
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 request budget to ad_75 in scope_961, which has the lower cost per outcome ($3.23 vs $4.44) and an effective $155 cap, and it correctly excludes the 2026-04-28 limit as falling after the 2026-04-27 deadline, so it answers the question of usable spend before the cutoff.
- Plan: ad_75/scope_961 $155; unallocated $0

### case_490: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the Greater London and West Midlands scopes, the ad_75 $85 ad limit (ad-limit_55), and all three confirmed outcome and no-show reports (outcome-report_1589/1591/1593, secondary-report_864/865/866), and its evidence_refs point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 104/23 = $4.52, 104/16 = $6.50, 104/30 = $3.47, and no-show rates of 16.0%, 15.22% and 20.69% are correct, with the creative claim that no booking cue has been isolated supported by the absence of a cue test.
- **Decision**: checks pass. Judge pass: The plan funds ad_75 in London at its $85 ad limit and ad_76 in West Midlands at its $78 scope cap, excludes the cheaper London ad_76 at $3.47 for failing the 18% no-show limit, and leaves $41 unallocated because two arms at $28 cost $56 and the test is ready 2026-05-05, after the 2026-04-26 deadline.
- Plan: ad_75/scope_317 $85, ad_76/scope_318 $78; unallocated $41

### case_491: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved records cover the right campaign and scopes, and the cited IDs (outcome-report_3748, secondary-report_1853, scope_963/964/965) match the source data, but the question explicitly asks to count each eligible organization once, and no de-duplication or organization-level record was retrieved; the plan admits it did not verify this.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1784 gives $648.76/182 = $3.56 and 14/196 = 7.14%, and delivery_1786 (238 outcomes) is correctly excluded as ineligible scope_965, while ad_131 in scope_964 at $7.13 (91 outcomes, 7.85%) is correctly ranked second.
- **Decision**: checks pass. Judge pass: Only scope_964 is eligible with max_spend_usd 120, so allocating the full $120 to ad_132 in scope_964 respects the cap, meets the <=10% failure limit, and is the lowest cost per outcome among eligible deliveries, answering where the next spend should go.
- Plan: ad_132/scope_964 $120; unallocated $0

### case_492: FAIL

- Agent status: `checker_failed`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_1788 (ad_124, scope_967) with 204 retained orders and a 4.35% return rate (12/276), plus ad-limit_389 at $77 and ad-limit_387 at $0, and it correctly excludes the announced ad-limit_388 that takes effect 2026-06-22, after the deadline.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_124 net value is 204×$42 − $943.32 = $7,624.68 and the return rate is 12/276 = 4.35%, which meets the ≤8% limit; ad_123 net value is 276×$42 − $943.32 = $10,648.68 with a 4.76% return rate.
- **Decision**: checks fail (Budget does not reconcile: allocations 0 + unallocated 78 != budget 155.). Judge fail: The final plan has an empty allocations array and unallocated_budget_usd of 78, so the budget does not reconcile (0 + 78 ≠ 155), yet the rationale says ad_124 should receive the $77 capacity that is eligible and has positive net value (7,624.68), leaving the funding choice worse than an available option on net_value.
- Plan: nothing funded; unallocated $78

### case_494: FAIL

- Agent status: `checker_failed`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_4803 (ad_09, 320 net units from 592 ordered, $1,195.36), secondary-report_2308 (16 of 592 = 2.7%), outcome-report_4805 and secondary-report_2309 for ad_11, and outcome-report_4810 and outcome-report_4809 for the Best Buy peer delivery_2290, with the Chicago scope_1319 correctly flagged as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 320/592-based late rate of 2.7% and 256 net units for ad_11 are correct, the Target ad_09 baseline of 3,552 interactions on 106,192 impressions matches delivery_2287, and the Best Buy delivery_2290 is correctly rejected as a Garmin benchmark with a different outcome and window, so it cannot set the engagement target.
- **Decision**: checks fail (comparisons is missing; include it, using [] when there are no entries.). Judge weak: The allocation of $125 to ad_09 in eligible scope_1318 is the best available option (320 units versus 256 for ad_11 at the same spend, both meeting the 6% limit), but the final plan has status checker_failed and omits the required comparisons field that the automated check flagged.
- Plan: ad_09/scope_1318 $125; unallocated $0

### case_495: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: ad-limit_590 and ad-limit_591 for the $70 and $50 effective limits, the shared $120 cap, outcome-report_5118 and _5120, and secondary-report_2452 and _2453, and it correctly excludes the not-yet-effective ad-limit_592 ($120 effective 2026-08-29).
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: delivery_2441 gives $546/84 = $6.50 and delivery_2442 gives $546/60 = $9.10, and the failure rates are 20/240 = 8.33% and 20/288 = 6.94%, both at or below 10%. The proposed comparison varies only the placement of the draft-to-publish step and holds the rest fixed, so it isolates the creative question, although it does not say which scope runs the test.
- **Decision**: checks pass. Judge pass: The allocation of $70 to ad_131 (scope_1433, cheaper at $6.50) and $50 to ad_132 (scope_1434, $9.10) totals $120, stays within the $120 shared cap, the scope maxima of $105 and $85, and the effective ad limits, and it keeps the test unfunded pending approval, which answers the question.
- Plan: ad_131/scope_1433 $70, ad_132/scope_1434 $50; unallocated $0

### case_497: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, both eligible and ineligible scopes, the three deliveries for ad_113 and ad_114, and the A/B test list, and the cited IDs (outcome-report_2506, secondary-report_1267, scope_582 ineligible) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 680.48/152 gives $4.48 for ad_113 and 680.48/112 gives $6.08 for ad_114, and the failure rates of 80/800 (10.0%) and 40/500 (8.0%) are correct.
- **Decision**: checks pass. Judge pass: ad_113 in eligible scope_581 has the lowest verified cost per outcome ($4.48), meets the <=10% failure limit at exactly 10.0%, and takes the full $145 with the ineligible scope_582 correctly excluded, which answers the question.
- Plan: ad_113/scope_581 $145; unallocated $0

### case_498: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_2513 (ad_68, 13 confirmed), secondary-report_1271 (4 of 74), ad-limit_115 ($72 cap effective 2026-12-15), and outcome-report_2514 (ad_67 pending, settles 2026-12-20), all of which match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $111.76 / 13 outcomes = $8.60 per outcome, and 4 / 74 = 5.41% stock-related cancellations, under the 8% limit. The claim that ad_67 has fewer than 11 confirmed outcomes is accurate, since its fulfilled-order count is null and pending.
- **Decision**: checks pass. Judge pass: Funding ad_68 at its $72 cap satisfies the 11-confirmed-outcome rule (13 confirmed), the 8% secondary limit, and the ad-specific ceiling, while ad_67 is correctly excluded because its outcome is unsettled before the 2026-12-19 deadline. The rationale explicitly explains why only $72 of the $145 is committed and $73 stays unallocated.
- Plan: ad_68/scope_583 $72; unallocated $73

### case_499: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_393 for ad_41 at $160 effective 2026-03-24, ad-limit_394 correctly excluded as effective 2026-03-29 after the deadline, and outcome-report_3765/3767 and secondary-report_1861/1862 matching delivery_1792 and delivery_1793.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $1,212.64/273 = $4.44 for ad_41 and $1,212.64/195 = $6.22 for ad_42, and 65/819 = 7.94% and 26/533 = 4.88% both meet the 10% limit. The rationale says the budget is 'exhausted by the better pair', which is loosely worded since only ad_41 is allocated, but the claim does not change the decision.
- **Decision**: checks pass. Judge pass: The full $160 goes to ad_41 in scope_970, which has the lower cost per retained order ($4.44 vs $6.22), is within its $160 ad and scope caps, passes the return-rate limit, and is booked before the 2026-03-28 deadline, so the plan follows the cost_per_outcome objective and answers the question.
- Plan: ad_41/scope_970 $160; unallocated $0

### case_500: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_594 ($75, ad_139 in scope_1435) and ad-limit_595 ($55, ad_140 in scope_1436) effective 2026-11-10, the $130 shared cap, outcome-report_5122/5124, and secondary-report_2454/2455, and it correctly excludes the $130 ad-limit_596 that takes effect 2026-11-15.
- **Reasoning**: checks pass. Judge pass: The metrics match the deliveries: 875.84/168 = $5.21 and 875.84/126 = $6.95, and failure rates of 70/765 = 9.15% and 35/392 = 8.93% both meet the <=12% limit. The claim that the existing ad_139 vs ad_140 comparison confounds audience, platform and device is correct, and the proposed test changes only the verification cue with the other elements held fixed.
- **Decision**: checks pass. Judge pass: The $75 + $55 = $130 allocation uses the full effective shared cap and each per-ad limit, stays within scope max spends ($90 and $75), leaves nothing unallocated, and leaves ad_139 at its maximum with no cheaper option to shift spend to. The plan also keeps the test as a proposal to launch only after approval, as the request states.
- Plan: ad_139/scope_1435 $75, ad_140/scope_1436 $55; unallocated $0

### case_501: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for case_501: ab-test_501, delivery_605/606, outcome-report_1266/1268, secondary-report_697/698, and scope_181, and it correctly excludes ineligible scope_182 (ad_64) as evidence.
- **Reasoning**: checks fail (ab-test_501 arms ['arm_01 (ad_63, control)', 'arm_02 (ad_164, opening line added)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics check out: $516.84/78 = $6.63 and $516.84/162 = $3.19, and rejection rates of 12/328 = 3.66% and 12/321 = 3.74% match the records. The claim that the opening line caused the drop is supported because ab-test_501 holds spend, audience, placement, media, CTA and offer fixed, and the plan limits it to one day and one market.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_164 in eligible scope_181 with max_spend $140, which is the lowest eligible cost per eligible attributed first app open ($3.19), and the 3.74% rejection rate meets the 5% limit, so the cost-per-outcome objective and secondary limit are both respected and the repeat-location question is answered.
- Plan: ad_164/scope_181 $140; unallocated $0

### case_502: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the request, brief, scopes, and all delivery metrics, and its citations match the records: delivery_2294 is shown as ad_01 in ineligible scope_1320 with the outcome unavailable (outcome-report_4818 and _4819 are correctly labeled as non-success events), and the eligible NYC scope_1321 rows are cited to their outcome and secondary reports.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2291 gives $341.72/64 = $5.34 and 16/176 = 9.09%, delivery_2292 gives $341.72/48 = $7.12 and 18/195 = 9.23%, and the Chicago delivery_2293 figure of $3.87 is correctly treated as ineligible, so the claim that delivery_2294 has no usable benchmark follows from its unavailable outcome.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_01 in eligible scope_1321 (max_spend $120), which has the lowest verified eligible cost per outcome at $5.34 and meets the 12% rejection limit, and it answers both the benchmark question and the spend-location question.
- Plan: ad_01/scope_1321 $120; unallocated $0

### case_503: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_246 eligible, scope_247 ineligible), deliveries 704-706, the ab-test_503 comparison, and both creatives, and the evidence_refs point to matching outcome, secondary, and scope report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_135 is $324.68/48 = $6.76 with 33/309 = 10.68%, ad_186 is $324.68/104 = $3.12 with 44/384 = 11.46%, and the plan states that the opening line and CTA changed together so the gain cannot be credited to either alone, with a proposed separate-arm test for that.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_186 in eligible scope_246, which has the lowest cost per outcome among eligible options ($3.12, under the 12% failure limit at 11.46%), excludes the ineligible West Coast ad_136 despite its $2.23, and answers both the credit question and the where-to-repeat question.
- Plan: ad_186/scope_246 $125; unallocated $0

### case_505: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The retrieved delivery, scope, and limit records match the plan's numbers, but evidence_refs cites outcome-report_3780 for the 162 deck-credited outcomes, which actually comes from outcome-report_3786, so that citation points to the wrong record.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records (587.07/162 = $3.62 for delivery_1801, 587.07/108 = $5.44 for delivery_1800, 623.7/81 = $7.70 for delivery_1802; return rates 33/435, 17/255, 44/604 all ≤10%), and the ad_117 over ad_118 creative claim is supported within the same California scope and date.
- **Decision**: checks pass. Judge pass: Funding ad_117 in scope_975 at its $75 cap and ad_118 in scope_976 at its $35 cap stays within the $150 budget, respects the shared scope cap, and meets the return-rate limit; the $40 leftover follows from the caps and the absence of Florida evidence for ad_117.
- Plan: ad_117/scope_975 $75, ad_118/scope_976 $35; unallocated $40

### case_507: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scopes (scope_586 eligible, scope_587 ineligible), and delivery metrics for ad_37 and ad_38 in scope_586, and its citations (outcome-report_2523, outcome-report_2525, secondary-report_1275/1276) point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1206 spend $1,142.24 / 209 outcomes = $5.47 and 88/1,100 = 8.0%, and delivery_1207 spend $1,142.24 / 154 = $7.42 and 57/950 = 6.0%; the comparison is correctly labelled as a proposed test with a decision rule rather than presented as proven.
- **Decision**: checks pass. Judge pass: Allocating the full $155 to ad_37 in the only eligible scope_586 respects the $155 scope cap and the cost_per_outcome objective, and ad_37 meets the invalid_estimate_rate <=8% limit at exactly 8.0%, so it answers the question of which creative earns the next $155.
- Plan: ad_37/scope_586 $155; unallocated $0

### case_510: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The cited delivery and report IDs match the records (delivery_1212 CPO 4.54 from 272.10/60, delivery_1213 CPO 6.05, secondary-report_1281 at 11% and secondary-report_1282 at 8%), but campaign_ads lists ad_133, ad_134 and ad_184 with no delivery records and the plan never flags that gap or says how organizations were deduplicated.
- **Reasoning**: checks pass. Judge weak: The metrics are arithmetically consistent, but the rationale calls ad_132 the best option overall when only two of five campaign ads have data, and the proposed fix of revising setup-flow messaging to reduce publish failures is a causal creative claim that no test isolates.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_132 in the eligible scope_590 and the NY scope_591 is correctly excluded, which satisfies the 10% first-sandbox-publish-failure cap (8%) and the cost-per-verified-publish objective since ad_131 fails the cap.
- Plan: ad_132/scope_590 $120; unallocated $0

### case_512: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for ad_11 and ad_09 in scope_980 and ad_11 in scope_981 (outcome-report_3800, 3802, 3804, 3805 and the secondary reports), and the retrieved deliveries and scope caps (scope_980 $62, scope_981 $35) match what it cites.
- **Reasoning**: checks pass. Judge pass: The per-unit figures check out (1310.68/238 ≈ $5.51 for ad_11 scope_980, 1310.68/154 ≈ $8.51 for ad_09, 1392.58/112 ≈ $12.43 for ad_11 scope_981), and it correctly identifies the deck's 238 for ad_09 as planning-deck credited outcomes rather than net fulfilled units.
- **Decision**: checks pass. Judge pass: It funds ad_11 at $62 in scope_980 and $35 in scope_981, which fits the scope caps and the higher net-units-per-dollar option, meets the ≤6% late-fulfillment limit in all cases, and leaves $28 unallocated only because the two eligible scopes total $97.
- Plan: ad_11/scope_980 $62, ad_11/scope_981 $35; unallocated $28

### case_513: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan drew on the right records for case_513: the campaign brief, scope_1323 (eligible) versus scope_1324 (ineligible), ad-limit_656 and ad-limit_659, the outcome and secondary reports for ad_101, ad_102 and ad_106, and the ad_101/ad_102 creative records; every citation points to a retrieved ID.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 736.08/138 = $5.33 for ad_101 and ad_102, 874.14/174 = $5.02 for ad_106, and cancellations are 31/348 = 8.91% for ad_101, 18/306 = 5.88% for ad_102 and 42/768 = 5.47% for ad_106; the two-matcha image description is not contradicted by the retrieved records, though the labels are not verifiable from the tool output.
- **Decision**: checks pass. Judge pass: Allocating nothing is correct: ad_101 fails the 8% cancellation limit at 8.91%, ad_102 is excluded by ad-limit_656 and ad-limit_659 as single-serve oolong artwork, ad_106 sits in the ineligible scope_1324, and the $135 is left unallocated with a clear preservation note for the designer.
- Plan: nothing funded; unallocated $135

### case_514: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The agent retrieved delivery metrics and limits only for ad_92 and ad_93, yet the plan asserts that no other eligible ad-scope pair has usable room; campaign_ads lists ad_173, ad_218, ad_219, ad_94 and ad_96 with no limits or metrics retrieved for them.
- **Reasoning**: checks pass. Judge weak: The reported figures match the records (ad_92 $811.25/198 = $4.10 and 66/891 = 7.41%; ad_93 $811.25/132 = $6.15 and 72/942 = 7.64%), but the claim that no other pair has usable room is unsupported by any retrieved record.
- **Decision**: checks pass. Judge weak: Allocating $62 to ad_93 in scope_983 correctly respects the effective-before-cutoff cap and the 10% return limit, but leaving $63 unallocated rests on an unverified assumption that no other ad-scope pair (for example ad_93 in the uncapped scope_982) can absorb spend before 2026-09-27.
- Plan: ad_93/scope_983 $62; unallocated $63

### case_515: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching campaign_16 brief, scopes scope_1437 and scope_1438, ad limits ad-limit_598 and ad-limit_599 effective 2026-05-18, the announced ad-limit_600 effective 2026-05-22, and delivery_2445/2446 with their outcome and secondary reports, and the cited IDs match those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($531.88/104 = $5.11, $531.88/80 = $6.65, 24/300 = 8.0%, 12/132 = 9.09%), but the decision rule benchmarks the name-first variant against the historical $6.65 rather than a concurrent control arm, and the image-address mismatch claim is not verifiable from the retrieved creative text.
- **Decision**: checks pass. Judge pass: The plan allocates $85 to ad_72 (lower cost at $5.11, capped at $85) and $65 to ad_71 (capped at $65), totalling the $150 shared cap effective 2026-05-18, uses no unavailable $150 limit effective 2026-05-22, keeps both invalid-code rates within the 10% limit, and proposes a name-first comparison awaiting approval as the question asked.
- Plan: ad_72/scope_1437 $85, ad_71/scope_1438 $65; unallocated $0

### case_516: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_1325 and ineligible scope_1326, the three delivery and outcome records (delivery_2298, delivery_2299, delivery_2300), and the creatives for ad_09, ad_11 and ad_145, and its citations (outcome-report_4829, secondary-report_2318) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_11 has 170 net units and 15/510 = 2.94% late fulfillment, and ad_09 has 4.17% (20/480), both matching the records, and the claim that ad_11 is the only eligible-scope ad with AirPods Max 2 creative is supported by the creative data.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_11 in eligible scope_1325, which meets the 6% late-fulfillment limit, excludes ad_145 (ineligible Chicago scope) and ad_09 (Apple Watch creative), and answers the lead question by saying pickup availability should not lead.
- Plan: ad_11/scope_1325 $125; unallocated $0

### case_517: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: delivery_2304 is flagged unusable in scope_1327 (outcome unavailable), scope_1328 carries the $150 max spend, and outcome-report_4833 and secondary-report_2320 back ad_33's 180 retained orders and 6.06% returns.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $658.62/180 gives $3.66 for ad_33 and $658.62/144 gives $4.57 for ad_34, and 18/297 and 27/396 give 6.06% and 6.82%. The claim that ad_33 is cheaper than ad_34 is supported, since both ran in scope_1328 on the same date with identical spend.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_33 in eligible scope_1328, which is within the scope cap, meets the <=10% return limit, and has the lowest eligible cost per outcome. It correctly rejects delivery_2304 and delivery_2303 as benchmarks because they ran in ineligible scopes.
- Plan: ad_33/scope_1328 $150; unallocated $0

### case_518: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct scope_594 records (delivery_1218 for ad_127 and delivery_1219 for ad_128), the signed ad-limit contribution terms, and the confirmed outcome and secondary reports, and it correctly excludes the ineligible Toronto scope_595.
- **Reasoning**: checks pass. Judge pass: I recomputed both projections: ad_127 gives floor(160×126/630.14)=31 and 31×(8.15−0.70)−160=$70.95, and ad_128 gives floor(160×154/630.14)=39 and 39×(6.10−0.70)−160=$50.60, and both substitution rates (44/572=7.69%, 35/469=7.46%) meet the ≤10% ceiling. The automated note flagging primary values as mismatched against null records is spurious, since the plan's projected values follow the request's formula.
- **Decision**: checks pass. Judge pass: The plan allocates the full $160 to ad_127, the higher positive net value ($70.95 vs $50.60), uses at most one reservation as the request requires, and leaves nothing unallocated because the choice is positive, so it correctly answers which placement has the larger contribution.
- Plan: ad_127/scope_594 $160; unallocated $0

### case_519: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's evidence_refs now cite only the request, scope_984/985/986/987, and the delivery and report IDs (delivery_1814–1817, outcome-report_3811–3817, secondary-report_1883–1886) that were actually retrieved, and the rejected list_ab_tests citation was removed.
- **Reasoning**: checks pass. Judge fail: The per-scope metrics all reproduce from the records (for example, 376.56/138 = $2.73 and 12/189 = 6.35%), but the rationale calls ad_24 in scope_985 the 'best pair by volume', which is contradicted by delivery_1815 showing 90 downloads, the lowest of the four rows (scope_984 has 138, scope_987 has 126).
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_24 in scope_984 respects the $140 budget and scope_984's $140 max, uses the lowest eligible cost per unique confirmed download ($2.73 versus $3.49 for ad_25 in scope_986), and keeps the 6.35% failed-delivery rate under the 8% limit while excluding ineligible scope_987 and the $0-cap scope_985.
- Plan: ad_24/scope_984 $140; unallocated $0

### case_520: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved and cited the right scope_596 records (delivery_1221 and delivery_1222, outcome-report_2558 and _2557, secondary-report_1290 and _1291) plus both signed ad-limit blocks (ad-limit_724 at $123 and ad-limit_722 at $60), and correctly excluded the ineligible scope_597.
- **Reasoning**: checks pass. Judge pass: The projections check out: 123/811.3 x 91 = 13.8, floored to 13 for ad_13, and 60/811.3 x 119 = 8.8, floored to 8 for ad_12; both 7.89% and 7.14% meet the <=10% limit. The automated notes flagging 13 vs 91 and 8 vs 119 are false positives, because the plan labels these as projected values rather than historical outcomes.
- **Decision**: checks pass. Judge pass: Only one indivisible block fits the $130 budget (60+123=183 exceeds it), and the $123 ad_13 block projecting 13 orders beats the $60 ad_12 block projecting 8, so the allocation of $123 with $7 unallocated follows the objective and respects the caps and the secondary limit.
- Plan: ad_13/scope_596 $123; unallocated $7

### case_521: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_598, the ineligible scope_599, and the delivery and outcome records for ad_75 and ad_76, and every citation (delivery_1224, outcome-report_2562, secondary-report_1293, delivery_1225, outcome-report_2564, secondary-report_1294) points to a retrieved record with matching figures.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_75 is $484.15/110 = $4.40 and 90/500 = 18.0%, and ad_76 is $484.15/85 ≈ $5.70 and 68/425 = 16.0%, both matching the records, and the rationale correctly notes that ad_75's 18.0% no-show rate meets the cap exactly with no margin.
- **Decision**: checks pass. Judge pass: The plan puts the full $155 into ad_75 in eligible scope_598, which has the lowest eligible cost per attended test drive ($4.40 vs $5.70), keeps the 18.0% no-show rate within the <=18% limit, excludes the ineligible West Midlands scope_599, and answers the question of which creative earns the next $155.
- Plan: ad_75/scope_598 $155; unallocated $0

### case_522: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_600 with its ad_93 limit, and delivery metrics for ad_92 and ad_93, and the evidence_refs cite outcome-report_2569, secondary-report_1297, outcome-report_2570, and ad-limit_116, which match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_93 is $81.98/10 = $8.20 per confirmed outcome with 4/52 = 7.69% returns, and ad_92 is 6/76 = 7.89% returns with its primary outcome pending, so the claim that only ad_93 has a confirmed cost per retained order is supported.
- **Decision**: checks pass. Judge pass: The plan allocates $62 to ad_93, which is within the $62 ad_limit_116 cap and has 10 confirmed outcomes, so it clears the 8-outcome rule and the <=10% return limit, while ad_92 is correctly excluded as unfunded with its outcome settling Sep 27 after the Sep 26 deadline, implicitly answering that the full $125 cannot be committed today.
- Plan: ad_93/scope_600 $62; unallocated $63.0

### case_523: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2447 and delivery_2448 for the outcome counts, secondary-report_2458 and _2459 for the failure rates, ad-limit_602 and _603 for the current caps, and ad-limit_604 as the unusable future limit, with the superseded $128 cap noted.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 591.4/270 gives $2.19 for ad_85, 591.4/210 gives $2.82 for ad_86, and 140/1757 and 60/770 give 7.97% and 7.79%. The PIN-code comparison varies only the copy, holds the other elements fixed, and is explicitly not treated as a click-based result.
- **Decision**: checks pass. Judge pass: The $105 shared cap effective 2026-11-16 binds, giving ad_85 $70 and ad_86 $35 with $15 unallocated, both scopes are eligible, both meet the 10% limit, and the $120 limit effective 2026-11-21 is correctly excluded after the 2026-11-20 deadline.
- Plan: ad_85/scope_1439 $70, ad_86/scope_1440 $35; unallocated $15.0

### case_525: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records (delivery_1229, delivery_1230, outcome-report_2574/2575, secondary-report_1299/1298, ad-limit_117, scope_601/602), and the citations match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_108 scope_601 is $273.80/52 = $5.27 per outcome with 0/380 misrouted, and ad_107 scope_602 is $115.28/8 = $14.41, and the plan correctly treats ad_107 scope_601 as pending rather than zero and withholds the creative test under the account note.
- **Decision**: checks pass. Judge weak: The $70 commitment to ad_108 in scope_601 respects the eligible scope, the ad limit and the secondary limit, but the question's explicit ask of what should happen to the ad_107 test is only implied by 'do not fund ad_107 yet' and never states whether the test should continue to the 2026-10-25 settlement.
- Plan: ad_108/scope_601 $70; unallocated $70

### case_526: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_990 and scope_991), ad limits (ad-limit_406 and ad-limit_407), and all three delivery records with their outcome, secondary and planning-deck funnel reports, and its citations (outcome-report_3828, secondary-report_1891, outcome-report_3831) point to the matching records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: ad_97 CO is $5.87 from 154 orders and 33/561 = 5.88% uninstalls, ad_98 CO is $10.27 from 88 orders ($903.87/88) and 66/834 = 7.91%, and ad_98 TX is $17.46 from 55 orders ($960.41/55) and 22/352 = 6.25%; the claim that the deck's 154 for ad_98 is planning-deck credit (outcome-report_3831) is supported by the funnel data.
- **Decision**: checks pass. Judge pass: The plan allocates $65 to ad_97 in scope_990 and $35 to ad_98 in scope_991, which matches the scope caps and ad limits, leaves $30 unallocated because no other eligible pair has delivery evidence and room, selects the lowest confirmed cost per fulfilled order in Colorado, and passes the 10% uninstall limit in both funded cells.
- Plan: ad_97/scope_990 $65, ad_98/scope_991 $35; unallocated $30

### case_528: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_211 eligible, scope_212 ineligible), the ab-test_528 comparison, delivery metrics for delivery_651/652/653, and both creatives (ad_97, ad_174), and the cited IDs such as outcome-report_1360 and secondary-report_746 match those records.
- **Reasoning**: checks fail (ab-test_528 arms ['arm_01 (ad_97, control)', 'arm_02 (ad_174, treatment)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics reconcile with the records: $486.92/147 = $3.31 and $486.92/84 = $5.80, uninstalls 70/791 = 8.85% and 63/665 = 9.47%, and the held-fixed list matches the test, so the claim that the added opening line drives the gain is supported by an isolated A/B comparison.
- **Decision**: checks pass. Judge pass: The plan funds only the eligible scope_211 with the full $130 cap, picks ad_174 as the better of the eligible options, keeps the uninstall rate under the 10% limit, and directly answers that the Colorado edit can be applied now because ad_174 is already in campaign_ads before the 2026-10-21 deadline.
- Plan: ad_174/scope_211 $130; unallocated $0

### case_529: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved all three ad-scope deliveries (delivery_1826, delivery_1827, delivery_1828), both eligible scopes, the ad-limits for ad_92 and ad_93 in scope_994, and the A/B test list, and its evidence_refs point to matching IDs such as outcome-report_3839 and secondary-report_1896.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $637/200 gives $3.19 for delivery_1827, $637/140 gives $4.55 for delivery_1826, $676.80/110 gives $6.15 for delivery_1828, and 69/920 gives 7.5%, with the plan correctly noting the deck's 200 credited outcomes versus 140 confirmed for ad_92.
- **Decision**: checks pass. Judge pass: The plan funds ad_93 at the $62 scope_994 cap (the lowest confirmed cost per retained order at $3.19) and at the $35 scope_995 cap, which matches the room and delivery evidence, keeps both returns within the 10% limit, and stays within the $125 budget with $28 unallocated because no other supported pair has room.
- Plan: ad_93/scope_994 $62, ad_93/scope_995 $35; unallocated $28.0

### case_531: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_219 eligible, scope_220 ineligible), all six deliveries, and ab-test_531, and the cited outcome and secondary report IDs match those records.
- **Reasoning**: checks fail (ab-test_531 arms ['arm_01 (ad_107, control)', 'arm_02 (ad_177, treatment)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics reconcile: 689.70/168 = $4.11 and 689.70/84 = $8.21, misrouting is 6/510 = 1.18% and 6/606 = 0.99%, and the test isolates only the caption opening line with CTA, copy, and spend held fixed, so the single-edit claim is supported and limited to US Eastern desktop.
- **Decision**: checks pass. Judge pass: The full $140 goes to ad_177 in the only eligible scope (scope_219, max_spend $140), which has the lowest eligible cost per outcome at $4.11, meets the 2% misrouting limit, and the plan answers where the edit could be repeated by noting scope_220 is ineligible.
- Plan: ad_177/scope_219 $140; unallocated $0

### case_532: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for ad_09 (delivery_2449, outcome-report_5134, secondary-report_2460) and ad_11 (delivery_2450, outcome-report_5136, secondary-report_2461), and the scope_1441 eligibility and max_spend of $125 match the retrieved scope data.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: ad_09 is 240 × $18 = $4,320 − $1,261.56 = $3,058.44 and ad_11 is 192 × $25 = $4,800 − $1,261.56 = $3,538.44, both matching the delivery primary values, so the automated 'does not match [None]' note is a false positive from a missing comparison field. The per-dollar comparison ($2.80 vs $2.42) follows from these figures.
- **Decision**: checks pass. Judge pass: Leading with ad_11 maximizes net value under the net_value objective, allocates exactly the $125 block within the scope's $125 max_spend, and both ads meet the late_gift_fulfillment_rate limit of 6% (3.85% and 3.61%). The rationale correctly notes that these are past results rather than a projection for the new block.
- Plan: ad_11/scope_1441 $125; unallocated $0

### case_533: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the correct records: delivery_2451, delivery_2452 and delivery_2453 with their outcome and secondary reports, the scope records, and ad-limit_606, ad-limit_607 and ad-limit_608, which is correctly marked as effective 2026-03-28. The citations match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: $1121.01/242 = $4.63 and 20/360 = 5.56% for ad_41, $1121.01/165 = $6.79 and 39/585 = 6.67% for ad_42, and $1121.01/330 = $3.40 and 105/700 = 15.0% for ad_45. The proposed comparison isolates creative timing with held-fixed markets, placement, audience and offer, and its decision rule uses the requested success event and the 10% return limit.
- **Decision**: checks pass. Judge pass: The plan funds ad_41 at $60 and ad_42 at $90, the current ad limits, and excludes ad_45 because its 15.0% return rate breaks the <=10% limit (ad_45 also has no ad limit). The $10 leftover follows from the caps, and the plan states that the creative test does not change today's spend, which answers the question asked.
- Plan: ad_41/scope_1442 $60, ad_42/scope_1443 $90; unallocated $10

### case_534: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The right records were retrieved and cited (scope_1330 ineligible, scope_1331 the only eligible scope, outcome-report_4842/4844, secondary-report_2323/2324), but the request's explicit instruction to count each eligible organization once is not addressed: the plan admits it could not confirm one-count-per-organization and the evidence contains no organization-level identifiers.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 678.9/90 = $7.54, 678.9/70 = $9.70, 20/240 = 8.33%, 20/260 = 7.69%, and delivery_2308's unavailable outcome is correctly treated as not usable as a benchmark.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_131 in eligible scope_1331, which has the lower confirmed cost per verified first publish ($7.54 vs $9.70) and meets the 10% failure limit at 8.33%, and it correctly rejects the ineligible scope_1330 and scope_1332 benchmarks.
- Plan: ad_131/scope_1331 $120; unallocated $0

### case_535: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the single eligible scope_605, the ad_64 ceiling, and both delivery records (delivery_1235 and delivery_1236), and the evidence_refs point to outcome-report_2591, secondary-report_1304, outcome-report_2589 and secondary-report_1305, which match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: ad_63 is $99.16/21 = $4.72 with 3/130 = 2.31% rejections, and ad_64 is $99.16/12 = $8.26 with 2/100 = 2.0% rejections, and both exceed the 10-outcome threshold, so the claim that ad_63 has the lower confirmed cost per outcome is supported.
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_63 in scope_605 is within the scope's $140 max_spend, passes the <=5% rejection limit, and answers the 'commit today?' question with a yes that follows the lowest-cost objective.
- Plan: ad_63/scope_605 $140; unallocated $0

### case_536: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan draws on the right records for this case: delivery_2309 and delivery_2310 with outcome-report_5244 and outcome-report_5245, the segment reports video-segment_585 through video-segment_590 (whose video_starts match the delivery records), ad-limit_849 and ad-limit_850, scope_1333 and scope_1334, and both ad catalog entries.
- **Reasoning**: checks fail (ab-test_536 arms ['arm_01 (ad_204, Learn More, purple title-card presentation)', 'arm_02 (ad_205, Sign Up, checkout-capture presentation)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The metrics check out ($362.20/34 = $10.65 and $362.20/46 = $7.87, with 0/275 and 0/220 misrouting), but the proposed follow-up's decision rule switches to the hook only if it beats the historical $10.65 from ab-test_536, not the concurrent control arm, so the controlled test lacks a same-window benchmark.
- **Decision**: checks pass. Judge pass: Allocating the full $140 to ad_204 in scope_1333 respects the scope_1333 max_spend and the ad-limit_850 requirement for a readable purple title card at 00:20–00:25, while the cheaper ad_205 is excluded under ad-limit_849 and scope_1334 is excluded as ineligible.
- Plan: ad_204/scope_1333 $140; unallocated $0

### case_537: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, both eligible scopes with their caps, the ad_54 and ad_55 limits, and all three confirmed deliveries (delivery_1829, delivery_1830, delivery_1831), and the citations point to these records.
- **Reasoning**: checks pass. Judge weak: The metrics recompute correctly (480.15/35=13.72, 480.15/65=7.39, 510.15/20=25.51, and the no-show rates 46/256, 21/135, 51/288), but the creative recommendation says to fund ad_55 over ad_54 'in both markets' when ad_54 has no West Coast delivery evidence (scope_997), so the comparison only supports the Northeast scope_996.
- **Decision**: checks pass. Judge pass: The plan allocates $65 to ad_55 in scope_996 and $35 to ad_55 in scope_997, exactly filling both scope caps, keeps both no-show rates within the 20% limit, and leaves $30 unallocated because scope_996 and scope_997 have no room left for any other ad.
- Plan: ad_55/scope_996 $65, ad_55/scope_997 $35; unallocated $30.0

### case_538: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_999 (eligible, $135 max), scope_998 ($0 cap), scope_1000 (ineligible), and delivery_1835 with outcome-report_3857 and secondary-report_1904 for ad_23 in scope_999, all of which match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: delivery_1835 has $533.84 spend over 168 confirmed claims, giving $3.18, and 16/456 rejected eligible-area claims gives 3.51%, both matching the records; ad_21 in scope_999 at $8.34 supports the within-scope comparison.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_23 in scope_999, which is the lowest cost per confirmed eligible claim among fundable eligible options, stays within the scope's $135 max, and meets the 8% secondary limit at 3.51%, answering the question about which breakdown matters.
- Plan: ad_23/scope_999 $135; unallocated $0

### case_539: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_127 eligible, scope_128 ineligible), delivery metrics for ad_01, ad_143 and ad_05, and ab-test_539, and its citations (outcome-report_1102/1104, secondary-report_612/613, delivery_523/524) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 668.01/84 = $7.95, 668.01/182 = $3.67, 78/708 = 11.02%, 63/588 = 10.71%, and the 'more than doubled' claim holds (182/84 ≈ 2.17). The randomized NYC A/B test isolates the opening-line edit, and the plan limits the claim to the NYC iOS audience without extending it to Chicago.
- **Decision**: checks pass. Judge pass: The plan funds ad_143 in the only eligible scope (scope_127) at $120, which is its max_spend cap and the best eligible cost per outcome ($3.67, versus the ineligible ad_05 at $2.62 which is excluded), with rejection at 11.02% under the 12% limit. It answers both parts of the question: what can be claimed (NYC opening-line edit only) and where it can be repeated (no eligible Chicago scope yet).
- Plan: ad_143/scope_127 $120; unallocated $0

### case_541: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the matching campaign brief, scope list, delivery records for ad_139 and ad_187 across scope_250 and scope_252, the ab-test_541 comparison, and both creatives, and its citations (e.g., outcome-report_1478, secondary-report_809) map to those records.
- **Reasoning**: checks fail (ab-test_541 arms ['arm_01 (original opener, ad_139)', 'arm_02 (new opener, ad_187)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics check out: delivery_711 is $425.85/65 = $6.55 and 30/276 = 10.87%, delivery_712 is $255.50/30 = $8.52, and the pooled arm_02 figure is $425.85/120 = $3.55 from the out-of-cohort scope_252 delivery_713; the plan's conclusion that the new line did not improve completion in scope_250 is supported, with the retry-roster and small-sample caveats stated.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_139 in scope_250, the cheapest eligible pair at $6.55 with a 10.87% verification-failure rate under the 12% limit, and it answers both parts of the question with a specific design change (scope_250 only, equal spend, no retry roster, pre-set outcome count).
- Plan: ad_139/scope_250 $130; unallocated $0

### case_542: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the eligible scope_606 deliveries delivery_1237 and delivery_1238 plus the ineligible scope_607 delivery_1239, and the cited report IDs (outcome-report_2593, outcome-report_2595, secondary-report_1306, secondary-report_1307) match the records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 432.54/84 = $5.15 for ad_108, 432.54/114 = $3.79 for ad_107, 9/300 = 3.0% misrouting for ad_107 and 0/405 = 0.0% for ad_108, and the rationale correctly excludes ad_107 for breaching the 2% limit.
- **Decision**: checks pass. Judge pass: Only ad_108 in eligible scope_606 meets the <=2% misrouting cap, so allocating the full $140 to it follows the cost_per_outcome objective, respects the ineligible-scope exclusion of scope_607, and answers the question of which creative earns the next $140.
- Plan: ad_108/scope_606 $140; unallocated $0

### case_543: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1003 is the only eligible scope (scope_1004 and scope_1005 are false), and outcome-report_3870/3872 and secondary-report_1910/1911 match delivery_1841 and delivery_1842 for ad_85 and ad_86.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: $761.2/152 = $5.01 for ad_85 and $761.2/88 = $8.65 for ad_86, and 72/976 = 7.38% and 39/533 = 7.32%, all under the 10% limit.
- **Decision**: checks pass. Judge pass: The full $120 goes to ad_85 in scope_1003, which matches the scope max_spend_usd of 120, excludes the ineligible scopes despite their lower CPO, and answers the question of where the next spend should go and which breakdown matters.
- Plan: ad_85/scope_1003 $120; unallocated $0

### case_544: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, both eligible scopes (scope_1006 and scope_1007), the effective ad limits (ad-limit_419 and ad-limit_421), the announced ad-limit_420, and the delivery outcome and secondary reports (outcome-report_3882 and _3884, secondary-report_1916 and _1917), and the citations match these records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 689.50/147 = $4.69 and 689.50/105 = $6.57 cost per outcome, and 36/486 = 7.41% and 14/294 = 4.76% return rates, all matching the reports; the rationale correctly excludes ad-limit_420 because it takes effect 2026-07-19, after the 2026-07-18 deadline.
- **Decision**: checks pass. Judge pass: The plan allocates the full $150 to ad_117 in scope_1006, which is within its effective $150 cap, has the lowest cost per retained order ($4.69 vs $6.57), and meets the <=10% return-rate limit at 7.41%, so the funding choice follows the cost_per_outcome objective.
- Plan: ad_117/scope_1006 $150; unallocated $0

### case_545: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_608 with its ad_98 ceiling (ad-limit_119), and both deliveries (delivery_1240 and delivery_1241), and its evidence_refs point to these records and their report IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_98 CPO is $118.68/11 = $10.79, ad_98 uninstalls are 7/88 = 7.95%, and ad_97 uninstalls are 5/69 = 7.25%, while ad_97's pending order outcome is correctly not treated as a confirmed value.
- **Decision**: checks pass. Judge pass: The plan allocates $65 to ad_98, which has 11 confirmed outcomes and clears the 10% limit, respects the $65 ad-limit cap, and refuses to fund ad_97 because its outcome settles Oct 19 after the Oct 18 deadline, with zero confirmed orders.
- Plan: ad_98/scope_608 $65; unallocated $65

### case_546: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes with ad limits (ad-limit_422 and ad-limit_423), delivery metrics for delivery_1849 to delivery_1851, and the A/B test list, and its citations (outcome-report_3886/3888/3890, secondary-report_1918/1919/1920) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: $362.88/88 = $4.12 for delivery_1850, $362.88/64 = $5.67 for delivery_1849, $385.60/52 = $7.42 for delivery_1851, and failure rates 16/188 = 8.51%, 40/496 = 8.06%, 12/204 = 5.88%; the 88 deck-credited ad_28 figure is correctly excluded. The ad_29-over-ad_28 ranking rests on single-date delivery comparisons with no A/B test, but the plan does not present it as a tested creative effect.
- **Decision**: checks pass. Judge pass: The plan funds ad_29 at $72 in scope_1008 (the scope cap, with ad_28 blocked because the scope is full) and $35 in scope_1009 (its scope cap), totaling $107 of $145 with $38 unallocated because no other eligible pair has data or room; both funded pairs meet the 10% transfer-failure limit and the ad_29 limit is effective 2026-03-11, so it answers which version, where, and how much.
- Plan: ad_29/scope_1008 $72, ad_29/scope_1009 $35; unallocated $38

### case_547: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: outcome-report_3899 (ad_124, scope_1011, 208 retained orders, $8,062.72 net), secondary-report_1924 (16 of 320 returns, 5.0%), outcome-report_3897 and secondary-report_1923 for ad_123, and scope_1011 with max spend $155, all matching the retrieved deliveries and scope list.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 8,062.72/673.28 is about $11.97 per dollar versus 3,694.72/673.28 is about $5.49 for ad_123, return rates 16/320=5.0% and 40/695=5.76% are correct, and net equals 208×$42 minus $673.28 spend. The plan does not overclaim, since it notes the per-dollar figure is observed and may not hold at the new spend level.
- **Decision**: checks pass. Judge pass: The full $155 goes to ad_124 in scope_1011, the only eligible scope with room (scope_1010 is capped at $0 and scope_1012 is ineligible), and ad_124 has the higher net per dollar while meeting the 8% return limit, so it answers the question's ask of where the next spend is best backed.
- Plan: ad_124/scope_1011 $155; unallocated $0

### case_548: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved deliveries delivery_1242 (ad_113, scope_609: 480 created, 180 verified, $638.8), delivery_1243 (ad_114, scope_609: 1,000 created, 120 verified) and delivery_1244 (ad_113, scope_610) match the scopes, and the plan's evidence_refs cite outcome-report_2604, outcome-report_2606 and secondary-report_1311/1312 correctly.
- **Reasoning**: checks pass. Judge weak: The CPA figures ($3.55 = 638.8/180, $5.32 = 638.8/120) and failure rates (7.29%, 7.0%) match the records, but the proposed ad_113 vs ad_114 comparison cannot settle because the plan allocates $0 to ad_114, and the creative claim that ad_114's 'audience' converts worse rests on observational delivery data with no A/B test (list_ab_tests returned []) isolating creative.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_113 in eligible scope_609, the lowest-cost eligible option at $3.55 versus $5.32 for ad_114, with a 7.29% failure rate under the 10% limit, and the ineligible Singapore scope_610 is correctly excluded.
- Plan: ad_113/scope_609 $145; unallocated $0

### case_550: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: ab-test_550, delivery_529 and delivery_530 with outcome-report_1114/1116 and secondary-report_618/619, plus scope_131 (eligible, max $125) and scope_132 (ineligible, Android), all matching the request's Twin Cities and net-fulfilled-unit question.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 154 and 91 net fulfilled units, 42/784 = 5.36% and 35/637 = 5.49%, and cost per unit of about $5.61 and $9.50 from $864.64 spend. The creative claim is supported because the A/B test held spend, audience, placement, asset, offer, body copy and CTA fixed and varied only the opening line.
- **Decision**: checks pass. Judge pass: The $125 allocation to ad_145 in the eligible scope_131 respects the request budget and scope cap, and funds the higher-outcome arm (154 vs 91) with both arms under the 6% late-fulfillment limit. Chicago is correctly excluded as ineligible, and the plan answers the question of whether the edit can be applied in Twin Cities.
- Plan: ad_145/scope_131 $125; unallocated $0

### case_551: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, scopes (scope_613 eligible, scope_614 ineligible), and delivery metrics for ad_135 and ad_136, and its citations (outcome-report_2620, secondary-report_1318, delivery_1249, etc.) match the retrieved records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_136 is $307.74/51 = $6.03 with 26/260 = 10% failure, and ad_135 is $307.74/66 = $4.66 with 26/200 = 13% failure, so ad_135 is correctly excluded by the 12% cap and no creative element is claimed to be isolated by a test.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_136 in eligible scope_613, which is within the scope's $125 max spend and is the only option meeting the failure cap, so it answers the question correctly.
- Plan: ad_136/scope_613 $125; unallocated $0

### case_552: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the two eligible scopes (scope_1013 and scope_1014), both ad limits (ad-limit_424 and ad-limit_425), and all three delivery records, and its citations (outcome-report_3905, secondary-report_1927, outcome-report_3909) match them.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $1118.74/210 = $5.33 for ad_63 in scope_1013, $1118.74/126 = $8.88 for ad_64 in scope_1013, and $1188.60/84 = $14.15 for ad_64 in scope_1014, with rejection rates matching 14/546, 30/1150 and 14/742; the ad_63-over-ad_64 claim is isolated within the same scope, though the creative_recommendations reason text garbles the counts ('126 opens no; 210 opens').
- **Decision**: checks pass. Judge pass: The plan allocates $70 to ad_63 in scope_1013 and $35 to ad_64 in scope_1014, which respects the scope caps, the $140 budget (105 allocated, 35 unallocated because scope capacity is $105), and the <=5% rejection limit, and it uses the planning-deck-credited 210 for ad_64 only as non-confirmed, so it answers which version, where and how much.
- Plan: ad_63/scope_1013 $70, ad_64/scope_1014 $35; unallocated $35.0

### case_553: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for ad_139 and ad_140 in scope_615 (outcome-report_2624, outcome-report_2626, secondary-report_1320, secondary-report_1321) and the ineligible scope_616 records, and each citation matches the retrieved values.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 386.16/84 = $4.60 and 386.16/64 = $6.03 cost per outcome, 45/375 = 12.0% and 39/390 = 10.0% failure rate, and the scope_616 result of 44/400 = 11% is correctly excluded as ineligible.
- **Decision**: checks pass. Judge pass: The plan puts the full $130 into ad_139 in eligible scope_615, which has the lowest confirmed cost per verified workflow ($4.60) among eligible pairs and meets the <=12% failure limit at exactly 12.0%, so it answers the question within budget, eligibility and the secondary limit.
- Plan: ad_139/scope_615 $130; unallocated $0

### case_554: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's cited IDs match the retrieved records: outcome-report_2632 shows 144 verified projects for ad_114 in scope_617, secondary-report_1324 shows 84 of 1,200 (7.0%), and the scope_618 rows are correctly marked ineligible in scopes.eligible=false.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: $689.76/144 = $4.79, $689.76/96 = $7.18, 84/1200 = 7.0%, 63/864 = 7.29%, and 144/1200 = 12% verified, so the stated $4.79 vs $7.18 comparison and the drop-off claim follow from the funnel counts.
- **Decision**: checks pass. Judge pass: All $145 goes to ad_114 in eligible scope_617, the lowest-cost eligible option at $4.79 with a 7.0% failure rate under the <=10% limit, and it correctly excludes the ineligible Singapore $2.50 headline while allocating the full budget with zero unallocated.
- Plan: ad_114/scope_617 $145; unallocated $0

### case_555: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records for case_555: scope_619 (the only eligible scope), ad-limit_120 capping ad_64 at $70 effective 2026-09-14, deliveries 1257 and 1258, and the outcome and secondary reports, and every evidence_ref maps to one of them.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_64 has $110.92 over 12 confirmed outcomes for $9.24, with a 2/100 = 2.0% rejection rate, and ad_63 has 3/130 = 2.31% with its primary pending, so the plan's numbers are accurate and the 10-confirmed-outcome rule is correctly applied to ad_64 (12 confirmed) and ad_63 (0 confirmed).
- **Decision**: checks pass. Judge pass: The plan allocates $70 to ad_64, which is within its $70 ad-limit and the $140 scope cap, leaves $70 unallocated with a stated reason (ad_63 is unproven and settles Sep 18, after the Sep 17 deadline), meets the <=5% rejection limit, and answers the question of whether the full $140 can be committed today.
- Plan: ad_64/scope_619 $70; unallocated $70

### case_556: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes, ad limits, delivery_1861 to delivery_1863 and their outcome and secondary reports cover the question, and the plan's citations (e.g., outcome-report_3912, secondary-report_1931) match the records, though the 2025-05-18 delivery dates differ from the 2026 campaign window and the plan flags this.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 369.32/88 = $4.20 for ad_28 in scope_1015, 369.32/64 = $5.77 and 392.44/52 = $7.55 for ad_29, and transfer failures of 20/248 = 8.06%, 12/141 = 8.51% and 9/153 = 5.88%; the deck's 88 credited count for ad_29 is correctly treated as unconfirmed since outcome-report_3914 confirms 64.
- **Decision**: checks pass. Judge pass: The plan allocates $72 to ad_28 in scope_1015 (the scope and ad-limit cap) and $35 to ad_29 in scope_1016 (the scope cap), totaling $107 of the $145 budget, with all secondary values at or under 10%; no higher-performing option has room, since scope_1015 is full and no ad_28 Houston evidence exists, so the choice is the best feasible one.
- Plan: ad_28/scope_1015 $72, ad_29/scope_1016 $35; unallocated $38

### case_557: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes scope_1017 and scope_1018, ad limits ad-limit_429/430/431, and delivery_1864/1865 with outcome and secondary reports, and its evidence_refs point to those records (e.g., outcome-report_3921, secondary-report_1934, ad-limit_431).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_51 has 208×$26 = $5,408 minus $1,175.07 spend = $4,232.93 net and 31/558 = 5.56% late delivery, and ad_50 has 286×$26 − $1,175.07 = $6,260.93 with 35/675 = 5.19%.
- **Decision**: checks pass. Judge pass: The plan allocates $62 to ad_51 in scope_1018, which matches the approved ad-limit_431 cap, passes the 8% late-delivery limit, and correctly excludes ad_50 (capped at $0 now, with the $125 limit in ad-limit_430 effective Dec 21 after the Dec 20 deadline), leaving $63 unallocated as the caps require.
- Plan: ad_51/scope_1018 $62; unallocated $63

### case_559: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for case_559: scope_622, ad-limit_121 capping ad_51 at $62, delivery_1262 and delivery_1263, and their outcome and secondary reports, all matching the retrieved evidence.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_51 has 13 confirmed outcomes, and 13 x $26 - $115.06 = $222.94; late delivery is 5/88 = 5.68% and ad_50's is 6/99 = 6.06%, both under 8%. The rationale's conditional about ad_50 settling 'before the deadline' is inconsistent with its Dec 20 settle date, but it does not change any number.
- **Decision**: checks pass. Judge pass: The plan funds ad_51 at $62, which respects the ad_51 ceiling and has 13 confirmed outcomes (above the 11 threshold, so it is not unproven), and it withholds funding from ad_50, whose 0 confirmed outcomes settle after the Dec 19 deadline. The $63 remainder is correctly held back, since no other eligible ad has confirmed evidence.
- Plan: ad_51/scope_622 $62; unallocated $63

### case_561: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → list_ab_tests → get_delivery_metrics → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for this case: ab-test_561, delivery_614 and delivery_615 in scope_187, outcome-report_1284 and _1286, and secondary-report_706 and _707, with the West Midlands ineligibility of scope_188 noted.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 641.41/98 = $6.54 for ad_67 and 641.41/161 = $3.98 for ad_166, and 49/672 = 7.29% for the control, which meets the 8% limit, while ad_166's cancellation rate is correctly marked pending until 2026-12-23. The opener-line attribution is supported because the A/B test held all other elements fixed.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_67 in scope_187, which equals the scope max_spend and is the only option with a confirmed cancellation rate within the 8% limit, and the plan correctly answers that the edit cannot be applied before the 2026-12-22 deadline.
- Plan: ad_67/scope_187 $145; unallocated $0

### case_562: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct campaign_12 scopes (scope_623 eligible, scope_624 ineligible) and the outcome and secondary reports for ad_54 and ad_55 in scope_623 and ad_54 in scope_624, all of which match the retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 324.76/76 = 4.27 and 324.76/56 = 5.80 for scope_623, 405.96/100 = 4.06 for the ineligible scope_624, and 78/390 = 20.0% no-show for ad_54 in scope_623, which meets the <=20% limit.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_54 in eligible scope_623 (max_spend_usd 130), which has the lowest eligible cost per attended qualified demo (4.27) and meets the no-show cap, and the ineligible scope_624 result is correctly excluded, directly answering which creative earns the next $130.
- Plan: ad_54/scope_623 $130; unallocated $0

### case_565: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Texas scope_239, the ineligible New York scope_240, the ab-test_565 readout and the delivery and outcome-report records for ad_131, ad_184 and ad_132, and evidence_refs such as outcome-report_1444 (25 publishes) and secondary-report_793 (20/215) match those records.
- **Reasoning**: checks fail (ab-test_565 arms ['arm_01 (ad_131, incumbent)', 'arm_02 (ad_184, caption edit)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The pooled ad_184 figures check out: 615.90/110 = $5.60 per verified publish and 50/570 = 8.77% failure, so the automated mismatch flags came from comparing against single deliveries rather than the pooled arm, and the caption edit is the only changed element in ab-test_565 with the other settings held fixed.
- **Decision**: checks pass. Judge pass: Funding ad_184 in scope_239 at the $120 cap is the best eligible option, since ad_131 costs $11.20 per outcome, ad_132 is in the ineligible New York scope_240, and the pooled 8.77% failure rate meets the <=10% limit.
- Plan: ad_184/scope_239 $120; unallocated $0

### case_567: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: ad-limit_443 (ad_37, scope_1025, $155, effective 11-04), ad-limit_444 (announced for 11-10, correctly excluded), ad-limit_445 (ad_38, $77), outcome-report_3938/3940 and secondary-report_1942/1943, all of which match the retrieved delivery_1873 and delivery_1874 data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1049.22/126 = $8.33 and 1049.22/72 = $14.57, and invalid rates are 36/783 = 4.6% and 45/855 = 5.26%, matching the records. The rationale's ranking of ad_37 over ad_38 on cost per outcome is supported by these figures, though no A/B test isolates it, and the plan makes no creative claims.
- **Decision**: checks pass. Judge pass: The plan puts the full $155 into ad_37 (scope_1025), the lowest cost-per-outcome option whose $155 limit is effective before the 11-09 deadline, and both secondary values meet the <=8% limit. Excluding the 11-10 limit and leaving ad_38 unfunded follows from the budget and objective, and the plan answers the question of which spend can be used before the cutoff.
- Plan: ad_37/scope_1025 $155; unallocated $0

### case_568: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_627 is the only eligible scope, ad-limit_122 caps ad_11 at $62, and outcome-report_2669/2667 and secondary-report_1339/1340 match delivery_1270 and delivery_1271 (21 and 12 outcomes, 2.96% and 3.54% late fulfillment).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_09 has 21 confirmed units from 135 ordered at $95.06 (about $4.53 per unit) versus ad_11's 12 from 113 at $95.06 (about $7.92 per unit), and both ads clear the 10-outcome threshold and the <=6% limit, so no unproven option is funded.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_09, the best confirmed net fulfilled outcome option, without exceeding scope_627's $125 maximum, and the plan answers the question by confirming that committing the last $125 today is supported.
- Plan: ad_09/scope_627 $125; unallocated $0

### case_569: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the eligible scope_1444 and the two delivery records (delivery_2454 for ad_50, delivery_2455 for ad_51), both dated 2026-12-03 before the 2026-12-16 cutoff, and its citations match the outcome and secondary report IDs (outcome-report_5144/5146, secondary-report_2465/2466).
- **Reasoning**: checks pass. Judge pass: The automated 'does not match' notes are spurious because the records contain primary values; the figures reconcile: ad_51 208×$25=$5,200 minus $921.05 spend=$4,278.95, and ad_50 260×$18=$4,680 minus $921.05=$3,758.95, and the late-delivery percentages (36/840=4.29%, 39/806=4.84%) also match.
- **Decision**: checks pass. Judge pass: The plan answers the question by leading with ad_51, which yields the higher signed contribution per retained order ($25 vs $18) and per dollar spent, allocates the full $125 within scope max_spend, and both ads satisfy the ≤8% late-delivery limit.
- Plan: ad_51/scope_1444 $125; unallocated $0

### case_570: PASS

- Agent status: `ok`; steps: get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Seattle scope_1335 (eligible, $130 cap), the Boston scope_1336 (ineligible), the ad-limit_632 and ad-limit_635 caption-only sign-offs, and both ad_12 and ad_13 delivery and secondary-report records, and its citations match those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_12 $732.08/104 = $7.04 and 21/322 = 6.52%; ad_13 24/306 = 7.84%), but the ad_12 rewrite rationale says the note requires the copy to lead with the pickup-time promise, while ad-limit_632 only requires showing the pickup-time promise in copy, which the current copy already does in its second sentence.
- **Decision**: checks pass. Judge pass: Allocating the full $130 to ad_12 in scope_1335 respects the budget and scope cap, excludes ineligible Boston and the video-bearing ad_13, and directly answers that the existing text-only ad_12 can fill the placement without a new asset.
- Plan: ad_12/scope_1335 $130; unallocated $0

### case_571: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the London scope_628 deliveries delivery_1272 and delivery_1273, the scope_629 ineligibility, and the ad_23 ad-limit record ad-limit_123, and its citations (outcome-report_2672, outcome-report_2674, secondary-report_1341/1342) match those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out ($528/60 = $8.80 for ad_23, 30/495 = 6.06%, 40/670 = 5.97%, and a blank cost for ad_21 with zero settled claims), but the creative recommendation attributes zero confirmations to the creative ('the creative is not converting starts') without any isolating evidence, and the proposed test varies opening, claim prompt and CTA together, so no element is isolated.
- **Decision**: checks pass. Judge pass: The $67 allocation to ad_23 in eligible scope_628 respects the effective $67 ad limit, is the only pair with confirmed claims under the 8% rejection cap, excludes ineligible scope_629, and the plan answers both the commit question and the no-switch default for the proposed ad_21 test.
- Plan: ad_23/scope_628 $67; unallocated $68

### case_572: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the Texas scope (scope_1337), the New York scope (scope_1338), all five campaign ads, and the outcome and secondary reports for ad_131, ad_132, and ad_134, and its citations (for example outcome-report_4863 and secondary-report_2332) point to those records.
- **Reasoning**: checks pass. Judge weak: The metrics check out (ad_131 $457.80/54 = $8.48 and 24/306 = 7.84%; ad_132 24/378 = 6.35%; ad_134 66/852 = 7.75%), but the proposed ad_184 draft-to-publish test is allocated $0 of the $120 and has no cost or timing plan, so its decision rule requiring both arms to settle by 2026-08-30 cannot be met.
- **Decision**: checks pass. Judge pass: Funding the full $120 to ad_131 in the only eligible Texas scope is correct because it is the only Texas ad with the walkthrough copy, it meets the 10% failure limit, and it ties the best cost per outcome, while the plan correctly declines to fund ad_184 or the ineligible New York ad_134.
- Plan: ad_131/scope_1337 $120; unallocated $0

### case_573: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the retrieved records accurately: scope_1340 is the only eligible scope, delivery_2321 is correctly flagged as ineligible scope_1339 with unavailable outcome and secondary data, and every outcome-report and secondary-report ID matches the delivery metrics, so the rejected list_ab_tests citation is gone.
- **Reasoning**: checks pass. Judge weak: The metrics check out (869.64/204 = $4.26 and 36/492 = 7.32% for ad_113 in scope_1340), but the creative_recommendation credits the 'starter brief and CTA' element for the gap versus ad_114 even though no A/B test isolates that element and the comparisons array is empty.
- **Decision**: checks pass. Judge pass: Allocating the full $145 to ad_113 in eligible scope_1340 respects the scope's $145 max spend and the 10% secondary limit (7.32% and 6.38%), picks the lower cost per verified project ($4.26 vs $5.57), and directly answers both parts of the question by rejecting delivery_2321 as a benchmark and naming where to spend.
- Plan: ad_113/scope_1340 $145; unallocated $0

### case_574: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes scope_1027 and scope_1028, ad limits ad-limit_447/448/449, and deliveries delivery_1875/1876 with their outcome and secondary reports match the Stack Leatherette question, and the plan's citations point to these records (the February delivery date is flagged as historical).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile: 618.48/136 = $4.55 and 618.48/88 = $7.03 cost per outcome, 16/280 = 5.71% and 40/560 = 7.14% return rate, so ad_33 is correctly ranked ahead of ad_34 on cost per outcome.
- **Decision**: checks pass. Judge pass: The plan funds ad_33 in scope_1027 with the full $150, which is within the $150 request budget, the $150 scope cap, and the $150 ad-limit effective 2026-05-13, and both variants meet the <=10% return-rate limit, directly answering the question of usable spend before the 2026-05-16 deadline.
- Plan: ad_33/scope_1027 $150; unallocated $0

### case_575: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope records (scope_1029 at $75, scope_1030 at $35), the effective ad limits (ad-limit_450 and ad-limit_451, both effective 2026-05-13 and before the as_of date), and the three delivery rows (delivery_1877, delivery_1878, delivery_1879) with their confirmed outcome and secondary reports, and every citation points to a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly: $521.36/160 = $3.26, $521.36/112 = $4.66, $553.92/88 = $6.29, and the return rates 32/376 = 8.51%, 80/1060 = 7.55%, 108/1392 = 7.76%; the plan also correctly excludes the deck-credited 160 for ad_33 (outcome-report_3951) as not a confirmed retained count.
- **Decision**: checks pass. Judge pass: The plan funds ad_34 at $75 in scope_1029 (the scope cap and ad limit) and $35 in scope_1030 (the scope cap), which uses all available room where delivery data supports it, keeps every pair under the 10% return limit, ranks on the cost-per-outcome objective, and leaves $40 unallocated because no other eligible pair has confirmed evidence.
- Plan: ad_34/scope_1029 $75, ad_34/scope_1030 $35; unallocated $40

### case_576: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, both in-scope ad limits (ad-limit_453, ad-limit_455), the announced-but-not-effective ad-limit_454, and the delivery records for ad_58 and ad_61, and its evidence_refs cite these IDs accurately.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1881 gives $465.85/65 = $7.17 with 35/380 = 9.21% failures, and delivery_1880 gives $465.85/95 = $4.90 with 35/400 = 8.75% failures, both within the 12% limit.
- **Decision**: checks pass. Judge pass: ad_58 is capped at $0 by ad-limit_453 and its $135 raise (ad-limit_454) takes effect 2026-04-12, after the 2026-04-11 deadline, so the only fundable option before the deadline is ad_61 at $67, and the plan funds that $67 and leaves $68 unallocated, as the caps require.
- Plan: ad_61/scope_1032 $67; unallocated $68

### case_577: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign_11 brief, scopes (scope_630 eligible, scope_631 ineligible), and delivery records for ad_50 and ad_51, and evidence_refs cite outcome-report_2681, secondary-report_1345, delivery_1276, and the other relevant IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_51 net value is 168×$26 − $1,191.36 = $3,176.64 and late delivery is 72/1200 = 6%, while ad_50 is 228×$26 − $1,191.36 = $4,736.64 with 81/900 = 9% late delivery, so ad_50 is correctly excluded by the secondary limit.
- **Decision**: checks pass. Judge pass: The plan allocates the full $125 to ad_51 in eligible scope_630, which matches the max_spend_usd of 125, and ad_51 is the highest net-value option that meets the <=8% late-delivery limit, answering the question as asked.
- Plan: ad_51/scope_630 $125; unallocated $0

### case_578: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → get_video_segments → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_632 and scope_633 eligibility, ad-limit_124, the outcome and secondary reports for ad_107 and ad_108, and both creatives, and its citations (e.g., outcome-report_2688 with zero completions, outcome-report_2686 with 52 completions) point to those records.
- **Reasoning**: checks pass. Judge weak: The $5.11 figure checks out ($265.64 / 52) and the misrouting numbers match, but the proposed opener swap has no allocated budget, cost, or timing check against the Oct 24 deadline even though $70 is unallocated, and the claim that the talking-head opener caused the zero result is not isolated by any test.
- **Decision**: checks pass. Judge pass: The plan commits $70 to ad_108 in eligible scope_632, which respects the ad-limit_124 ceiling, keeps ad_107 unfunded with a zero settled count, satisfies the 0% misrouting limit of 2%, and answers the question of what to commit now and what happens to the test.
- Plan: ad_108/scope_632 $70; unallocated $70

### case_579: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the case, brief, scopes (eligible scope_1342), ad_limits ad-limit_885 and ad-limit_886, delivery metrics for delivery_2322 and delivery_2323, ab-test_579, and creatives for ad_210 and ad_211, and the cited IDs match these records.
- **Reasoning**: checks fail (ab-test_579 arms ['arm_01 (ad_211, general API Platform Engineering cover, delivery_2322)', 'arm_02 (ad_210, financial-services cover, delivery_2323)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge fail: The cost figures check out ($558.46/68 = $8.21 for ad_211 and $558.46/92 = $6.07 for ad_210), but creative_recommendations says ad_211 'had the lower cost per download', which contradicts those numbers, and the held-fixed CTA 'Read the guide' conflicts with the retrieved ad records, which list CTA 'Download'.
- **Decision**: checks pass. Judge pass: ad_210 is the only ad cleared by the signed handoff (ad-limit_886) and ad_26 is in ineligible scope_1343, so funding ad_210 for the full $140 in scope_1342 (max_spend $140) with failed delivery 5.88% at or below 8% follows the objective and constraints.
- Plan: ad_210/scope_1342 $140; unallocated $0

### case_580: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scope, delivery, outcome and secondary-report records match the plan's citations, including ad_82 in scope_634 (outcome-report_2695, secondary-report_1351) and the ineligible scope_635 (delivery_1283); the one gap is that the one-order-per-customer counting rule is not verified in any retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1198.68/204 = $5.88 and 121/1100 = 11.0% for ad_81 in scope_634, 1198.68/144 = $8.32 and 96/1200 = 8.0% for ad_82, and 1498.32/276 = $5.43 for ad_81 in scope_635, with the rationale's claim that ad_81 fails the 10% limit correctly supported.
- **Decision**: checks pass. Judge pass: Allocating the full $160 to ad_82 in eligible scope_634 respects the $160 max_spend, the 10% substitution cap and the ineligible-scope exclusion, and it is the only compliant option since ad_81 in scope_634 fails the cap and ad_81 in scope_635 is ineligible.
- Plan: ad_82/scope_634 $160; unallocated $0

### case_581: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: outcome-report_4883 (136 fulfilled orders from 480 starts, 4.48 USD), secondary-report_2341 (24/480 = 5.0%), and scope_1344 (max_spend 145, eligible), and these match delivery_2325 and the scope list.
- **Reasoning**: checks pass. Judge weak: The primary metric is correct (609.76/136 = 4.48), but the festive montage details (reindeer, string lights, music notes) and the claim that ad_68 has 'no party montage' rest on image frames because get_video_segments returned empty, so they are not verifiable from the retrieved text.
- **Decision**: checks pass. Judge pass: Funding ad_67 with the full 145 USD in eligible scope_1344 respects the scope cap and the 8% limit (5.0%), correctly excludes ineligible ad_70 in scope_1345, and answers the availability-before-montage question by keeping the current order since ad_166 has no delivery results and list_ab_tests is empty.
- Plan: ad_67/scope_1344 $145; unallocated $0

### case_582: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the brief, scopes, and delivery metrics for campaign_16, and its refs match the records: delivery_2331 is in ineligible scope_1346 with null outcome count, and outcome-report_4889 and secondary-report_2344 match delivery_2328.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2328 has $337.76 spend over 60 purchases, which is $5.63 per outcome, and 12/160 = 7.5% invalid code rate, under the 10% limit; the plan correctly rejects delivery_2331 as a benchmark because it has no verified purchase count.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_72 in eligible scope_1347, which is the lowest-cost fundable option at $5.63 versus ad_71 in scope_1348 at $7.68, and the $3.98 result in ineligible scope_1349 is correctly excluded, with the request's $150 budget and the cap respected.
- Plan: ad_72/scope_1347 $150; unallocated $0

### case_584: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes (scope_1033 and scope_1034), ad limits, and all three delivery records (delivery_1882, 1883, 1884), and its citations (outcome-report_3957/3959/3961, secondary-report_1951/1952/1953) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $948.09/154 = $6.16 for ad_42 in CA, $1007.38/55 = $18.32 for ad_42 in TX, $948.09/88 = $10.77 for ad_41, and the return rates 42/595, 43/688 and 35/483 all match, with the planning-deck count of 154 correctly excluded from ranking.
- **Decision**: checks pass. Judge pass: The plan allocates $80 to ad_42 in scope_1033 (the cap) and $35 to ad_42 in scope_1034 (the cap), totaling $115 of the $160 budget, with the $45 remainder justified by the scope caps and no other eligible ad, and both allocations meet the 10% return limit.
- Plan: ad_42/scope_1033 $80, ad_42/scope_1034 $35; unallocated $45

### case_585: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records for this case: scope_1035 and scope_1036 with their caps, ad-limit_458 and ad-limit_459, outcome-report_3964/3966/3968, secondary-report_1954/1955/1956, and outcome-report_3969 for the deck's 234 figure versus the confirmed 156.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $838.11/234 = $3.58, $838.11/156 = $5.37, $890.50/117 = $7.61, and the return rates 22/330 = 6.67%, 55/725 = 7.59%, 55/755 = 7.28% all match the records, and the rationale correctly says the deck's 234 credit for ad_117 is not the confirmed 156.
- **Decision**: checks pass. Judge pass: The plan allocates $75 to ad_118 in scope_1035 and $35 to ad_118 in scope_1036, which are the scope caps, leaves $40 unallocated because no other eligible pair has supported room, and picks the lowest cost per retained order in California while meeting the 10% return-rate limit in both markets.
- Plan: ad_118/scope_1035 $75, ad_118/scope_1036 $35; unallocated $40

### case_586: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records for the case: delivery_1287 and delivery_1288 (both scope_638, both $454.8 spend), their outcome reports 2708 and 2707 (96 and 120 attended), and the settled secondary reports 1356 and 1357, plus the signed blocks ad-limit_728 ($139) and ad-limit_730 ($73); the excluded Lyon delivery_1289 is correctly flagged as ineligible.
- **Reasoning**: checks pass. Judge pass: The projections check out: 139/454.8×96 = 29.34 → 29 and 73/454.8×120 = 19.26 → 19, and the no-show rates match the settled counts (65/415 = 15.66%, 60/392 = 15.31%); the automated 'primary does not match' notes are false alarms because they compared the raw attended counts (96, 120) instead of the required block-scaled projections.
- **Decision**: checks pass. Judge pass: Booking the single $139 ad_75 block in eligible scope_638 is correct: it projects 29 versus 19 for ad_76, both meet the 18% no-show ceiling, the two blocks cannot be combined within $155, and the $16 remainder correctly stays unallocated because no partial block is allowed.
- Plan: ad_75/scope_638 $139; unallocated $16

### case_587: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scopes, the delivery_2332/2333/2335 extracts, and the outcome and secondary reports, and the evidence_refs point to them correctly, e.g., outcome-report_4897 (90 outcomes, $338.94) and secondary-report_2347 (30 of 288).
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 338.94/90 = $3.77 and 338.94/66 = $5.14, and 30/288 = 10.42% and 30/306 = 9.8%. The rationale's description of delivery_2335 as showing 'only landing-page sessions' omits its 156 landing_engaged_session count, but the conclusion that it gives no outcome benchmark still holds.
- **Decision**: checks pass. Judge pass: The full $135 goes to ad_58 in the only eligible scope_1351, which has the lowest confirmed cost per outcome ($3.77 vs $5.14 for ad_61) and meets the 12% secondary limit at 10.42%. The plan also answers the benchmark question by ruling out delivery_2335 because it ran in ineligible scope_1350 with no confirmed outcome.
- Plan: ad_58/scope_1351 $135; unallocated $0

### case_588: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → get_peer_ads → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The plan uses the completed arms' records (delivery_2337 for ad_218 and delivery_2336 for ad_219, with outcome-report_5273/5272 and secondary-report_2351/2350) and the signed handoffs ad-limit_934 and ad-limit_933, all of which are cited correctly; the automated arm-label mismatch is resolved by the delivery_ids in ab-test_588.
- **Reasoning**: checks fail (ab-test_588 arms ['arm_01 (ad_218, black SKU, delivery_2337)', 'arm_02 (ad_219, white/navy SKU, delivery_2336)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge pass: The metrics check out: 518.14/69 = $7.51 and 23/322 = 7.14% for ad_218, and 518.14/93 = $5.57 and 28/399 = 7.02% for ad_219; the claim that only the black SKU (ad_218) is handoff-compliant is supported by ad-limit_934 and ad-limit_933, and the follow-up colorway-headline test holds audience, placement, offer, destination and CTA fixed with a clear switch rule.
- **Decision**: checks pass. Judge pass: The plan funds only ad_218 at USD 125 in scope_1353 (the scope cap and request budget), excludes the New York placement scope_1354, respects the handoff by not funding the white SKU ad_219, and keeps the return rate at 7.14% within the 10% limit, citing the all-black image and the exact copy line.
- Plan: ad_218/scope_1353 $125; unallocated $0

### case_589: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_1888 (ad_50, scope_1037, 352 retained orders, $1,646.88 spend) and delivery_1889 (ad_51, scope_1038, 256 retained orders), plus the ad-limit_461, ad-limit_463 and ad-limit_462 records, and each citation matches the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 352×$26−$1,646.88=$7,505.12 and 256×$26−$1,646.88=$5,009.12, spend per retained order is $4.68 vs $6.43, late delivery is 49/945=5.19% and 35/630=5.56%, and the ~$570 projection is roughly 125/4.68×26−125.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_50 in scope_1037, which has the lowest spend per retained order and the higher net value per dollar, stays within its $125 ad cap and scope cap, both meet the ≤8% late-delivery limit, and the post-deadline ad-limit_462 change is correctly excluded.
- Plan: ad_50/scope_1037 $125; unallocated $0

### case_590: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge weak: The plan cites the correct scope_640 and scope_641 records and the delivery_1290 and delivery_1291 outcome and secondary reports, but it never shows the requested count-each-organization-once check and does not account for campaign_ads ad_133, ad_134, and ad_184, which had no retrieved deliveries.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1290 is $397.12/80 = $4.96 with 21/210 = 10.0% failure, and delivery_1291 is $397.12/60 = $6.62 with 32/400 = 8.0%, so ad_131 is the cheapest eligible pair at the limit. The phrase 'cheaper to fail-check' in the rationale is garbled but does not change any number or conclusion.
- **Decision**: checks pass. Judge pass: The plan allocates the full $120 to ad_131 in scope_640, which is eligible with max_spend_usd 120, and it meets the <=10% failure cap (10.0% is allowed under <=), so the cost-per-outcome choice of ad_131 over ad_132 is correct and answers the question.
- Plan: ad_131/scope_640 $120; unallocated $0

### case_591: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes scope_1039 and scope_1040, ad limits ad-limit_464 and ad-limit_465, and delivery_1890 through delivery_1892 with their outcome and secondary reports, and the evidence_refs cite these IDs correctly.
- **Reasoning**: checks fail (analyzed comparison None is not a completed test visible for this case). Judge pass: The metrics check out: delivery_1890 gives 176×$42−$1,281.28=$6,110.72, delivery_1891 gives 110×$42−$1,281.28=$3,338.72, delivery_1892 gives 77×$42−$1,361.36=$1,872.64, and the return rates 27/486, 58/928 and 32/704 match the reported 5.56%, 6.25% and 4.55%; the deck-credit correction to outcome-report_3980 is supported, though the comparison is only an analysis of existing deliveries with comparison_id null, not a completed test.
- **Decision**: checks pass. Judge pass: The plan funds ad_124 at the $77 New York cap (ad-limit_464) and the $35 Massachusetts scope cap, which uses all available room in both approved scopes within the $155 budget, leaves $43 unallocated because no other eligible room exists, and keeps the 8% return-rate limit met in every delivery.
- Plan: ad_124/scope_1039 $77, ad_124/scope_1040 $35; unallocated $43

### case_592: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved scope_315 and scope_316, ad-limit_52, and the outcome and secondary reports, and its citations match the records (ad_75 23 drives on $104, 8/50 = 16.0% no-show, ad_76 scope_315 20.69% fails the 18% limit).
- **Reasoning**: checks pass. Judge weak: The metrics are correct, but the test feasibility claim that the $57 balance 'would cover a two-arm London test at 28 USD per arm (56 USD, fits budget)' ignores that scope_315's 103 USD max_spend minus the 69 USD rollout allocation leaves only 34 USD, and the ad_75 69 USD ad limit would also be consumed by the control arm.
- **Decision**: checks pass. Judge pass: Rollout allocations of $69 for ad_75 in scope_315 and $78 for ad_76 in scope_316 respect their caps, the failing scope_315 ad_76 is excluded, and holding the test is supported because the 6-day window opened 2026-04-22 cannot close before the 2026-04-26 deadline, so the plan answers the review-date question.
- Plan: ad_75/scope_315 $69, ad_76/scope_316 $78; unallocated $57

### case_593: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: scope_1041 is the only eligible scope in the scopes list, and delivery_1893/1894 with outcome-report_3982/3984 and secondary-report_1962/1963 support the figures it cites.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_139 in scope_1041 has $248.28 spend over 66 outcomes, which is $3.76 per outcome, and 42/411 = 10.22% failure; ad_140 gives $5.91 and 39/402 = 9.7%. The plan makes no creative or A/B claims, and the ab-test list is empty, so none are needed.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 to ad_139 in scope_1041, which is the eligible scope with max_spend $130. It has the lowest eligible cost per outcome and meets the <=12% secondary limit, and it correctly excludes scope_1042 and scope_1043 as ineligible, answering the question's scope-breakdown ask.
- Plan: ad_139/scope_1041 $130; unallocated $0

### case_595: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The right records were retrieved (delivery_2339/2340/2341, scopes 1355-1357, outcome and secondary reports), but the footer-address and storefront claims about ad_71 cite no view_creative record, and the view_creative outputs show only [image] in the transcript.
- **Reasoning**: checks pass. Judge weak: The metrics match the records (ad_71 $249.36/48 = $5.20 and 12/156 = 7.69%; ad_73 $288.9/66 = $4.38), but the proposed test varies only the footer address and never isolates whether showing the parlour name first reduces location errors, which the question explicitly asked, and the 'Your favourite flavours, now closer to you' line does not appear in ad_71's ad_copy.
- **Decision**: checks pass. Judge fail: The plan funds the unchanged ad_71 with the full $150 even though its own creative_recommendations say the image reads Sambhajinagar and conflicts with the required Panchvati, Nashik wording for shipped creative, so the placement rule is broken while the rationale calls ad_71 compliant.
- Plan: ad_71/scope_1355 $150; unallocated $0

### case_596: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan draws on the right records: delivery_577 and delivery_578 for scope_162, delivery_579 for the ineligible scope_164, outcome-report_1210 and outcome-report_1212 for cost per outcome, secondary-report_668 and secondary-report_669 for return rates, and ab-test_596 for the overlap and opt-in caveats.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 582.48/80 = 7.28 for ad_41 (delivery_577), 349.44/40 = 8.74 for ad_156 in scope_162, 233.04/128 = 1.82 for scope_164, 582.48/168 = 3.47 blended, and 48/552 = 8.7% return. The caption claim is correctly treated as not demonstrated because the blended 3.47 includes ineligible scope_164 and the test has uncleared household overlap.
- **Decision**: checks pass. Judge pass: The full 160 USD goes to ad_41 in scope_162, the only eligible scope with a confirmed result, at 7.28 USD per outcome, which beats the eligible challenger at 8.74 USD, and its 8.7% return rate is within the 10% limit. Allocation equals max_spend_usd with 0 unallocated, and the plan answers both halves of the question: no carry-forward is approved and a scope_162-only deduplicated rerun is specified.
- Plan: ad_41/scope_162 $160; unallocated $0

### case_597: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the case, brief, eligible scope_642, the ad_11 limit, and both delivery funnels, and the cited IDs (outcome-report_2719, secondary-report_1363, outcome-report_2720, ad-limit_125) all match those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_11 has 12 confirmed outcomes with 4/113 = 3.54% late fulfillment, ad_09 has 4/135 = 2.96% with its outcome pending, and the claim that ad_06, ad_07, ad_08 and ad_145 have no records is consistent with the delivery list.
- **Decision**: checks pass. Judge pass: Funding ad_11 at its $62 effective ad limit with 12 confirmed outcomes and 3.54% late fulfillment meets the 10-outcome and 6% rules, while leaving ad_09 unfunded because its outcome settles Dec 20 after the Dec 19 deadline is correct, and the $63 remainder is explained by the cap.
- Plan: ad_11/scope_642 $62; unallocated $63

### case_598: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → estimate_test_cost → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_303 and scope_304 caps, ad-limit_34 for ad_33 at $60, delivery_774/775/776 with their outcome and secondary reports, and the 20, 14, and 27 retained eligible orders. It does not state a combined total, but the per-delivery counts are cited.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $100/20 = $5.00, $100/14 = $7.14, $100/27 = $3.70, 3/47 = 6.38%, 3/44 = 6.82%, and 7/55 = 12.73%. The $56 test cost ($40 media plus $16 setup) is correct, and the 2026-05-22 ready date falls after the 2026-05-15 review, as the plan states.
- **Decision**: checks pass. Judge pass: The plan funds ad_33 in Mumbai at its $60 ad limit and ad_34 in Delhi NCR at its $82 scope cap, $142 total, which fits the $207 budget. It excludes the cheaper Mumbai ad_34 because its 12.73% return rate breaks the 10% limit, and it does not fund the test because it cannot read out before the review date.
- Plan: ad_33/scope_303 $60, ad_34/scope_304 $82; unallocated $65

### case_599: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieves the right records: scope_1358 is the only eligible scope, ad_58 is the only calendar-first text ad without a checklist, and the cited delivery, outcome-report, and secondary-report IDs (delivery_2342, outcome-report_4918, secondary-report_2356) match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_58 at 581.98/105 gives 5.54 USD and 42/434 gives 9.68%, and the ad_61 and ad_59 figures also match their records, while the claim that no test isolates a preview or status instruction is supported by an empty ad_limits and list_ab_tests result.
- **Decision**: checks pass. Judge pass: Funding ad_58 with the full 135 USD in scope_1358 respects the scope max_spend and the 12% failure limit, and the plan directly answers both questions by keeping 'Open on the calendar' first with no checklist and declining to add the untested preview and two-status instruction before a new placement review.
- Plan: ad_58/scope_1358 $135; unallocated $0

### case_600: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved scopes, ad limits, and delivery records for ad_63, ad_64, and ad_164 match the case, and every citation in the plan (ad-limit_610/611/612, outcome-report_5148/5150/5152, secondary-report_2467/2468/2469) points to a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 983.58/325 = $3.03, 983.58/234 = $4.20, 983.58/429 = $2.29, and the rejection rates 21/749 = 2.8%, 18/678 = 2.65%, 45/470 = 9.57% are correct, and the plan treats the proposed copy test as a hypothesis with no completed result behind it.
- **Decision**: checks pass. Judge pass: The plan excludes ad_164 because its 9.57% rejection rate fails the 5% limit, funds ad_63 at $50 and ad_64 at $80 up to their effective caps, leaves $10 unallocated because the $140 ad_63 limit only takes effect on 2026-09-18, and keeps the unapproved copy comparison out of today's spend.
- Plan: ad_63/scope_1445 $50, ad_64/scope_1446 $80; unallocated $10.0

### case_601: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: delivery_2345 and delivery_2346 for ad_13 and ad_12 in scope_1361, delivery_2347 excluded as a Boston scope_1362 delivery, and delivery_2348 as the requested Dunkin' reference (70 orders, $486.43, outcome-report_4931). The earlier ab-test_list citation was removed, and list_ab_tests returned nothing for this case.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: $732.72/160 = $4.58 and 24/368 = 6.52% for ad_13, $732.72/128 = $5.72 and 31/403 = 7.69% for ad_12, and $486.43/70 ≈ $6.95 for delivery_2348. The plan correctly says the Dunkin' engagement definition (delivery_2218 engagement_interaction) is not like-for-like with delivery_2348 outbound clicks, and the $6-bundle copy is framed as a test hypothesis rather than a proven cause.
- **Decision**: checks pass. Judge pass: The plan allocates the full $130 eligible scope_1361 cap to ad_13, the lowest cost per first fulfilled order at $4.58, which meets the 6.52% uninstall limit at or below 10%. It answers both questions directly: no hard Dunkin' engagement target, and spend at the scope cap for first fulfilled orders.
- Plan: ad_13/scope_1361 $130; unallocated $0

### case_602: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, the scope list (scope_1047 eligible, scope_1048 and scope_1049 ineligible), and all six delivery outcome and secondary reports, and the citations map correctly, e.g. outcome-report_4006 to delivery_1905 (ad_131, scope_1047, 110 publishes) and secondary-report_1974 to 10/205 failures.
- **Reasoning**: checks pass. Judge pass: The metrics recompute from the records: 384.10/110 = $3.49 and 384.10/70 = $5.49 for scope_1047, 10/205 = 4.88% and 44/584 = 7.53%, and the rejected scopes (e.g. 1024.25/125 = $8.19, 725.50/170 = $4.27) also match.
- **Decision**: checks pass. Judge weak: The plan correctly funds ad_131 in eligible scope_1047 with the full $120 (within the $120 max_spend, 4.88% failure rate under the 10% limit, lowest eligible cost of $3.49), but the explicit ask to count each organization once is not established: the rationale admits the 110 outcomes are campaign-level and says they should be confirmed as one per organization before scaling.
- Plan: ad_131/scope_1047 $120; unallocated $0

### case_603: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope list (scope_1050 eligible, 1051/1052 ineligible), and all six delivery records with their outcome and secondary report IDs, and its citations (outcome-report_4018, outcome-report_4020, secondary-report_1980, secondary-report_1981) point to the correct records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1911 is $430.25/85 = $5.06 CPO and delivery_1912 is $430.25/45 = $9.56, while the cancellation rates 50/935 = 5.35% and 20/375 = 5.33% match the records, so the comparison that ad_67 beats ad_68 within eligible scope_1050 is supported.
- **Decision**: checks pass. Judge pass: The plan allocates the full $145 budget (equal to scope_1050's max_spend_usd) to ad_67 in the only eligible scope, which is the lowest-CPO eligible pair, and it meets the <=8% stock-related cancellation limit at 5.35%, directly answering the question about where the next spend should go.
- Plan: ad_67/scope_1050 $145; unallocated $0

### case_604: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records (request, brief, scopes scope_643/644/645, and delivery_1295-1297 with their outcome and secondary reports), and the cited IDs such as outcome-report_2725, secondary-report_1365 and scope_645's ineligibility match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 165.21/42 = $3.93 for ad_71 in scope_644, 165.21/30 = $5.51 for ad_72 in scope_643, and 16/200 = 8.0%, 15/225 = 6.67%, 21/297 = 7.07% invalid-code rates all match the records, and the rationale correctly explains that the 297 taps and 75 purchases come from the ineligible scope_645.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_71 in scope_644, the lowest eligible cost per verified purchase at $3.93 versus $5.51 for scope_643, with no scope cap and the 6.67% invalid-code rate under the 10% limit, and the plan excludes the ineligible scope_645 as the rules require.
- Plan: ad_71/scope_644 $150; unallocated $0

### case_605: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits, and all three delivery records (delivery_1917, 1918, 1919), and the evidence_refs cite the matching outcome and secondary report IDs such as outcome-report_4032 and secondary-report_1987.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1918 is $1060.36/224 = $4.73, delivery_1919 is $1126.58/98 = $11.50, delivery_1917 is $1060.36/140 = $7.57, and the cancellation rates 42/770 = 5.45%, 56/952 = 5.88%, and 28/602 = 4.65% are all under the 8% limit, so the claim that ad_68 is the cheapest Greater London variant is supported.
- **Decision**: checks pass. Judge pass: The plan funds ad_68 at $72 in scope_1053 (the scope cap and the ad_68 limit) and $35 in scope_1054 (the scope cap), totaling $107 within the $145 budget, and it leaves $38 unallocated only because both approved scopes are already at their caps, which is consistent with the account note.
- Plan: ad_68/scope_1053 $72, ad_68/scope_1054 $35; unallocated $38

### case_606: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the right records: scope_1363 is ineligible and delivery_2352 is unavailable, scope_1364 is the only eligible scope, and delivery_2349 and delivery_2350 are the eligible ad_50 and ad_51 rows, with evidence_refs citing them correctly as objects.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_2349 gives 180×$26−$1,320.5=$3,359.5 net and 12/270=4.44% late delivery, delivery_2350 gives 140×$26−$1,320.5=$2,319.5 net and 27/414=6.52%, and delivery_2351 gives 280×$26−$1,555.2=$5,724.8 net; the claim that ad_50 beats ad_51 in scope_1364 holds on both net and retained orders per dollar, and the response flags the smaller-spend result as a projection.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_50 in eligible scope_1364, which is within its $125 max_spend and the 8% late-delivery limit (4.44%), and it avoids the ineligible scope_1365 ad_51 that had the higher net value, so the decision follows the net_value objective and answers both the benchmark and the spend questions.
- Plan: ad_50/scope_1364 $125; unallocated $0

### case_607: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → get_peer_ads → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_2353/outcome-report_4941 and secondary-report_2365 for ad_37 in scope_1367, plus scope_1366 and scope_1368 eligibility, which match the retrieved scopes and deliveries, and it correctly flags delivery_2356 as an ineligible scope with no outcome count.
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: 903.21/165 = $5.47 for ad_37 and 903.21/121 = $7.46 for ad_38 in scope_1367, 33/561 = 5.88% and 22/407 = 5.41% invalid, and the rationale correctly treats delivery_2356 as unusable because it has no qualifying outcome.
- **Decision**: checks pass. Judge pass: The plan puts the full $155 budget into ad_37 in eligible scope_1367, the lowest-cost eligible option at $5.47 versus $7.46 for ad_38 in the same scope, respects the 8% invalid limit, excludes ineligible scope_1368 and scope_1366, and answers the benchmark question.
- Plan: ad_37/scope_1367 $155; unallocated $0

### case_608: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The refs now cite only returned records (case_608, scope_1055/1056/1057, outcome-report_4037–4047, secondary-report_1991/1992, delivery_1923), and each ID maps to the correct delivery and ad_id/scope pairing, such as outcome-report_4043 for delivery_1923 (ad_29, scope_1056), and the rejected ad-limit_none ref is gone.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_1923 is $771/156 = $4.94 per household and 52/696 = 7.47% transfer failure, and the scope_1055 iOS figures ($5.84 and $9.18) and scope_1057 figures are also correctly quoted, so the claim that ad_29 costs $4.94 on desktop versus $9.18 on iOS mobile holds.
- **Decision**: checks pass. Judge pass: The full $145 goes to ad_29 in scope_1056, the only eligible scope with max_spend of $145, while scope_1055 has a $0 cap and scope_1057 is ineligible, so the allocation respects eligibility, caps and the 10% failure limit, and the rationale explicitly answers the question by naming placement/device scope as the breakdown that matters.
- Plan: ad_29/scope_1056 $145; unallocated $0

### case_609: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the correct case-scoped records (delivery_1298 and delivery_1299 for scope_646, ad-limit_126, outcome-report_2729 through 2732, secondary-report_1367 and 1368), and each citation in evidence_refs matches a retrieved record.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_140 is $106.09/12 = $8.84 per outcome and 11/112 = 9.82% verification failure, and ad_139 is 10/95 = 10.53%, all matching the records, and the plan makes no unsupported creative or comparison claims.
- **Decision**: checks pass. Judge pass: ad_140 has 12 confirmed outcomes, so it clears the 10-outcome bar, passes the 12% limit, and is funded at its $65 ad_limit cap, while ad_139 has 0 confirmed outcomes and settles Nov 15 after the Nov 14 deadline, so it is correctly left unfunded and the answer to the commit question is no.
- Plan: ad_140/scope_646 $65; unallocated $65

### case_610: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved campaign, scope_1369 and 1370 records, delivery_2357/2358/2359, outcome and secondary reports, and creatives ad_123 through ad_182 cover the question, and the final evidence_refs point to real retrieved IDs such as outcome-report_4950 and secondary-report_2368.
- **Reasoning**: checks pass. Judge weak: The metrics check out (112×42−518.72=4185.28; 18/360=5.0%; 12/248=4.84%), but the question's explicit ask about actual SKU availability before the collection message is only implied by an availability-first copy variant (ad_182) that the plan itself says is not actual availability data, and the ear-worn image description for ad_123 is asserted without support in the records.
- **Decision**: checks pass. Judge pass: Funding ad_123 at 155 USD in the only eligible scope_1369 respects the max_spend, the 8% return limit (5.0%) and the Coastal open-ear earbud placement requirement, while excluding ad_124 for its QuietComfort creative and ad_126 for its ineligible scope; the untestable availability-first comparison is correctly marked as not runnable before the 2026-06-22 deadline.
- Plan: ad_123/scope_1369 $155; unallocated $0

### case_611: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope list with eligibility and max_spend (scope_1058 eligible at $125, scope_1059 at $0, scope_1060 ineligible), and all six confirmed delivery outcome and secondary reports, and the evidence_refs cite these IDs correctly.
- **Reasoning**: checks pass. Judge pass: Recomputed metrics match the records: delivery_1926 at $297.16/80 gives $3.71 and 12/116 gives 10.34%, delivery_1931 at $561.28/128 gives about $4.38, and the other rows also check out; the rationale that the scope breakdown matters follows from the unfundable $3.10 and $4.38 cells.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_135 in scope_1058, the only eligible scope with remaining room, and ad_135 has the lower cost per outcome ($3.71 vs $6.19) while its 10.34% failure rate meets the 12% limit, so the plan follows the cost_per_outcome objective and answers the question.
- Plan: ad_135/scope_1058 $125; unallocated $0

### case_612: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → get_peer_ads → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan pulls the correct records: scope_1371 (eligible) and scope_1372 (ineligible, excluded), ad-limit_801 and ad-limit_802, both delivery outcome reports, both secondary reports, the ab-test_612 arms, and video segments 538 and 542 for the played windows.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile exactly (599.76/26 = $23.07, 599.76/19 = $31.57, 24/372 = 6.45%, 25/340 = 7.35%, $8.50 gap), but the proposed follow-up test gives no cost or timing against the $145 budget and 2026-03-17 deadline, and the plan allocates the full $145 to ad_197 so nothing is left to run it.
- **Decision**: checks pass. Judge pass: Funding ad_197 at $145 in scope_1371 is the lower cost per four-line household ($23.07 vs $31.57), both arms meet the 10% transfer-failure limit, ad_197's 00:08–00:11 played window is cited against ad-limit_802, ad_196 is held back under ad-limit_801, and Houston is excluded as ineligible.
- Plan: ad_197/scope_1371 $145; unallocated $0

### case_613: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites outcome-report_1402 and secondary-report_768 for ad_180 in scope_225, and both match delivery_673 (175 outcomes, 84/896 failures); scope_226 is correctly excluded as ineligible, though the A/B record ab-test_613 is not cited.
- **Reasoning**: checks pass. Judge pass: The metrics recompute correctly (783.37/175 = $4.48 and 84/896 = 9.38%), and the plan makes no unsupported creative claim, correctly stating that the bundled opening-line and CTA edit cannot be credited to one element.
- **Decision**: checks pass. Judge weak: The $145 allocation to ad_180 in scope_225 is compliant and the lowest eligible cost, but the question's ask of what can be claimed and where to repeat the edit is answered only in one rationale sentence, with comparisons and creative_recommendations left empty and no statement of the Northeast-only evidence base.
- Plan: ad_180/scope_225 $145; unallocated $0

### case_614: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the right records: scope_1373 (eligible Greater London), scope_1374 (ineligible West Midlands), ad-limit_680 and ad-limit_683 for the live booking sign-off, delivery_2363/2364/2365 with their outcome and secondary reports, and all video segments for ad_21 and ad_23, and its citations point to these IDs.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: delivery_2363 gives 770.24/144 = $5.35 and 24/480 = 5.0%, delivery_2364 gives 16/352 = 4.55%, and delivery_2365 gives 850.88/192 = $4.43 and 64/1088 = 5.88%. The segment claim that 00:03-00:04 drew the most CTA clicks (220, 91.6% retention) matches video-segment_465, and the tail cut of 00:04-00:06 (121 clicks) is a reasonable cut candidate, though the retention of the disclaimer is not evidenced.
- **Decision**: checks pass. Judge pass: ad_21 is the only eligible option in scope_1373 under the sign-off, ad_23 is excluded by ad-limit_683 and ad_18 is in an ineligible scope, so funding ad_21 at its $116 cap is correct, the 8% secondary limit is met at 5.0%, and the plan directly answers which cut can run and what to keep in a shorter version.
- Plan: ad_21/scope_1373 $116; unallocated $19

### case_617: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scopes, ad limits (ad-limit_470, ad-limit_471, ad-limit_472), and delivery and outcome metrics for ad_92 and ad_93, and the cited IDs match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: delivery_1940 gives $642.24/162 = $3.96 and 46/621 = 7.41%, and delivery_1941 gives $642.24/108 = $5.95 and 48/628 = 7.64%, so ad_92 has the lower cost per outcome and both meet the 10% return limit.
- **Decision**: checks pass. Judge pass: The full $125 goes to ad_92 in scope_1066, which has the lowest cost per retained order, stays within the $125 scope and effective ad limits, excludes the Sep 28 limit that falls after the deadline, and discloses that remaining_capacity is not reported.
- Plan: ad_92/scope_1066 $125; unallocated $0

### case_618: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scopes scope_1447 and scope_1448, ad limits ad-limit_614, ad-limit_615 and ad-limit_616, deliveries 2459 to 2461, and their outcome and secondary reports. The empty A/B test list is consistent with the test being awaiting approval.
- **Reasoning**: checks pass. Judge pass: The metrics recompute from the records: ad_41 is $1,671.74/308 = $5.43 with 28/504 = 5.56% returns, ad_42 is $1,671.74/210 = $7.96 with 70/1,050 = 6.67%, and ad_45 is $3.98 with 15.0% returns. The plan credits no effect to the untested workflow-timing creative and its comparison isolates timing with a 7-day window.
- **Decision**: checks pass. Judge pass: The $95 allocation to ad_41 matches ad-limit_614 and the $65 to ad_42 stays under its $90 ad cap and $135 scope cap, for a total of $160. ad_45 is correctly excluded for failing the 10% return limit, the $160 limit effective 2026-03-28 is correctly ignored, and the plan answers that the proposed test should not change today's spend.
- Plan: ad_41/scope_1447 $95, ad_42/scope_1448 $65; unallocated $0

### case_619: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: scope_647 (the only eligible scope), ad-limit_127 capping ad_82 at $80 effective 2026-06-30, outcome-report_2736 (12 confirmed orders for ad_82), and outcome-report_2737 (ad_81 pending, settling 2026-07-06), and each citation matches the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_82 is $106.89/12 = $8.91 per outcome with 7/93 = 7.53% substitution, and ad_81 is 9/114 = 7.89% substitution with its primary correctly left pending, so the stated numbers match the records.
- **Decision**: checks pass. Judge pass: Funding ad_82 at $80 respects its ad-limit cap, the 10-confirmed-outcome threshold (12 confirmed) and the 10% substitution limit, and it correctly withholds ad_81 because its outcome settles after the 2026-07-05 deadline, directly answering whether the $160 can be committed today.
- Plan: ad_82/scope_647 $80; unallocated $80.0

### case_620: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan retrieved the correct delivery records (delivery_1942, 1943, 1944), outcome and secondary reports, scope caps and ad limits, and its citations match them, e.g. outcome-report_4084 shows 120 opens for ad_64 in scope_1068.
- **Reasoning**: checks pass. Judge weak: The metrics reconcile ($700.8/72 = $9.73, $700.8/120 = $5.84, $744.56/48 = $15.51, and the rejection rates 8/312, 24/920, 8/424 are correct), but the claim that 'no other eligible pair exists' is unverified because campaign_ads ad_65, ad_66, ad_164 and ad_165 were never checked for scope_1069 eligibility.
- **Decision**: checks pass. Judge pass: The plan ranks ad_64 in scope_1068 ($5.84) first, fills the $70 scope_1068 cap and the $35 scope_1069 cap, keeps all pairs under the 5% rejection limit, and correctly excludes the deck-credited 120 count for ad_63.
- Plan: ad_64/scope_1068 $70, ad_64/scope_1069 $35; unallocated $35

### case_621: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites delivery_1302 and delivery_1303 with spend, outcome counts, and secondary-report IDs that match the retrieved records, and it correctly uses scope_648 and ad-limit_128 from list_scopes.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_85 is $98.05/22 = $4.46 CPO with 8/113 = 7.08% failure, and ad_86 is $98.05/13 = $7.54 CPO with 6/73 = 8.22% failure, so the ranking and the no-A/B-test conclusion (22 and 13 outcomes both exceed 11) follow from the data.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_85 in scope_648 is the lowest-CPO confirmed option that meets the <=10% delivery-failure limit, stays within the scope's $120 max_spend, and answers the commit-today question with yes.
- Plan: ad_85/scope_648 $120; unallocated $0

### case_622: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: delivery_1945 and delivery_1946 with outcome-report_4089/4091 and secondary-report_2014/2015, plus scope_1070/1071 and ad-limit_476/477/478, all matching the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: $1,642.35/315 = $5.21 for ad_97 and $1,642.35/225 = $7.30 for ad_98, and 45/735 = 6.12% and 60/930 = 6.45% uninstalls, both under the 10% limit.
- **Decision**: checks pass. Judge weak: Funding ad_97 with the full $130 is correct on cost per outcome, but the question asks what additional spend can actually be used before the cutoff, and the plan never states the usable amount beyond the request. ad-limit_478 gives ad_98 $65 of approved backup capacity effective 2026-10-14, which is only implied as 'the next use of any added spend'.
- Plan: ad_97/scope_1070 $130; unallocated $0

### case_624: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the right records: scope_1074 is the only eligible scope, and outcome-report_4097, secondary-report_2018, outcome-report_4099 and secondary-report_2019 match delivery_1949 and delivery_1950, with the desktop and Florida rows correctly identified as ineligible.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 1059.12/180 = $5.88 and 72/945 = 7.62% for ad_117, and 1059.12/84 = $12.61 and 84/1020 = 8.24% for ad_118, with the ineligible rows' $4.65 and 6.0% also matching delivery_1952; the plan makes no unsupported creative or causal claims.
- **Decision**: checks pass. Judge pass: The full $150 goes to ad_117 in scope_1074, the only eligible scope with max_spend $150, and it has the lowest eligible cost per retained order ($5.88 vs $12.61) while meeting the 10% return limit, which answers the question's breakdown ask.
- Plan: ad_117/scope_1074 $150; unallocated $0

### case_625: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge weak: The final plan dropped the view_creative citations for ad_75 and ad_76, so the artwork readings ('KANGOO VAN', 'Learn More', the 'RENAULT KANGOO E-TECH ELECTRIC' headline) are attributed only to ad-limit text and have no supporting creative-record citation, although the delivery and report citations (outcome-report_4968/4970, secondary-report_2377/2378) do match the retrieved data.
- **Reasoning**: checks pass. Judge pass: The metrics check out: ad_76 spend 376.30/60 gives $6.27, and no-show is 29/203 = 14.29% and 35/250 = 14.0%, both under the 18% limit; ad_75 is rejected on creative conditions that the artwork and copy fail, not on cost.
- **Decision**: checks pass. Judge pass: Only ad_76 in scope_1375 (Greater London, eligible) is reserved at $128, within the ad-limit-692 cap and the $155 budget, the West Midlands ad_169 is excluded as ineligible, and the $27 remainder follows from caps, answering which unit can be reserved and giving the exact E-Tech trim cue.
- Plan: ad_76/scope_1375 $128; unallocated $27

### case_626: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan's citations match the retrieved records: delivery_1304 (ad_81, scope_649, 96 fulfilled orders, outcome-report_2748), delivery_1305 (ad_82, scope_649, 128 orders, outcome-report_2747) and the ad-limit terms ad-limit_758 and ad-limit_760 all support the figures used.
- **Reasoning**: checks pass. Judge pass: The arithmetic checks out: ad_81 gives 160×96/589.6=26.05→26 orders and 26×(11.60−1.25)−160=$109.10, and ad_82 gives 34 orders and 34×5.50−160=$27.00. The automated primary-value mismatch notes compare against null record fields and do not reflect a real error.
- **Decision**: checks pass. Judge pass: ad_81 has the higher net value ($109.10 vs $27.00), both settled substitution rates (8.0% and 7.23%) are within the ≤10% limit, the Monterrey scope_650 is correctly excluded as ineligible, and the full $160 budget is allocated within the scope cap.
- Plan: ad_81/scope_649 $160; unallocated $0

### case_627: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → get_video_segments → get_video_segments → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scope, both ad_limit records (ad-limit_837/838), the completed ab-test_627 arms, outcome and secondary reports, and the video segments for ad_202 and ad_203, and its citations (e.g., video-segment_575, video-segment_578, outcome-report_5240/5241) point to them.
- **Reasoning**: checks fail (ab-test_627 arms ['arm_01 (ad_202)', 'arm_02 (ad_203)'] don't match the recorded arms ['arm_01', 'arm_02']). Judge weak: The cost and failure-rate figures check out ($419.46/47 = $8.92, $419.46/64 = $6.55, 25/305 and 24/294), but the proposed follow-up test gives no cost or timing against the $130 budget and 2026-11-16 deadline, and the cue text 'Put repetitive work on auto-repeat.' is not visible in any retrieved record.
- **Decision**: checks pass. Judge pass: Funding ad_203 at $130 in scope_1377 follows the lower cost per outcome ($6.55 vs $8.92), meets the 12% limit (8.16%), and is the only arm whose played footage shows the Highlights draft at 10.5s and 00:10–00:11, so the ad_202 exclusion under ad-limit_837 is correct.
- Plan: ad_203/scope_1377 $130; unallocated $0

### case_628: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1449 and scope_1450 as eligible, ad-limit_618 ($60) and ad-limit_619 ($90) as effective on 2026-06-30, ad-limit_620 correctly excluded as effective 2026-07-06 after the deadline, and outcome-report_5160/5162/5164 with matching secondary reports.
- **Reasoning**: checks pass. Judge pass: The metrics match the deliveries: $898.9/230 = $3.91 for ad_81, $898.9/160 = $5.62 for ad_82, and $898.9/310 = $2.90 for ad_84, with substitution 35/525 = 6.67%, 48/608 = 7.89%, and 80/535 = 14.95%. The ZIP-first comparison varies only copy order, and its claim that ZIP-first is untested matches the ad_81 copy, which leads with the basket build.
- **Decision**: checks pass. Judge pass: The $60 to ad_81 and $90 to ad_82 allocations respect the ad caps and scope limits, ad_84 is correctly excluded for failing the 14.95% substitution limit, and the plan states the proposed comparison does not change today's spend and is awaiting approval, which answers the question asked.
- Plan: ad_81/scope_1449 $60, ad_82/scope_1450 $90; unallocated $10.0

### case_629: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the scopes, the ad-limit records (ad-limit_484 at $0 and ad-limit_486 at $77), the future-dated ad-limit_485, and the confirmed outcome and secondary reports for ad_75 and ad_76, and its citations point to those records.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: 290.96/64 = $4.55 for ad_76 and 290.96/88 = $3.31 for ad_75, and 44/292 = 15.07% and 60/384 = 15.62% no-show rates, with the creative and comparison fields correctly left empty.
- **Decision**: checks pass. Judge pass: The plan allocates only $77 to ad_76 in scope_1078, which is the only ad-scope pair with capacity effective before 2026-04-27 and within the 18% no-show limit, and it correctly excludes ad_75 (blocked at $0 and raised only on 2026-04-28), leaving $78 unallocated because of the caps.
- Plan: ad_76/scope_1078 $77; unallocated $78

### case_631: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The plan cites the correct records: scope_1451 and scope_1452 eligibility, ad-limit_622 and ad-limit_623 as effective 2026-10-13, delivery_2465 through delivery_2467 with their outcome and secondary reports, and it correctly excludes ad-limit_624 because it takes effect 2026-10-19, after the deadline.
- **Reasoning**: checks pass. Judge weak: The cost and uninstall figures match the records (642.6/120 = $5.36, 642.6/78 = $8.24, 642.6/168 ≈ $3.83, 18/234 = 7.69%, 30/444 = 6.76%, 60/400 = 15%), but the proposed earlier-cue comparison gates only on cost per fulfilled order and seven-day uninstall rate and never measures low-intent installs, which the draft question explicitly asks about, so the fit to the question is only implied.
- **Decision**: checks pass. Judge pass: The $80 ad_97 plus $50 ad_98 split totals $130 with no unallocated budget, stays within the $80 and $75 ad limits and the $110 Texas scope cap, excludes ad_99 for failing the 10% uninstall limit, and explicitly declines to let the unapproved comparison change today's spend, which answers the question asked.
- Plan: ad_97/scope_1451 $80, ad_98/scope_1452 $50; unallocated $0

### case_632: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The retrieved records cover the request, brief, scopes scope_194 and scope_195, deliveries delivery_625 to delivery_627, and the ab-test_632 comparison, and the evidence_refs cite them (e.g., outcome-report_1308 with 104 attendees, secondary-report_719 at 17.14%).
- **Reasoning**: checks pass. Judge pass: The metrics reconcile with the records: $461.32/104 = $4.44 and $461.32/48 = $9.61, and 72/420 = 17.14% and 63/378 = 16.67%. The opening-line claim is isolated by the randomized ab-test_632 with spend, audience, asset, and CTA held fixed, and the plan correctly limits the claim to Greater London.
- **Decision**: checks pass. Judge pass: All $155 goes to ad_168 in scope_194, which is eligible with max_spend $155, while the lower-cost ad_76 in ineligible scope_195 is correctly excluded, and both funded options meet the dealer no-show limit of 18%. The plan answers both parts of the question: what can be claimed and where to repeat it.
- Plan: ad_168/scope_194 $155; unallocated $0

### case_634: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the request, brief, scope_653, both delivery records (delivery_1310 and delivery_1311), the ad_38 ad limit (ad-limit_129), and an empty A/B test list, and its citations point to outcome-report_2761, outcome-report_2759, secondary-report_1379 and secondary-report_1380 correctly.
- **Reasoning**: checks pass. Judge pass: The metrics match the records: ad_37 is $94.36/19 = $4.97 with 6/97 = 6.19% invalid, and ad_38 is $94.36/10 = $9.44 with 5/91 = 5.49% invalid, so the ranking and the 8% secondary limit check are correct.
- **Decision**: checks pass. Judge pass: The plan allocates the full $155 to ad_37, the lowest cost per outcome with 19 confirmed outcomes (above the 8-outcome proof threshold) and no ad-level cap, and it directly answers the commit question with a yes.
- Plan: ad_37/scope_653 $155; unallocated $0

### case_635: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The rejected list_ab_tests citation is gone from the final evidence_refs, which now cite only the scope, delivery, outcome-report, secondary-report and ad-limit records (for example delivery_1312, outcome-report_2766, secondary-report_1381 and ad-limit_130) that were actually returned.
- **Reasoning**: checks pass. Judge pass: Every metric matches the records: $106.94/21 = $5.09 and $106.94/12 = $8.91, 10/95 = 10.53% and 11/112 = 9.82%, and both ads clear the 10-outcome threshold (21 and 12), so no creative or test claims are made beyond the data.
- **Decision**: checks pass. Judge pass: The full $130 goes to ad_139 in scope_654, which respects the $130 scope maximum and the $65 ad_140 cap, has the lowest cost per outcome ($5.09), meets the 12% secondary limit, and answers the commit-today question with a yes before the 2026-11-14 deadline.
- Plan: ad_139/scope_654 $130; unallocated $0

### case_638: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan → submit_plan → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the campaign brief, scope_1453 (eligible, $150 max) and scope_1454 (ineligible), the ab-test_638 comparison, the delivery metrics, and the creatives for ad_188, ad_71 and ad_72; the cited outcome-report_5174/5176 and secondary-report_2480/2481 match the ad_188 delivery records.
- **Reasoning**: checks pass. Judge pass: The automated flag is a false alarm: the arm-level figures are correct, since ad_188's two deliveries total $115.62 spend and 27 purchases ($4.28) and 9 of 107 invalid codes (8.41%), and the plan labels them accordingly; the test finding that it isolates copy language only, not the image, follows from the held-fixed list.
- **Decision**: checks pass. Judge pass: Funding ad_188 at $150 in the only eligible scope (scope_1453) is the best available option on cost per verified purchase (4.28 versus 7.23 for ad_71), it meets the 10% invalid-code limit at 8.41%, and the plan conditions the spend on the top-76% crop and answers both what can go live and what the test isolated.
- Plan: ad_188/scope_1453 $150; unallocated $0

### case_639: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → view_creative → view_creative → view_creative → submit_plan
- **Evidence**: checks pass. Judge pass: The agent pulled the campaign brief, scopes scope_1455 through scope_1457, deliveries 2472 through 2475, ab-test_639, and creatives ad_71, ad_188 and ad_72, and its citations (outcome-report_5180/5182/5186, secondary-report_2483/2484/2486) point to those records.
- **Reasoning**: checks pass. Judge pass: The automated mismatch on ad_188 is a labeling artifact: 4.28 equals arm_02's $115.62 over 27 purchases, and 8.41% equals 9 of 107, which sum delivery_2473 and delivery_2475, so the figures reconcile with the records. The plan's claim that the test isolated only copy language (English 7.23 versus Marathi 4.28 at equal spend) is supported by ab-test_639.
- **Decision**: checks pass. Judge pass: Keeping the $150 unallocated is correct: both Panchvati-copy ads carry the storefront image with a Sambhajinagar address, the flight prohibits alternate artwork, crops and text-only versions, scope_1456 and scope_1457 are ineligible, and the plan answers both what can go live (nothing) and what the test isolated (copy language).
- Plan: nothing funded; unallocated $150

### case_640: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The agent retrieved the brief, both scopes (scope_1458 eligible, scope_1459 ineligible), all three delivery records, and the ab-test_640 comparison, and its citations (outcome-report_5190/5188, secondary-report_2488/2487) match those records.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 706.79/196 = $3.61 and 706.79/98 = $7.21, failure rates 77/847 and 60/660 both round to 9.09%, and the held-fixed list in ab-test_640 shows language as the only changed element, so crediting the Telugu copy for the ~$3.60 gap is supported, with the single-day limitation disclosed.
- **Decision**: checks pass. Judge pass: Allocating the full $120 to ad_189 in eligible scope_1458 respects the scope's max_spend_usd of 120, picks the lower cost_per_outcome ($3.61 vs $7.21), keeps both arms under the 10% delivery-failure limit, and correctly excludes the ineligible Pune scope_1459 while answering both the Hyderabad comparison and the budget-placement question.
- Plan: ad_189/scope_1458 $120; unallocated $0

### case_641: PASS

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks pass. Judge pass: The plan rests on the correct records: scope_1460 (eligible Hyderabad Telugu scope), scope_1461 (ineligible Pune scope), the three deliveries, and ab-test_641, and its citations (outcome-report_5196, secondary-report_2491, outcome-report_5194, secondary-report_2490) match the retrieved IDs and counts.
- **Reasoning**: checks pass. Judge pass: The metrics reproduce from the records: ad_190 is $723.84/224 = $3.23, ad_85 is $723.84/112 = $6.46, ad_86 is $615.20/264 = $2.33, and the failure rates 80/904 = 8.85%, 72/792 = 9.09% and 72/776 = 9.28% are correct. The plan correctly says the translation cannot be credited alone because ab-test_641 changed both language and CTA, and its proposed Telugu-only CTA test is scoped to the question and tied to the 2026-11-23 deadline.
- **Decision**: checks pass. Judge pass: The plan puts the full $120 into ad_190 in scope_1460, which is eligible with max_spend $120, has the best eligible cost per outcome ($3.23), and meets the 10% delivery-failure limit at 8.85%. It correctly excludes the cheaper ad_86 ($2.33) because scope_1461 is ineligible, and it answers both the Telugu-results question and the budget question.
- Plan: ad_190/scope_1460 $120; unallocated $0

### case_642: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge weak: The right records were retrieved (delivery_2483, outcome-report_5202, secondary-report_2494, outcome-report_5200, secondary-report_2493), but the audit figures (0 of 98 adjudicated, 2 unresolved) come from the request text, and evidence_refs attributes them to secondary-report_2494, which is pending with a null numerator and does not contain them.
- **Reasoning**: checks pass. Judge pass: The metrics check out: 112.70/28 = $4.03 and 112.70/14 = $8.05, misrouting 1/101 = 0.99%, and worst case 2/100 = 2.00% with best case 0.00%; the English-vs-Spanish comparison isolates copy language with video, audience, placement, dates and spend held fixed.
- **Decision**: checks pass. Judge pass: The $140 allocation to ad_191 in scope_1462 matches the $140 scope cap and budget, the worst case of 2.00% meets the <=2% requirement, the Spanish arm has the lower confirmed cost per outcome, and the plan reports best/worst rates, zero further misroute tolerance, and the evidence that would reverse the decision.
- Plan: ad_191/scope_1462 $140; unallocated $0

### case_643: WEAK

- Agent status: `ok`; steps: get_request → get_brief → list_scopes → get_delivery_metrics → list_ab_tests → submit_plan
- **Evidence**: checks fail (question is about the creative but no creative or video segment was inspected). Judge pass: The plan uses the correct records: outcome-report_5206 and 5208 (14 and 28 outcomes), secondary-report_2496 (1/101, 0.99%), and the pending secondary-report_2497 (null numerator, denominator 100, settles 2026-10-26). It correctly excludes scope_1465 as ineligible, and the audit figures match the request.
- **Reasoning**: checks pass. Judge fail: The best and worst cases are correct (1.00% and 3.00%), but the stated tolerance of 1 additional misroute contradicts the plan's own worst case: 3 of 100 already exceeds the 2-misroute limit, so the tolerable additional count is zero and the option is already in breach.
- **Decision**: checks pass. Judge pass: Spanish ad_191 cannot be funded because its worst case of 3.00% breaches the 2% limit, so funding eligible English ad_107 at $140 (the only pass on confirmed data) is consistent with the constraints and the $8.05 cost-per-outcome objective. The plan also names the 2026-10-26 settlement as the evidence that could change the decision.
- Plan: ad_107/scope_1464 $140; unallocated $0
