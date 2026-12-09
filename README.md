Codex assisted with implementation, testing and documentation; Purdue GenAI Studio powers AskStefan. The analysis and decisions are mine; education, not investment advice.

# Capstone prototype — club reserve and UiPath

Working prototype; not a final submission. It reuses the Project 1 PATH model and frozen input and the Project 2 committee engine and frozen ETF inputs. The submitted source locations are [PATH research](https://github.com/snikolaherning/PATH---research) and [Project 2 committee branch](https://github.com/snikolaherning/Project-2/tree/project2-committee). The named reused model, inputs, test, committee, portfolio and price files were checked against the submitted revisions; see [reuse audit](docs/reuse-audit.md). Historical inputs are dated 2026; no current prices are implied.

From this directory, Python 3.10+:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Windows: activate with `.venv\Scripts\activate`. Test the bridge with `python -m unittest -v test_bridge`. The first install needs internet. Existing price snapshot integrity checks still apply.

The corporate scenario value flows to the hypothetical PATH-only portfolio loss contribution. Its loss-budget gate is exploratory and does not alter the mandate: PATH is outside the permitted universe and live allocation remains zero. It is not total portfolio drawdown, an allocation optimizer, a forecast, or evidence that the existing fund satisfies its hard loss cap or spending requirement. Other holdings are held flat; indirect PATH exposure through VT is not estimated.

## Not yet complete

- Review the documented real Purdue calls and challenged output; assess whether the AI role is sufficiently load-bearing.
- Upload the completed changed-input comparison and validation record to GitHub; investigate the differing prediction baseline.
- Source/dated WACC repair, current data decision, full cross-component failure validation, and clean-user reproduction.
- Committee recommendation, validation record, launch post, manifest and three videos/transcripts. Illustrative bounds and loss budget require student/instructor review.

The sidebar has bounded illustrative WACC, sleeve and budget controls and a reset. The WACC sensitivity is an exploratory model input; the original 11% assumption is not a sourced current estimate. See [executed output snapshot](OUTPUT-SNAPSHOT.md) and the [changed-input comparison](docs/locked-test-result.md); neither replaces an independent cold run.

## AI evidence review (preliminary)

`ai_component.py:call_purdue` uses the [Purdue GenAI Studio API](https://docs.rcac.purdue.edu/services/genai/api/) when a user explicitly requests it. Set `GENAI_API_KEY` in your local environment; `.env.example` names it but is not automatically loaded. The app can also display the exact prompt and accept an actual manually obtained response, as the assignment permits if the API fails. Use only public source text. The quote/schema guard checks exact text, but cannot verify context, relevance or completeness; human review and documentation are required. An unresolved or unreviewed risk holds the research-sleeve review. Real API interactions and a challenged answer are documented in [validation and AI use](docs/validation-and-ai-use.md). Existing universe and live-allocation blocks still apply.

## December 8 instructor feedback

The app includes a multi-turn research chat for Purdue AI and a chart comparing corporate scenarios. With a local API key, users can submit questions and source passages; the app reports an error if access fails. Real AI output and a challenge are recorded; AI-generated scenarios, a hedge model and calibrated probabilities are not claimed. Defensible probabilities require supported assumptions and validation. See `docs/office-hours-feedback-dec8.md`.

## Conditional simulation — working prototype

The student selected a potential PATH mandate amendment and 10,000 illustrative scenarios with frozen historical data. In the app, the illustrative portfolio funds PATH from BIL in an 85% BIL / 15% VT starting mix; the app assumes other assets remain flat during the PATH shock. Actual mandate amendment, spending protection and risk limits are not established. The real recommendation remains 0% live capital.

The simulation uses a fixed seed of 43900. One uniform factor moves the five operating-driver paths jointly between the existing downside, base and upside cases; an independent uniform WACC is sampled between 9% and 14%. These are analyst-chosen, uncalibrated distributions and do not represent empirical probabilities. A ±10% valuation-to-price comparison band is illustrative. All draws, including invalid cases, remain in the denominator. Run the simulation first, then ask the research assistant to discuss the summary. The model computes all values; AI text does not change model inputs, mandate rules or the decision. No live AI response has yet been produced or independently validated.

Create your own Purdue key; provide it only through a local `GENAI_API_KEY` environment variable. Do not share it with the instructor or place it in the repository. The instructor uses their own key, or the documented manual protocol if the API fails.

## AskStefan and scenario controls

Open **AskStefan** to ask questions about the project and the selected case. The assistant can read a completed scenario summary and user-supplied public source passage. Review its output against the original sources and record any correction. A quote-matching check and a documented human review drive the research-evidence HOLD indicator; they do not authorize a trade. The professor should configure their own `GENAI_API_KEY` locally; no key is included. If Purdue access fails, the manual protocol is documented under `docs/purdue-access.md`.

Open **Scenario analysis** to select 1,000, 5,000 or 10,000 draws and adjust the operating factor and WACC ranges. Each output displays the actual saved settings, since editing controls does not re-run the model. Results are hypothetical, based on uncalibrated inputs and an October 2026 price; they do not establish the probability of a successful investment.
