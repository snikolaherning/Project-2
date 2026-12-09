# Video 2 speaking script — technical overview

Draft speaking script, not a transcript. Maximum 10:00. Show your face and the actual application, files and results; adjust the words to match what you show and say. Record the actual transcript afterward.

---

I used Codex to help with implementation, testing, and documentation, and Purdue GenAI Studio powers AskStefan. The analysis and the decisions are mine. This project is for education, not investment advice.

I'll show how the corporate valuation, portfolio screen, scenarios, and AI component work together, and then discuss the validation.

[Open the app and show the decision controls.]

The inputs in this case are historical. The PATH price is thirteen dollars and three cents as of October nineteenth, 2026. The sidebar lets the user select an operating case, a hypothetical PATH weight, a loss budget, and a discount rate. The default discount rate of eleven percent is a classroom assumption, not a current independently sourced WACC.

The corporate model comes from my first project. In the downside case at eleven percent WACC it estimates about two dollars and sixty-eight cents per share. The bridge compares that value with the historical price and calculates the implied loss on a hypothetical position. With a two-percent PATH weight, the loss contribution is about one point five nine percent of total portfolio value, assuming the other assets stay flat. Against the illustrative one-percent loss budget, the screen fails.

The funding illustration starts with eighty-five percent BIL and fifteen percent VT. The hypothetical purchase comes from BIL, giving eighty-three percent BIL, fifteen percent VT, and two percent PATH. This is not a full portfolio stress: it holds the other assets flat and does not measure correlations, trading costs, or the PATH exposure already inside VT. The existing mandate also blocks direct PATH ownership.

[Show the relevant files.]

The Streamlit interface is in app dot py. The reused corporate model is in corporate slash model dot py. Bridge dot py translates the corporate value into a PATH shock and a portfolio loss contribution. Simulation dot py runs repeated valuations. AI component dot py contains call underscore purdue, which sends a request to Purdue GenAI Studio, and the AI guard checks the structure and quotation. The user supplies their own API key through the local environment; the key is not part of the repository.

[Open Scenario analysis and run a simulation.]

The scenario feature samples an operating factor and a WACC within selected ranges. The operating assumptions move together, and WACC is sampled separately. The app reports the distribution of modeled values and the share of draws above, near, or below a band around the historical price. These percentages depend on our uncalibrated assumptions. They are not verified probabilities that the stock is actually under- or overvalued, and they are not buy or sell probabilities.

[Open AskStefan and the source-review section.]

AskStefan can answer questions about the supplied case or a completed simulation. In a real Purdue call, it extracted an AI-related risk from a UiPath filing passage and returned an exact quotation. The app checks the quotation against the supplied text and requires human review. I marked the risk unresolved, so the research action remains on hold. That check does not independently verify the source context or authorize a trade.

[Show the locked prediction and result.]

For the changed-input test, I wrote my prediction with AI off and committed it to GitHub before the test. Codex then ran the comparison. Raising WACC from eleven to thirteen percent reduced the downside model value from about two dollars and sixty-eight cents to two dollars and fifty-three cents. The modeled portfolio loss rose from about one point five nine to one point six one percent. The direction and the continued watch-or-defer decision matched my prediction. My prediction used a different historical price and starting model value, so the size of the change is not an apples-to-apples comparison. The record retains that discrepancy rather than changing the prediction afterward.

The cloned GitHub project passed thirty-three automated tests and displayed the decision screen in a fresh developer-created environment. That is not the same as an independent user's cold run, and tests cannot establish that the assumptions or forecasts are correct. The main unresolved issues include the WACC source, the mixed timing of inputs, full portfolio stress, and independent evidence review.
