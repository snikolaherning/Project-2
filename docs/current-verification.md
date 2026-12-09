# Verification snapshot — December 9, 2026

From the capstone prototype directory, the following tests were run using the existing local Python environment:

```sh
python -B -m unittest -q test_bridge test_ai_guard test_ai_component test_portfolio_reuse test_research_assistant test_simulation test_wacc_workup
```

Result: 33 tests passed. These are developer-environment tests, not a clean-user installation or proof that the financial assumptions and forecasts are correct.

On December 9, Streamlit AppTests of the decision screen produced no app exceptions and displayed research HOLD when AI evidence was absent. Using fictional test fixtures for source evidence, the tests also observed the revise action when the loss screen failed and advance-for-review when it passed. The fixtures are not actual AI evidence; the mandate remains blocked in all cases.

A fresh local virtual environment using Python 3.9 on this Mac successfully installed `requirements.txt` from the package index and displayed the decision screen in Streamlit AppTest without exceptions. This was a developer-run clean-environment check, not a separate person's cold run or verification of Python 3.10+ and every setup path. The first attempt at additional tests failed because the sandbox did not provide a writable temporary directory; retrying with a workspace-local temporary directory succeeded. The install warned that the pip cache was not writable but completed successfully.

After the capstone branch was pushed, a fresh GitHub clone at commit `72e3c81` was checked with that fresh environment: all 33 tests passed, and an AppTest showed the decision screen with zero app exceptions. This confirms the uploaded code can be retrieved with the developer's access; it does not establish anonymous or teaching-team access or replace an independent user's check.

The student's AI-off prediction was committed on GitHub before the 11%-to-13% WACC comparison. Actual values, the different baseline in the student's prediction, the decision effect and reproduction command appear in [locked-test-result.md](locked-test-result.md). The test was executed by Codex after the commit.

A real Purdue API chat and source-risk extraction were recorded in `docs/evidence/`. Source interpretation and materiality remain subject to independent review; the human disposition was material unresolved, so the evidence check remained HOLD. A prior source search for common credential file extensions returned no matches in the project folder, excluding Git internals and virtual environments; this is not a comprehensive secret audit. The actual API key must not be committed.

An independent user cold run, complete source and as-of review, upload of the final files, accessible videos and transcripts, and final student approval of the full submission are still outstanding.
