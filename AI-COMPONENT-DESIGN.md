# AI component: draft manual protocol and guard

Status: development only. No real AI call, AI output, source verification, or student challenge has yet been performed. The test fixture in `test_ai_guard.py` is invented for software testing and is not evidence about UiPath.

## Proposed role and decision link

The student supplies a dated primary-source passage containing a corporate risk. A generative model proposes a structured risk statement and an exact quote. The guard rejects malformed output, an unrecognized source identifier and quotes absent from that exact passage. A human then checks whether the quote actually supports the interpretation and whether omitted context changes it. Until reviewed, the finding is quarantined. The proposed investment decision gate would defer a research-sleeve decision if a material, unresolved corporate risk is identified. The API, manual-entry interface and review gate are now implemented and software-tested with fixtures. They have not been exercised with a real AI response or established as sufficiently load-bearing; ask the instructor whether this role suffices.

## Draft prompt template

> Using only the source passage below, identify one risk material to the proposed UiPath research-sleeve decision. Return a JSON object with exactly three string keys: `risk`, `quote`, and `source_id`. The quote must reproduce an uninterrupted passage exactly, and `source_id` must equal the supplied identifier. Do not make a valuation, infer missing facts, or recommend an allocation. If the source does not contain a relevant risk, say so in the risk field and quote supporting context. Source ID: [insert]. Source passage: [insert].

Use the Purdue GenAI Studio API as directed by the brief. If it fails, the assignment permits the manual protocol: save the exact prompt, actual pasted output and validation. Do not invent an API result or claim a call occurred.

## Remaining controls and evidence

- Select a relevant dated primary-source passage and record source URL, publication date, access date and any permitted-use constraints.
- Preserve the exact prompt and the actual model, version, date, output, API/manual route and failure if relevant; never commit a key.
- Check quotation and source identity with `ai_guard.validate_extraction`; inspect context and materiality independently. The automated guard cannot detect misleading cherry-picking, unsupported interpretation or an omitted risk.
- Document one real challenged or corrected output and the evidence and disposition. Connect the reviewed finding to an explicit, testable decision gate. Add refusal tests for missing, conflicting and unreviewed AI evidence.
- Ensure a clean user can operate either the live call or documented fallback; provide an empty `.env.example` if credentials become necessary. Never send confidential or private material without proper authorization.
