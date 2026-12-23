import pandas as pd
from src.config import FEATURES


def analyse(student):
    """Rule-based readiness score, skill gaps and recommendations."""
    score, rows, tips = 0.0, [], []
    for key, (label, _, _, _, target, weight, advice) in FEATURES.items():
        value = student[key]
        score += weight * min(value / target, 1)
        gap = max(target - value, 0)
        rows.append({"Skill": label, "You": value, "Target": target, "Gap": round(gap, 2),
                     "Achieved %": round(min(value / target, 1) * 100)})
        if gap > 0:
            tips.append((weight * gap / target, f"**{label}:** {advice}"))
    score -= 5 * student["backlogs"]
    tips = [t for _, t in sorted(tips, reverse=True)]
    if student["backlogs"]:
        tips.insert(0, "**Backlogs:** Clear these first. Many companies require none.")
    if not tips:
        tips = ["You meet every target. Keep practising mock interviews."]
    return round(max(score, 0)), pd.DataFrame(rows), tips
