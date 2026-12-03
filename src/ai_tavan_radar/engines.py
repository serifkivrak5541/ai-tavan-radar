def aday_puani(h):
    change = h.get("change_pct")
    volume = h.get("volume_ratio")
    position = h.get("close_position")

    if not all(isinstance(x, (int, float)) for x in
               [change, volume, position]):
        return None

    if not 0 <= position <= 1 or volume <= 0:
        return None

    score = 0
    score += 35 if volume >= 3 else 25 if volume >= 2 else 15 if volume >= 1.5 else 0
    score += 25 if position >= .85 else 15 if position >= .70 else 0
    return score

def tavan_adaylari(stocks):
    results = []

    for h in stocks:
        change = h.get("change_pct")
        score = aday_puani(h)

        if score is None or not isinstance(change, (int, float)):
            continue

        if 0 < change < 9:
            score += min(change, 8.9) * 2
            if score >= 30:
                results.append({
                    "symbol": h.get("symbol"),
                    "score": round(score, 1)
                })

    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "ana": results[:3],
        "yedek": results[3:5]
    }

def tavan_devam(stocks):
    results = []

    for h in stocks:
        change = h.get("change_pct")
        pullback = h.get("pullback_from_high_pct")
        score = aday_puani(h)

        if score is None:
            continue

        if not isinstance(change, (int, float)):
            continue

        if not isinstance(pullback, (int, float)):
            continue

        if change < 9 or pullback < 0:
            continue

        if pullback <= .5:
            score += 30
        elif pullback <= 1:
            score += 20
        elif pullback <= 1.5:
            score += 10
        else:
            continue

        if score >= 40:
            results.append({
                "symbol": h.get("symbol"),
                "score": round(score, 1),
                "pullback": pullback
            })

    return sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )
