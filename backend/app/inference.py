from math import isfinite
def scenario(revenue, cost, shock):
    if not all(isfinite(x) for x in (revenue,cost,shock)) or min(revenue,cost)<0 or not -100<=shock<=100:
        raise ValueError('Inputs out of range')
    adjusted=revenue*(1+shock/100)
    return {'baseline':round(revenue-cost,2),'scenario':round(adjusted-cost,2),'revenue':round(adjusted,2)}
