def score_property(p):
    score = 0
    if p.get("price", 0) < 600000:
        score += 25
    if p.get("beds", 0) >= 3:
        score += 15
    if p.get("baths", 0) >= 2:
        score += 10
    if p.get("sqft", 0) > 1200:
        score += 10
    return score
