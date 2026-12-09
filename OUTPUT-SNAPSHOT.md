# Prototype output snapshot — November 29, 2026

Executed locally on the historical inputs. This is preliminary research evidence, not the required final cold-user run or locked changed-input experiment. PATH price: $13.03 on October 19, 2026; downside scenario; hypothetical 2% PATH weight; 1% illustrative PATH-only loss budget. The 11% WACC is the old classroom assumption, not a newly sourced estimate.

| WACC | Downside model value/share | PATH-only loss contribution | Risk screen |
| --- | ---: | ---: | --- |
| 10% | $2.7928 | 1.5713% | FAIL |
| 11% | $2.6823 | 1.5883% | FAIL |
| 14% | $2.4738 | 1.6203% | FAIL |

At every setting, the separate mandate gate blocks PATH because the Project 2 investment universe excludes individual shares; live allocation remains 0%. This calculation assumes the rest of the portfolio stays unchanged; it is not a full portfolio drawdown. These automatic checks are not the student's AI-off changed-input record.

Four bridge tests passed, including known arithmetic, input refusal, frozen-case execution and WACC direction. A Streamlit application test launched the interface, changed WACC and reset controls successfully. A later fresh developer-created environment installed dependencies and displayed the app; an independent user cold run remains outstanding. The [separate locked changed-input record](docs/locked-test-result.md) compares 11% with 13% WACC after the student's AI-off prediction was committed. The current Project 2 engine rejects the historical 85/15 candidate on its 5% net return target and remains simulation only.
