# Office hours feedback — reported December 8

The student reported that the instructor suggested a third component such as an in-app chatbot that discusses UiPath competitors, risk management and hedging, with analysis contributing to the decision. Another option mentioned was AI-generated scenarios using multiple variables, with a diagram and assessment of overvaluation or undervaluation. This is a student report, not a verbatim transcript; confirm exact requirements where unclear.

Changes: `app.py` now displays the three existing corporate scenarios, recalculated from the financial model, and provides a Purdue research-question interface. `ai_component.py:make_chat_prompt` constrains the assistant to supplied scenario facts and source text, acknowledges unknowns, prohibits invented probabilities and cannot authorize investment. A basic nonempty-output guard is not a fact check. No real AI response has been obtained or checked; the existing model scenarios are not AI-generated. The interface does not yet calculate a complete hedge, maintain a multi-turn conversation, or feed an independently reviewed AI conclusion into the financial decision. These remain open.

Do not present the fraction of scenarios above or below the share price as a probability. A defensible probability requires an explicit distribution or calibrated scenario weights, methodology, supporting evidence and sensitivity; otherwise show outcomes and call them conditional illustrations.

Open questions: Did the instructor approve the existing PATH/ETF mandate bridge? What did he say about funding a PATH sleeve and total portfolio risk? What are his instructions on WACC, source dates, real AI use, and the locked experiment? Check Purdue access; never share or commit the API key.
