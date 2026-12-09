"""Seeded hypothetical distribution for the frozen PATH DCF; not calibrated."""
import math
import random
from corporate import model

DRIVERS=('growth','gm','sga','rd','dr')

def case_overrides(data, factor, wacc):
    if not -1 <= factor <= 1 or not .07 <= wacc <= .20:
        raise ValueError('Operating factor or WACC outside supported bounds.')
    base=model.assumptions(data,'base')
    endpoint=model.assumptions(data,'downside' if factor < 0 else 'upside')
    f=abs(factor)
    out={k:[x+f*(y-x) for x,y in zip(base[k],endpoint[k])] for k in DRIVERS}
    out['wacc']=wacc
    return out

def simulate(n=10000, seed=43900, tolerance=.10, factor_min=-1.0, factor_max=1.0, wacc_min=.09, wacc_max=.14):
    if not isinstance(n,int) or not 1 <= n <= 10000 or not isinstance(seed,int):
        raise ValueError('Use 1–10,000 scenarios and an integer seed.')
    if not all(math.isfinite(x) for x in (tolerance,factor_min,factor_max,wacc_min,wacc_max)):
        raise ValueError('All bounds must be finite.')
    if not 0 < tolerance < 1 or not -1 <= factor_min <= factor_max <= 1 or not .07 <= wacc_min <= wacc_max <= .20:
        raise ValueError('Invalid comparison band or scenario bounds.')
    rng=random.Random(seed); data=model.load(); price=data['market']['PATH']['price']
    values=[]; invalid=0
    for _ in range(n):
        factor=rng.uniform(factor_min,factor_max); wacc=rng.uniform(wacc_min,wacc_max)
        try:
            v=model.run(data,override=case_overrides(data,factor,wacc))[2]['per_share']
            if not math.isfinite(v): raise ValueError('Nonfinite value')
            values.append(v)
        except (ValueError,OverflowError,ZeroDivisionError): invalid+=1
    if not values: raise ValueError('Every scenario failed; no distribution can be reported.')
    under=sum(v>price*(1+tolerance) for v in values)
    near=sum(price*(1-tolerance)<=v<=price*(1+tolerance) for v in values)
    over=sum(v<price*(1-tolerance) for v in values)
    ordered=sorted(values)
    def pct(q): return ordered[round((len(ordered)-1)*q)]
    return {'n':n,'seed':seed,'price':price,'as_of':data['metadata']['valuation_date'],
      'tolerance':tolerance,'factor_min':factor_min,'factor_max':factor_max,'wacc_min':wacc_min,'wacc_max':wacc_max,
      'undervalued_count':under,'near_count':near,'overvalued_count':over,'invalid_count':invalid,
      'p05':pct(.05),'median':pct(.5),'p95':pct(.95),'values':values,
      'distribution':f'Uniform common operating factor {factor_min:.2f} to {factor_max:.2f}, and independent uniform WACC {wacc_min:.2%} to {wacc_max:.2%}; illustrative and uncalibrated.'}
