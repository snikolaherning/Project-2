"""Illustrative PATH shock bridge; not a forecast or mandate authorization."""
from math import isfinite
from corporate import model


def evaluate(weight, loss_budget, case='downside', wacc=None):
    if not all(isfinite(x) for x in (weight, loss_budget)) or not 0 <= weight <= .10 or not 0 <= loss_budget <= .10:
        raise ValueError('Weight and loss budget must be finite and between 0 and 10%.')
    if case not in ('downside', 'base', 'upside'):
        raise ValueError('Unknown corporate case.')
    if wacc is not None and (not isfinite(wacc) or not .07 <= wacc <= .20):
        raise ValueError('WACC must be between 7% and 20%.')
    data = model.load()
    price = data['market']['PATH']['price']
    assumptions, _, valuation = model.run(data, case=case, override={'wacc': wacc} if wacc is not None else None)
    value = valuation['per_share']
    if not isfinite(price) or price <= 0 or not isfinite(value) or value < 0:
        raise ValueError('Invalid price or valuation; stop the bridge.')
    shock = value / price - 1
    # Scenario loss attributed to this sleeve; positive upside is not a negative loss.
    loss = weight * max(0., -shock)
    return {'case': case, 'price': price, 'value': value, 'shock': shock, 'wacc': assumptions['wacc'],
            'weight': weight, 'sleeve_loss': loss, 'loss_budget': loss_budget,
            'risk_gate': 'PASS' if loss <= loss_budget else 'FAIL',
            'mandate_gate': 'BLOCK: PATH is outside the approved ETF universe',
            'live_allocation': 0.0, 'as_of': data['metadata']['valuation_date']}


def funded_stress(weight, price, value):
    """Illustrative PATH purchase funded from BIL in an 85/15 mix; others flat."""
    if not all(isfinite(x) for x in (weight,price,value)) or not 0 <= weight <= .10 or price <= 0 or value < 0:
        raise ValueError('Invalid funding or scenario value.')
    bil=.85-weight
    return {'bil':bil,'vt':.15,'path':weight,'total':bil+.15+weight,
            'bil_floor_pass':bil>=.20,
            'path_shock':value/price-1,
            'total_portfolio_change_if_other_holdings_flat':weight*(value/price-1),
            'mandate': 'CURRENT MANDATE BLOCKS PATH; amendment is hypothetical',
            'live_allocation':0.0}
