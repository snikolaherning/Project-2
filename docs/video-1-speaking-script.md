# Video 1 speaking script — building the system with AI

Draft speaking script, not a transcript. Maximum 6:00. Show your face, demonstrate the actual app and evidence, and adjust the words to match what you show and say. Record the actual transcript afterward.

---

I used Codex to help build, test, and document this project, and I used Purdue GenAI Studio for the AskStefan feature. The analysis and the decisions are mine. This project is for education, not investment advice.

My capstone connects two earlier projects. Project 1 valued UiPath, ticker PATH, using operating projections and discounted cash flow. Project 2 evaluated a university club's investment mandate and portfolio. I reused those projects to ask a committee question: should the club consider a direct PATH position, and should it approve this system for decision use?

The system passes the corporate model's value per share into a portfolio risk screen. It compares that value to the historical PATH price and estimates the loss contribution of a hypothetical PATH position. It also checks the investment mandate. The existing mandate permits specific ETFs, so it blocks a direct PATH position even if a separate risk screen passes.

I used Codex to help connect the components, build the interface, write tests, and draft documentation. I reviewed the recommendation and the results. AskStefan uses Purdue GenAI Studio as a research assistant inside the app. It can discuss the selected case and explain a completed simulation, subject to the information supplied to it. It does not approve trades.

[Show the AskStefan source review and, if available, the saved source review record.]

For a real test, I supplied a sentence from UiPath's 2026 annual report about potential reputational harm or liability from its use of AI. AskStefan identified that risk and returned a quotation. The app checked that the quotation matched the supplied passage exactly. I marked the risk unresolved because the excerpt does not tell me its probability or financial impact. The research evidence check therefore stays on hold. An exact match is a useful guard, but it cannot prove the interpretation is complete or financially material.

[Show the saved research response.]

I also challenged a separate AI answer. It described the model's downside value as a possible floor. I would not rely on that: the downside value is the output of one scenario, not a guaranteed minimum share price. The answer also suggested protections were effective even though our supplied facts said they were unproven. This is why I check AI output instead of treating it as fact.

The remaining limits are important. The financial inputs are historical, the eleven-percent discount rate is a classroom assumption, and the portfolio screen is not a full stress test. My recommendation is to defer a direct PATH investment and defer approval of the system for actual decision use while the outstanding evidence is reviewed.
