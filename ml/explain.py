def explain(row):
    if row["attempts"] > 20 and row["avg_gap"] < 5:
        return "Brute force pattern"
    return "Normal behavior"