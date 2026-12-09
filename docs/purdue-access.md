# Purdue GenAI access — practical setup

The instructor's original URL returned 404 when checked November 29. The current [RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/) describes the GenAI Studio API and Settings → Account → API Keys. Do not send your key to Codex or commit it.

1. Sign in to Purdue GenAI Studio using the access route in the RCAC guide. Check that you can view the model list and the API Keys setting. If access is unavailable, note the exact error; RCAC supports account access.
2. When ready to run locally, create a key according to the guide. In a private terminal session, set the `GENAI_API_KEY` environment variable yourself; the app never asks you to paste it into the UI. `.env.example` only lists its name and is not loaded automatically. Clear it after use if desired. Do not share your screen while entering it.
3. Start the app from that same terminal. Supply a short public filing passage and source ID; choose an available model ID. Clicking the Purdue request button sends that passage and prompt to Purdue. Keep a dated record of the model, exact prompt, response and your source check. The example `gpt-oss:120b` comes from the RCAC guide; availability is not confirmed for this account.
4. If API access fails, preserve the actual error and use the assignment's manual protocol: the exact prompt, actual pasted model output and validation. Do not substitute a simulated test for a real response.

Quote matching only verifies matching text in the supplied passage. Verify the original filing, full context, significance and any omissions personally. Record an actual challenged or corrected output. The model cannot change the mandate or authorize capital.
