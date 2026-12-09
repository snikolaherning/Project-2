# WACC source workup — historical case, preliminary

## A dated anchor, not a finished WACC

The [U.S. Treasury daily par yield curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202610&type=daily_treasury_yield_curve) lists **5.09% for the 10-year maturity on October 16, 2026**. That is the prior business day before the model's October 19, 2026 11:15 a.m. ET stock-price observation; using the previous day's curve is intended to avoid using the same day's later yield for a morning decision. The page was checked November 29, 2026. A historical vintage/publication-time check is still needed before claiming this exact value was verifiably available at that timestamp. A 10-year Treasury yield is a conventional proxy, not a perfect risk-free rate or a maturity match to every cash flow.

The original classroom WACC was 11%, based on 4.5% risk-free rate, beta 1.3 and equity risk premium 5%; the instructor requested dated, sourced components. As a **conditional illustration only**, replacing the risk-free input with 5.09% while retaining the **unsourced classroom** beta and premium gives an equity cost of 5.09% + 1.3 × 5.0% = **11.59%**. Treating that as WACC additionally assumes a 100% equity weight and no other financing adjustment. This is not a completed capital-structure analysis, a sourced beta or premium, or a student-approved new base case. Debt, cash, lease and claim treatment must be reconciled to the model's enterprise-to-equity bridge to avoid double counting. Do not apply the rate as a final WACC until beta method, benchmark, return interval/lookback, premium source and date, capital structure and timing are documented.

## Illustrative sensitivity, not a locked record

The following calculation uses the existing frozen October 19 model, changing only WACC within each case. The 13.09% rate is a **hypothetical** 150 bp shock to the conditional 11.59% illustration, not a sourced estimate. Both operating and WACC changes are combined in the last comparison.

| Operating case | WACC | Value per basic share |
| --- | ---: | ---: |
| Base | 11.00% | $4.4929 |
| Base | 11.59% | $4.2988 |
| Downside | 11.59% | $2.6294 |
| Downside | 13.09% | $2.5235 |

Changing both from base at 11.59% to downside at 13.09% reduces the modeled value by about $1.7753 per share. That combines operating assumptions and discount-rate movement; it is not an independent estimate of probability or actual future return. The source stock price is $13.03. The prototype's frozen model and historical price are not a current valuation. These runs were AI-assisted developer checks, not the student's AI-off changed-input record.

## What remains

1. Obtain a contemporaneously available, reproducible beta and document index, frequency, window, leverage and method. Check whether beta is meaningful for the company and adjust debt/equity assumptions consistently.
2. Select a dated equity-risk premium published by the decision date, define its method and currency, and retain source evidence. No source or contemporaneous number is asserted here.
3. Determine defensible capital-structure weights and after-tax debt cost or support an all-equity approximation; reconcile claims and cash in the equity bridge.
4. Confirm source publication times and decide whether to retain the historical as-of case or refresh all material inputs consistently.
5. Obtain the student's financial judgment and test the highest-risk claim, including terminal-value sensitivity. Instructor feedback should guide the final method.
