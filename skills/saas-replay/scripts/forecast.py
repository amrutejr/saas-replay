"""Calculate 12 monthly cohorts from scenario JSON using Python 3."""
import json
import math
import sys


def number(x, field, limit=1e15):
    if type(x) not in (int, float) or not 0 <= x <= limit or not math.isfinite(x):
        raise ValueError("Invalid " + field)
    return x


def forecast(s):
    price, market, capacity = [number(s[k], k) for k in ("price", "market", "capacity")]
    churn = number(s["churn"], "churn", 1)
    channels = s["channels"]
    if not isinstance(channels, list) or not channels:
        raise ValueError("Provide at least one channel")
    wins = [0.0] * 12
    total = 0
    for c in channels:
        reach = c["reach"]
        if not isinstance(reach, list) or len(reach) != 12:
            raise ValueError("Provide 12 months of unique qualified reach")
        rate = number(c["conversion"], "conversion", 1)
        lag = c["lag"]
        if type(lag) is not int or lag < 0:
            raise ValueError("lag must be a nonnegative whole month count")
        for i, count in enumerate(reach):
            total += number(count, "reach")
            if i + lag < 12:
                wins[i + lag] += count * rate
    if total > market:
        raise ValueError("Unique reach exceeds market. Check overlap and saturation.")
    active = revenue = 0.0
    rows = []
    for month, new in enumerate(wins, 1):
        active = min(capacity, active * (1 - churn) + new)
        mrr = price * active
        revenue += mrr
        rows.append(dict(month=month, active=round(active, 3), mrr=round(mrr, 2),
                         cumulative_sales=round(revenue, 2)))
    return rows


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            cases = json.load(f)
        if not isinstance(cases, dict) or not cases:
            raise ValueError("Provide a nonempty object of named scenarios")
        print(json.dumps({name: forecast(case) for name, case in cases.items()}, indent=2))
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        sys.exit("Usage: python3 forecast.py cases.json — check inputs: " + str(exc))
