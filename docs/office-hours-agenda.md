# Office hours — Wednesday, December 2

## 30-second opening

“My capstone reuses my UiPath valuation and my Project 2 club-reserve system. The prototype passes a corporate downside value into a hypothetical position-level portfolio loss screen. PATH is outside my existing ETF mandate, so the app blocks a real position and retains a 0% live allocation. I want to confirm that the decision and integration are sufficiently substantive before finishing the AI and validation work.”

Show the running app: change the WACC and weight, point to the loss contribution and the mandate block. Explain that the PATH-only screen is not a full portfolio drawdown, the data are frozen and the values are illustrative.

## Ask these in order

1. **Integration and decision (most important):** “Does this pass a material input between corporate finance and investment in the way you expect? Since PATH is outside the existing mandate, is a blocked hypothetical sleeve sufficiently decision-useful, or should I explicitly propose a mandate amendment and model the funding asset and total portfolio?” Ask for a concrete example of what would make this adequate.
2. **Avoid a predetermined result:** “If the mandate always blocks PATH, what decision should the corporate scenario be capable of changing? Would a separate watchlist/research-budget decision be sufficient, or should the system evaluate a conditional mandate amendment?”
3. **AI component:** “The proposed AI call extracts and interprets a risk from a public filing, cites an exact passage, and holds research approval until a person reviews the result. Is that load-bearing enough? What would you expect to see it actually change in the system?” Show the prompt, quote guard and pending human-review gate. Say no real API result or corrected case exists yet.
4. **Financial soundness:** “The model's 11% WACC was a classroom assumption. What dated sources and conventions would you expect for risk-free rate, beta and equity-risk premium? Do I need to refresh the whole valuation, or may I use an explicitly historical as-of case? How should a joint operating-plus-WACC downside be framed?”
5. **Highest-risk validation:** “Which assumption or claim would you most want challenged? Does a human-predicted WACC or valuation-to-risk change, with magnitude and decision effect, qualify for the locked record? Should the cross-component test target the shared input, the funding leg, or a contradiction between mandate and valuation?” Do not ask AI to write the prediction; write it independently later with AI off.
6. **Priorities and final evidence:** “Given the time until December 10, what two or three changes would most improve decision readiness? Are my proposed source/as-of boundaries, visible output, and AI manual fallback adequate? Anything in the manifest or submission format that students commonly miss?”

## Leave with answers

- Preferred committee question and authorized universe/funding assumptions.
- Exact material input and what output/decision it should affect.
- Whether the AI use is sufficiently load-bearing and what guard/challenge is expected.
- Required source freshness and WACC evidence.
- Most important validation and any changes to the expected deliverables.

## Notes during the meeting

- Instructor's exact guidance / example:
- Required changes vs suggestions:
- Open questions and follow-up source:
- Date and any changed due-time or submission instruction:
