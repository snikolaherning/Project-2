# Validation and AI-use — working record

## Status and scope

This is a working record, not a final submission. Codex assisted with design, code, tests and drafting; exact model/version disclosure must be completed from actual session information if available. The student confirmed the defer/defer recommendation on December 9 but has not yet reviewed every claim in the package. Real Purdue calls and the changed-input comparison are documented below. An independent clean-user cold run remains outstanding.

## Sources, lineage and timing

- Project 1: copied `model.py`, `data/inputs.json` and `test_model.py` match PATH research GitHub commit `4abc0ac2899ab39e3fbace07cbd10706ef0cc268` by SHA-256. Corporate sources and conventions are preserved in `corporate/docs/source-register.md` and `model-method.md`. $13.03 intraday October 19, 2026; opening corporate balances July 31, 2026. This is an historical case, not a current quote. WACC 11% is an unsourced classroom input requiring repair; scenarios and bounds are judgments, not observed returns.
- Project 2: copied `committee.py`, `portfolio.py` and `Lab15 2/prices.csv` match submitted branch `project2-committee` at `5296a9030683870161e8ab0b5449f3ac47e259fe` by SHA-256. Historical prices September 2021–September 2026, retrieved October 22, 2026. The corporate October 19 price and ETF series are from different as-of boundaries; this is not a point-in-time integrated backtest. Data rights and any updated data remain to be reviewed.
- Bridge: `max(0, 1 - modeled_value / historical_price) × hypothetical_PATH_weight` is a single-position instantaneous loss contribution. It does not model the funding sleeve, other holdings, correlations, indirect PATH via VT, trading or total drawdown.

## Tests performed

`python3 -m unittest -v test_bridge test_ai_guard test_ai_component` passed 11 tests on November 29: known-answer arithmetic, invalid input refusal, historical corporate scenario, WACC directional sensitivity, quote/schema rejection, review gates and a mocked API request. Mocked data and fictional source text are software fixtures, not actual AI evidence. Streamlit AppTest launched the app, changed WACC/reset and displayed a default AI hold; it is not an independent clean install. See `OUTPUT-SNAPSHOT.md` for old illustrative results. Re-run after each substantive change.

A cross-component refusal is shown by the mandate block even if the illustrative loss-budget screen passes. A dedicated demonstration must capture actual contrasting outputs and explain the decision effect. Corporate model statement checks are reused but require running the original test suite and reconciling the copied source version.

## Real AI use and review — December 9

`ai_component.py:call_purdue` calls Purdue; `assess` and `ai_guard.py:validate_extraction` enforce structure and quotation matching. On December 9 Purdue GenAI Studio model `gpt-oss:120b` extracted an AI-related reputational and liability risk from a user-supplied excerpt of UiPath's 2026 Form 10-K. The recorded quotation matches the passage; the student marked its materiality unresolved because the excerpt does not quantify likelihood or impact. The resulting AI evidence gate stayed HOLD. Exact prompt, response, source and review: [source review](evidence/ai-source-review.json). A match does not establish interpretation, completeness or materiality; the gate cannot override the mandate. Whether this AI role is sufficiently load-bearing remains a submission risk.

An earlier real chat response is preserved in [research record](evidence/ai-research-record.json). It inaccurately called the $2.68 downside scenario a possible floor and suggested protection was assumed effective even though the supplied context says it is unproven. It also claimed sensitivity analysis was absent although the application offers scenarios; the chat prompt did not include a completed simulation. These statements were challenged and should not be used as established facts. The student should independently verify the source in context and review this disposition before final submission.

## Locked Changed-Input Record — December 9

The student confirmed that the prediction was independently authored with AI off. It was committed before the comparison in [GitHub commit 3f09550](https://github.com/snikolaherning/Project-2/commit/3f095500116882d1c12d0e62c8b5038334fcb9df). On December 10, the student confirmed they also ran the 11%-to-13% comparison independently with AI closed; no timestamp or saved output of that separate run was provided. Codex separately ran the comparison and produced the preserved outputs below; that execution was AI-assisted. With WACC increasing from 11% to 13%, the app's downside value fell from $2.6823 to $2.5290 per share and the modeled loss at 2% PATH weight rose from 1.5883% to 1.6118% of portfolio value. The loss screen failed and the mandate blocked PATH in both cases. Direction and unchanged watch/defer decision matched the prediction, but the prediction used different baseline values and its magnitude did not match. See [complete comparison and unresolved baseline discrepancy](locked-test-result.md) and [original prediction](locked-prediction.md).

**Human prediction committed before the test, verbatim:**

> **1. PATH value:** I expect the value to drop by about $0.75 a share, from $5.69 to roughly $4.95 (about 13%). A higher discount rate shrinks the terminal value, which is most of the operating value, but the $1.4B of cash doesn't change, so the total falls less than the operating business does.
> **2. Portfolio loss and decision:** The loss gets bigger, from about 55% to about 61% of the position, if PATH is marked from $12.68 down to my model value. My decision stays watch/defer, because my value was already far below the price at 11%, and a higher WACC only pushes it further below.

**Recorded comparison and diagnosis:** WACC was the only changed input, from 11% to 13% (a two-percentage-point increase), with the downside case, 2% hypothetical weight and 1% loss budget held fixed. The recorded app baseline uses a $13.03 historical price and $2.6823 starting value, not the $12.68 and $5.69 used in the prediction. Value fell by $0.1533 rather than the predicted approximately $0.75; implied position loss rose from 79.41% to 80.59%, rather than the predicted approximately 55% to 61%. Both the actual mandate block and failed risk screen persisted. Because the starting price and modeled value differ and the prediction's case and source date are not established, the magnitude discrepancy cannot be fully diagnosed from the available evidence. The prediction was retained unchanged.

## Remaining highest-priority validation

Dated WACC components; terminal-value exposure and joint downside; financial bridge and funding/mandate assumptions; independent contextual review of AI output; fresh install, error handling and saved visible output; final recommendation and accessible submission consistency.

## Executed contradiction check — November 29

At the historical downside scenario, 11% WACC and a 1% illustrative PATH-only loss budget, a 0.5% hypothetical PATH weight produces 0.3971% loss contribution and **passes** that risk screen. The mandate gate still **blocks** PATH and live allocation remains 0%. At a 2% weight, the loss contribution is 1.5883% and the risk screen fails; the same mandate block remains. A Streamlit AppTest displayed the risk-pass/mandate-block case, changed WACC, and successfully reset the controls. This tests an explicit conflict between the proposed sleeve and investment mandate. It does not prove the instructor will consider the integration sufficiently decision-useful and does not satisfy the human locked test.

## Reused-model tests and local comparison — November 29

The reused corporate model's original ten-test suite passed after restoring its `legacy/Lab09proforma.py` test dependency. The first attempt had one missing-file error; that failure and resolution are not a clean cold run. Eight copied Project 2 committee-engine tests also passed. On December 9, the three specified corporate files and three specified Project 2 files were verified byte-for-byte against their GitHub commits; see `docs/reuse-audit.md`. These checks support the copied code's calculations, not the accuracy of forecasts, timeliness or complete source provenance.

## WACC workup — November 29

`docs/wacc-workup.md` identifies 5.09% as a candidate prior-business-day Treasury anchor, but a December 9 attempt did not retrieve the dated source row, so the value and publication timing are unverified. Conditional arithmetic using that candidate and the old unsourced beta and premium gives 11.59% equity cost. Capital structure, beta and ERP remain unsubstantiated; 11.59% is not a final approved WACC. A joint downside example changes operating case and rate (11.59% base $4.2988 to 13.09% downside $2.5235). This developer sensitivity is not the AI-off locked record.

## AskStefan and adjustable scenarios — December 9

The student requested the AskStefan name and an interactive scenario tool. The app accepts a research question, uses the selected case and last saved simulation summary as context, and calls Purdue when the user submits. API credentials come from the local environment and are excluded from exported records. Multi-turn history is limited and explicitly identified as unverified. The AI evidence check on the decision screen defaults to HOLD until an output matches a supplied passage and a human documents a review; it does not override the mandate. The research action changes from hold, to revise the sleeve if the loss screen fails, to further committee review if both research screens pass. AppTests verified all three displayed actions using fictional fixtures where needed. Neither the source match nor a human selection proves correctness. A fresh developer-created environment installed dependencies and displayed the app; an independent cold-user verification remains pending. See `docs/current-verification.md`.

The scenario tab now permits selecting count, seed, operating-factor range and WACC bounds. Stored output is labeled with the settings that produced it; changed controls require a new run. Interpolation moves operating drivers together and WACC is independent. Results remain conditional on uncalibrated assumptions, not verified probabilities. The first rerun after changing the simulation schema hit a stale-session KeyError; the app now detects and clears the old schema before showing results. A later live 10,000-draw run displayed the revised results. Developer tests are not the student's AI-off locked experiment.
