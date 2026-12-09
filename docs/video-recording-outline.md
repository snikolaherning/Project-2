# Capstone video recording outline — preparation, not transcripts

These are prompts for the student's own presentations, not claims that videos have been recorded. Begin each video by identifying the AI tools and their roles, stating that the analysis and decisions are yours, and saying the work is educational, not investment advice. Show your face on camera. Use the actual running app and recorded evidence; do not imply the historical data is current or a hypothetical mandate change has been approved. After recording, correct captions and save the actual transcripts.

## Video 1 — Building with AI (maximum 6:00)

1. Introduce the decision and explain how the existing PATH valuation and investment committee projects were reused.
2. Describe how Codex assisted with implementation, testing and drafting, and how Purdue GenAI Studio powers AskStefan. Identify the tools and versions actually used where available.
3. Show the genuine Purdue source-risk extraction and explain the exact-quotation guard and human review. A matched quotation does not prove materiality or context. The AI risk was marked unresolved and the gate remained HOLD.
4. Show the actual chatbot record and discuss the incorrect description of the downside as a possible floor. Explain your correction and why the human remains responsible.
5. Close with what was not established, including the model's unsourced WACC and the unresolved material risk.

## Video 2 — Technical overview (maximum 10:00)

1. Explain the data flow: corporate operating assumptions and WACC feed the per-share model; value compared with historical price feeds the PATH shock and hypothetical portfolio loss; mandate and risk rules gate the decision.
2. Show `app.py`, `corporate/model.py`, `bridge.py`, `simulation.py`, and `ai_component.py:call_purdue` and the quote/schema guard. Explain what each does and how a user supplies their own API key without committing or sharing it.
3. Run the app and demonstrate bounded controls, the funding mix, the mandate block, a scenario simulation, and AskStefan. Make clear that simulation frequencies depend on uncalibrated assumptions and are not real-world probabilities.
4. Present the locked prediction's GitHub commit and the 11% versus 13% WACC results, including the historical-baseline mismatch and unchanged decision. The prediction was AI-off; Codex ran the comparison afterward.
5. Show tests and discuss remaining source, portfolio-stress and independent cold-run limitations. Show an error or guard only if it actually occurs or is clearly labeled as a demonstration.

## Video 3 — Committee presentation (maximum 8:00)

1. Open with the app running live. State the required disclosures and identify the user, decision and five-year reserve context.
2. State the two proposed decisions: defer a direct PATH sleeve and defer approval of the system for live decision use, pending your final review.
3. Demonstrate the $13.03 historical price, $2.68 downside value, 2% hypothetical sleeve funded from BIL, approximately 1.59% contribution to loss, and 1% illustrative budget. PATH is outside the current mandate.
4. Explain the AI risk finding, the unresolved human review and the limits of the quotation guard. Explain the 11%-to-13% WACC test and the differing prediction baseline.
5. Identify the conditions for reconsideration: mandate authority, sourced and current assumptions, portfolio-wide stress and spending protection, resolved evidence, and independent cold-run review. Ask the committee to continue research without authorizing live capital.

## Before submission

- Upload the three separate videos to YouTube as Unlisted or Public, never Private; enable captions.
- Verify each link while logged out, record real durations and timestamps, and correct the transcripts against the recordings.
- Do not display an API key, terminal environment, private data, or credentials in a recording.
- Replace any provisional recommendation above with the student's final decision and ensure it matches the memo, output and manifest.
