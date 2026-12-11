# Locked changed-input test result

The student confirmed their prediction was independently authored with AI off. It was committed on GitHub before the comparison, in commit [3f095500116882d1c12d0e62c8b5038334fcb9df](https://github.com/snikolaherning/Project-2/commit/3f095500116882d1c12d0e62c8b5038334fcb9df), committed December 9, 2026 at 11:45:54 a.m. Eastern. The unchanged prediction is in [the committed record](https://github.com/snikolaherning/Project-2/blob/3f095500116882d1c12d0e62c8b5038334fcb9df/docs/locked-prediction.md). On December 10, the student confirmed that they also ran the 11%-to-13% comparison independently with AI closed. A timestamp and saved output for that separate student run were not supplied with this confirmation. The specific outputs tabulated below come from the separately documented Codex execution after verification of the prediction commit; that execution was AI-assisted.

## Controlled comparison

Used `bridge.evaluate` and the reused corporate model, downside case, historical price $13.03 per share as of October 19, 2026, hypothetical 2% PATH weight, and illustrative 1% portfolio loss budget. Only WACC changed; the PATH position was funded hypothetically and other holdings were held flat.

| Measure | 11% WACC | 13% WACC | Change |
| --- | ---: | ---: | ---: |
| Model value per share | $2.6823 | $2.5290 | -$0.1533 (-5.72%) |
| Loss on PATH position versus $13.03 | 79.41% | 80.59% | +1.18 percentage points |
| Contribution to portfolio loss at 2% weight | 1.5883% | 1.6118% | +0.0235 percentage points |
| 1% illustrative loss screen | Fail | Fail | No change |
| Existing mandate | PATH blocked | PATH blocked | No change |

The student's prediction was a $0.75 decrease, from $5.69 to about $4.95, position loss increasing from approximately 55% to 61%, and a continued watch/defer decision. The direction of value and loss, and unchanged watch/defer decision, agree; the levels and magnitude do not. The prediction referred to a $12.68 historical price and an unconfirmed $5.69 baseline, while this comparison uses the app's $13.03 price and downside-case $2.6823 baseline. This mismatch prevents an apples-to-apples magnitude test. The source date and operating-case assumptions of the student's original baseline remain unknown, so the discrepancy cannot be fully attributed or corrected retroactively. The 11% and 13% discount rates are illustrative, not newly sourced WACC estimates.

The result is an illustrative instantaneous PATH-only mark with all other holdings flat, before costs; it is not an overall portfolio stress, forecast, or approved mandate change. No live PATH allocation is authorized. The recorded decision effect is that the risk screen remains failed and the mandate remains blocking; the watch/defer action is unchanged. The simulation does not by itself establish whether the system is fit for decision use.

Reproduction from the project folder:

```sh
python -c 'import json; from bridge import evaluate; print(json.dumps({"baseline":evaluate(.02,.01,"downside",.11),"changed":evaluate(.02,.01,"downside",.13)},indent=2))'
```
